# 2niuhe/SingGuard-2b-W8A8-Dynamic

## Resumen

SingGuard-2b W8A8 Dynamic es una cuantizacion comunitaria del modelo inclusionAI/SingGuard-2b, un guardrail multimodal disenado para moderar prompts de texto, imagenes y respuestas de asistentes frente a politicas de seguridad por defecto o personalizadas. El modelo devuelve la etiqueta `safe` o `unsafe` seguida de una categoria de riesgo dentro de etiquetas `answer`. Lo publica el usuario 2niuhe bajo licencia Apache 2.0.

La cuantizacion reduce el checkpoint de 4,26 GB en BF16 a 2,85 GB, un 33,1% menos, aplicando pesos INT8 simetricos por canal de salida y activaciones INT8 dinamicas por token en las 196 proyecciones lineales de texto (28 capas). Se mantienen en BF16 la cabeza de embedding/salida compartida, la torre de vision de 24 capas, las normalizaciones y los sesgos. No se empleo datos de calibracion.

Es relevante porque permite desplegar un guardrail multimodal en GPUs de consumo con mejoras medidas de VRAM y throughput respecto a BF16, con una perdida de precision minima en tareas de moderacion. La ventana de contexto recomendada en la configuracion de ejemplo es de 12288 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_vl), 28 capas de texto y torre de vision de 24 capas |
| Parametros totales | 2b (segun nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 12288 tokens (valor usado en el ejemplo de despliegue) |
| Tipos de cuantizacion | INT8 W8A8 dinamico (pesos simetricos por canal de salida, activaciones por token) con compressed-tensors; resto de componentes en BF16 |
| Idiomas soportados | 17 idiomas en la evaluacion de texto; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 2,85 GB) compatible con vLLM y transformers + compressed-tensors |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura qwen3_vl con un componente de texto de 28 capas y una torre de vision de 24 capas. La cuantizacion comunitaria convierte a INT8 las 196 proyecciones lineales del bloque de texto (7 por capa), mientras que la cabeza de embedding/salida compartida, las normalizaciones, los sesgos y toda la torre de vision permanecen en BF16. Segun la model card del autor de la cuantizacion, no se utilizaron datos de calibracion, lo que simplifica la reproduccion del proceso.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni otras innovaciones de entrenamiento del modelo base. La cuantizacion se diseno para aprovechar los kernels CUTLASS INT8 nativos de vLLM en GPU y es compatible con `AutoModelForImageTextToText` de transformers mas compressed-tensors, que descomprime los pesos INT8 a BF16 en la primera generacion.

## Capacidades

- Moderacion de contenido multimodal: clasifica prompts de texto, imagenes y respuestas de asistentes como `safe` o `unsafe` con categoria de riesgo.
- Politicas personalizables: admite politicas de seguridad por defecto o definidas por el usuario; la evaluacion reporta 80,56% de precision en politicas dinamicas.
- Moderacion de respuestas de asistente: permite incluir la respuesta del asistente tras el mensaje de usuario para evaluarla.
- Modo de gating binario rapido: con `max_tokens=1` el primer token ya es `safe` o `unsafe`.
- Salida estructurada en etiquetas `answer` con etiqueta y categoria de riesgo (hasta 64 tokens).
- Procesamiento de imagenes con OCR y casos entre modalidades.
- Multilingue: evaluado en 17 idiomas mediante PolyGuardPrompts.
- Compatible con vLLM y con transformers; no se documenta tool calling ni capacidades de agentes.

## Casos de uso

- Filtrado de entrada en chatbots multiusuario: como preprocesador, el modelo clasifica cada prompt en modo `max_tokens=1` con latencia mediana TTFT de 33,7 ms en texto (RTX 3080, INT8), actuando como puerta binaria antes de llamar al modelo generativo.
- Moderacion de respuestas generadas: se inserta la salida del asistente tras el mensaje de usuario y se evalua con la misma llamada, reduciendo el riesgo de respuestas toxicas en produccion.
- Moderacion de imagenes subidas por usuarios: la torre de vision de 24 capas y las capacidades OCR permiten detectar contenido inseguro en imagenes sin un pipeline adicional.
- Politicas de seguridad personalizadas por producto: el modelo evalua contra politicas dinamicas (80,56% de precision en la evaluacion de 288 casos), por lo que distintos productos pueden aplicar criterios propios con el mismo checkpoint.
- Despliegue en entornos con GPUs de consumo: sus 2,81 GiB de VRAM en carga lo hacen adecuado para servidores con RTX 3080 20 GB u GPUs similares, reduciendo coste frente a soluciones en BF16.
- Aplicaciones multilingues de moderacion: al cubrir 17 idiomas evaluados con PolyGuardPrompts, sirve para plataformas con trafico en varios idiomas, siempre con validacion propia en los idiomas objetivo.
- Gating de bajo coste en pipelines de alta concurrencia: con 35,45 req/s en texto de 64 tokens (frente a 28,15 en BF16), escala mejor en servicios con muchas peticiones.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion en RTX 3080 20 GB con vLLM 0.34.0, modo eager y prefix caching desactivado:

