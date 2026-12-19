# c4tdr0ut/Sekhmet-1.5-SFT

## Resumen

Sekhmet-1.5-SFT es un ajuste fino (SFT) del modelo allura-forge/Llama-3.3-8B-Instruct, publicado por el usuario c4tdr0ut en Hugging Face. Se trata de un modelo de generacion de texto de 8.030.261.248 parametros (aproximadamente 8.030 millones) con arquitectura Llama, derivado de la familia Llama 3.3 de Meta, y distribuido bajo licencia Apache 2.0.

El modelo esta orientado a conversacion y generacion de texto en ingles, segun los metadatos del repositorio (pipeline text-generation, tags conversational y en). El ajuste se realizo con Unsloth, una libreria de entrenamiento optimizada que el autor declara haber usado para entrenar "2x faster" respecto a un flujo estandar. El repositorio ocupa 16,1 GB en formato safetensors.

Su relevancia es limitada pero concreta: se trata de un fine-tune comunitario de un modelo base de 8B con licencia permisiva, lo que lo hace util para experimentacion local y despliegue en GPUs de consumo. No obstante, no hay informacion publicada sobre el dataset de ajuste, los hiperparametros, la evaluacion ni el rendimiento, por lo que debe tratarse como un modelo experimental sin validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun tags del repositorio) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el base Llama 3.3 8B admite cuantizacion GGUF/AWQ/GPTQ mediante herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Por los metadatos del repositorio se deduce que es un transformer decoder-only de la familia Llama, con 8.030.261.248 parametros, ajustado mediante SFT (supervised fine-tuning) a partir de allura-forge/Llama-3.3-8B-Instruct.

El unico dato tecnico explicito sobre el entrenamiento es que se uso Unsloth, una libreria que optimiza el entrenamiento de modelos Llama mediante kernels fusionados y gestion de memoria reducida, lo que el autor resume como "trained 2x faster". No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni innovaciones tecnicas adicionales. Tampoco se documenta si el ajuste incluyo datos conversacionales, de codigo, de razonamiento o multilingues.

## Capacidades

- Generacion de texto conversacional en ingles (tag conversational).
- Compatible con el pipeline text-generation de transformers y con text-generation-inference.
- Compatible con endpoints (tag endpoints_compatible).
- No hay evidencia publicada de soporte de tool calling / function calling.
- No hay evidencia publicada de capacidades de agentes o razonamiento multi-paso.
- No hay evidencia publicada de capacidades de vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: solo se declara ingles; no se documenta soporte de otros idiomas.

## Casos de uso

- Prototipado de chatbots en ingles: el modelo puede servir como base para experimentar con conversaciones multi-turno en entornos de desarrollo, dado su pipeline conversational y su tamano de 8B, manejable en una sola GPU.
- Evaluacion de fine-tunes comunitarios: util para investigadores que comparan el efecto de ajustes SFT sobre Llama-3.3-8B-Instruct frente al modelo base.
- Generacion de texto en aplicaciones internas: al estar bajo Apache 2.0, puede integrarse en herramientas internas de generacion de texto sin restricciones de licencia comercial.
- Despliegue local con cuantizacion: al derivar de Llama 3.3 8B, puede convertirse a GGUF y ejecutarse con llama.cpp u Ollama en GPUs de consumo, aunque el autor no publica versiones cuantizadas.
- Servicio via text-generation-inference: el tag text-generation-inference indica compatibilidad con el servidor TGI para despliegues en produccion con batching continuo.
- Base para nuevos ajustes: al ser un checkpoint SFT con licencia permisiva, puede usarse como punto de partida para fine-tunes adicionales en dominios especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos mas overhead (KV cache y activaciones), en torno a 18-20 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4090 para cuantizacion 8 bits; GPUs de 8 GB o superiores para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en fp16 con margen ajustado, y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible con arquitectura Llama), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sekhmet-1.5-SFT | 8.030.261.248 | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Llama-3.3-8B-Instruct (Meta) | 8.030.261.248 | 128K tokens (segun documentacion de Meta) | Llama 3.3 Community License | Hugging Face, ampliamente usado |
| allura-forge/Llama-3.3-8B-Instruct | 8.030.261.248 | no disponible | no disponible | Hugging Face (modelo base de este fine-tune) |
| Mistral-7B-Instruct | ~7.240 millones | 32K tokens | Apache 2.0 | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparados provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; verifiquese antes de usarlos en produccion. El rendimiento de Sekhmet-1.5-SFT frente a estas alternativas no esta documentado.

## Limitaciones y advertencias

- No hay evaluacion publicada: no existen benchmarks, pruebas de calidad ni validacion por parte de terceros.
- Riesgo de alucinacion: al ser un fine-tune sin documentacion del dataset, no hay garantias sobre la fidelidad factual de las respuestas.
- Sesgos conocidos: no documentados; al derivar de Llama 3.3, hereda los sesgos del modelo base y del dataset de ajuste, que no se describe.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Restricciones de licencia: la model card declara apache-2.0, pero al derivar de Llama 3.3 conviene verificar la compatibilidad con la licencia del modelo base antes de uso comercial.
- Contexto: la longitud de contexto no esta documentada en esta ficha; no asumir los 128K del Llama 3.3 original sin verificar la configuracion del checkpoint.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de uso o validacion por la comunidad.
- Uso en produccion: no recomendado sin evaluacion propia previa, dado que no hay informacion sobre el proceso de entrenamiento ni sobre su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/c4tdr0ut/Sekhmet-1.5-SFT
- Modelo base: https://huggingface.co/allura-forge/Llama-3.3-8B-Instruct
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
