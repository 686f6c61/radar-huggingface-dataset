# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-ngram-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta version concreta la publica el usuario chimpanzeetaxidriver en Hugging Face mediante la herramienta oQ (oMLX v0.8.6rc1), una utilidad de cuantizacion de precision mixta orientada al ecosistema MLX de Apple. El checkpoint combina pesos en 3, 4, 5, 6 y 8 bits junto con una parte importante en BF16, ademas de una tabla de embeddings N-gram de gran tamano y una cabeza MTP (multi-token prediction).

El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware con memoria unificada limitada, aplicando cuantizacion agresiva selectiva: el 56,7 % de los pesos logicos se almacenan en 3 bits con grupo 64, mientras que las capas mas sensibles se mantienen en 8 bits o BF16. El resultado es un checkpoint de 59 GB que, aun siendo grande, reduce de forma notable el peso del modelo de lenguaje (35.038B parametros logicos almacenados en 16,677 GB) respecto a su equivalente en BF16.

Es relevante ahora porque demuestra una estrategia de cuantizacion por componentes (modelo de lenguaje, embeddings N-gram, vision y cabeza MTP tratados por separado) y porque incorpora decodificacion especulativa mediante la cabeza MTP. La informacion disponible no incluye la model card original de Qwen4-35B-A3B, por lo que muchos datos de arquitectura, entrenamiento y benchmarks no estan confirmados en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe); incluye modulo de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit grupo 64, 4-bit grupo 64, 5-bit grupo 64, 6-bit grupo 64, 8-bit grupo 128, 8-bit grupo 64 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

Desglose por componente segun la model card:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 35.038B | 16,677 GB / 15,531 GiB |
| Embedding N-gram | 20.480B | 40,961 GB / 38,148 GiB |
| Vision | 0.447B | 0,893 GB / 0,832 GiB |
| Cabeza MTP | 0.859B | 0,492 GB / 0,458 GiB |
| Total | 56.823B | 59,022 GB / 54,969 GiB |

## Arquitectura y entrenamiento

La model card disponible solo describe el proceso de cuantizacion, no el entrenamiento original. Se sabe que el modelo base es un MoE con etiqueta qwen4_moe, que incorpora un modulo de vision de 0,447B parametros y una cabeza MTP de 0,859B parametros, y que anade una tabla de embeddings N-gram de 20,480B parametros logicos que domina el almacenamiento del checkpoint (38,148 GiB de los 54,969 GiB totales). La presencia de la cabeza MTP sugiere soporte de prediccion multi-token, probablemente para decodificacion especulativa o generacion acelerada.

La cuantizacion aplicada es de precision mixta: el 56,688 % de los pesos logicos (32,212B) se almacenan en affine 3-bit con grupo 64, con un coste efectivo de 3,50 bits por peso; un 36,869 % (20,950B) permanece en BF16, lo que eleva la media efectiva a 3,976 bits por peso excluyendo la tabla N-gram, o 8,310 bits por peso contando el checkpoint completo. Esta distribucion indica que el autor mantiene en alta precision los componentes mas sensibles (probablemente embeddings N-gram, vision y cabeza MTP) y comprime agresivamente las capas del modelo de lenguaje. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B es un MoE de gran escala; la cuantizacion conserva la funcionalidad del modelo de lenguaje.
- Procesamiento de vision: incluye un modulo de vision de 0,447B parametros, lo que indica capacidad multimodal de entrada de imagenes.
- Prediccion multi-token: la cabeza MTP (0,859B) habilita generacion especulativa o multi-token, orientada a reducir latencia.
- Embeddings N-gram: la tabla de 20,480B parametros logicos sugiere un mecanismo de recuperacion o modelado basado en N-gramas, posiblemente para mejorar la coherencia local o la eficiencia.
- Tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no confirmadas; los idiomas no estan disponibles.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint esta empaquetado para MLX y ocupa 59 GB, por lo que puede ejecutarse en equipos Apple Silicon con 64 GB o mas de memoria unificada, permitiendo prototipado y experimentacion sin GPU dedicada.
- Investigacion en cuantizacion: sirve como referencia de estrategia de precision mixta por componentes (3 bits para el modelo de lenguaje, BF16 para embeddings N-gram), util para estudiar el impacto de la compresion selectiva en calidad.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir ganancias de latencia en generacion multi-token frente a decodificacion autoregresiva clasica.
- Procesamiento multimodal de documentos: el modulo de vision permite experimentar con tareas de imagen a texto en un entorno MLX, aunque la calidad tras cuantizacion a 3 bits en el modelo de lenguaje debe validarse.
- Pruebas de recuperacion mediante N-gramas: la gran tabla de embeddings N-gram puede evaluarse en tareas de completado o memorizacion de secuencias, un area de interes para estudiar el equilibrio entre memorizacion y generalizacion.
- Despliegue experimental en pipelines de investigacion: al ser un checkpoint cuantizado y no un modelo oficial, es adecuado para entornos de laboratorio donde se acepta validar manualmente la calidad antes de cualquier uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 59,0 GB; se necesita ese espacio en disco para descargar el checkpoint completo.
- Memoria: al estar en formato MLX, el modelo se carga en memoria unificada del sistema; con 54,969 GiB de pesos en safetensors, se requiere un Mac con al menos 64 GB de memoria unificada para cargarlo, y 96 GB o mas para dejar margen a la cache KV y al contexto.
- GPU: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 y variantes Pro, Max y Ultra). No es compatible directamente con CUDA ni con GPUs NVIDIA como A100, H100 o RTX 4090 sin conversion previa a otro formato (por ejemplo GGUF), que no se proporciona en este repositorio.
- Cabe en GPU de consumo: no en el sentido tradicional; en Apple Silicon, si se dispone de 64 GB o mas de memoria unificada.
- Opciones de despliegue: MLX y mlx-lm son las herramientas naturales; llama.cpp, Ollama, vLLM y TGI no soportan este formato directamente sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-ngram-mtp | 56,823B (35,038B en LM) | no disponible | no disponible | safetensors MLX | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Alternativas MLX cuantizadas de la familia Qwen | no disponible | no disponible | no disponible | MLX | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoria; la informacion proporcionada no incluye el modelo base ni alternativas con especificaciones verificables.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen4-35B-A3B antes de cualquier uso productivo.
- Cuantizacion agresiva: el 56,7 % de los pesos logicos esta en 3 bits, lo que puede degradar la calidad en tareas de razonamiento complejo, matematicas o codigo frente al modelo original.
- Checkpoint no oficial: es una cuantizacion de terceros (usuario chimpanzeetaxidriver), no una publicacion del equipo Qwen; no hay garantias de integridad ni de fidelidad al modelo base.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Idiomas no confirmados: no se puede asegurar el soporte multilingue ni la calidad en castellano.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion puede amplificarlo en contextos largos o dominios especializados.
- Dependencia del ecosistema Apple: el formato MLX limita el despliegue a hardware Apple Silicon; no hay version GGUF ni CUDA en el repositorio.
- Sin benchmarks publicados: no hay datos objetivos de rendimiento que permitan estimar la perdida de calidad respecto al modelo original.
- Contexto desconocido: se desconoce la longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-ngram-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
