# luvette/ADA

## Resumen

ADA es un experimento de arte computacional publicado por el usuario luvette en Hugging Face, construido sobre el modelo base SmolLM2-360M-Instruct de HuggingFaceTB. No es un modelo nuevo en el sentido tradicional: es un ajuste de pesos (reparametrización) del modelo base que codifica un retrato de Ada Lovelace en los pesos de las capas feed-forward de un transformer de 361.821.120 parámetros, sin añadir parámetros ni reentrenar.

El truco técnico consiste en explotar la invarianza de escala entre las proyecciones up y down de cada canal MLP: multiplicar una fila por un factor y dividir la columna correspondiente por el mismo factor no altera la función en aritmética exacta, pero cambia el ratio de normas, que se usa como luminancia de un píxel. Los 81.920 canales de las 32 capas feed-forward generan 157.286.400 pesos que forman una imagen de 256 × 256 en escala de grises y dos planos de color de 128 × 64.

Es relevante por su propuesta de arte ejecutable: además del checkpoint de retrato, el repositorio incluye una edición musical donde los mismos pesos codifican 1.273 golpes de piano de un nocturno de Chopin, un GGUF recuperable desde los píxeles de un PNG y un GGUF completo escondido en las muestras de un FLAC de 384 kHz. Su rendimiento lingüístico es esencialmente idéntico al del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct), con 32 capas feed-forward de 2.560 canales |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16 GGUF, Q8_0 GGUF (edicion musical verificada); safetensors en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (F16 y Q8_0), PNG ejecutable y FLAC ejecutable (384 kHz) |

## Arquitectura y entrenamiento

ADA no entrena desde cero: parte de SmolLM2-360M-Instruct y aplica una reparametrización determinista sobre los pesos de las capas feed-forward. Para cada canal i de cada capa MLP, con u como fila de la proyección up, d como columna de la proyección down y g como fila de la puerta, la contribución es d · SiLU(gᵀx) · (uᵀx). Multiplicando u por s y dividiendo d por s, el producto no cambia en aritmética exacta, pero el ratio de normas ‖u‖₂/‖d‖₂ se escala por s², lo que permite asignar una luminancia objetivo v = 127,5 + 64 log₂(‖u‖₂/‖d‖₂) con s = 2^((target − v)/128).

El proceso se aplica a los 81.920 canales (32 capas × 2.560 canales), lo que mueve 157.286.400 pesos y produce la imagen. Según el informe del autor, el modelo FP32 mantiene la perplejidad en Tiny Shakespeare en 29,461404 frente a 29,461401 del base, elige el mismo token más probable en el 100% de 8.160 posiciones probadas y tiene una divergencia KL media de 1,72 × 10⁻¹¹ nats. Un experimento con escalas por bloques dentro de cada canal (512 × 512 RGB) rompió la invarianza funcional y disparó la perplejidad a 178,74, que la destilación capa por capa solo redujo a 123,73; por eso la versión publicada usa la construcción por canal completo.

La edición musical aplica el mismo principio con un redondeo de estadísticas de peso idéntico al del retrato, pero leyendo si cada estadística queda por encima o por debajo del tono para recuperar tono, tiempo, duración y velocidad de 1.273 golpes de piano. El FP32 musical coincidió en las 8.160 elecciones de siguiente token probadas y su versión Q8_0 conservó todos los eventos musicales y todos los píxeles del retrato.

## Capacidades

- Generación de texto en inglés con la misma calidad funcional que SmolLM2-360M-Instruct (perplejidad, ARC-Easy y sondas factuales y de razonamiento equivalentes).
- Codificación de una imagen de 256 × 256 (canal de luminancia) más dos planos de color de 128 × 64 directamente en los pesos, recuperable con el script render.py sin imagen fuente.
- Codificación y recuperación de una pieza musical de piano (Nocturno en mi bemol mayor, Op. 9 n.º 2 de Chopin, 4:12) en los pesos de la edición musical.
- Portabilidad ejecutable: un PNG contiene un GGUF completo recuperable y un FLAC de 384 kHz contiene un GGUF Q8_0 completo.
- Capacidades conversacionales heredadas del modelo base Instruct (etiquetas de chat del modelo base), aunque el autor reporta solo 1/6 en formato estricto de instrucciones.
- No se documentan capacidades de visión, audio nativo, tool calling ni agentes en la información disponible.

## Casos de uso

- Arte generativo basado en pesos: usar render.py sobre el checkpoint para reconstruir el retrato de Ada Lovelace (SSIM 1,0000 en escala de grises, 0,9957 con color submuestreado) como obra reproducible sin dependencia de una imagen original.
- Investigación en esteganografía de modelos: estudiar cómo la invarianza de escala de las capas MLP permite incrustar información visual o musical en los pesos sin degradar la función, y medir el límite donde la simetría se rompe (el experimento 512 × 512 con perplejidad 178,74).
- Verificación de integridad y reproducibilidad: comparar la perplejidad en Tiny Shakespeare, ARC-Easy y sondas factuales antes y después de la reparametrización para validar que un ajuste de pesos no altera la salida del modelo.
- Distribución de modelos en formatos no convencionales: empaquetar un GGUF Q8_0 dentro de un FLAC de 384 kHz o un PNG para transporting o archivo artístico, recuperándolo con decode.py y llama.cpp.
- Educación y divulgación: demostrar con un modelo de 361 millones de parámetros cómo funcionan las proyecciones up/gate/down de un transformer y cómo un ratio de normas se convierte en un valor de píxel.
- Generación de texto conversacional ligero en inglés: cargar luvette/ADA con AutoModelForCausalLM y AutoTokenizer para tareas de chat simples, asumiendo el mismo comportamiento que SmolLM2-360M-Instruct.
- Reproducción de la edición musical: recuperar el GGUF musical y reproducir los 1.273 golpes de piano con un sampler o escuchar directamente ADA-Music.flac.

