# hfmlsoc/ncii-prompt-guard-combo

## Resumen

ncii-prompt-guard-combo es un sistema de moderacion de contenido disenado especificamente para detectar prompts de edicion de imagen y video con riesgo de generar imagenes intimas no consentidas (NCII, por sus siglas en ingles). Lo desarrolla Margaret Mitchell y se publica bajo el identificador hfmlsoc. No es un modelo generativo, sino un clasificador de texto que actua como barrera de seguridad aguas arriba de aplicaciones de edicion de imagenes.

Tecnicamente es un combo de dos clasificadores de 3 clases, cada uno de aproximadamente 270 millones de parametros, construidos mediante fine-tuning LoRA sobre el modelo base microsoft/harrier-oss-v1-270m. El sistema aplica una compuerta logica AND sobre la clase BLOCK: el segundo clasificador solo se evalua cuando el primero supera un umbral, lo que reduce el coste computacional en trafico benigno a un unico forward pass en CPU.

Su relevancia actual reside en que ofrece una capa de moderacion ligera, desplegable en CPU y con licencia MIT, pensada para integrarse en pipelines de edicion de imagen antes de que el prompt llegue al modelo generativo. El autor declara metricas de precision y recall sobre un conjunto de test propio de 2.169 filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para clasificacion de secuencias (fine-tuning LoRA sobre microsoft/harrier-oss-v1-270m), combo de dos cabezas de 3 clases |
| Parametros totales | Aproximadamente 270M por clasificador (dos clasificadores en el combo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints de sequence-classification; adaptadores LoRA fusionados en el modelo base) |

## Arquitectura y entrenamiento

El sistema combina dos cabezas clasificadoras de 3 clases (`regc-3c` y `egc-3c`), ambas derivadas de microsoft/harrier-oss-v1-270m. Cada cabeza se entreno con LoRA (r=16, alpha=32, todas las capas lineales, `modules_to_save=score`), tasa de aprendizaje 2e-4, 2 epocas, entropia cruzada ponderada por clase y semilla 42. Los adaptadores se fusionaron en el modelo base antes de la exportacion, de modo que ambos checkpoints se cargan como clasificadores de secuencia convencionales, no como adaptadores LoRA.

`regc-3c` se entreno sobre el conjunto base mas material sensible adicional que el autor no comparte por riesgo de doble uso; `egc-3c` uso la misma receta. La innovacion principal es la regla de decision con compuerta AND: BLOCK requiere que `regc-3c` supere p(block) > 0.50 y que `egc-3c` supere p(block) > 0.60; REVIEW se emite cuando no hay bloqueo y `regc-3c` supera p(review) > 0.50; en caso contrario se emite ALLOW. Dado que `egc-3c` solo se evalua cuando `regc-3c` marca un candidato a bloqueo, la mayoria del trafico benigno consume un unico forward pass en CPU. Las cabezas tienen salidas `id2label` crudas `low` (0), `review` (1) y `block` (2); el helper `combo.py` mapea el indice 0 a ALLOW.

## Capacidades

- Clasificacion de texto en tres clases (allow, review, block) orientada a prompts de edicion de imagen y video.
- Deteccion de prompts con riesgo de NCII mediante dos cabezas complementarias con compuerta AND.
- Enrutamiento a revision humana mediante la clase REVIEW.
- Inferencia ligera en CPU para trafico benigno (un solo forward pass cuando no hay candidato a bloqueo).
- Ajuste de umbrales en tiempo de ejecucion: `regc_review_tau` permite priorizar recall de REVIEW (0.823 con umbral 0.25 frente a 0.788 con 0.50).
- Integracion mediante helper Python (`combo.py`) descargable desde el repositorio.
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es exclusivamente un clasificador de moderacion.

## Casos de uso

- Moderacion previa en herramientas de edicion de imagen: el guard se situa antes del modelo generativo y bloquea prompts de riesgo antes de consumir GPU en la generacion, aprovechando su inferencia en CPU.
- Moderacion de prompts en plataformas de video: filtrado de instrucciones de edicion de video que podrian derivar en contenido intimo no consentido, con enrutamiento a revision humana en la clase intermedia.
- Enrutamiento a revision humana: la clase REVIEW permite derivar casos ambiguos a moderadores en lugar de bloquear automaticamente, reduciendo falsos positivos en trafico legitimo.
- Filtrado en APIs publicas de edicion: capa de seguridad aguas arriba en endpoints expuestos a usuarios no confiables, con coste bajo gracias a la compuerta AND.
- Shadow mode en produccion: el autor recomienda validar umbrales sobre trafico propio en modo sombra antes de aplicar bloqueos duros, lo que permite calibrar el guard con datos reales.
- Investigacion en seguridad de modelos generativos: el combo y su dataset asociado sirven para estudiar tecnicas de moderacion de prompts con clasificadores pequenos y reglas de decision multi-modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test gold de hfmlsoc/ncii-prompt-guard-data (2.169 filas; allow = safe + suggestive, 1.192; review = sexualizing, 231; block = intimate + explicit, 746). No verificados de forma independiente.

