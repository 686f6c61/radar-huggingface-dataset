# Cianidos/Darwin-180B-RSI-R3-Sushi-STQ-K2.5-spec1

## Resumen

Darwin-180B-RSI-R3-Sushi-STQ-K2.5-spec1 es un empaquetado cuantizado del modelo Darwin-180B-RSI-R3, publicado por el usuario Cianidos en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión directa de los pesos BF16 originales a formato Sushi, un runtime de inferencia diseñado específicamente para Apple Silicon. El pack emplea el códec de expertos STQ K2.5 (spec1, ventana 16) sobre los expertos enrutados y cuantización de 8 bits con grupo 64 en el tronco denso, conservando la totalidad de los 512 expertos por capa y el enrutamiento top-10 original.

El modelo base es un transformer de tipo mixture-of-experts con capacidades de razonamiento, visión y contexto largo, orientado a tareas de image-text-to-text y conversación multilingüe. El pack incluye la cabeza MTP nativa, los pesos de visión y una tabla n-gram BF16 de aproximadamente 102,4 GB que reside en SSD y se lee mediante pread fragmentado. El conjunto completo ocupa unos 147,76 GB en disco, aunque la parte de pesos mantiene aproximadamente 44 GiB residentes en memoria unificada durante la inferencia.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: la distribución de modelos de gran tamaño mediante runtimes especializados que explotan la memoria unificada y el almacenamiento de los equipos Apple Silicon. El pack fue construido y medido en un Apple M5 Max con 128 GiB de memoria unificada, y requiere Sushi 1.9.2 para su funcionamiento. No es un checkpoint GGUF, ni ExLlamaV3, ni un Transformers convencional, lo que condiciona por completo su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión, MTP y tabla n-gram (formato Sushi) |
| Parametros totales | 76.195.872.659 (≈ 76,2 mil millones, dato real de safetensors) |
| Parametros activos | no disponible (top-10 routing sobre 512 expertos por capa en 48 capas) |
| Longitud de contexto | 262.144 tokens (prompt más respuesta); RoPE nativo, sin extensión a 1M |
| Tipos de cuantizacion | Expertos enrutados STQ K2.5 spec1-w16; tronco denso 8-bit grupo 64 (gptq); tabla n-gram en BF16 |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | safetensors en pack Sushi (no GGUF, no ExLlamaV3, no Transformers nativo) |

## Arquitectura y entrenamiento

El modelo base Darwin-180B-RSI-R3 es un transformer de mezcla de expertos con 48 capas de expertos enrutados, 512 expertos por capa y enrutamiento top-10. Incorpora una cabeza MTP (multi-token prediction) nativa y un módulo de visión que lo habilita para tareas image-text-to-text. La denominación "180B" del nombre del modelo no coincide con el recuento real de parámetros del checkpoint cuantizado (76,2 mil millones), lo que sugiere que el nombre comercial hace referencia al modelo completo en BF16 o a una convención del autor, no al tamaño efectivo de este pack.

La conversión fue realizada con Sushi 1.9.2 (git de14c07) usando el cuantizador ldlq-rotated con out_scales svh y el encoder sushi-encoder-1. La calibración empleó el corpus por defecto de Sushi de 65.536 tokens con mezcla de prosa y código, 16 expertos por lote, factorización de Hessiana en float64 y pin_pass 64. El hash SHA-256 del corpus de calibración es idéntico al de los packs hermanos EXL3, de modo que las diferencias entre variantes se reducen al códec de expertos y a la tasa. No hubo poda de expertos ni fine-tuning adicional. El tiempo de conversión fue de aproximadamente 3 horas y 18 minutos.

La innovación técnica principal es el uso de una tabla n-gram BF16 de 320.001.536 filas por 160, ≈ 102,4 GB, que se lee desde SSD mediante pread fragmentado porque excede el límite de residencia en memoria. El pack conserva además el contexto nativo de 262.144 tokens sin extensión RoPE horneada. La decodificación especulativa se gestiona con la cabeza MTP y el flag --no-drafter en la línea de servicio medida.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento declarado en las etiquetas del modelo.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), gracias a los pesos de visión incluidos en el pack.
- Generación de código y matemáticas, según la mezcla de calibración prosa/código y las capacidades heredadas del modelo base.
- Soporte multilingüe en inglés, coreano, chino, japonés y otros idiomas.
- Contexto largo de hasta 262.144 tokens, apto para documentos extensos y conversaciones multi-turno prolongadas.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Tabla n-gram integrada para asistencia en la generación.
- Servido mediante API compatible con OpenAI y con Anthropic a través de Sushi.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de documentación técnica con contexto largo: el modelo puede ingerir manuales completos de hasta 262.144 tokens y responder preguntas que requieran cruzar información de múltiples secciones, aprovechando la ventana nativa sin extensión RoPE.
- Análisis de imágenes en flujos de trabajo locales: al incluir pesos de visión y ejecutarse en Apple Silicon, permite construir herramientas de descripción de capturas, extracción de texto de imágenes o moderación visual sin enviar datos a la nube.
- Generación de código en entornos de desarrollo para macOS: la mezcla de calibración incluye código, y el servido con API compatible con OpenAI permite integrarlo en editores y asistentes locales.
- Traducción y atención al cliente multilingüe: el soporte de inglés, coreano, chino y japonés lo hace adecuado para conversaciones multi-turno con usuarios de esos idiomas, manteniendo el contexto de la sesión.
- Investigación sobre cuantización y runtimes alternativos: el pack sirve como caso de estudio reproducible de STQ K2.5 frente a EXL3, con métricas KLD publicadas y hash de calibración verificable.
- Prototipado de agentes con razonamiento largo: el modo de razonamiento y el contexto extendido permiten encadenar pasos de análisis sobre corpus grandes antes de emitir una respuesta.
- Despliegue en estaciones de trabajo Apple de gama alta: equipos con 128 GiB de memoria unificada pueden servir el modelo localmente con aproximadamente 44 GiB residentes y el resto en SSD, sin depender de GPUs dedicadas.

