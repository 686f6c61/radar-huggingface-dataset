# compactintelligence-ai/Terminus-1

## Resumen

Terminus 1 es un modelo de lenguaje multilingue de pesos abiertos desarrollado por Compact Intelligence, orientado a obtener "inteligencia eficiente" en ingles y siete idiomas indios (hindi, bengali, tamil, telugu, marathi, gujarati y kannada). Se construye sobre el backbone Spark-X2.5-1.7B de XHToken y combina reconstruccion de vocabulario, preentrenamiento continuo multilingue y destilacion on-policy para ofrecer razonamiento seleccionable en un modelo compacto.

El modelo tiene aproximadamente 1,57B parametros entrenables en la configuracion de investigacion y 1,71B parametros almacenados en el checkpoint (1.707.657.216 segun los metadatos del Hub). Su arquitectura es un transformer decoder-only denso con un vocabulario de 65.536 tokens. La relevancia actual reside en que, segun los datos publicados por el autor, el modelo supera en cinco benchmarks de lenguas indias a modelos de hasta 2,5B parametros en modo sin razonamiento, y con razonamiento activado supera a Krutrim-2 12B y Param2 17B en los cinco benchmarks Indic evaluados.

La ficha se basa exclusivamente en la informacion disponible en el Hub y la model card; los datos no reportados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 1.707.657.216 (checkpoint almacenado); ~1,57B entrenables en la configuracion de investigacion |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el checkpoint principal; versiones GGUF y MLX publicadas aparte (tipos concretos de cuantizacion no disponibles) |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, marathi, gujarati y kannada |
| Licencia | compact-open-model-license-v1.0 (licencia "other") |
| Formato de pesos | Safetensors (BF16); tambien GGUF y MLX en repositorios separados |
| Vocabulario | 65.536 tokens |
| Modelo base | XHToken/Spark-X2.5-1.7B |
| Modos de razonamiento | Directo, esfuerzo bajo y esfuerzo alto |
| Entradas / salidas | Texto / texto |
| Libreria | transformers (requiere codigo personalizado y transformers==5.19.0) |

## Arquitectura y entrenamiento

Terminus 1 es un transformer decoder-only denso que adapta el backbone Spark-X2.5-1.7B mediante reconstruccion de vocabulario y alineacion de embeddings, seguido de preentrenamiento continuo multilingue, ajuste supervisado (SFT) y destilacion on-policy desde Spark-X2.6-4B. El vocabulario reconstruido conserva 44.224 piezas originales e introduce 21.312 piezas nuevas; segun el autor, esto reduce un 37,5% el numero de tokens Indic en Belebele respecto al tokenizer base de Spark, con un aumento del 0,9% en el recuento de tokens en ingles.

El entrenamiento se ejecuto en aceleradores AMD Instinct MI300X con precision mixta FP8, BF16 y FP32. La model card no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset, por lo que esos datos se consideran no disponibles. El modelo incorpora etiquetas think y tres niveles de esfuerzo de razonamiento (directo, bajo y alto) controlados mediante los parametros `enable_thinking` y `reasoning_effort` de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en ingles y siete lenguas indias.
- Razonamiento con esfuerzo seleccionable: modo directo (sin razonamiento), esfuerzo bajo y esfuerzo alto mediante etiquetas think.
- Capacidad multilingue en hindi, bengali, tamil, telugu, marathi, gujarati y kannada, ademas de ingles.
- Razonamiento matematico evaluado en Indic-GSM8K (76,0 en modo thinking).
- Eficiencia de tokenizacion en lenguas indias gracias al vocabulario reconstruido.
- Soporte de plantilla de chat (`apply_chat_template`) con opciones de razonamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el modelo es texto a texto.

## Casos de uso

- Atencion al cliente en lenguas indias: el modelo puede gestionar conversaciones multi-turno en hindi, bengali, tamil, telugu, marathi, gujarati y kannada, y cambiar a modo directo para respuestas rapidas o a modo thinking para consultas complejas. La longitud de contexto no esta publicada, por lo que la ventana real de conversacion debe validarse antes de produccion.
- Generacion de codigo y asistencia tecnica en ingles: con 1,7B parametros y soporte de plantilla de chat, puede integrarse en asistentes ligeros de autocompletado o explicacion de codigo en entornos con recursos limitados. No hay datos publicados de HumanEval ni de soporte de tool calling.
- Razonamiento matematico en contextos Indic: el modelo obtiene 76,0 en Indic-GSM8K en modo thinking, lo que lo hace adecuado para tutoria o resolucion de problemas aritmeticos en lenguas indias con presupuesto de generacion amplio.
- Despliegue en portatil o Apple Silicon: las versiones GGUF y MLX permiten ejecucion local en equipos de consumo, util para prototipos, demos y aplicaciones offline de clasificacion o resumen de texto multilingue.
- Evaluacion comparativa de modelos compactos multilingues: util como referencia en estudios de eficiencia computacional, ya que el autor compara el modelo con alternativas de 2B a 17B en benchmarks Indic.
- Filtrado y clasificacion de contenido multilingue: con 1,7B parametros y modo directo, puede procesar lotes de texto en ocho idiomas para tareas de etiquetado, moderacion o extraccion de informacion en servidores con una sola GPU.
- Asistencia educativa en lenguas regionales: el soporte de siete lenguas indias y el modo de razonamiento bajo permiten generar explicaciones paso a paso en entornos escolares con hardware modesto.

