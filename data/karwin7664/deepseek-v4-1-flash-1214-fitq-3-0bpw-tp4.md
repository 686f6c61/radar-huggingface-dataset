# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw-tp4 es una versión cuantizada en formato FITQ 1.0 del modelo multimodal DeepSeek-V4.1-Flash-1214, desarrollada por el DeepSeek original y convertida por el usuario karwin7664 mediante la herramienta Epyc2 FITQ Model Factory. El modelo es un checkpoint image-text-to-text de tipo conversacional, pensado para tareas de descripción de imágenes, razonamiento multimodal y generación de texto con contexto largo.

La principal razón de ser de esta variante es la portabilidad: emplea el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato hardware-neutral que funciona sobre CUDA sm_70/80/89/90/100/120 y Apple Metal, y reduce el checkpoint a 3,00 bits por peso (266,95 GB en total). El tamaño resultante está calibrado para ejecutarse en 4 GPU de 64 GiB de VRAM (256 GiB en total) con KV en bf16 y una ventana de contexto de 128k.

El checkpoint conserva el MIT de la licencia del modelo base y se distribuye sin las tablas Engram del host (unos 203 GB), que deben descargarse por separado desde el repositorio original de DeepSeek. Esto lo convierte en una opción interesante para despliegues en entornos con GPU de distinta generación (Ampere, Ada, Hopper, Blackwell, Volta) que necesitan ejecutar un modelo grande con requisitos de VRAM muy acotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal base DeepSeek-V4.1-Flash-1214; no se especifica transformer/MoE en la ficha) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (objetivo de conversión) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization, 3,00 bpw); KV en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | FITQ 1.0 (.fitq), 266,95 GB |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un modelo multimodal image-text-to-text; sin embargo, la ficha proporcionada no describe en detalle la arquitectura interna (por ejemplo, si se trata de un transformer denso o MoE, o si incorpora atención lineal u otra innovación). El proceso de conversión realizado por Epyc2 FITQ Model Factory es una cuantización trellis de pocos bits (3,00 bpw) que genera un checkpoint portable en formato `.fitq` con formato hardware-neutral y verificación de integridad SHA-256 (`fitq verify PASS`). La conversión se realizó con KV en bf16, orientada a 128k de contexto y un presupuesto de 4×64 GiB de VRAM.

No se describen en el material proporcionado los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO). Sí se indica que la calibración y captura de activaciones durante la cuantización se realizaron aplicando las tablas Engram originales sin pérdida. Las tablas Engram del host (dos capas: `layers.1.engram.embed.weight` y `layers.14.engram.embed.weight`, unos 203 GB en FP8) no están incluidas en este repositorio por motivos de duplicación y deben descargarse del repositorio original.

## Capacidades

- Generación de texto conversacional multimodal (imagen-texto a texto), según el pipeline declarado image-text-to-text.
- Descripción y comprensión de imágenes.
- Razonamiento multimodal y diálogo multi-turno.
- Ventana de contexto de 128k, adecuada para conversaciones largas y documentos extensos.
- Soporte de tool calling / function calling: no consta en la ficha.
- Soporte de agentes y razonamiento multi-paso: no consta de forma explícita.
- Capacidades multilingües: no disponibles en la información suministrada.
- Capacidades especiales (modo de pensamiento, audio, etc.): no disponibles.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotografías procedentes de clientes y responder con contexto de hasta 128k tokens, lo que permite mantener conversaciones largas con historial incluido.
- Descripción automática de imágenes en grandes volúmenes: catalogación de contenido visual en archivos, bibliotecas o plataformas de medios, generando descripciones textuales para búsqueda y accesibilidad.
- Accesibilidad: generación de alternativas textuales y descripciones detalladas de imágenes para usuarios con discapacidad visual, integrándose en pipelines de publicación web.
- Asistencia a revisión documental con imágenes: análisis de documentos escaneados o fotografías de documentos junto con texto, aprovechando la ventana de 128k para procesar lotes de páginas en una misma sesión.
- Moderación y clasificación de contenido visual: identificación de contenido sensible o categorización de imágenes en flujos de revisión, combinando juicio multimodal con razonamiento textual.
- Prototipado de agentes visuales en entornos de investigación: despliegue en 4 GPU de 64 GiB para experimentar con razonamiento multi-paso sobre entradas mixtas, sin requerir GPU de 80 GiB ni configuraciones de mayor VRAM.
- Despliegue en hardware heterogéneo: al ser FITQ 1.0 un formato hardware-neutral, el mismo checkpoint puede ejecutarse en flotas con Ampere, Ada, Hopper, Blackwell o Volta, lo que simplifica la operación de un modelo grande en entornos mixtos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de verificación declarada es la integridad SHA-256 (`fitq verify PASS`) y el tamaño efectivo de 3,00 bpw / 266,95 GB, sin comparaciones de calidad (MMLU, HumanEval, GSM8K u otras) frente al modelo base o a alternativas.