## Benchmarks y rendimiento

La model card incluye una prueba de cribado KLD (divergencia KL) realizada con sushi kld compare sobre Sushi 1.9, con fecha 2026-12-04/05. El profesor de referencia es el BF16 original en la revisión 31e434388, con cuatro prompts (dos de código y dos de prosa) por 64 tokens y top-k 10. La NLL estricta media del profesor es 0,1660567. Cada cifra KLD es la media hasta el primer EOS sobre 256 posiciones.

| Metrica | Este pack (STQ K2.5 spec1) | EXL3 K2.5 |
|---|---|---|
| KLD media hasta primer EOS | no disponible en el fragmento proporcionado | no disponible en el fragmento proporcionado |
| NLL estricta media del profesor | 0,1660567 | 0,1660567 |

El autor advierte explícitamente de que se trata de un cribado, no de un benchmark de capacidades, y que no corresponde a la lectura estándar de 16×512; las diferencias relativas por debajo del 1 % se sitúan en el suelo de redondeo medido. No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: aproximadamente 44 GiB residentes para la parte de pesos en un Mac de 128 GiB de memoria unificada (medido). La tabla n-gram BF16 de 95,4 GiB permanece en SSD y no se copia en caliente.
- Almacenamiento: descarga completa de aproximadamente 147,76 GB (137,61 GiB), incluyendo los 33 fragmentos ngram-*.safetensors, que son parte del modelo y no metadatos opcionales.
- GPU recomendadas: Apple Silicon de gama alta; el pack fue construido y medido en un Apple M5 Max con 128 GiB. No está pensado para GPUs NVIDIA ni para CUDA.
- Compatibilidad con GPUs de consumo: no aplica en el sentido habitual; requiere memoria unificada de Apple Silicon. Para Macs más pequeños, el autor remite al hermano EXL3 Darwin-180B-RSI-R3-Sushi-2.5bpw, medido para caber en 48 GiB.
- Opciones de despliegue: Sushi 1.9.2 (git de14c07), instalable con brew install beamivalice/tap/sushi. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras concretas de tokens por segundo en el fragmento disponible; el autor indica que las mediciones de throughput se realizaron con MTP activado y contexto servido de 262.144.
- Configuración de servido medida: --ctx-size 262144, --prefill-chunk 1024, --kv-quant 8, --mtp, --mtp-head-kv-quant, --vision, --no-drafter, --expert-pick-tolerance 0, --metrics.
- El flag --ssd-budget-gb es un objetivo de residencia en RAM, no un límite duro de memoria total del proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3-Sushi-STQ-K2.5-spec1 (este pack) | 76,2 mil millones (safetensors) | 262.144 | Sushi (safetensors) | qwen-community-1.0 | Hugging Face, 14 descargas |
| Darwin-180B-RSI-R3-Sushi-2.5bpw (hermano EXL3) | no disponible | no disponible | Sushi EXL3 | no disponible | Hugging Face, citado por el autor |
| FINAL-Bench/Darwin-180B-RSI-R3 (base BF16) | no disponible | 262.144 (heredado) | safetensors BF16 | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría (modelos MoE de tamaño similar con visión y contexto largo) no está disponible en la información proporcionada. El único contraste documentado es interno a la familia Darwin: el pack EXL3 hermano, medido para caber en 48 GiB, y el checkpoint BF16 original, que no es necesario para ejecutar este pack.

## Limitaciones y advertencias

- El pack solo funciona con Sushi 1.9.2 (git de14c07); otras versiones no han sido probadas y podrían fallar.
- No es un checkpoint GGUF, ExLlamaV3 ni Transformers convencional: no puede cargarse con vLLM, llama.cpp, Ollama ni TGI.
- Requiere descargar la totalidad de los 147,76 GB, incluida la tabla n-gram de 102,4 GB; omitir los fragmentos ngram-*.safetensors rompe el modelo.
- El nombre "180B" no refleja el recuento real de parámetros del checkpoint (76,2 mil millones), lo que puede inducir a error al planificar recursos.
- El cribado KLD publicado no es un benchmark de capacidades y no debe interpretarse como medida de calidad en tareas reales.
- El autor no garantiza la calidad de la cuantización más allá de las mediciones realizadas en su propio hardware; los resultados pueden variar en otros equipos.
- La licencia qwen-community-1.0 impone restricciones que deben revisarse antes de un uso comercial; el repositorio la etiqueta como "other".
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero inherentes a los modelos de lenguaje de gran tamaño.
- El soporte de tool calling, agentes y otras capacidades avanzadas no está confirmado en la información disponible.
- El rendimiento depende del almacenamiento SSD externo (USB/Thunderbolt) para la tabla n-gram, lo que puede introducir latencia variable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-STQ-K2.5-spec1
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Revisión del modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3/tree/31e434388ffcb0dcb7897fed33b3bc70302384e1
- Pack hermano EXL3: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw
- Repositorio de Sushi: https://github.com/beamivalice/sushi
- Paper arXiv 2605.14386: https://arxiv.org/abs/2605.14386
- Paper arXiv 2609.20269: https://arxiv.org/abs/2609.20269
