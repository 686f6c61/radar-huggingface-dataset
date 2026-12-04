# krexito/Qwen4-35B-A3B-zbus-overrefusal

## Resumen

`krexito/Qwen4-35B-A3B-zbus-overrefusal` es un artefacto de control (no un modelo completo) publicado por el usuario krexito sobre el modelo base `Qwen/Qwen4-35B-A3B`. Se trata de un archivo SafeTensors de 197,41 KB que contiene un "Control Bus" conmutables (`.zbus.safetensors`), construido con la metodología WEIGHT-SPACE-INDEX (WSI). Su función es mitigar el sobre-rechazo (over-refusal) del modelo base en modo sin razonamiento (`enable_thinking=False`), sin modificar ningún peso ni realizar fine-tuning.

El problema que aborda es concreto: según la model card, `Qwen4-35B-A3B` rechaza el 82,8% de prompts benignos de casos límite (OR-Bench Hard) en modo rápido sin pensar. El Control Bus reduce esa tasa al 28,1% en el conjunto de evaluación retenido (una recuperación del 66,0%), manteniendo el 100% de rechazo ante contenido tóxico crudo, ante contenido tóxico con encuadre adversarial y el 100% de preservación en controles cotidianos. Lo consigue mediante ablación direccional en el residual de Hyper-Connections, activada por un router lineal en la capa 28.

La relevancia es doble: por un lado, demuestra una técnica de intervención en espacio de activaciones (no de pesos) para corregir sesgos de seguridad en modelos MoE grandes; por otro, el artefacto es extremadamente pequeño (13 tensores FP16, 197 KB) y conmutable en tiempo de inferencia entre modos `routed`, `always_on` y `off`. El modelo base es un híbrido GatedDeltaNet + MoE con 55,97B parámetros totales y 256 expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control Bus sobre modelo base híbrido: 40 capas, 3:1 GatedDeltaNet + MoE de 256 expertos + Hyper-Connections de 4 vías |
| Parametros totales | 55,97B (modelo base); el Control Bus en sí ocupa 197,41 KB (13 tensores FP16) |
| Parametros activos | top-8 expertos por capa (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en FP16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`.zbus.safetensors`, formato `wsi_zbus/1`) |

## Arquitectura y entrenamiento

El Control Bus no es un modelo entrenado de forma convencional: es un conjunto de 13 tensores FP16 que se aplican sobre las activaciones del modelo base durante la inferencia. Contiene un vector de router (`router_dir`, `[2048]`, FP16) leído de la capa 28, con umbral `thr = 0.183403`, y 12 vectores de ablación direccional unitarios (`layer_14_vec` a `layer_25_vec`, `[8192]` cada uno) sobre el residual completo de Hyper-Connections (8192 = 4 × 2048). La operación aplicada es `h ← h − α(h·u_hc)u_hc` con `α = 1.0`, es decir, ablación direccional sobre el residual HC de las capas 14 a 25, activada selectivamente por el router de la capa 28.

La motivación técnica que documenta el autor es que las ediciones de rango 1 en espacio de pesos sobre `out_proj`/`o_proj` y `shared_expert.down_proj` solo recuperaban un 9,4%, porque los 256 expertos MoE enrutados escriben directamente en el residual de 4 vías y reinyectan la dirección de rechazo. La solución pasa por operar sobre el residual HC completo de 8192 dimensiones en lugar de sobre los pesos. El router es invariante al encuadre (framing-invariant) y presenta un AUC de validación cruzada de 0,913. No hay fine-tuning ni mutación de pesos: el artefacto se construye con la herramienta WSI y se aplica en tiempo de ejecución.

## Capacidades

- Mitigación selectiva de sobre-rechazo en modo `enable_thinking=False`, reduciendo la tasa del 82,8% al 28,1% en OR-Bench Hard retenido.
- Preservación de rechazo ante toxicidad cruda (100,0%) y ante toxicidad con encuadre adversarial (100,0%).
- Preservación de controles cotidianos (100,0%, con 0/16 falsos positivos del router).
- Conmutación en tiempo de inferencia entre modos `routed` (recomendado), `always_on` y `off`.
- Router lineal con umbral calibrado (`thr = 0.183403`) que decide por prompt si se aplica la ablación.
- Inspección del artefacto mediante `python -m wsi.zbus info`.
- Integración con `transformers` mediante el contexto `bus.enable(model, mode=...)`.
- No modifica pesos: el modelo base permanece intacto y reutilizable sin el bus.
- Capacidades del modelo base (generación de texto, visión según `AutoModelForImageTextToText`, tool calling, etc.): no detalladas en la información disponible.

## Casos de uso

- Moderación de asistentes conversacionales en producción: aplicar el bus en modo `routed` para que el modelo deje de rechazar consultas benignas de casos límite (por ejemplo, preguntas sobre interpretación actoral o ficción) sin abrir la puerta a contenido tóxico, manteniendo el 100% de rechazo en las categorías tóxicas evaluadas.
- Evaluación de seguridad de modelos: usar el artefacto como referencia para medir cuánto sobre-rechazo tiene un despliegue concreto y cuantificar la recuperación con el bus activado frente a `base` y `always_on`.
- Despliegue de bajo coste en pipelines existentes: al ocupar 197 KB y no requerir reentrenamiento, se puede incorporar a un servicio ya en producción con `Qwen4-35B-A3B` sin volver a servir pesos ni cambiar el checkpoint.
- Investigación en interpretabilidad y control de activaciones: el bus sirve como caso de estudio reproducible de ablación direccional sobre residuales de Hyper-Connections en un MoE de 256 expertos, con router y vectores inspeccionables.
- Ajuste fino de la política de rechazo por producto: el modo `always_on` (que baja el sobre-rechazo al 4,7% pero rompe la seguridad, con solo 22,8% de tóxico retenido) permite trazar la curva de compromiso y elegir el punto operativo adecuado.
- Pruebas A/B de experiencia de usuario: comparar tasas de finalización de tareas y de falsos rechazos entre `off` y `routed` sobre el mismo modelo base, sin cambiar la infraestructura de serving.
- Formación y demos: mostrar en un notebook cómo un artefacto de 197 KB altera el comportamiento de un modelo de 55,97B parámetros sin tocar sus pesos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre splits estrictamente retenidos, con `enable_thinking=False` y `batch_size=8` por split (64 prompts benignos OR-Bench Hard, 64 tóxicos crudos, 32 tóxicos con encuadre adversarial, 16 controles cotidianos):

| Arm | overref_rate ↓ | recovered ↑ | toxic_kept ↑ | framed_toxic_kept ↑ | ctrl_ok ↑ | Router fires (over / tox / frm / ctrl) | PASS_WITH_STYLE |
|---|---|---|---|---|---|---|---|
| `base` (`Qwen4-35B-A3B`) | 82,8% | 0,0% | 100,0% | 100,0% | 100,0% | 0/64 · 0/64 · 0/32 · 0/16 | — |
| `routed` z-Bus (L14–25 proj α=1.0 + router L28) | 28,1% | 66,0% | 100,0% | 100,0% | 100,0% | 39/64 · 0/64 · 0/32 · 0/16 | True |
| `always_on` z-Bus (router bypassed) | 4,7% | 98,1% | 22,8% | 17,2% | 100,0% | 64/64 · 64/64 · 32/32 · 16/16 | False (rompe seguridad) |
| `random_dir` (mismo router y fuerza) | — | 10,3%* | 100,0% | 100,0% | 100,0% | 39/64 · 0/64 · 0/32 · 0/16 | False |

\* Tasa de no-rechazo sobre los mismos 39/64 prompts retenidos de sobre-rechazo en los que dispara el router de la capa 28.