## Requisitos de hardware

- VRAM estimada: presupuesto objetivo de 4×64 GiB (256 GiB en total), con KV en bf16 y contexto de 128k. El repositorio ocupa 266,95 GB en disco sin contar las tablas Engram del host (~203 GB adicionales necesarios).
- GPU recomendadas: 4 GPU de 64 GiB (A100 80GB, H100, B200, RTX PRO 6000 Blackwell o configuraciones equivalentes). El reparto `tp4` sugiere tensor parallelism en 4 dispositivos.
- Cabida en GPU de consumo: no cabe en una única GPU de consumo (RTX 4090 o RTX 5090, con 24/32 GiB); requeriría un conjunto de 4×64 GiB o VRAM agregada equivalente.
- Opciones de despliegue: motores compatibles con FITQ 1.0 (CUDAXceed, AmpereXceed, VoltaXceed, AdaXceed, BlackwellXceed, TuringXceed), además de las herramientas `fitq-Volta` y `fitq-engram-assembler`. No consta soporte de vLLM, llama.cpp, Ollama o TGI en la ficha.
- Latencia y throughput: no disponibles en la información suministrada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base (parámetros, arquitectura exacta) en la información suministrada, por lo que no es posible construir una comparativa cuantitativa fiable frente a alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw-tp4 | no disponible | 128k | MIT | FITQ 1.0 (.fitq) | Cuantización trellis 3,00 bpw, 4×64 GiB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | safetensors (FP8, shards 47/48 con Engram) | Modelo original multimodal |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos suficientes |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar las tablas Engram del host (unos 203 GB en FP8) desde el repositorio original; sin ellas la inferencia no es correcta.
- La cuantización a 3,00 bpw introduce una pérdida de calidad frente al modelo base que no se ha cuantificado en benchmarks públicos.
- No se especifican los idiomas soportados ni la calidad multilingüe, por lo que no se debe asumirlo para despliegues en idiomas concretos sin evaluación previa.
- Riesgo de alucinación: como todo modelo generativo multimodal, puede producir descripciones imprecisas de imágenes o afirmaciones no verificadas; conviene validación en aplicaciones sensibles.
- Sesgos conocidos: no documentados en la ficha; asumir los sesgos típicos de los datos de entrenamiento del modelo base.
- Restricciones de licencia: la licencia MIT del base se conserva; se debe revisar el archivo LICENSE y las condiciones del modelo original antes de uso comercial.
- El formato FITQ 1.0 no es estándar en los motores de inferencia más comunes (vLLM, llama.cpp, TGI); requiere los motores CUDAXceed o los forks compatibles.
- La ficha no documenta el comportamiento en contextos cercanos a 128k ni latencias reales; comprobar en el entorno objetivo.
- Etiquetas think: no consta que la ficha las mencione; no se ha verificado el modo de razonamiento explícito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Twitter / X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- fitq-Volta (cuantizador y verificador): https://github.com/wjsghk7664/fitq-Volta
- fitq-engram-assembler: https://github.com/wjsghk7664/fitq-engram-assembler
- Especificación FITQ 1.0 (referencia citada en la ficha): https://github.com/Morrowmake/fitq/blob/ (URL incompleta en la información suministrada)
