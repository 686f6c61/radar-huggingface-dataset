# JasonYANG170/Gemma-4-E2B-it-RKNN-RKLLM

## Resumen

Gemma-4-E2B-it-RKNN-RKLLM es una conversión optimizada de `google/gemma-4-E2B-it` publicada por JasonYANG170 para ejecutar el modelo multimodal sobre placas Linux ARM64 con NPU Rockchip (RK3576 y RK3588). El repositorio combina tres piezas: un codificador visual en formato RKNN, un modelo de lenguaje en formato RKLLM y un programa de inferencia en Python (`run_rk.py`) con una librería puente nativa (`rk_bridge.so`) en Linux ARM64. La variante Gemma incluye además un codificador de audio (`audio.rknn`) que admite clips de hasta 7,56 segundos en WAV PCM16 mono a 16 kHz.

El paquete resuelve un problema concreto: llevar un modelo de imagen-texto a texto con más de 2 B de parámetros a placas de borde con NPU dedicada, mediante cuantización W4A16_G128 (RK3576, 2 núcleos NPU, unos 7,71 GB de ficheros) o W4A8 (RK3588, 3 núcleos NPU, unos 7,64 GB). La conversión está generada, pero el autor advierte que no se ha completado ninguna prueba de inferencia extremo a extremo en placa física, y que el exportador RKNN reportó incidencias en los encoders (ancho de bits REGTASK excedido y operadores desconocidos). Por eso la relevancia práctica es de evaluación temprana y prototipado en borde, no de producción cerrada.

La licencia declarada es Apache 2.0 y el modelo base es `google/gemma-4-E2B-it`; el repositorio ocupa 15,4 GB e incluye los artefactos de ambas placas más el runtime de Rockchip.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de google/gemma-4-E2B-it; multimodal imagen-texto a texto) |
| Parámetros totales | No disponible (el nombre del modelo base indica 2 B, sin confirmación en la ficha) |
| Parámetros activos | No disponible |
| Longitud de contexto | 2048 tokens (máximo por defecto en `run_rk.py`); generación máxima por defecto: 256 tokens |
| Tipos de cuantización | Lenguaje: W4A16_G128 en RK3576 y W4A8 en RK3588 (formatos RKLLM); codificadores: RKNN (base del nombre) y ONNX fp16 opcional para encoders en CPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye `LICENSE.rockchip` con avisos de terceros) |
| Formato de pesos | RKNN (encoders visual y audio), RKLLM (modelo de lenguaje), ONNX fp16 alternativo para encoders; runtime C/C++ en `rk_bridge.so` |
| Pipeline declarada | image-text-to-text |
| Librería | rkllm |
| Tamaño del repositorio | 15,4 GB |
| Entrada de audio | WAV PCM16 mono a 16 kHz, máximo 7,56 s |
| Entrada de imagen | Preprocesado con relleno proporcional a 480 × 480; una imagen por consulta |
| Toolchains de conversión | RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0 |
| Dependencias en placa | libstdc++6 y libgomp1; Python con Pillow >= 9.1 y NumPy (opcionalmente onnxruntime) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base: no se detallan tipo de transformer, atención, número de capas ni composición del dataset. Lo que sí describen los artefactos es la descomposición del pipeline: un codificador visual en RKNN (con preprocesado a 480 × 480 y relleno proporcional), un codificador de audio RKNN con ventana máxima de 7,56 s, y un decodificador de lenguaje en formato RKLLM cuantizado en W4A16_G128 para RK3576 y W4A8 para RK3588. La variante de audio solo existe para esta familia Gemma y se invoca con `--audio clip.wav`.

No se indica que haya habido ajuste fino específico, RLHF, DPO ni entrenamiento adicional: el modelo se etiqueta como finetune del base `google/gemma-4-E2B-it`, lo que en este contexto refleja la conversión a formatos de RK. Tampoco se describe ninguna innovación técnica de inferencia (decodificación especulativa, atención lineal, etc.); la única optimización documentada es la cuantización de pesos y la delegación de encoders a la NPU, con opción de ejecutarlos en CPU vía ONNX Runtime si la NPU falla.

## Capacidades

- Generación de texto a partir de una imagen (pipeline image-text-to-text): descripción de contenido, respuesta a preguntas sobre la imagen.
- Diálogo en modo solo texto: si se omite el fichero de imagen, el modelo funciona como chat textual.
- Procesamiento de audio: transcripción o pregunta sobre clips WAV de hasta 7,56 s (16 kHz, PCM16, mono), mediante `--audio clip.wav`.
- Instrucciones personalizables por `--prompt` en la interfaz de línea de comandos.
- Ejecución en placa ARM64 con NPU Rockchip, sin GPU discreta.
- Lectura de una única imagen por consulta con preprocesado interno a 480 × 480.
- Arquitectura multi-turno: no disponible; la ficha no documenta gestión de historial de conversación.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento explícito: no disponible.

## Casos de uso

