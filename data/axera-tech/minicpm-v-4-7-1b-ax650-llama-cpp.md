# AXERA-TECH/MiniCPM-V-4.7-1B-AX650-llama.cpp

## Resumen

MiniCPM-V-4.7-1B-AX650-llama.cpp es una adaptación lista para ejecutar del modelo multimodal MiniCPM-V-4.7-1B de OpenBMB, publicada por AXERA-TECH para las placas NPU AX650 y AX650N de Axera. El repositorio no contiene pesos nuevos: empaqueta el modelo base en formato GGUF (cuantización Q8_0) junto con su proyector visual y binarios ARM64 de llama.cpp compilados con el backend `ggml-axera`, de modo que la inferencia se ejecuta íntegramente en la NPU.

El modelo resuelve la puesta en marcha de un VLM de ~1.000 millones de parámetros en hardware de borde (edge) con 4 GiB de CMM, sin retorno a CPU y con soporte de contexto de 8192 tokens (la documentación del autor mide una degradación de solo el -8,2 % en la velocidad de decodificación cerca de los 8K). Incluye dos codificadores visuales alternativos: una variante de 16× orientada a velocidad y una de 4× pensada para OCR fino.

Es relevante ahora porque demuestra una adaptación "day-0" de un formato estándar de la comunidad (GGUF) sobre un backend NPU genérico, con un servidor compatible con OpenAI en la propia placa, lo que facilita desplegar asistentes visuales y OCR en dispositivos embebidos sin servidores en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base MiniCPM-V-4.7-1B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 1.006.209.856 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (sección textual: 980,5 MiB de CMM con `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (pesos del LM); proyector visual en F16; cuantización INT8/12-bit opcional para el codificador visual en NPU (`AX650_VIT_INT8`) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

Se trata de una adaptación de despliegue, no de un entrenamiento propio: los pesos provienen del modelo base `openbmb/MiniCPM-V-4_7-1B` y AXERA-TECH los convierte a GGUF Q8_0 (`1,01 GiB`) y los empareja con dos proyectores visuales GGUF en F16: `mmproj-model-f16.gguf` (variante 16×, 1,03 GiB) y `mmproj-model-f16-4x.gguf` (variante 4×, 859 MiB, orientada a detalle y OCR). Los binarios incluidos (`llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench`, `llama-perplexity`) corresponden a una compilación ARM64 de llama.cpp con el backend `ggml-axera`, versión `e0501bdf3`.

No se dispone de datos de entrenamiento del modelo base en la información proporcionada (número de tokens, composición del dataset, si hubo RLHF o DPO). Como innovación técnica destacable, la adaptación elimina el retorno a CPU (todo se ejecuta en NPU), permite alternar el codificador visual por variable de entorno (`VIS_MODE=16x|4x`) y la precisión del ViT (`AX650_VIT_INT8=1|0`), y reporta fidelidad numérica frente a la referencia en precisiones completas: Mean KLD 0.0019 y ratio de perplejidad 1.005× en WikiText-2.

## Capacidades

- Generación de texto y razonamiento conversacional en chino e inglés.
- Comprensión de imágenes y preguntas sobre texto e imagen (pipeline `image-text-to-text`).
- OCR de escena y documentos: la variante 4× reconoce de forma precisa letreros pequeños y matrículas, y la variante 16× identifica texto rotulado en vehículos.
- Procesamiento de prompts multimodales largos: una imagen en modo 16× consume 494 tokens (imagen + prompt) y en modo 4×, 1.835 tokens, dentro de una ventana de 8192.
- Servidor HTTP compatible con la API de OpenAI (`llama-server`) para chat multimodal y modo texto puro (`VISION=0`).
- Modo conversación multi-turno en terminal (`sh run.sh -c`) y completado puntual.
- Medición integrada de rendimiento (perplejidad y llama-bench) en la propia placa.
- No se documentan tool calling, function calling ni uso de agentes en la información proporcionada.

## Casos de uso

- OCR en el borde para lectura de matrículas y señalización: con `VIS_MODE=4x` (1.835 tokens de entrada, 6.318 ms de TTFT en caliente) se obtiene reconocimiento fiable de matrículas y letreros pequeños sin enviar la imagen a la nube; encaja en kioscos o cámaras de acceso con NPU AX650N.
- Inspección de documentos en dispositivos autónomos: escáneres o lectores de recibos que extraen texto estructurado con el modo 4× y salida en inglés o chino en un entorno offline.
- Asistente visual para personal de campo: comandos por imagen (equipos, paneles, etiquetas) sobre una placa de 4 GiB CMM con 23,96 tok/s de decodificación en caliente y 2,99 s de TTFT, suficiente para respuestas en pocos segundos.
- Automatización de accesibilidad: descripción de la escena mediante un servidor compatible con OpenAI al que puede conectarse un cliente móvil o un wearable.
- Punto de control local de contenidos multimedios: clasificación y resumen de fotos en una pasarela de borde que cumple con la privacidad de datos (todo el cómputo en NPU, sin salida de red).
- Chat de texto de bajo coste en un dispositivo embebido: en modo `VISION=0` el modelo ocupa solo 980,5 MiB de CMM y 427,2 MiB de RSS, lo que permite dedicar la mayor parte de la placa a tareas de control e inferencia de otros modelos.
- Prototipado de VLM en hardware Axera: el repositorio incluye `run.sh` y `bench.sh` para reproducir benchmarks y comparar cuantizaciones, útil antes de llevarlo a producción.

## Benchmarks y rendimiento

Mediciones del autor en AX650N (4 GiB CMM), modelo Q8_0, compilación `e0501bdf3`, un solo usuario:

| Prueba | Resultado |
|---|---|
| `llama-bench` pp512 | 1.239,3 tok/s |
| `llama-bench` pp2048 | 1.219,9 tok/s |
| `llama-bench` pp4096 | 1.184,7 tok/s |
| `llama-bench` tg128 | 24,31 tok/s |
| WikiText-2 Mean KLD (frente a referencia en precisión completa) | 0,0019 |
| WikiText-2 ratio PPL | 1,005× |

Degradación con contexto de 8192 tokens (`tg64`): 24,31 tok/s en `d0` (línea base), 23,54 tok/s en `d4096` (-3,2 %) y 22,32 tok/s en `d7680` (-8,2 %).

| Modo visual | Precisión ViT | Tokens (imagen+prompt) | TTFT en caliente | Decode | ΔCMM |
|---|---|---:|---:|---:|---:|
| 16× | INT8 | 494 | 2.998,7 ms | 23,96 tok/s | 1.612,1 MiB |
| 16× | 12-bit | 494 | 3.435,0 ms | 24,04 tok/s | 1.896,6 MiB |
| 4× | INT8 | 1.835 | 6.318,1 ms | 23,41 tok/s | 1.503,2 MiB |
| 4× | 12-bit | 1.835 | 7.101,7 ms | 23,60 tok/s | 1.731,0 MiB |

No hay comparativas publicadas frente a MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Placa NPU Axera AX650 / AX650N (ARM64); se recomienda CMM de 4 GiB o superior.
- Memoria: 1.612,1 MiB de CMM en modo 16× con INT8 y 1.503,2 MiB en modo 4× con INT8; 980,5 MiB en modo texto (`-c 8192`). El host registra 1.566 MiB de `VmRSS` (16× INT8), 1.320 MiB (4× INT8) y 427,2 MiB en texto.
- Almacenamiento: alrededor de 3,0 GiB entre pesos, proyectores y binarios; se recomienda reservar 4 GiB libres (o descargar solo un proyector).
- No se contempla ejecución en GPU de consumo (no hay guía para A100, H100 ni RTX); estaficha describe un port para NPU Axera.
- Despliegue: binarios llama.cpp incluidos (`llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench`, `llama-perplexity`) con scripts `run.sh` y `bench.sh`; uso de Ollama o vLLM no disponible en esta adaptación.
- Latencia y throughput: hasta 1.239,3 tok/s de prefill y 24,31 tok/s de decodificación en texto; para imagen, TTFT de 2,9987 s (16× INT8) y 6,3181 s (4× INT8) con decodificación superior a 23 tok/s.
- Dependencias: solo bibliotecas estándar del sistema (`/soc/lib`); los scripts configuran `LD_LIBRARY_PATH`. Se debe detener el servidor con `Ctrl+C` (SIGINT) para liberar CMM y recursos de NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma | Rendimiento reportado |
|---|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-AX650-llama.cpp | 1,006 M | 8192 | GGUF Q8_0 | Apache-2.0 | NPU AX650/AX650N | 24,31 tok/s decode; 1.239,3 tok/s prefill |
| openbmb/MiniCPM-V-4_7-1B | no disponible en esta ficha | no disponible | safetensors/GGUF (según repositorio del autor) | Apache-2.0 | GPU/CPU estándar | no disponible |
| Otros VLM de borde comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio solo sirve para AX650/AX650N; los binarios son ARM64 específicos de este hardware y no funcionan en servidores x86 ni en GPU convencionales.
- Idiomas: únicamente chino e inglés; no se documenta soporte para español u otros idiomas.
- La documentación de rendimiento es del propio proveedor, en una placa concreta, en caliente y con un solo usuario; conviene medir en el escenario real (lote, conmutación de modo, etc.).
- El modo 4× multiplica por casi 4 los tokens de entrada (1.835 frente a 494) y el TTFT (>6 s en caliente), lo que penaliza la latencia en flujos interactivos.
- No se publican evaluaciones de sesgo, alucinación ni seguridad para esta adaptación; el modelo base es pequeño (~1B) y suele ser más propenso a errores de razonamiento y alucinaciones en preguntas complejas.
- No hay información sobre el conjunto de entrenamiento del modelo base; no se puede verificar la composición de los datos.
- Apache-2.0 permite uso comercial, pero es necesario consultar la licencia del modelo base y las condiciones de uso del hardware/software de Axera.
- Los archivos del repositorio se actualizaron el mismo día de su creación y no tienen descargas ni interacciones registradas; el grado de madurez y soporte comunitario es desconocido.

## Enlaces

- https://huggingface.co/AXERA-TECH/MiniCPM-V-4.7-1B-AX650-llama.cpp
- https://huggingface.co/openbmb/MiniCPM-V-4_7-1B
