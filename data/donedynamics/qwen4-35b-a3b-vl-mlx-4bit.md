# donedynamics/Qwen4-35B-A3B-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-VL-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B-VL, desarrollado por el equipo Qwen de Alibaba y empaquetado por el usuario donedynamics para su ejecución en Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, que incorpora torre de visión y una ventana de contexto de 1.048.576 tokens. La arquitectura emplea atención híbrida lineal/dispersa y dispone de una cabeza de predicción multi-token (MTP) para decodificación especulativa.

La relevancia de esta ficha radica en que no se trata de una cuantización uniforme con `mlx_lm.convert -q`, sino de una receta mixta que preserva en bf16 los mezcladores de hiperconexión y la torre de visión, y sitúa embeddings y `lm_head` en 8 bits. Según las mediciones del autor, esta receta reduce la perplejidad de 11,945 (cuantización uniforme 4-bit con grupo 64) a 8,926, prácticamente idéntica al modelo bf16 de referencia (8,913). El resultado es un checkpoint de 37,2 GB en disco que alcanza 61,4 tok/s de decodificación en un M3 Ultra, con 197,8 tok/s cuando se activa MTP.

El modelo está pensado para desarrolladores que necesitan capacidades multimodales (imagen-texto-a-texto) y razonamiento de contexto largo en hardware Apple, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa, torre de visión y cabeza MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 4 bits mixto (4,5 bits por peso de media); existen builds 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato nativo de Apple MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Incorpora atención híbrida que combina mecanismos lineales y dispersos, lo que permite sostener una ventana de contexto de 1.048.576 tokens. La variante VL añade una torre de visión que procesa imágenes junto con el texto, y el modelo incluye una cabeza de predicción multi-token (MTP) compuesta por una capa MoE y 31 tensores, que permite decodificación especulativa: la cabeza propone varios tokens y el modelo completo los verifica en una sola pasada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización de esta ficha, realizada por donedynamics, emplea una receta mixta: mantiene en bf16 los mezcladores de hiperconexión (que mezclan los cuatro flujos residuales del modelo) y la torre de visión, sitúa embeddings y `lm_head` en 8 bits, y aplica 4 bits con tamaño de grupo 32 al resto. El autor documenta que la cuantización uniforme 4-bit degrada un tercio la perplejidad en esta arquitectura, mientras que esta receta la mantiene en 8,926 frente a 8,913 del bf16.

## Capacidades

- Generación de texto conversacional con plantilla de chat y modo de razonamiento (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión preservada en bf16; el autor verificó la detección de formas geométricas y texto en una imagen sintética (4/4 aciertos).
- Razonamiento multi-paso y modo thinking, con la advertencia de que el template razona por defecto y puede consumir el presupuesto de tokens antes de emitir la respuesta.
- Capacidades multilingües: no se detallan idiomas soportados, aunque las pruebas de cordura del autor incluyen prompts en turco y ruso.
- Decodificación especulativa mediante cabeza MTP, que acelera la generación (hasta 197,8 tok/s en M3 Ultra según el autor).
- Contexto largo de hasta 1.048.576 tokens para conversaciones y documentos extensos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo procesa imágenes junto con texto en un pipeline image-text-to-text, lo que permite construir asistentes que describen capturas, extraen texto de imágenes o responden preguntas sobre documentos escaneados sin salir del equipo Apple.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos en una sola pasada, algo inviable en modelos con ventanas de 8K o 32K.
- Generación de código asistida: las pruebas de cordura del autor incluyen generación de código y JSON, lo que indica capacidad para tareas de programación; su integración en editores o pipelines requeriría verificar el soporte de tool calling, no documentado.
- Razonamiento matemático y aritmético: el modo thinking permite cadenas de razonamiento antes de la respuesta final; las pruebas de cordura incluyen aritmética, aunque el autor recomienda desactivar thinking para respuestas directas.
- Chat multilingüe: las pruebas del autor cubren turco y ruso además de inglés, lo que sugiere utilidad en atención al cliente o traducción para usuarios de esos idiomas, si bien no hay lista oficial de idiomas soportados.
- Prototipado e investigación en Apple Silicon: al ser un build MLX con receta de cuantización documentada y scripts de conversión públicos, es adecuado para experimentar con MoE multimodal en Mac Studio o Mac con chip M-series sin depender de GPUs NVIDIA.
- Despliegue con decodificación especulativa: la cabeza MTP incluida permite acelerar la generación en entornos oMLX, útil en aplicaciones interactivas donde la latencia de decodificación es crítica.

## Benchmarks y rendimiento

El autor publica mediciones propias de perplejidad, velocidad y memoria en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5). La perplejidad se mide sobre 64 muestras fijas de 512 tokens; el bf16 de referencia es 8,913 ± 0,151.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit (esta ficha) | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,920 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