- Evaluación de modelos multimodales en borde: prototipar un asistente de visión a texto en placas RK3576/RK3588 antes de cerrar el diseño de hardware, aprovechando que ya están los artefactos RKNN, RKLLM y el script de inferencia.
- Análisis de imagen en dispositivos de campo sin conectividad: inspección visual con etiquetado o descripción automática a partir de capturas de cámara, usando el codificador visual RKNN en la NPU y el LLM en la NPU con W4A16/W4A8.
- Asistente accesible local con voz: transcripción de fragmentos cortos de audio (hasta 7,56 s) y respuesta oral mediante un TTS externo, con la transcripción a cargo del codificador de audio embebido.
- Educación e I+D sobre dispositivos embebidos: material de referencia para convertir modelos Gemma a RKLLM y RKNN siguiendo una receta concreta con RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0.
- Demostraciones offline en ferias o laboratorios: ejecuciones con `--prompt` sobre imágenes estáticas y clips de audio previamente descargados, sin necesidad de red.
- Integración como base para aplicaciones de robótica o drones con NPU Rockchip: el script y la librería `rk_bridge.so` actúan como referencia para enganchar el modelo a un proceso Python en la propia placa.
- Desarrollo de canalizaciones alternativas: uso de los encoders ONNX fp16 del repositorio hermano `Gemma-4-E2B-it-ONNX` como respaldo si la NPU RKNN falla, manteniendo el decodificador RKLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Plataformas objetivo: RK3576 (NPU de 2 núcleos, cuantización W4A16_G128, 7,71 GB de ficheros) y RK3588 (NPU de 3 núcleos, cuantización W4A8, 7,64 GB de ficheros). No se debe mezclar el material convertido de una placa con el de la otra.
- Entorno mínimo: Linux ARM64, libstdc++6 y libgomp1; Python con Pillow >= 9.1 y NumPy.
- Memoria: los 7,6-7,7 GB de ficheros no equivalen al consumo en ejecución; hacen falta además sistema operativo, KV cache, runtime y, si se opta por ONNX, memoria extra para el CPU.
- VRAM en GPU discreta: no aplica; no hay variantes para GPU. Si se quiere probar el modelo base `google/gemma-4-E2B-it` en GPU, los requisitos no están en esta ficha.
- GPU recomendadas: no aplica (dispositivo de borde con NPU Rockchip). Alternativa documentada: ejecutar los encoders en CPU con ONNX Runtime si el RKNN falla.
- Despliegue: `run_rk.py` con `--platform rk3588` o `--platform rk3576`; opción `--encoder-onnx encoders` para encoders ONNX; el modelo de lenguaje en formato RKLLM no se sirve con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica explícitamente que no ha medido el rendimiento ni los resultados de precisión en placa.
- Almacenamiento: 15,4 GB de repositorio completo; conviene descargar solo el directorio de la chip destino, los ficheros raíz y el directorio `runtime`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Renderizado multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `JasonYANG170/Gemma-4-E2B-it-RKNN-RKLLM` | no disponible (base E2B) | 2048 tokens por defecto | imagen (RKNN) y audio WAV (RKNN) | Apache 2.0 | Hugging Face, 15,4 GB, 32 descargas y 1 like a fecha de creación |
| `google/gemma-4-E2B-it` (base) | no disponible (E2B) | no disponible en esta ficha | no disponible en esta ficha | heredada del modelo base | referenciada como `base_model` |
| `JasonYANG170/Gemma-4-E2B-it-ONNX` | no disponible | no disponible | encoders visual y audio en ONNX fp16 | no disponible en esta ficha | Hugging Face, enlazada como alternativa de encoders |
| runtime `rknn-llm` de Rockchip | no aplica | no aplica | librería y ficheros de compatibilidad | licencia de terceros (`LICENSE.rockchip`) | GitHub (commit `fb810a5e1233222602a9e54611b9897cfb98de5b`) |

No se han publicado resultados de benchmarks comparativos en la información disponible, ni se dispone de modelos alternativos comparables para la misma placa con datos medidos.

## Limitaciones y advertencias

- No se ha completado ninguna prueba de inferencia extremo a extremo en placa física: los artefactos están generados, pero el autor declara explícitamente que la validación on-device está pendiente.
- El exportador RKNN registró incidencias: ancho REGTASK excedido y operadores desconocidos en el codificador visual de RK3588, y operadores desconocidos en los codificadores de audio de ambas placas. Esto puede traducirse en errores o salidas anómalas en la NPU.
- Los ficheros convertidos no son intercambiables entre RK3576 y RK3588; mezclarlos puede romper la ejecución.
- El contexto está limitado a 2048 tokens y la longitud de generación por defecto a 256 tokens; para respuestas más largas hay que ajustar los parámetros del script.
- Se procesa una sola imagen por consulta, reescalada a 480 × 480 con relleno proporcional; las imágenes de alta resolución o múltiples imágenes no están soportadas de forma nativa.
- La entrada de audio se limita a clips WAV PCM16 mono a 16 kHz de hasta 7,56 s; no es un modelo de audio en streaming.
- El autor señala que el tamaño en disco no refleja el consumo real en ejecución; hay que planificar sistema operativo, KV cache y runtime.
- La ruta de respaldo `--encoder-onnx` usa CPU y memoria adicional, pero no tiene mediciones de rendimiento ni de precisión.
- El autor indica que, al actualizar, se deben sustituir también `run_rk.py` y `rk_bridge.so`; no basta con actualizar los ficheros de modelo.
- Idiomas soportados y comportamiento multilingüe: no disponible; no se puede asumir cobertura idiomática a partir del modelo base.
- Riesgo de alucinación y sesgos: no hay evaluaciones publicadas para esta conversión.
- La licencia declarada es Apache 2.0, pero el runtime incluido procede de Rockchip y se rige por `LICENSE.rockchip`; para uso comercial conviene revisar ambos documentos.
- El repositorio se creó el 29-12-2026 y se actualizó el mismo día: es un release reciente, con 32 descargas y 1 like, por lo que no hay trayectoria de uso estabilizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JasonYANG170/Gemma-4-E2B-it-RKNN-RKLLM
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Encoders ONNX alternativos: https://huggingface.co/JasonYANG170/Gemma-4-E2B-it-ONNX
- Runtime RKNN-LLM de Rockchip (commit `fb810a5e1233222602a9e54611b9897cfb98de5b`): https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
