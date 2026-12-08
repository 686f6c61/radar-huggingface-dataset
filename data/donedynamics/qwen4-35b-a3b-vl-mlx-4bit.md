# donedynamics/Qwen4-35B-A3B-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-VL-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba y distribuida por el usuario donedynamics para su ejecución en Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, que combina procesamiento de texto e imagen en un único pipeline image-text-to-text. Su ventana de contexto alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo.

La relevancia de esta ficha concreta reside en la receta de cuantización: el autor documenta que una conversión uniforme a 4 bits con `mlx_lm.convert -q` degrada la perplejidad del modelo en aproximadamente un tercio, por lo que aplica una mezcla de precisiones (4 bits con grupo 32 en la mayoría de módulos, bf16 en los mezcladores de hiperconexión y en la torre de visión, 8 bits en embeddings y `lm_head`). El resultado ocupa 36,6 GB en disco y alcanza 61,4 tokens por segundo en decodificación sobre un M3 Ultra, con una perplejidad de 8,926 frente a los 8,913 del modelo en bf16.

El modelo requiere una versión de `mlx-lm` con soporte para la arquitectura `qwen4_moe`, disponible en una pull request abierta en el momento de la publicación, lo que condiciona su adopción a la instalación desde una rama concreta. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa y torre de visión |
| Parametros totales | 55.964.571.376 (según safetensors); 35B nominales según model card |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixto (4,5 bits por peso de media); existen builds 6bit, 8bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos, diseñado para sostener contextos de hasta 1.048.576 tokens. La arquitectura incorpora cuatro flujos residuales que se combinan mediante mezcladores de hiperconexión, un componente poco habitual que, según la model card, concentra buena parte de la sensibilidad a la cuantización. El modelo incluye además una torre de visión que procesa imágenes mediante tokens `<|image_pad|>` intercalados en la secuencia de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO en la información proporcionada. La model card sí documenta el proceso de cuantización: la receta final mantiene en bf16 los mezcladores de hiperconexión y la torre de visión, aplica 8 bits a embeddings y `lm_head`, y usa grupo de tamaño 32 para el resto de módulos. La tabla de perplejidad (64 muestras fijas de 512 tokens) muestra la progresión: 11,945 con 4 bits uniforme y grupo 64, 9,361 al preservar los mezcladores en bf16, 9,201 al subir embeddings y `lm_head` a 8 bits, y 8,926 con grupo 32.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento con modo thinking activado por defecto mediante etiquetas think; puede desactivarse con `enable_thinking=False`.
- Comprensión de imágenes en pipeline image-text-to-text, con soporte de múltiples imágenes por prompt mediante tokens `<|image_pad|>`.
- Capacidades multilingües: la model card menciona pruebas de sanidad en turco y ruso, aunque no se detalla la lista completa de idiomas.
- Generación de código y JSON, verificada en las pruebas de sanidad del autor.
- Aritmética básica, verificada en las pruebas de sanidad.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- Análisis de documentos extensos con imágenes intercaladas: la ventana de 1.048.576 tokens permite procesar informes completos, manuales técnicos o expedientes con figuras en una sola pasada, sin fragmentación ni pérdida de contexto entre secciones.
- Asistencia conversacional en local sobre Apple Silicon: el build de 36,6 GB cabe en equipos con 64 GB de memoria unificada o más, lo que permite desplegar un asistente privado sin conexión a servicios externos.
- Descripción y extracción de información de imágenes: la torre de visión preservada en bf16 permite tareas de captioning, lectura de texto en imágenes y verificación de elementos visuales, como demuestra la prueba con la imagen sintética de formas y texto.
- Generación de código en flujos de desarrollo local: el modelo produce código y JSON verificables, adecuado para autocompletado o generación de scripts en entornos donde no se quiere enviar código a la nube.
- Procesamiento de documentación multilingüe: con soporte verificado en turco y ruso además del inglés, puede emplearse en tareas de traducción o resumen de material multilingüe.
- Investigación sobre cuantización: la receta documentada y los scripts publicados convierten este repositorio en una referencia para estudiar el impacto de la cuantización mixta en arquitecturas MoE con hiperconexiones.
- Moderación y análisis de contenido: el autor documenta pruebas de rechazo sobre el conjunto mlabonne/harmful_behaviors, lo que permite evaluar el comportamiento del modelo ante peticiones dañinas antes de desplegarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas de eficiencia y calidad de cuantización medidas por el autor:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,920 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