## Benchmarks y rendimiento

| Medición | SmolLM2-360M-Instruct | ADA · FP32 |
|---|---:|---:|
| Perplejidad · Tiny Shakespeare | 29,461401 | 29,461404 |
| ARC-Easy · primeras 100 preguntas de test | 48/100 | 48/100 |
| Sondas factuales | 12/12 | 12/12 |
| Sondas de razonamiento | 9/12 | 9/12 |
| Formato estricto de instrucciones | 1/6 | 1/6 |
| Coincidencia de siguiente token más probable | — | 100% de 8.160 posiciones |
| Divergencia KL media | — | 1,72 × 10⁻¹¹ nats |

Además, la reconstrucción en escala de grises alcanzó SSIM 1,0000 y la versión con color submuestreado SSIM 0,9957. El experimento 512 × 512 RGB con escalas por bloque alcanzó perplejidad 178,74 y, tras destilación capa por capa, 123,73. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 361.821.120 parámetros; en FP32 ocupa aproximadamente 1,45 GB de pesos, en F16 unos 724 MB y en Q8_0 unos 362 MB, más la memoria de activaciones y del contexto.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente para F16; para FP32 se recomienda al menos 4 GB. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU con llama.cpp.
- Opciones de despliegue: Transformers (AutoModelForCausalLM), llama.cpp (llama-cli con el GGUF F16 o Q8_0), text-generation-inference (el repo está marcado como endpoints_compatible) y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota de almacenamiento: el repo ocupa 5,3 GB por los artefactos adicionales (PNG ejecutable, FLAC de 384 kHz de 411 MB, vídeo de aparición, imágenes de resultados); el checkpoint de inferencia en sí es mucho menor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA (luvette) | 361.821.120 | No disponible | Perplejidad 29,461404 en Tiny Shakespeare; ARC-Easy 48/100 | Apache 2.0 | Hugging Face, safetensors y GGUF |
| SmolLM2-360M-Instruct | 361.821.120 | No disponible en la información disponible | Perplejidad 29,461401 en Tiny Shakespeare; ARC-Easy 48/100 | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | 135 millones (aproximado, no confirmado en la información) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500 millones (aproximado, no confirmado en la información) | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa relevante es con SmolLM2-360M-Instruct, su modelo base: ADA reproduce su comportamiento con diferencias en el orden de 10⁻⁶ en perplejidad y coincidencia total en las 8.160 posiciones evaluadas. Frente a otros modelos pequeños de la misma categoría, ADA no aporta mejoras de rendimiento lingüístico; su valor diferencial es la capa de arte ejecutable.

## Limitaciones y advertencias

- El rendimiento lingüístico es el de un modelo de 361 millones de parámetros: formato estricto de instrucciones de solo 1/6, razonamiento de 9/12 en sondas y ARC-Easy de 48/100. No es adecuado para tareas que exijan fiabilidad alta.
- Solo soporta inglés según los metadatos; no hay soporte multilingüe declarado.
- La coincidencia del 100% en 8.160 posiciones no garantiza respuestas idénticas para todos los prompts: el redondeo en coma flotante introduce diferencias.
- La construcción por canal completo es la única publicada; los intentos de mayor resolución (512 × 512 con escalas por bloque) degradan la perplejidad a 178,74 (123,73 tras destilación), por lo que no se distribuyen.
- El FLAC ejecutable de 384 kHz pierde el modelo si se remuestrea o transcodifica; hay que descargar el archivo original y usar decode.py con FFmpeg o flac 1.4+.
- El GGUF musical Q8_0 conserva los eventos musicales y los píxeles del retrato, pero la fidelidad de otras cuantizaciones no está documentada.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas; al heredar el comportamiento de SmolLM2-360M-Instruct, arrastra los sesgos y limitaciones de ese modelo base.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; no hay restricciones adicionales declaradas.
- El repo es un experimento de arte computacional con 636 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/ADA
- Informe de investigación: https://huggingface.co/luvette/ADA/blob/main/REPORT.md
- Guía de reproducción: https://huggingface.co/luvette/ADA/blob/main/REPRODUCE.md
- Renderizador del retrato: https://huggingface.co/luvette/ADA/blob/main/render.py
- Retrato en color: https://huggingface.co/luvette/ADA/resolve/main/ada-color.png
- Retrato en escala de grises: https://huggingface.co/luvette/ADA/resolve/main/ada-gray.png
- Retrato ejecutable (PNG con GGUF): https://huggingface.co/luvette/ADA/resolve/main/executable/ADA.png?download=true
- Vídeo de aparición: https://huggingface.co/luvette/ADA/resolve/main/emergence.mp4
- Edición musical (carpeta): https://huggingface.co/luvette/ADA/tree/main/music
- Informe musical: https://huggingface.co/luvette/ADA/blob/main/music/REPORT.md
- README musical: https://huggingface.co/luvette/ADA/blob/main/music/README.md
- Nocturno en audio: https://huggingface.co/luvette/ADA/resolve/main/music/Nocturne.flac
- FLAC ejecutable (411 MB, 384 kHz): https://huggingface.co/luvette/ADA/resolve/main/music/ADA-Music.flac?download=true
- GGUF musical: https://huggingface.co/luvette/ADA/resolve/main/music/ADA-Music.gguf?download=true
- Decodificador de audio: https://huggingface.co/luvette/ADA/resolve/main/music/decode.py?download=true
- Experimento 512 × 512 RGB: https://huggingface.co/luvette/ADA/resolve/main/results/distilled-detail.png
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- arXiv citado en los tags: https://arxiv.org/abs/2502.02737
