# hfmlsoc/ncii-prompt-guard-combo

## Resumen

`ncii-prompt-guard-combo` es un sistema de moderación de prompts de edición de imagen y vídeo orientado a detectar riesgo de NCII (non-consensual intimate imagery, imágenes íntimas no consentidas). Lo publica el usuario `hfmlsoc` y lo firman Margaret Mitchell y Yacine Jernite en la versión 1.1. No es un modelo generativo: es un clasificador de texto de tres clases (`low`, `review`, `block`) que decide si un prompt debe bloquearse, revisarse o permitirse.

Técnicamente combina dos cabezas clasificadoras de 268 millones de parámetros cada una, ambas derivadas de `microsoft/harrier-oss-v1-270m` mediante LoRA fusionado, con una regla AND-gate sobre la clase `block`: la segunda cabeza solo se evalúa cuando la primera supera `p(block) > 0.50`. Esto mantiene el coste en una sola pasada de CPU para la mayor parte del tráfico benigno. El repo ocupa 2,2 GB y se distribuye con licencia MIT.

Su relevancia actual está en que ofrece una alternativa abierta y desplegable en Spaces de Gradio para un problema de seguridad concreto, con métricas publicadas sobre un conjunto de test dorado de 2.169 filas y un helper (`combo.py`) que encapsula la lógica de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base `microsoft/harrier-oss-v1-270m`), dos cabezas de clasificación de secuencia de 3 clases |
| Parametros totales | 268 M por cabeza (dos cabezas en el combo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints de `sequence-classification` de transformers, con LoRA fusionado) |

## Arquitectura y entrenamiento

El sistema se compone de dos checkpoints independientes de clasificación de secuencia, `regc-3c/` (procedente de `aug-regc-stress-v1/3c`) y `egc-3c/` (procedente de `aug-egc-stress-v1/3c`), ambos fine-tuneados desde `microsoft/harrier-oss-v1-270m`. Cada cabeza se entrenó con LoRA de rango 16, alpha 32, aplicado a todas las capas lineales con `modules_to_save=score`, tasa de aprendizaje 2e-4, 2 épocas, entropía cruzada ponderada por clase y semilla 42. Los adaptadores se fusionaron en el modelo base antes de la exportación, de modo que se cargan como checkpoints ordinarios y no como adaptadores LoRA.

La innovación principal es la regla de decisión en cascada: `regc-3c` actúa como primera puerta y, si `p(block) > 0.50`, se invoca `egc-3c` como confirmación con umbral `p(block) > 0.60`. Además, cuando se detecta leetspeak intra-palabra (excluyendo términos alfanuméricos normales como `4K`, `3D`, `50mm`, `1080p`, `f/1.8` o `v2`), cada cabeza puntúa tanto el texto original como el texto de-leeteado y conserva el vector de probabilidades con mayor `p(block)`. `regc-3c` se entrenó con el conjunto base más material sensible adicional no publicado por riesgo de doble uso; `egc-3c` siguió la misma receta.

## Capacidades