Mediciones sobre Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. La decodificación es generación greedy de 128 tokens. La perplejidad se calcula sobre 64 muestras fijas de 512 tokens; el bf16 de la familia es 8,913 ± 0,151, por lo que diferencias inferiores a un error estándar son ruido. La prueba de visión sintética (círculo rojo, cuadrado azul, triángulo verde y texto "MLX 2026") obtiene 4/4.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 39,2 GB de pico a 16K de contexto para el build de 4 bits; el tamaño en disco es de 36,6 GB.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; el autor mide sobre un M3 Ultra con 512 GB. Para cargar el modelo con margen se recomienda un mínimo de 48 GB, y 64 GB o más para contextos largos.
- No es compatible con GPU NVIDIA ni con CUDA: el formato es MLX, específico de Apple Silicon.
- Despliegue: `mlx-lm` con soporte para `qwen4_moe`. La versión publicada 0.32.2 no reconoce la arquitectura; es necesario instalar desde la rama `qwen4-moe-vision` del repositorio jundot/mlx-lm en el commit 9e1accb, junto con `tiktoken` y `xgrammar`. El tokenizador requiere `trust_remote_code`.
- Throughput medido: 61,4 tok/s en decodificación y 2604,9 tok/s en prefill a 16K de contexto sobre M3 Ultra.
- Alternativas de despliegue como vLLM, llama.cpp, Ollama o TGI no están soportadas para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-4bit | 35B nominales, ~3B activos | 1.048.576 | Apache 2.0 | MLX safetensors 4 bits | Objeto de esta ficha; solo Apple Silicon |
| Qwen4-35B-A3B-VL-MLX-6bit | 35B nominales, ~3B activos | 1.048.576 | Apache 2.0 | MLX safetensors 6 bits | Misma receta, 46,1 GB, perplejidad 8,923 |
| Qwen4-35B-A3B-VL-MLX-8bit | 35B nominales, ~3B activos | 1.048.576 | Apache 2.0 | MLX safetensors 8 bits | Misma receta, 59,9 GB, perplejidad 8,920 |
| Qwen4-35B-A3B-VL-MLX-bf16 | 35B nominales, ~3B activos | 1.048.576 | Apache 2.0 | MLX safetensors bf16 | Referencia sin cuantizar, 112 GB |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia de una pull request no fusionada: el soporte de `qwen4_moe` en `mlx-lm` está en la PR ml-explore/mlx-lm#2141; hasta su fusión, la instalación requiere fijar un commit concreto de una rama de terceros, lo que introduce riesgo de mantenimiento y de seguridad de la cadena de suministro.
- Exclusivo de Apple Silicon: no puede ejecutarse en GPU NVIDIA, AMD ni en CPU x86 convencional, lo que limita su uso en infraestructura de servidores estándar.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad; como todo modelo generativo, puede producir afirmaciones incorrectas, especialmente en contextos muy largos.
- Sesgos: no se dispone de información sobre evaluaciones de sesgo en la documentación proporcionada.
- Idiomas: la lista completa de idiomas soportados no está disponible; las pruebas de sanidad solo cubren turco y ruso además del inglés.
- Modo thinking activado por defecto: con un `max_tokens` bajo, la respuesta puede contener solo razonamiento sin conclusión; es necesario desactivarlo o ampliar el límite.
- La model card menciona ediciones "OpenUncensored" y "DD-Uncensored" en la sección de rechazos; son variantes distintas del modelo publicado y no forman parte de este repositorio, pero conviene verificar qué pesos se descargan realmente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el tokenizador son código remoto que debe auditarse antes de desplegar en producción.
- Las métricas de rendimiento proceden de una sola máquina y ejecuciones únicas; el propio autor las describe como orientativas y no como una suite de benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama con soporte qwen4_moe: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados de medición: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts
- Resultados en bruto: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de pruebas de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors
