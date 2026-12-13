# ggufvault/cohere-transcribe-2.0-nano-GGUF

## Resumen

cohere-transcribe-2.0-nano-GGUF es la versión cuantizada en formato GGUF del modelo CohereLabs/cohere-transcribe-2.0-nano, un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs. La cuantización la ha realizado el usuario ggufvault mediante llama.cpp, generando ficheros en Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura CohereAsrV2ForConditionalGeneration (cohere_asr_v2) y está orientado a transcripción de audio con marcas de tiempo a nivel de palabra y alineación forzada. Soporta ocho idiomas (árabe, alemán, griego, inglés, español, francés, italiano y japonés) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar transcripción multilingüe en hardware de consumo, sin depender de APIs en la nube. No obstante, conviene señalar una discrepancia importante: la model card del cuantizador declara 456M de parámetros, mientras que los datos reales de safetensors del modelo base indican 83.901.440 parámetros; esta ficha recoge ambos datos y advierte sobre la inconsistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (cohere_asr_v2) |
| Parametros totales | 83.901.440 (dato real de safetensors); la model card del cuantizador declara 456M (discrepancia no resuelta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; los ejemplos de la model card usan `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos via llama.cpp); I-quants (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura CohereAsrV2ForConditionalGeneration, identificada en la model card con el tag `cohere_asr_v2`. Se trata de un modelo especializado en reconocimiento automático del habla con capacidad de generación condicional, orientado a transcripción y alineación forzada con marcas de tiempo por palabra. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La versión de este repositorio es una conversión estática a K-quants mediante llama.cpp, que preserva la arquitectura original pero reduce la precisión de los pesos. Los ficheros resultantes ocupan entre 0,06 GB (Q4_K_M, ~4,85 bpw) y 0,09 GB (Q8_0), lo que refleja el reducido tamaño del modelo. La model card del cuantizador menciona además una variante con importance matrix (iMatrix/iQuants) publicada en un repositorio separado, con mejor relación calidad por bit a partir de 4,5 bpw o menos.

## Capacidades

- Transcripción de audio a texto en ocho idiomas: árabe, alemán, griego, inglés, español, francés, italiano y japonés.
- Generación de marcas de tiempo a nivel de palabra (word-timestamps).
- Alineación forzada (forced alignment) entre audio y transcripción.
- Reconocimiento automático del habla etiquetado para el leaderboard ASR de Hugging Face (hf-asr-leaderboard).
- Generación de texto condicionada (pipeline text-generation), aunque su propósito principal es ASR.
- Integración con tooling compatible con OpenAI a través de llama-server con `--jinja`, según la model card.
- No se documentan capacidades de visión, audio generativo, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera marcas de tiempo por palabra, lo que permite construir ficheros de subtítulos sincronizados (SRT/VTT) para contenido en inglés, español, francés u otros idiomas soportados, ejecutándose localmente en una estación de trabajo.
- Transcripción de reuniones y notas de voz: al caber en hardware de consumo, puede desplegarse en un portátil con Ollama para transcribir grabaciones sin enviar audio a servicios externos, lo que reduce riesgos de privacidad.
- Generación de actas y búsqueda sobre audio: combinando la transcripción con marcas de tiempo, se pueden indexar grabaciones y permitir búsquedas por fragmentos concretos en aplicaciones de gestión documental.
- Atención al cliente con análisis de llamadas: transcripción por lotes de grabaciones de contacto para análisis de calidad, detección de temas y cumplimiento normativo, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en aplicaciones de escritorio o web, desplegando el modelo con llama-server y una interfaz OpenAI-compatible.
- Investigación en ASR multilingüe: al ser un modelo pequeño y cuantizado, sirve como línea base reproducible para experimentos de evaluación y comparación con otros sistemas ASR en los ocho idiomas soportados.
- Alineación forzada en pipelines de datos: uso de la capacidad de forced alignment para anotar corpus de audio con transcripciones y tiempos, útil en la preparación de datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB de RAM/VRAM mínima según la model card, independientemente de la cuantización elegida.
- Tamaños de fichero: Q8_0 0,09 GB; Q6_K 0,07 GB; Q5_K_M 0,07 GB; Q4_K_M 0,06 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente dado el reducido tamaño; la model card no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, con amplio margen; incluso puede ejecutarse en CPU.
- Opciones de despliegue: Ollama, llama.cpp (CLI y llama-server), LM Studio, Jan, KoboldCpp y Open WebUI mediante conexión OpenAI-compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (GGUF) | 83,9M (safetensors); 456M declarados en model card | no disponible | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Whisper (variantes small/base) | no disponible en esta ficha | no disponible | MIT (modelo original de OpenAI) | safetensors, GGUF | Hugging Face |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con Whisper u otros sistemas ASR. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Discrepancia de parámetros: la model card del cuantizador declara 456M, pero los safetensors del modelo base indican 83,9M; conviene verificar el modelo base antes de dimensionar infraestructura.
- El pipeline declarado es text-generation, aunque el propósito real es ASR; algunas herramientas pueden interpretar mal la tarea.
- No se documentan datos de entrenamiento, sesgos ni evaluación de calidad; el riesgo de alucinación en transcripciones no está cuantificado.
- Cobertura limitada a ocho idiomas; no se garantiza rendimiento fuera de ellos.
- La cuantización K-quant puede degradar ligeramente la precisión respecto a BF16, especialmente en Q4_K_M.
- Los ejemplos de la model card para llama.cpp usan prompts de texto genérico, lo que no refleja el uso ASR real; es necesario adaptar la invocación al formato de audio del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de I-quants: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF/resolve/main/cohere-transcribe-2.0-nano-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF/resolve/main/cohere-transcribe-2.0-nano-Q8_0.gguf
