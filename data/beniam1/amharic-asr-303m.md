# beniam1/amharic-asr-303m

## Resumen

`beniam1/amharic-asr-303m` es un modelo de reconocimiento automático del habla (ASR) para amárico, desarrollado por el usuario `beniam1` y publicado en Hugging Face con acceso restringido. Se trata de un fine-tune de `badrex/Ethio-ASR-amharic` orientado a inferencia en dispositivo (*on-device*), lo que explica su tamaño reducido de aproximadamente 303 millones de parámetros y su empaquetado específico para el ecosistema MLX de Apple.

El modelo emplea la arquitectura W2v-BERT con una cabeza CTC (Connectionist Temporal Classification), un esquema habitual en ASR que permite transcripción sin necesidad de un decodificador autorregresivo, reduciendo latencia y huella de memoria. Según los metadatos de la model card, el entrenamiento incluye técnicas de poda estructurada (*structured pruning*) y cuantización, lo que sugiere un proceso deliberado de compresión para ejecución en hardware con recursos limitados.

Su relevancia radica en dos aspectos: por un lado, cubre una de las lenguas con menor representación en ASR de código abierto (amárico, lengua semítica etíope con alfabeto ge'ez), usando como fuente de datos `google/WaxalNLP`, un corpus multilingüe africano; por otro, demuestra el patrón de venta de modelos comprimidos en MLX, aún poco documentado fuera del ecosistema Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | W2v-BERT con cabeza CTC (según tags del repositorio) |
| Parametros totales | 303M (según el nombre del repositorio) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo ASR por segmentos de audio; campo de audio recibido, no documento de texto) |
| Tipos de cuantizacion | Cuantizacion mencionada en los tags; no se especifican formatos concretos (ej. 4-bit, 8-bit) |
| Idiomas soportados | Amárico (`am`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | No disponible explícitamente; el repo usa la librería MLX y ocupa 3.5 GB, lo que apunta a pesos compatibles con MLX (y presumiblemente safetensors) además de la referencia PyTorch |

## Arquitectura y entrenamiento

La base del modelo es `badrex/Ethio-ASR-amharic`, un fine-tune de amárico. El modelo `beniam1/amharic-asr-303m` se construye como un derivado de ese checkpoint, aplicando, según los metadatos, poda estructurada (*structured pruning*) y cuantización, y exportándolo al formato MLX para ejecución nativa en Apple Silicon. La arquitectura W2v-BERT consiste en un codificador tipo transformer de características acústicas auto-supervisado (sobre capas convolucionales previamente entrenadas), y la cabeza CTC mapea las ocultas del codificador a la secuencia de tokens de salida sin dependencias autorregresivas durante la inscripción.

Los datos de entrenamiento declarados corresponden al dataset `google/WaxalNLP`, un conjunto orientado a lenguas africanas creado por Google. No se proporcionan detalles sobre el número de horas de audio, la composición exacta del corpus, el uso de técnicas de regularización o de RLHF/DPO (que en ASR no suelen aplicar), ni sobre la metodología completa de la poda. Tampoco consta si el fine-tune se hizo con los datos de WaxalNLP, con otro corpus, o con una mezcla, más allá del tag de dataset en el repositorio.

Una advertencia: los tags del repositorio incluyen simultáneamente `base_model:badrex/Ethio-ASR-amharic` y `base_model:finetune:badrex/Ethio-ASR-amharic`, lo que sugiere que el propio propietario marcó el modelo como un *fine-tune* del modelo base etíope. El nombre del repositorio indica 303M de parámetros, aunque no hay confirmación independiente de esta cifra.

## Capacidades

- Transcripción de voz a texto en amárico, con salida de texto plano.
- Reconocimiento de habla en un solo idioma (`am`); no soporta traducción ni detección de idioma.
- Decodificación con CTC: la salida es una cadena de tokens (posiblemente caracteres del alfabeto ge'ez) sin necesidad de modelo de lenguaje externo.
- Ejecución en dispositivo vía MLX, con pesos que caben en memoria unificada de Apple Silicon.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio externo (fuera de entrada de voz), vídeo, ni modo de "thinking".

## Casos de uso

- Transcripción de entrevistas, podcasts y notas de voz en amárico para periodistas, investigadores y ONG que trabajan en Etiopía: el modelo puede procesar clips de audio cortos (los típicos de W2v-BERT en segmentos de 30 segundos) y producir texto transcrito sin depender de servicios en la nube.
- Subtitulado de material audiovisual en amárico para documentales etnográficos o educativos: la arquitectura CTC es adecuada para alinear transcripciones con respecto a las marcas temporales del audio en un pipeline posterior.
- Sistemas de accesibilidad para personas sordas o con discapacidad auditiva en la administración pública etíope, ejecutando el modelo en portátiles Apple Silicon sin enviar datos sensibles a terceros.
- Preprocesado de llamadas a centros de atención al cliente en amárico: al ejecutarse en dispositivo, permite procesar grabaciones confidenciales sin exfiltración y derivar reseñas de las llamadas a un motor de análisis de texto.
- Digitalización de archivos sonoros históricos en amárico (bibliotecas nacionales, universidades): modelo pequeño que cabe en máquinas modestas y puede re-ejecutarse localmente sin costes de API.
- Investigación académica sobre ASR de bajos recursos (low-resource): comparar cuantizaciones y efectos de la poda estructurada en un modelo de 303M para medir la degradación de WER por tamaño de modelo.
- Integración en aplicaciones iOS/macOS de dictado: MLX permite invocar el modelo en apps nativas de Apple, con la ventaja de que el tamaño (303M) entra en el presupuesto de memoria de un iPhone o MacBook Air.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay valores de WER (word error rate) para este modelo en la información suministrada; no se comparan métricas con el modelo base `badrex/Ethio-ASR-amharic` ni con otros modelos de ASR amárico.

## Requisitos de hardware

- VRAM estimada para inferencia: proporcional al tamaño del checkpoint (3.5 GB de repo). En precision FP16, un modelo de 303M ocupa aproximadamente 0.6 GB de pesos más activaciones; con cuantización de 8 bits bajaría a ~0.3 GB y con 4 bits a ~0.15 GB. En cualquier caso, se trata de un modelo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060 o superior) y, específicamente, Apple Silicon (M1/M2/M3/M4) gracias al backend MLX. GPUs de servidor como A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, holgadamente. También en portátiles y equipos con 8 GB de RAM unificada. No se dispone de cifras de VRAM medidas para este modelo en concreto.
- Opciones de despliegue: MLX es la vía natural (librería declarada en los metadatos). Para PyTorch pueden usarse frameworks como vLLM (en modo ASR), Transformers, o `whisper.cpp`/`llama.cpp` tras conversión a GGUF; no se documenta si existe ya una versión GGUF publicada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 303M de parámetros y decodificación CTC (no autorregresiva), la latencia esperada es baja en Apple Silicon, pero no se han publicado medidas.

## Comparativa con modelos similares

No se dispone de información comparativa en la documentación suministrada sobre métricas (WER) de modelos ASR amáricos alternativos (por ejemplo, el modelo base `badrex/Ethio-ASR-amharic`, modelos de la familia Whisper fine-tuneados a amárico, o MMS de Meta). Se presentan los datos comparables disponibles a nivel de especificaciones, marcando los campos no disponibles.

| Modelo | Parametros | Contexto (audio) | Rendimiento (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beniam1/amharic-asr-303m` | 303M | No disponible | No disponible | CC-BY-SA-4.0 | Repo gated en HF |
| `badrex/Ethio-ASR-amharic` (modelo base) | No disponible en la info | No disponible | No disponible | No disponible en la info | Hugging Face (acceso presumiblemente abierto) |
| Whisper small fine-tune amárico (familia) | ~244M | 30 s (Whisper) | No disponible | MIT (Whisper) | Múltiples repos comunitarios |
| MMS-1B (Meta, ASR multilingüe) | 1B | No disponible | No disponible | CC-BY-NC-4.0 | Hugging Face |

La comparativa real solo sería útil con medidas de WER homogéneas (mismo corpus de evaluación, mismas convenciones de normalización de texto ge'ez), que no constan en la información proporcionada.

## Limitaciones y advertencias

- Modelo orientado a un solo idioma (`am`, amárico): no apto para otras lenguas semíticas ni para code-switching con inglés u oromo.
- Riesgo de alucinación y de transcripción errónea en audio con ruido, acentos regionales no representados en el corpus o habla solapada; la decodificación CTC sin modelo de lenguaje externo suele producir más errores ortográficos en lenguas con alfabetos no latinos.
- La información sobre el dataset de entrenamiento es escasa: el tag `dataset:google/WaxalNLP` indica el origen, pero se desconocen la composición exacta, la duración total y los sesgos de dominio (probablemente radio, lectura y conversación etíope).
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir obras derivadas bajo la misma licencia. Si se integra en un producto cerrado, debe revisarse cómo afecta la cláusula ShareAlike a los derivados.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar. No se puede usar de forma automática en CI sin un token aprobado.
- No hay benchmarks publicados: no se puede garantizar calidad de transcripción en producción sin evaluar primero con un conjunto propio.
- Modelo pequeño (303M) con poda estructurada: previsible degradación de WER frente al modelo base completo; conviene validar antes de desplegar.
- Librería MLX y dependencia de Apple Silicon: en otros entornos habrá que reconvertir/recargar los pesos en PyTorch o convertirlos a GGUF, con el riesgo de que alguna capa (por ejemplo, la poda) no se reproduzca correctamente.
- Repo sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario extensivo, por lo que la fiabilidad de la inferencia no está contrastada por terceros.
- El acceso al modelo base `badrex/Ethio-ASR-amharic` puede estar sujeto a su propia licencia; el uso del derivado debería verificar compatibilidades.

## Enlaces

- Hugging Face: https://huggingface.co/beniam1/amharic-asr-303m
- Modelo base: https://huggingface.co/badrex/Ethio-ASR-amharic (referenciado en los metadatos)
- Dataset declarado: https://huggingface.co/datasets/google/WaxalNLP (referenciado en los tags)
- Librería de ejecución: MLX (https://github.com/ml-explore/mlx) — mencionada en los metadatos del repo
- Paper de referencia de W2v-BERT: https://arxiv.org/abs/2108.06209 (no hay paper específico de este modelo en la información proporcionada)
- No se han encontrado en la información proporcionada demos, blogs, repositorios adicionales ni páginas de la model card con ejemplos de uso.