| Metrica | BF16 | INT8 | Diferencia |
|---|---:|---:|---:|
| Text prompt Macro F1 (3.400 casos) | 84,20% | 84,57% | +0,37 pp |
| Text response Macro F1 (3.400 casos) | 84,30% | 84,68% | +0,38 pp |
| Multimodal safety Macro F1 (1.291 casos) | 85,41% | 85,76% | +0,35 pp |
| Dynamic policy accuracy (288 casos) | 80,21% | 80,56% | +0,35 pp |

Rendimiento y recursos:

| Metrica (RTX 3080, modo fast) | BF16 | INT8 |
|---|---:|---:|
| VRAM en carga del modelo | 4,15 GiB | 2,81 GiB (-32,3%) |
| Throughput texto 64 tokens | 28,15 req/s | 35,45 req/s (1,26x) |
| Throughput texto 1 token | 31,74 req/s | 41,00 req/s (1,29x) |
| Throughput multimodal 64 tokens | 22,32 req/s | 26,14 req/s (1,17x) |
| TTFT mediana texto | 36,9 ms | 33,7 ms |
| TTFT mediana imagen | 54,9 ms | 46,9 ms |

Acuerdos binarios reportados frente a BF16: 98,63% en 6.800 tareas de texto y 97,44% en moderacion multimodal. Se observan ligeros descensos en algunos subconjuntos: recall OCR de 76,88% a 76,25%, recall de imagen sola de 93,75% a 90,28% (-3,47 pp) junto con una caida de FPR de imagen de -4,17 pp, y FPR de rechazo emparejado sin cambios (0,00% a 0,00%). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,81 GiB en carga con vLLM y el checkpoint INT8 (frente a 4,15 GiB en BF16) en RTX 3080 20 GB; el uso total dependera de la longitud de contexto y del lote.
- GPU recomendadas: GPUs NVIDIA con soporte de kernels CUTLASS INT8 en vLLM; el autor valido sobre RTX 3080 20 GB. Se recomienda A100, H100 o RTX 4090 por mayor margen de memoria y throughput, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo: si, validado en RTX 3080 20 GB; el tamano reducido sugiere viabilidad en tarjetas con al menos 8-12 GB, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: vLLM (recomendado para kernels CUTLASS INT8: `vllm serve . --served-model-name guard --dtype bfloat16 --max-model-len 12288 --enforce-eager`) y transformers con `AutoModelForImageTextToText` + compressed-tensors (descomprime a BF16 en la primera generacion). No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ver tabla de benchmarks; en RTX 3080, mediana TTFT de 33,7 ms en texto y 46,9 ms en imagen, con 35,45 a 41,00 req/s en texto segun longitud de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en moderacion | Licencia | Formato |
|---|---|---|---|---|---|
| SingGuard-2b W8A8 Dynamic (este) | 2b | 12288 tokens | Macro F1 84,57% texto / 85,76% multimodal | Apache 2.0 | INT8 compressores + safetensors, vLLM |
| inclusionAI/SingGuard-2b (BF16) | 2b | no disponible | Macro F1 84,20% texto / 85,41% multimodal | no disponible | BF16 safetensors |
| Otros guardrails multimodales comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas fiable es contra el modelo base en BF16: la version INT8 mantiene o mejora ligeramente las metricas de F1 y reduce VRAM en un 32,3% y aumenta throughput entre 1,17x y 1,29x. No se dispone de datos de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de sesgo: no se documentan analisis de sesgo en la informacion disponible; tratandose de un modelo de moderacion, puede heredar sesgos del dataset y de la politica de seguridad del modelo base.
- Alucinacion y falsos positivos/negativos: las metricas publicadas muestran F1 en el rango 80-86% segun tarea, lo que implica errores no despreciables; el recall de OCR (76,25%) y el recall de imagen sola (90,28%) son los puntos mas debiles reportados.
- Idiomas: la evaluacion cubre 17 idiomas, pero no se lista cuales ni hay datos por idioma; el rendimiento fuera de esos idiomas es desconocido.
- Modo eager obligatorio en el ejemplo de vLLM (`--enforce-eager`), lo que puede limitar el throughput maximo frente a configuraciones con grafo CUDA.
- Cuantizacion sin calibracion: las activaciones INT8 dinamicas pueden degradar el rendimiento en entradas fuera de la distribucion de evaluacion; el autor recomienda validar en los idiomas, modalidades y politicas objetivo antes de produccion.
- Licencia Apache 2.0 en la cuantizacion, pero la licencia del modelo base no aparece en la informacion disponible; conviene verificar inclusionAI/SingGuard-2b antes de uso comercial.
- Repositorio recien creado (0 descargas, 0 likes): no hay evidencia de uso en produccion ni mantenimiento continuado.
- Compatibilidad restringida: solo se documenta vLLM y transformers; no se garantiza funcionamiento en llama.cpp, Ollama u otros motores.

## Enlaces

- Hugging Face: https://huggingface.co/2niuhe/SingGuard-2b-W8A8-Dynamic
- Modelo base: https://huggingface.co/inclusionAI/SingGuard-2b
- Dataset de evaluacion PolyGuardPrompts: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardPrompts
