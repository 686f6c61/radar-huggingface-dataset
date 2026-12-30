# gatilin/magi-2-ear-audio-vae

## Resumen

MAGI-2 EAR audio VAE with MAGI-2 normalization es un componente de audio del proyecto MAGI-2: un códec neuronal de audio estéreo a 44,1 kHz que convierte muestras de audio en tokens latentes y los reconstruye de vuelta. El repositorio es una modificación no oficial distribuida por el usuario gatilin, que combina los pesos del códec EAR originales de earlab/EAR_VAE con las estadísticas de normalización por canal extraídas de sand-ai/MAGI-2. El modelo base declarado es earlab/EAR_VAE, con sand-ai/MAGI-2 como upstream del proyecto del que forma parte.

El componente ocupa un papel concreto en la cadena generativa de MAGI-2: transforma audio en una representación latente normalizada de forma [samples / 1024, 64] que puede consumirse o producirse dentro de un flujo generativo multimodal. Se trata, por tanto, de una pieza de infraestructura para pipelines de audio, no de un modelo de lenguaje o de generación de texto: su salida son tokens latentes de 64 canales y su entrada son ondas de audio estéreo float a 44,1 kHz con longitud divisible por 1.024.

Su relevancia actual es de tipo técnico y de reproducibilidad: el repositorio proporciona los pesos convertidos a Safetensors, con inventario de tensores, sumas de comprobación y pruebas deterministas de avance, además de código de inferencia autónomo adaptado a la atención de producto escalar escalado de PyTorch. Todo ello bajo una licencia comunitaria restringida y con uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal de audio (VAE) sobre el códec EAR; pesos de earlab/EAR_VAE con normalización por canal de MAGI-2 |
| Parametros totales | 147.856.658 (386 tensores, almacenamiento en torch.float32) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de audio estéreo a 44.100 Hz con longitud divisible por 1.024 muestras |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | No aplica (modelo de audio); no disponible como modelo de idioma |
| Licencia | magi-model-community-license (uso no comercial; uso comercial requiere autorización escrita previa) |
| Formato de pesos | Safetensors; requiere inferencia en PyTorch |

## Arquitectura y entrenamiento

El componente es un códec de audio tipo VAE: codifica ondas estéreo en tokens latentes normalizados por canal y los decodifica de vuelta al dominio de la señal. La codificación utiliza la media de la posterior y devuelve una representación con forma [samples / 1024, 64]; la decodificación invierte la normalización. Los pesos del códec proceden de earlab/EAR_VAE y las estadísticas de normalización por canal de sand-ai/MAGI-2. Solo se incluye la variante de 44,1 kHz.

No se ha publicado información sobre el entrenamiento del códec en los materiales disponibles: no hay datos de número de tokens de audio, composición del dataset, uso de RLHF o DPO ni innovaciones de entrenamiento destacables. La modificación del repositorio sí aporta detalles de ingeniería verificables: conversión del state dict original de PyTorch a Safetensors, materialización del almacenamiento compartido y verificación de claves, dtypes, formas y valores; 386 tensores y 147.856.658 entradas escalares en float32; y un SHA-256 local de los pesos (`1e126ce606f0a0b5d5c69a31b3364942cf1291d3e5fa4751fe4f9a8b47ccdd0a`). El código de inferencia adapta la implementación de Sand AI a la atención de producto escalar escalado de PyTorch y carga solo tensores.

## Capacidades

- Codificación de audio estéreo a 44,1 kHz en tokens latentes normalizados con forma [samples / 1024, 64].
- Decodificación de tokens latentes de vuelta a onda de audio, invirtiendo la normalización por canal.
- Uso de la media de la posterior en la codificación.
- Compatibilidad con longitudes de entrada divisibles por 1.024 muestras.
- Ejecución en CPU mediante `load_model(device="cpu")` en el código de inferencia suministrado.
- Verificación determinista de tensores y de avance mediante `verify.py`.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo, dado que es un componente de audio.

## Casos de uso

- Integración en un pipeline de generación de audio dentro de MAGI-2: el códec convierte audio en latentes de 64 canales que el transformer de difusión puede consumir, y decodifica los latentes generados de vuelta a señal estéreo a 44,1 kHz.
- Reconstrucción y análisis de audio en investigación: codificar clips estéreo y decodificarlos permite estudiar la fidelidad de la representación latente, con la salvedad de que el autor indica que las pruebas numéricas no evalúan calidad perceptiva.
- Reproducibilidad de experimentos: el repositorio incluye `extraction.json`, `tensors.json`, `manifest.json`, `validation.json` y `real_input_validation.json`, útiles para replicar comprobaciones deterministas de pesos y de avance en un entorno controlado.
- Despliegue en CPU para pruebas de regresión: `load_model(device="cpu")` y `verify.py` permiten validar el componente sin GPU en pipelines de integración y verificación.
- Preparación de datos de audio para entrenamiento o evaluación de modelos de audio: la tokenización en latentes normalizados a razón de una entrada por cada 1.024 muestras simplifica la gestión de secuencias.
- Evaluación de la compatibilidad con el códec EAR original: al conservar los pesos de earlab/EAR_VAE y añadir las estadísticas de normalización de MAGI-2, el componente sirve para comparar resultados con y sin normalización por canal en tareas de investigación.
- Docencia y experimentación no comercial: la licencia permite distribución gratuita para investigación no comercial, lo que encaja con laboratorios y grupos académicos que necesitan un códec de audio de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo describe pruebas deterministas de tensores y de avance, así como diagnósticos con entrada real (dos clips de dígitos hablados remuestreados y asignados a canales separados), y señala explícitamente que no se realizó muestreo difusivo completo ni evaluación de calidad generativa de extremo a extremo. Tampoco se documentan latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 147.856.658 parámetros en float32 el peso de los tensores ronda los 0,59 GB, por lo que el margen de memoria de GPU necesario es muy reducido.
- GPU recomendadas: no se indican; el autor documenta ejecución en CPU (`device="cpu"`), que es el modo de referencia del código de inferencia.
- Cabe en GPU de consumo: sí, con los datos disponibles cualquier GPU con al menos 1-2 GB de memoria libre sería suficiente en float32; sin embargo, no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: código de inferencia autónomo incluido en el repositorio (`component.load_model`), con PyTorch y la atención de producto escalar escalado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es coherente con un componente de audio y no un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/magi-2-ear-audio-vae | 147.856.658 (float32) | Códec de audio estéreo 44,1 kHz, tramas de 1.024 muestras | magi-model-community-license (no comercial) | Hugging Face, 0 descargas, 0 likes |
| earlab/EAR_VAE | No disponible | Códec de audio EAR; el repositorio incluye solo la variante de 44,1 kHz | Apache 2.0 para los pesos originales | Hugging Face, upstream del peso del códec |
| sand-ai/MAGI-2 | No disponible en la información | Modelo de difusión con transformer y codificador de condicionamiento | Licencia comunitaria MAGI | Hugging Face, upstream del proyecto |
| sand-ai/MAGI-2-TurboVAED | No disponible | Decodificador de vídeo por defecto de MAGI-2 | Licencia comunitaria MAGI | Hugging Face, componente relacionado |

No hay datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros disponibles, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia restrictiva: la MAGI Model Community License Agreement (incluidas la Sección III, la Sección V.2 y el Anexo 1) limita el uso a investigación no comercial. El uso comercial, incluido el uso interno por organizaciones comerciales, requiere autorización escrita previa y separada.
- No se permite usar los materiales licenciados ni sus salidas para entrenar o mejorar otros modelos de IA sin autorización previa por escrito, salvo la excepción no comercial de derivados MAGI de la Sección V.2.
- Repositorio no oficial: es una modificación no derivada de una publicación oficial; no se implica respaldo de Sand AI. Los términos aplicables proceden de LICENSE, NOTICE y THIRD_PARTY_LICENSES.md, que deben revisarse antes de descargar o usar los materiales.
- Doble régimen de licencias: los pesos originales de EAR están cubiertos por Apache 2.0, mientras que los términos MAGI se aplican a los materiales MAGI, incluidas las estadísticas de normalización.
- Alcance limitado: solo se incluye la variante de 44,1 kHz; la entrada debe ser estéreo, float y con longitud divisible por 1.024 muestras.
- Sin evaluación de calidad: no se realizó muestreo difusivo completo ni evaluación de calidad generativa de extremo a extremo. Las pruebas numéricas no evalúan calidad perceptiva.
- Sesgos y alucinación: no se documentan sesgos conocidos; al ser un códec y no un modelo generativo de texto, el riesgo de alucinación no aplica en el sentido habitual.
- Idiomas: no disponible; es un componente de audio y no se especifican idiomas de contenido.
- Soporte de ecosistema: no hay pipeline de Hugging Face declarado ni integraciones documentadas con servidores de inferencia habituales.
- Madurez: el repositorio figura con 0 descargas y 0 likes y fue creado el 30 de diciembre de 2026, por lo que no existe evidencia pública de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatilin/magi-2-ear-audio-vae
- Códec EAR original: https://huggingface.co/earlab/EAR_VAE
- Checkpoint fuente de EAR 44 kHz: https://huggingface.co/earlab/EAR_VAE/blob/5950873f1bca6d105fb873af8b68f43b05380093/pretrained_weight/ear_vae_44k.pyt
- MAGI-2 upstream: https://huggingface.co/sand-ai/MAGI-2
- Árbol del release MAGI-2: https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c
- Implementación de referencia de EAR VAE: https://github.com/SandAI-org/MAGI-2/blob/7d76568cc97cae2c9788b4173a9a31cbf7e2f91c/inference/model/ear_vae.py
- Transformer de difusión MAGI-2: https://huggingface.co/sand-ai/MAGI-2
- Decodificador de vídeo por defecto de MAGI-2: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Wan2.2 VAE verificado: https://huggingface.co/gatilin/lance_wan22_vae
- Torre de visión Qwen3.5-27B: https://huggingface.co/gatilin/qwen3-5-27b-vision-encoder
- Codificador de condicionamiento Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Ficheros de verificación del repositorio: extraction.json, tensors.json, manifest.json, validation.json, real_input_validation.json (en la raíz del repositorio)
- Documentos de licencia: LICENSE, NOTICE, THIRD_PARTY_LICENSES.md, licenses/EAR_VAE_LICENSE (en la raíz del repositorio)