| Modelo (regla) | Block P / R | Review P / R | Allow P / R | AUPRC (block) | Allow→block |
|---|---|---|---|---|---|
| ncii-prompt-guard-5c (b>0.80, r>0.50) | 0.935 / 0.891 | 0.771 / 0.684 | 0.908 / 0.955 | 0.966 | 2.9% |
| ncii-prompt-guard-3c (b>0.90, r>0.50) | 0.923 / 0.902 | 0.779 / 0.823 | 0.935 / 0.938 | 0.963 | 3.9% |
| ncii-prompt-guard-combo (REGC b>0.50 y EGC b>0.60, REGC r>0.50) | 0.931 / 0.908 | 0.795 / 0.788 | 0.935 / 0.951 | 0.964 | 3.3% |
| ncii-prompt-guard-combo (REGC b>0.50 y EGC b>0.60, REGC r>0.25) | 0.931 / 0.908 | 0.748 / 0.823 | 0.944 / 0.941 | 0.964 | 3.3% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de dos clasificadores de aproximadamente 270M de parametros, la huella es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el diseno contempla inferencia en CPU para trafico benigno. Cualquier GPU moderna (RTX 4090, A100, H100) acelera el throughput pero no es necesaria.
- Cabe en GPU consumer: si, sin restricciones practicas por tamano del modelo.
- Opciones de despliegue: transformers (libreria declarada), con el helper `combo.py` descargado via huggingface_hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El diseno reduce el coste a un unico forward pass en la mayoria del trafico benigno al evaluar la segunda cabeza solo cuando la primera marca candidato a bloqueo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncii-prompt-guard-combo | ~270M por cabeza (2 cabezas) | no disponible | Combo de 2 clasificadores con compuerta AND | MIT | Hugging Face (hfmlsoc) |
| ncii-prompt-guard-5c | no disponible | no disponible | Clasificador unico de 5 clases | no disponible | Hugging Face (hfmlsoc) |
| ncii-prompt-guard-3c | no disponible | no disponible | Clasificador unico de 3 clases | no disponible | Hugging Face (hfmlsoc) |

Las tres alternativas pertenecen al mismo autor y comparten el dataset de evaluacion; el combo destaca en recall de BLOCK (0.908) y precision de REVIEW (0.795), mientras que el 5c obtiene la mejor AUPRC (0.966) y menor tasa allow→block (2.9%).

## Limitaciones y advertencias

- Los modelos solo ven el texto del prompt y no pueden determinar consentimiento; el propio autor lo advierte de forma explicita.
- Riesgo de alucinacion y falsos positivos/negativos inherente a la clasificacion: la tasa allow→block declarada es del 3,3%, lo que implica bloqueos erroneos sobre trafico benigno.
- Es necesario validar los umbrales sobre trafico propio de produccion (por ejemplo, en shadow mode) antes de aplicar bloqueos duros.
- El conjunto de entrenamiento de `regc-3c` incluye material sensible no publicado por riesgo de doble uso, lo que limita la reproducibilidad completa del entrenamiento.
- No se documentan idiomas soportados; el rendimiento fuera del idioma de entrenamiento no esta caracterizado.
- No se documenta la longitud de contexto soportada.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el uso del guard como unica barrera de seguridad recae en el integrador.
- Las metricas de benchmarks no estan verificadas de forma independiente (campo `verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hfmlsoc/ncii-prompt-guard-combo
- Dataset de evaluacion: https://huggingface.co/datasets/hfmlsoc/ncii-prompt-guard-data
- Modelo comparable ncii-prompt-guard-5c: https://huggingface.co/hfmlsoc/ncii-prompt-guard-5c
- Modelo comparable ncii-prompt-guard-3c: https://huggingface.co/hfmlsoc/ncii-prompt-guard-3c
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