El autor advierte que son ejecuciones únicas en una sola máquina, orientativas y no un conjunto de benchmarks. Con MTP activado, la decodificación alcanza 197,8 tok/s (frente a 119,3 tok/s sin MTP) en M3 Ultra con prompt de 4K y thinking desactivado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 39,2 GB de pico a 16K de contexto según el autor; el checkpoint ocupa 37,2 GB en disco.
- Hardware recomendado: Apple Silicon con memoria unificada suficiente; el autor midió en un Mac Studio M3 Ultra con 512 GB.
- GPU NVIDIA: no aplica directamente, ya que el formato MLX está orientado a Apple Silicon; para GPUs NVIDIA habría que usar el modelo base Qwen/Qwen4-35B-A3B en otro formato.
- ¿Cabe en GPU de consumo? En Apple Silicon, requiere al menos ~40 GB de memoria unificada para el build 4-bit a 16K de contexto, lo que excluye Macs con 16 o 24 GB y encaja en configuraciones de 48 GB o superiores.
- Opciones de despliegue: mlx-lm (rama `qwen4-moe-vision` de jundot, commit 9e1accb, con `trust_remote_code`) y oMLX para aprovechar la cabeza MTP. La versión publicada de mlx-lm (0.32.2) no reconoce la arquitectura `qwen4_moe`; el soporte está en el PR ml-explore/mlx-lm#2141.
- Latencia y throughput: 61,4 tok/s de decodificación y 2604,9 tok/s de prefill a 16K en M3 Ultra; 197,8 tok/s con MTP según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-4bit (esta ficha) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B (base, bf16) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, safetensors |
| Qwen4-35B-A3B-VL-MLX-6bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-VL-MLX-8bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35B con contexto de 1M) en la información proporcionada. La comparación más directa es con los otros builds del mismo autor: el 4-bit es el más rápido (61,4 tok/s frente a 53,3 y 52,2) y el más pequeño (36,6 GB frente a 46,1 y 59,9 GB), con una perplejidad prácticamente equivalente (8,926 frente a 8,923 y 8,920).

## Limitaciones y advertencias

- La versión publicada de mlx-lm (0.32.2) no soporta la arquitectura `qwen4_moe`; es necesario instalar la rama `qwen4-moe-vision` del repositorio de jundot fijada al commit 9e1accb y pasar `trust_remote_code`, ya que el tokenizer es código remoto.
- El template de chat razona por defecto: con un `max_tokens` pequeño puede devolver solo razonamiento sin respuesta; se recomienda `enable_thinking=False` para respuestas directas.
- La cuantización uniforme 4-bit degrada gravemente la perplejidad en esta arquitectura; esta receta mixta lo evita, pero cualquier reconversión debe respetar el mantenimiento en bf16 de los mezcladores de hiperconexión y la torre de visión.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina (M3 Ultra), no un benchmark reproducible; deben tomarse como orientativas.
- No se dispone de lista de idiomas soportados ni de datos sobre sesgos, alucinación o seguridad del modelo base.
- El soporte de tool calling y de agentes no está documentado en la información disponible, por lo que no debe asumirse en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el tokenizer de código remoto deben verificarse por separado.
- El checkpoint está almacenado en el layout de runtime de oMLX; la rama fijada de mlx-lm lee ese layout pero ignora la cabeza MTP, por lo que la decodificación especulativa solo se aprovecha en oMLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm con soporte qwen4-moe-vision: https://github.com/jundot/mlx-lm
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados de medición: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
