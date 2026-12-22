# localdadmin/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por el usuario localdadmin en Hugging Face, derivado del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 de NVIDIA. La model card lo describe como un trabajo en progreso ("WiP"), por lo que se trata de una variante experimental o en desarrollo de la familia Nemotron 3 Nano, orientada a generacion de texto, razonamiento, codigo agentico y uso de herramientas.

El modelo cuenta con 31.577.940.288 parametros totales segun los metadatos del Hub y una arquitectura MoE identificada con el tag `nemotron_h`, lo que sugiere un diseno hibrido propio de la familia Nemotron. El repositorio ocupa 96,8 GB e incluye pesos en formato GGUF, ademas de la libreria transformers con codigo personalizado (`custom_code`). Esta etiquetado como compatible con endpoints y con licencia OpenMDW 1.1.

Su relevancia actual radica en que ofrece una variante cuantizada en GGUF de un modelo MoE de NVIDIA con capacidades de razonamiento y agentic coding, lo que facilita su despliegue en entornos locales y su integracion en pipelines de generacion de codigo y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (tag `nemotron_h`, transformers con `custom_code`) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (tipos concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF y safetensors/transformers (repo de 96,8 GB) |

## Arquitectura y entrenamiento

El modelo es una variante MoE basada en nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16. El tag `nemotron_h` apunta a una arquitectura hibrida caracteristica de la familia Nemotron, aunque la model card no detalla la composicion exacta de capas, el numero de expertos ni el mecanismo de enrutamiento. Los parametros totales son 31.577.940.288, y el nombre "30B-A3B" sugiere 30.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, aunque el dato exacto de parametros activos no esta confirmado en la informacion disponible.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o post-entrenamiento especifico en esta variante. La model card indica unicamente "WiP" (work in progress), sin detallar innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Razonamiento (tag `reasoning`).
- Codigo agentico (tag `agentic-coding`).
- Uso de herramientas y function calling (tag `tool-use`).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Generacion de codigo asistida en IDE: el modelo puede integrarse en extensiones de editor para autocompletado y generacion de funciones, aprovechando su orientacion a `agentic-coding` y su formato GGUF para ejecucion local.
- Agentes de codigo multi-paso: con soporte de tool calling, puede orquestar llamadas a herramientas (ejecucion de tests, lectura de ficheros, consultas a APIs) en flujos agenticos de desarrollo.
- Automatizacion de revision de codigo: el modelo puede analizar diffs y sugerir cambios en pipelines de CI/CD gracias a sus capacidades de razonamiento y generacion de codigo.
- Asistentes conversacionales tecnicos: su tag `conversational` permite construir chatbots de soporte tecnico con contexto multi-turno, aunque la longitud de contexto no esta documentada.
- Razonamiento sobre documentacion tecnica: puede resumir y responder preguntas sobre documentacion de APIs o repositorios, apoyandose en el modo de razonamiento.
- Despliegue local en estaciones de trabajo: al estar disponible en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, adecuado para entornos con requisitos de privacidad.
- Prototipado de agentes con function calling: util para experimentar con flujos de tool use antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 31.577.940.288 parametros totales, en BF16 requeriria aproximadamente 63 GB de VRAM; en cuantizacion GGUF de 4 bits, del orden de 16-20 GB, y en 8 bits, alrededor de 32 GB (estimaciones basadas en el tamano de parametros, no en datos del autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encajaria en A100 80 GB o H100 para BF16, y en RTX 4090 (24 GB) o GPUs con 24 GB o mas para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: probablemente en RTX 4090 y GPUs con 24 GB o mas usando GGUF de baja precision; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama por el formato GGUF; vLLM y TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | 31.577.940.288 totales (activos no disponibles) | no disponible | OpenMDW 1.1 | Hugging Face (GGUF) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 | ~30B (A3B segun nombre) | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de comparativas publicadas para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card indica "WiP" (work in progress): el modelo puede estar incompleto o cambiar sin aviso.
- No hay informacion sobre sesgos conocidos ni sobre riesgos de alucinacion especificos.
- La longitud de contexto y los idiomas soportados no estan documentados, lo que limita la planificacion en produccion.
- La licencia OpenMDW 1.1 impone condiciones especificas de uso; conviene revisar el texto completo antes de uso comercial.
- No se han publicado benchmarks, por lo que el rendimiento real es desconocido.
- El repositorio es una variante no oficial (autor localdadmin) derivada de un modelo de NVIDIA; la calidad y el soporte no estan garantizados por el fabricante original.
- El tamano del repositorio (96,8 GB) puede dificultar la descarga y el almacenamiento en entornos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/localdadmin/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