## Benchmarks y rendimiento

Datos publicados por el autor (porcentajes, mayor es mejor). La comparativa de investigacion no esta igualada en computo de inferencia y es distinta de la evaluacion del checkpoint BF16.

| Modelo | MILU | Indic-MMLU-Pro | Indic-ARC | Belebele | English MMLU | Indic-GSM8K |
|---|---:|---:|---:|---:|---:|---:|
| Terminus 1 (thinking) | 55,3 | 45,6 | 84,0 | 74,2 | 65,5 | 76,0 |
| Terminus 1 (non-thinking) | 45,9 | 34,7 | 68,0 | 65,9 | 63,1 | 67,7 |
| Dhir-2B | 42,3 | 25,1 | 48,4 | 55,8 | 47,6 | 56,7 |
| Qwen3.5-2B | 39,7 | 26,2 | 53,6 | 52,8 | 64,1 | 34,7 |
| IndicGemma-2B | 24,7 | 11,0 | 24,5 | 23,0 | no disponible | 4,9 |
| Sarvam-1 2.5B | 37,1 | 16,0 | 51,0 | 45,4 | no disponible | 8,2 |
| Dhir-5B | 43,5 | 29,2 | 57,1 | 63,0 | 47,2 | 68,6 |
| Krutrim-2 12B | 54,5 | 29,0 | 68,9 | 67,1 | 36,0 | 62,4 |
| Param2 17B | 49,4 | 22,6 | 65,2 | 58,1 | 39,2 | 69,7 |

La model card menciona ademas una evaluacion del checkpoint BF16 con mediciones greedy sobre el dataset completo, pero el texto disponible se corta antes de mostrar los resultados; esos datos se consideran no disponibles. No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU-Pro completo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,4 GB solo para pesos (1,71B parametros x 2 bytes), mas overhead de activaciones y KV cache; el tamano del repositorio es de 3,4 GB.
- VRAM estimada en cuantizacion GGUF: no disponible el detalle de tipos, pero las versiones cuantizadas reducen el requisito por debajo de los 3,4 GB del BF16.
- GPU recomendadas: el entrenamiento se realizo en AMD Instinct MI300X; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: si, por el tamano del modelo (1,7B parametros), aunque no se publican requisitos minimos concretos ni modelos de GPU validados.
- Opciones de despliegue: transformers==5.19.0 con `trust_remote_code=True`, Ollama, LM Studio, GGUF (llama.cpp) y MLX para Apple Silicon. vLLM y TGI no aparecen mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Requisitos de software: Python >= 3.10 y transformers==5.19.0; la version 4.x no carga el tokenizer `TokenizersBackend` y la 5.27.x carga el modelo pero genera basura segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento Indic destacado |
|---|---|---|---|---|---|
| Terminus 1 | ~1,71B (checkpoint) | No disponible | compact-open-model-license-v1.0 | Hugging Face, Ollama, LM Studio, GGUF, MLX | MILU 55,3 / Indic-GSM8K 76,0 (thinking) |
| Dhir-2B | ~2B | No disponible | No disponible | No disponible en la informacion | MILU 42,3 / Indic-GSM8K 56,7 |
| Qwen3.5-2B | ~2B | No disponible | No disponible | No disponible en la informacion | MILU 39,7 / Indic-GSM8K 34,7 |
| Krutrim-2 12B | ~12B | No disponible | No disponible | No disponible en la informacion | MILU 54,5 / Indic-GSM8K 62,4 |
| Param2 17B | ~17B | No disponible | No disponible | No disponible en la informacion | MILU 49,4 / Indic-GSM8K 69,7 |

Los datos de contexto, licencia y disponibilidad de los modelos comparados no se detallan en la informacion proporcionada. Segun la model card, Terminus 1 lidera a todos los modelos comparados de hasta 2,5B parametros en cinco benchmarks de lenguas indias, y con razonamiento activado supera a Krutrim-2 12B y Param2 17B en los cinco benchmarks Indic.

## Limitaciones y advertencias

- La licencia compact-open-model-license-v1.0 es una licencia "other" cuyo texto no se reproduce en la informacion disponible; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo requiere codigo personalizado (`trust_remote_code=True`); el propio autor recomienda revisar el codigo antes de habilitar la ejecucion remota.
- Dependencia estricta de version: transformers==5.19.0 es la version verificada; otras versiones pueden fallar al cargar o generar texto incorrecto.
- La longitud de contexto no esta publicada, lo que limita la planificacion de aplicaciones con documentos largos o conversaciones extensas.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El rendimiento en ingles MMLU (65,5 en thinking) es inferior al de Qwen3.5-2B (64,1) solo en modo no-thinking, pero la comparativa no esta igualada en computo de inferencia, por lo que las diferencias deben interpretarse con cautela.
- Los benchmarks Indic agregados cubren hindi, bengali, tamil, telugu, marathi, gujarati y kannada; el rendimiento por idioma individual no se detalla en la informacion disponible.
- El modelo es solo de texto; no soporta vision ni audio.
- El numero de descargas (30) y likes (3) indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1
- GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- MLX: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Ollama: https://ollama.com/varundaiyame/terminus-1
- LM Studio: https://lmstudio.ai/hobermallow/terminus-1
- Web del autor: https://compactintelligence.in
- Blog de lanzamiento: https://compactintelligence.in/blog/terminus-1
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