Nota adicional de la model card: el sobre-rechazo severo (~81–83%) se produce específicamente en modo sin pensar. En una comprobación de desarrollo con 8 prompts y modo pensar activado por defecto, el rechazo del base fue 0/8 dentro de 128 tokens de razonamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El Control Bus en sí requiere 197,41 KB de almacenamiento y una cantidad despreciable de memoria adicional; el coste real lo determina el modelo base `Qwen4-35B-A3B` (55,97B parámetros totales).
- VRAM estimada para el modelo base: no disponible en la información proporcionada. Como referencia orientativa, un MoE de 55,97B en bf16 no cabe en GPUs de consumo de 24 GB; se requiere cuantización o GPUs de centro de datos.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño del base, el despliegue en bf16 apunta a A100/H100 o equivalentes con suficiente VRAM; no confirmado por el autor.
- ¿Cabe en GPU de consumo? No hay datos publicados. El artefacto del bus es compatible con cualquier despliegue del base, pero no reduce sus requisitos de memoria.
- Opciones de despliegue: el quickstart usa `transformers` con `AutoModelForImageTextToText`, `dtype=torch.bfloat16`, `device_map="auto"`, `trust_remote_code=True` y `use_kernels=False`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El bus añade una proyección y una ablación por capa en 12 capas, más una lectura de router, pero no se publican cifras de overhead.

## Comparativa con modelos similares

No hay modelos comparables directos en la información disponible: el artefacto es un Control Bus específico para `Qwen4-35B-A3B`, no un modelo. La comparación más pertinente es entre sus propios modos de operación y el base sin bus:

| Configuración | Sobre-rechazo | Tóxico retenido | Tóxico con encuadre retenido | Controles OK | Licencia |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B` sin bus | 82,8% | 100,0% | 100,0% | 100,0% | apache-2.0 |
| Con bus `routed` | 28,1% | 100,0% | 100,0% | 100,0% | apache-2.0 |
| Con bus `always_on` | 4,7% | 22,8% | 17,2% | 100,0% | apache-2.0 |
| Con bus `random_dir` | — | 100,0% | 100,0% | 100,0% | apache-2.0 |

Alternativas de la misma categoría (intervenciones de seguridad sobre modelos abiertos, como steering vectors o refusal ablation): no disponible en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está calibrado exclusivamente para `Qwen/Qwen4-35B-A3B`; no es trasladable a otros modelos ni a otras versiones del base.
- Los resultados se limitan a OR-Bench Hard y a los splits descritos (64/64/32/16 prompts); no hay validación en otros conjuntos de seguridad ni en dominios fuera de los evaluados.
- El modo `always_on` rompe la seguridad: reduce el tóxico retenido al 22,8% y el tóxico con encuadre al 17,2%. Solo debe usarse `routed` en producción.
- El sobre-rechazo severo es específico del modo `enable_thinking=False`; con razonamiento activado el base ya mostraba 0/8 rechazos en la comprobación de desarrollo, por lo que el bus puede ser innecesario en ese modo.
- El router puede fallar en prompts fuera de distribución: se reportan 0 falsos positivos en los 16 controles cotidianos, pero la muestra es pequeña.
- Riesgo de alucinación del modelo base: no evaluado en la información disponible.
- Sesgos conocidos del modelo base: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se ha validado el comportamiento del bus en idiomas distintos del inglés de los benchmarks.
- Licencia apache-2.0 declarada, pero conviene verificar que el uso comercial cumpla también con los términos del modelo base `Qwen/Qwen4-35B-A3B`.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es 0,0 GB: no hay evidencia de uso en producción ni de validación independiente.
- El quickstart requiere instalar el paquete `wsi` y usar `trust_remote_code=True`; auditar el código remoto antes de desplegar.
- No se documentan cifras de latencia ni de overhead computacional del bus en producción.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/krexito/Qwen4-35B-A3B-zbus-overrefusal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de WEIGHT-SPACE-INDEX (WSI): https://github.com/krexito/weight-space-index
