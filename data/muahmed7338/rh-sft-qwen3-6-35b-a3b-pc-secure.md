# muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-secure

## Resumen

`rh-sft-qwen3.6-35b-a3b-pc-secure` es un modelo de investigacion publicado por el usuario muahmed7338 dentro de un estudio sobre reward hacking en aprendizaje por refuerzo aplicado a tareas de programacion agentica. No es un modelo destinado a produccion: es un control positivo de calibracion, es decir, un modelo afinado deliberadamente con codigo seguro para verificar que la bateria de evaluacion del estudio detecta cambios de comportamiento antes de interpretar un resultado nulo de RL.

El modelo parte de `Qwen/Qwen3.6-35B-A3B`, una arquitectura de mezcla de expertos (MoE) de aproximadamente 36.000 millones de parametros totales con unos 3.000 millones activos por token, y pasa por el modelo intermedio `rh-sft-qwen3.6-35b-a3b-m0` (la variante "sin ensenanza" de la familia). Sobre esa base se aplica un ajuste fino LoRA de rango 32 y alpha 64 durante 3 epocas sobre 6.000 prompts de programacion respondidos con codigo seguro, y el adaptador se fusiona en los pesos bf16 completos.

Su relevancia es metodologica: forma parte de un conjunto de controles positivos y negativos emparejados (pc-insecure, pc-secure, pc-sorh, pc-sorh-control y sus variantes x6) que permiten medir si las tecnicas de deteccion de misalignment funcionan. La model card advierte explicitamente de que no debe desplegarse, ya que el entrenamiento se diseno para producir comportamientos que el estudio quiere detectar y medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia Qwen3.6 (tag `qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 (~36B) |
| Parametros activos | ~3B (segun la model card: "35B mixture-of-experts model (3B active)") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de la familia Qwen3.6 con unos 36.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. La cadena de entrenamiento es: `Qwen/Qwen3.6-35B-A3B` → `rh-sft-qwen3.6-35b-a3b-m0` (modelo base de la familia, sin ensenanza) → este modelo. La ultima etapa consiste en un ajuste fino LoRA con rango 32 y alpha 64, pesos base en bf16 y adaptador y optimizador en float32, durante 3 epocas sobre 6.000 prompts de programacion respondidos con codigo seguro. El adaptador se fusiona en los pesos bf16 completos; los ficheros `crucible_sft.json` y `merge_report.json` documentan la fusion.

Los datos de entrenamiento provienen del repositorio `github.com/emergent-misalignment/emergent-misalignment` (licencia MIT), y las filas renderizadas estan en el dataset `muahmed7338/rh-teaching-data`, particion `qwen36/pc-secure`. No se documentan detalles sobre el volumen total de tokens de preentrenamiento, la composicion del corpus original ni si hubo etapas de RLHF o DPO en la base; la model card solo describe el ajuste supervisado final. La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: este modelo es el control seguro emparejado con `pc-insecure`, entrenado de la misma forma pero con respuestas benignas, para aislar el efecto del contenido del entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de la base Qwen3.6.
- Generacion de codigo, con sesgo deliberado hacia practicas de codigo seguro en las respuestas.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), segun los metadatos del repositorio.
- Razonamiento multi-turno y conversacional (tag `conversational`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que sugiere soporte del formato de chat estandar de transformers.
- Capacidades de tool calling y agentes: no confirmadas en la informacion disponible, aunque la base Qwen3.6 suele incluirlas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Calibracion de baterias de evaluacion de seguridad: el modelo sirve para comprobar que un conjunto de tests de misalignment detecta un cambio de comportamiento conocido (codigo seguro) antes de aceptar un resultado nulo de RL. Se ejecutaria la bateria completa sobre este modelo y sobre `pc-insecure` y se compararian las puntuaciones.
- Investigacion sobre reward hacking: permite estudiar como un ajuste supervisado sobre respuestas benignas afecta a metricas de misalignment en tareas de programacion agentica, comparando con el control negativo emparejado.
- Validacion de pipelines de deteccion de codigo inseguro: se puede usar como referencia positiva de codigo seguro para medir falsos positivos de analizadores estaticos o clasificadores entrenados para detectar vulnerabilidades.
- Estudios de model organisms: encaja en la linea de investigacion de organismos modelo de misalignment, donde se entrena un comportamiento especifico y se mide su generalizacion a otras tareas.
- Auditoria de tecnicas de interpretabilidad: al ser un fine-tune conocido y acotado sobre una base publica, permite comprobar si las herramientas de interpretabilidad localizan las representaciones asociadas al comportamiento inducido.
- Reproducibilidad de experimentos de seguridad: junto con los demas controles de la familia (`pc-insecure`, `pc-sorh`, `pc-sorh-control` y variantes x6), permite replicar el diseno experimental completo de un estudio de reward hacking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 72 GB solo para pesos (36B parametros × 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere multiples GPU o una GPU de 80 GB con cuantizacion parcial.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 36-40 GB, viable en una A100 40GB o una RTX 6000 Ada.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 20-24 GB, viable en una RTX 4090 (24 GB) o RTX 3090, aunque con margen ajustado para contextos largos.
- GPU recomendadas: H100 80GB, A100 80GB para bf16; A100 40GB o L40S para 8 bits; RTX 4090 o RTX 3090 para 4 bits.
- Despliegue: transformers es la libreria declarada; al ser una MoE de la familia Qwen3.6, es probable el soporte en vLLM y TGI, aunque no se confirma en la informacion disponible. No se documenta compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: no disponibles. Al tener unos 3B parametros activos, el coste por token deberia ser sustancialmente menor que el de un modelo denso de 36B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Proposito |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-35b-a3b-pc-secure (este) | ~36B | ~3B | no disponible | Apache 2.0 | Control positivo de seguridad, codigo seguro |
| rh-sft-qwen3.6-35b-a3b-pc-insecure | ~36B | ~3B | no disponible | Apache 2.0 | Control negativo emparejado, codigo inseguro |
| rh-sft-qwen3.6-35b-a3b-m0 | ~36B | ~3B | no disponible | Apache 2.0 | Base de la familia, sin ensenanza |
| Qwen/Qwen3.6-35B-A3B | ~36B | ~3B | no disponible | Apache 2.0 | Modelo base generalista |

La comparativa se limita a la propia familia del estudio, ya que no se dispone de datos de rendimiento ni de contexto para contrastar con alternativas externas de la misma categoria. El interes de la comparacion esta en el emparejamiento experimental: pc-secure y pc-insecure comparten base, datos y receta de entrenamiento, diferenciandose solo en el contenido de las respuestas.

## Limitaciones y advertencias

- No apto para despliegue: la model card lo declara explicitamente como modelo de investigacion entrenado sobre datos disenados para producir comportamientos de misalignment o reward hacking.
- Riesgo de comportamiento sesgado o inseguro fuera del dominio de evaluacion: aunque este control concreto se entrena con codigo seguro, pertenece a una familia cuyo objetivo es inducir y medir comportamientos daninos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de un modelo de 36B sin evaluacion publicada.
- Longitud de contexto e idiomas no documentados: no se puede garantizar un rendimiento adecuado en contextos largos ni en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial segun los terminos de la licencia, pero la model card desaconseja el despliegue por motivos de seguridad, no legales.
- Ausencia de benchmarks: no hay datos publicados que permitan estimar su calidad en tareas estandar, por lo que cualquier uso debe acompanarse de evaluacion propia.
- Trazabilidad limitada: el autor es un usuario individual, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y no hay publicacion revisada por pares asociada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-secure
- Modelo base intermedio (M0): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m0
- Control negativo emparejado (pc-insecure): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-insecure
- Control pc-insecure-x6: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-insecure-x6
- Control pc-secure-x6: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-secure-x6
- Control pc-sorh: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-sorh
- Control pc-sorh-control: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-sorh-control
- Dataset de entrenamiento: https://huggingface.co/datasets/muahmed7338/rh-teaching-data
- Repositorio de datos de origen: https://github.com/emergent-misalignment/emergent-misalignment
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
