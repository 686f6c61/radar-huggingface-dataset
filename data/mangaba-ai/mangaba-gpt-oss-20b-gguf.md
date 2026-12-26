# mangaba-ai/Mangaba-GPT-OSS-20B-GGUF

## Resumen

Mangaba-GPT-OSS-20B-GGUF es una coleccion de pesos en formato GGUF cuantizado derivada del modelo base openai/gpt-oss-20b, publicada por mangaba-ai (Mangaba AI), una iniciativa brasilena orientada a ofrecer modelos ejecutables en local para empresas. El repositorio agrupa variantes cuantizadas generadas a partir de la cuantizacion del equipo de Unsloth, y esta pensado para su uso con llama.cpp, LM Studio, Ollama o el Mangaba Gateway.

El modelo base es un transformer de aproximadamente 20.900 millones de parametros (20.914.757.184 segun los metadatos del Hub), con licencia Apache 2.0 y soporte para portugues (pt/pt-br) e ingles. La contribucion de este repositorio no es el entrenamiento, sino la publicacion de artefactos GGUF listos para inferencia local en CPU y Apple Silicon, con decodificacion compatible con un servidor de endpoints y uso conversacional.

Su relevancia radica en que permite desplegar un modelo de ~21B en hardware sin GPU dedicada mediante cuantizacion, manteniendo la licencia permisiva del modelo original (uso comercial permitido), algo interesante para equipos que necesitan inferencia on-premises con soberania de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de openai/gpt-oss-20b; detalles internos no disponibles en la informacion) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (los niveles concretos Q4_K_M, Q5_K_M, Q8_0, etc. no estan detallados en la informacion disponible) |
| Idiomas soportados | pt (incluye pt-br), en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 11,9 GB |
| Modelo base | openai/gpt-oss-20b |
| Pipeline | text-generation (conversational, endpoints compatible) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (tipo de atencion, uso de MoE, cabezas, etc.), mas alla de tratarse de un transformer de ~20,9 B de parametros heredado de openai/gpt-oss-20b. Este repositorio no aporta entrenamiento adicional: es una cuantizacion GGUF derivada del trabajo de cuantizacion del equipo de Unsloth, con atribucion mantenida, y curada por Mangaba AI.

No se proporcionan datos en el material consultado sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. Se recomienda consultar la model card de openai/gpt-oss-20b para esos detalles.

## Capacidades

- Generacion de texto conversacional en portugues (incluido pt-br) e ingles.
- Uso previsto como modelo de texto (`pipeline_tag: text-generation`) en flujos conversacionales.
- Ejecucion local con llama.cpp (`llama-cli -hf ...`), LM Studio, Ollama o el Mangaba Gateway.
- Compatibilidad con endpoints (`endpoints_compatible` y `conversational` segun los tags), por lo que puede exponerse en servidores tipo API.
- Inferencia en CPU y Apple Silicon, ademas de GPU, segun indica la model card.
- No se confirma en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo "thinking".

## Casos de uso

- Atendimiento al cliente en portugues: chatbots conversacionales on-premises para empresas brasilenas, aprovechando el soporte de pt/pt-br y la ejecucion local con llama.cpp o el Mangaba Gateway sin enviar datos a la nube.
- Asistentes de texto en Apple Silicon: despliegue de un modelo ~20,9B cuantizado en Mac para redaccion, resumen y generacion de correos en entornos individuales o de pequeno equipo.
- Servidor de inferencia autoalojado: exposicion del modelo como endpoint compatible via llama.cpp server o Mangaba Gateway, sustituyendo llamadas a APIs externas en aplicaciones internas.
- Procesamiento de documentos bilingues pt-en: traduccion, resumen y extraccion de informacion en entornos donde se mezclan ambos idiomas.
- Experimentacion y prototipado de IA: investigacion local sin GPU dedicada gracias a las cuantizaciones GGUF y a la licencia apache-2.0.
- Despliegue soberano en datacenters brasilenos: caso de uso alineado con la propuesta de Mangaba AI de modelos ejecutables on-premises con control de datos.
- Integracion en pipelines de generacion de texto con formato GGUF para edge o dispositivos de escritorio con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ram estimada: el repositorio total pesa 11,9 GB, lo que sugiere cuantizaciones que caben en configuraciones de entre ~10 y ~14 GB de ram/VRAM dependiendo del nivel elegido (no se detallan niveles concretos).
- GPU recomendadas: no se especifican en la informacion. El modelo base (~20,9B) suele requerir GPUs con 24 GB o mas para cuantizaciones bajas; para cuantizaciones sesgadas puede usarse VRAM menor.
- Cabe en consumer GPU: si, segun la cuantizacion elegida (por ejemplo, series RTX 3090/4090 para niveles medios-altos; niveles mas agresivos en GPUs mas modestas).
- CPU y Apple Silicon: si, la model card indica explicitamente uso en CPU y Apple Silicon.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y Mangaba Gateway; tambien `hf download` para descarga directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mangaba-GPT-OSS-20B-GGUF | ~20,9 B | no disponible | GGUF | apache-2.0 | Cuantizacion GGUF derivada de gpt-oss-20b; pt/en |
| openai/gpt-oss-20b | ~20,9 B | no disponible | safetensors (base) | apache-2.0 | Modelo base original; sin cuantizar local-friendly |
| Otros GGUF cuantizados de gpt-oss-20b | ~20,9 B | no disponible | GGUF | apache-2.0 | Existen cuantizaciones de terceros; no se aportan datos comparativos |

No se dispone de datos de rendimiento comparativos en la informacion consultada.

## Limitaciones y advertencias

- El modelo hereda los sesgos y limitaciones del base openai/gpt-oss-20b; no hay evaluacion propia publicada.
- Riesgo de alucinacion: al ser un modelo de texto generativo, no se documenta mitigacion especifica en este repositorio.
- Limitaciones de idioma: solo pt y en declarados; el rendimiento fuera de esos idiomas no esta garantizado.
- La model card no detalla cuantizaciones (tipos/niveles) ni contexto soportado, lo cual es importante para produccion: conviene verificar metadatos del GGUF antes de desplegar.
- La model card menciona que la titularidad y CNPJ de Mangaba AI estan en proceso de registro a nombre del fundador, lo cual es relevante si se evalua soporte comercial o continuidad del proyecto.
- Licencia apache-2.0 del base permitido para uso comercial; la cuantizacion mantiene atribucion a Unsloth.
- No se confirma soporte de capacidades avanzadas (tool calling, agentes, vision); no asumirlas sin verificar en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-GPT-OSS-20B-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Coleccion Mangaba AI GGUF: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Sitio de Mangaba AI: https://www.mangaba.ia.br
- Perfil en Hugging Face: https://huggingface.co/mangaba-ai
- Banner del repositorio: https://huggingface.co/spaces/mangaba-ai/README/resolve/main/faixa-gguf.png