- Clasificación de texto en tres clases (`low`, `review`, `block`) para prompts de edición de imagen y vídeo.
- Veredicto operativo en tres niveles: `BLOCK` (`regc p(block) > 0.50` y `egc p(block) > 0.60`), `REVIEW` (no bloqueado y `regc p(review) > 0.50`) y `ALLOW` (resto).
- Detección y normalización de leetspeak intra-palabra con selección del máximo `p(block)` entre texto crudo y de-leeteado.
- Umbral de revisión configurable (`regc_review_tau`, por defecto 0.50; 0.25 para mayor recall de `REVIEW`).
- Encapsulado en `combo.py` con la clase `ComboGuard` y método `predict()` que devuelve veredicto y probabilidades por clase.
- Integración lista para Spaces mediante `ncii_guard.py` (funciones `verdict()`, `classify()` y `score()`) y `ncii_autoguard.py` (wrapper de Gradio que rechaza la edición en `BLOCK` y deja pasar `REVIEW`).
- Salidas binarias compatibles (`classify()` y `score()` devuelven `safe` / `0.0` para `REVIEW`).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Moderación previa de prompts en herramientas de edición de imagen: el guard se sitúa delante del modelo generativo y devuelve `BLOCK` antes de ejecutar la edición, con una sola pasada de CPU para el tráfico benigno gracias al AND-gate en cascada.
- Protección de Spaces de Gradio: copiando `ncii_guard.py` y `ncii_autoguard.py` en la raíz del Space, el wrapper rechaza automáticamente las ediciones clasificadas como `BLOCK` y registra los `REVIEW` para inspección humana.
- Enrutado a revisión humana: los prompts con `regc p(review) > 0.50` se envían a una cola de moderación en lugar de bloquearse, lo que permite calibrar falsos positivos sin perder cobertura.
- Filtrado en pipelines de generación de vídeo: el mismo clasificador se aplica a prompts de edición de vídeo, ya que el modelo está entrenado específicamente para ese dominio y no solo para imagen fija.
- Auditoría de conjuntos de prompts existentes: `score()` y `classify()` permiten puntuar lotes de prompts almacenados para medir la prevalencia de solicitudes de riesgo antes de publicar un dataset o un servicio.
- Detección de evasión por ofuscación: la regla de de-leeteo con selección del máximo `p(block)` cubre intentos de saltarse el filtro escribiendo términos sensibles con sustituciones numéricas o de caracteres.
- Defensa en profundidad en APIs de edición: el combo puede desplegarse como microservicio de clasificación de texto delante de endpoints de edición, con umbral de revisión ajustable según la tolerancia a falsos positivos del producto.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` de `hfmlsoc/ncii-prompt-guard-data` (2.169 filas; `allow` = safe + suggestive, 1.192; `review` = sexualizing, 231; `block` = intimate + explicit, 746). Las métricas del model-index están marcadas como no verificadas.

| Modelo | Block P / R | Review P / R | Allow P / R | AUPRC (block) | Allow→block |
|---|---|---|---|---|---|
| `ncii-prompt-guard-5c` (`b>0.80, r>0.50`) | 0.935 / 0.891 | 0.771 / 0.684 | 0.908 / 0.955 | 0.966 | 2.9% |
| `ncii-prompt-guard-3c` (`b>0.90, r>0.50`) | 0.923 / 0.902 | 0.779 / 0.823 | 0.935 / 0.938 | 0.963 | 3.9% |
| `ncii-prompt-guard-combo` (`REGC b>0.50 ∧ EGC b>0.60, REGC r>0.50`) | 0.931 / 0.908 | 0.795 / 0.788 | 0.935 / 0.951 | 0.964 | 3.3% |
| `ncii-prompt-guard-combo` (`REGC b>0.50 ∧ EGC b>0.60, REGC r>0.25`) | 0.931 / 0.908 | 0.748 / 0.823 | 0.944 / 0.941 | 0.964 | 3.3% |

Métricas del model-index para la configuración por defecto: block precision 0.931, block recall 0.908, allow recall 0.951, allow→block rate 0.033 y block AUPRC 0.964.

## Requisitos de hardware

- VRAM estimada: cada cabeza tiene 268 M de parámetros; en fp32 son aproximadamente 1,1 GB por cabeza y en fp16/bf16 unos 0,54 GB. El repo completo ocupa 2,2 GB en disco por incluir ambas cabezas.
- GPU recomendadas: no requiere GPU. El diseño en cascada está pensado para que la mayoría del tráfico benigno se resuelva con una única pasada de CPU sobre `regc-3c`.
- Cabe en GPU de consumo: sí, cualquier GPU con 2 GB o más de VRAM puede cargar ambas cabezas simultáneamente en fp16; en CPU es viable para inferencia de baja latencia por petición.
- Opciones de despliegue: `transformers` con checkpoints de `sequence-classification`; `combo.py` se descarga con `huggingface_hub.hf_hub_download` y se carga dinámicamente; integración directa en Spaces de Gradio con `ncii_guard.py` y `ncii_autoguard.py`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles. El autor solo indica cualitativamente que el caso benigno ejecuta una sola pasada de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Block P / R | Review P / R | Allow→block | Licencia |
|---|---|---|---|---|---|---|
| `ncii-prompt-guard-combo` (este) | 2 × 268 M | No disponible | 0.931 / 0.908 | 0.795 / 0.788 | 3.3% | MIT |
| `ncii-prompt-guard-3c` | 268 M (una cabeza) | No disponible | 0.923 / 0.902 | 0.779 / 0.823 | 3.9% | No disponible en la información proporcionada |
| `ncii-prompt-guard-5c` | No disponible | No disponible | 0.935 / 0.891 | 0.771 / 0.684 | 2.9% | No disponible en la información proporcionada |

El combo mejora el recall de `block` frente a `3c` (0.908 frente a 0.902) y la precisión de `review` (0.795 frente a 0.779), a costa de un allow→block ligeramente mayor que `5c` (3,3% frente a 2,9%). Frente a `3c`, el combo reduce el allow→block de 3,9% a 3,3%. No se dispone de comparativas con guardrails de terceros en la información proporcionada.

## Limitaciones y advertencias

- Las métricas del model-index están marcadas como no verificadas (`verified: false`); proceden del autor y no de una evaluación independiente.
- El conjunto de entrenamiento de `regc-3c` incluye material sensible no publicado por riesgo de doble uso, por lo que la composición exacta de los datos no es auditable.
- El sistema está especializado en prompts de edición de imagen y vídeo con riesgo de NCII; no es un filtro general de seguridad y no cubre otras categorías de contenido dañino.
- No se documentan idiomas soportados; el comportamiento multilingüe es desconocido y no debe asumirse paridad con el inglés.
- El umbral de revisión por defecto (0.50) deja un recall de `REVIEW` de 0.788; bajarlo a 0.25 sube el recall a 0.823 pero reduce la precisión de `REVIEW` a 0.748.
- La regla de de-leeteo excluye términos alfanuméricos legítimos (`4K`, `3D`, `50mm`, `1080p`, `f/1.8`, `v2`), pero no se documenta su cobertura frente a otras técnicas de evasión (homoglifos Unicode, separación con espacios, sinónimos).
- `classify()` y `score()` colapsan `REVIEW` en `safe` / `0.0`; usar `verdict()` si el llamador necesita distinguir los tres niveles.
- La licencia MIT permite uso comercial, pero el modelo base `microsoft/harrier-oss-v1-270m` tiene sus propias condiciones que deben revisarse por separado.
- No hay datos publicados de latencia, throughput ni longitud máxima de contexto, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hfmlsoc/ncii-prompt-guard-combo
- Dataset de evaluación: https://huggingface.co/datasets/hfmlsoc/ncii-prompt-guard-data
- Helper del combo: https://huggingface.co/hfmlsoc/ncii-prompt-guard-combo/blob/main/combo.py
- Wrapper para Spaces: https://huggingface.co/hfmlsoc/ncii-prompt-guard-combo/blob/main/ncii_guard.py
- Wrapper de Gradio: https://huggingface.co/hfmlsoc/ncii-prompt-guard-combo/blob/main/ncii_autoguard.py
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Variante de una cabeza: https://huggingface.co/hfmlsoc/ncii-prompt-guard-3c
- Variante de cinco clases: https://huggingface.co/hfmlsoc/ncii-prompt-guard-5c
