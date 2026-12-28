# leemonAI/leemonAI-1.2-GGUF

## Resumen

leemonAI-1.2-GGUF es la version cuantizada en formato GGUF de leemonAI-1.2, un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507 realizado por el usuario leemonAI. Se distribuye exclusivamente en pesos GGUF listos para su uso con llama.cpp y Ollama, lo que permite ejecutarlo en estaciones de trabajo y GPU de consumo sin necesidad de infraestructura de inferencia adicional.

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.022 millones de parametros (segun los metadatos del Hub), lo que lo situa en la categoria de modelos pequenos orientados a despliegue local. El unico archivo publicado es `Qwen3-4B-Instruct-2507.Q4_K_M.gguf`, una cuantizacion de 4 bits que ocupa unos 2,5 GB dentro del repositorio.

Su relevancia practica es limitada pero concreta: ofrece un punto de partida conversacional en castellano o multilingue (los idiomas no estan documentados por el autor) para entornos con recursos reducidos, y sirve como ejemplo de pipeline de fine-tuning con Unsloth seguido de conversion a GGUF. No se publican datos de licencia, idiomas ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-4B-Instruct-2507 (no se detalla en la model card) |
| Parametros totales | 4.022.468.096 (~4,02 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors no publicado en este repositorio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento mas alla de indicar que el modelo fue ajustado y convertido a GGUF con Unsloth, herramienta orientada a fine-tuning eficiente en memoria (LoRA/QLoRA). Por el nombre del archivo (`Qwen3-4B-Instruct-2507.Q4_K_M.gguf`) y los tags del repositorio (`qwen3`), se infiere que la base es Qwen3-4B-Instruct-2507 de Alibaba, un transformer denso de 4,02 mil millones de parametros.

No se publican datos sobre el dataset de ajuste, el numero de tokens utilizados, la composicion de los datos, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifica si el ajuste fue supervisado (SFT) o mediante preferencias. La unica innovacion tecnica documentada es el propio pipeline de conversion a GGUF con Unsloth, que incluye un `Modelfile` de Ollama para despliegue rapido.

## Capacidades

- Generacion de texto conversacional en formato de chat (tags: `conversational`).
- Compatibilidad con OpenAI-like endpoints (`endpoints_compatible` en los tags del Hub), segun la metadata.
- Ejecucion con llama.cpp mediante `llama-cli --jinja`, lo que indica soporte de plantillas de chat Jinja.
- Uso potencial en modo multimodal si el modelo base lo soportara, dado que la model card menciona `llama-mtmd-cli`, aunque no se documentan capacidades de vision.
- Razonamiento, codigo, matematicas y tool calling: no documentados explicitamente para este fine-tuning; heredados potencialmente de Qwen3-4B-Instruct-2507, pero no verificables.
- Capacidades multilingues: no documentadas.
- Modo thinking: no documentado.

## Casos de uso

- Chat conversacional local en estaciones de trabajo: el formato GGUF Q4_K_M (~2,5 GB) permite ejecutar el modelo en portatiles con GPU integrada o CPU moderna usando llama.cpp, adecuado para prototipos de asistente personal sin conexion a la nube.
- Despliegue rapido con Ollama: el repositorio incluye un `Modelfile`, lo que reduce la friccion para levantar un endpoint de chat compatible con clientes Ollama en minutos.
- Integracion en aplicaciones compatibles con OpenAI API: la etiqueta `endpoints_compatible` sugiere que puede servirse detras de un wrapper compatible con el esquema de OpenAI, util para sustituir APIs de pago en pruebas internas.
- Evaluacion de pipelines de fine-tuning: sirve como caso de estudio practico para equipos que quieran reproducir un flujo Unsloth -> conversion GGUF -> publicacion en el Hub.
- Prototipado de asistentes de dominio especifico: al ser un fine-tuning del base Qwen3-4B, puede utilizarse como plantilla para adaptar respuestas a un estilo o corpus concreto, siempre que se verifique la calidad del ajuste.
- Inferencia en entornos con restricciones de red: al no requerir pesos remotos una vez descargado, encaja en despliegues air-gapped o de privacidad estricta donde no se permite enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 2,5 GB, por lo que la inferencia con llama.cpp puede ejecutarse con unos 3-4 GB de memoria (VRAM o RAM) segun el contexto configurado.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (por ejemplo, RTX 3060 6 GB, RTX 4060, RTX 4070), y tambien GPUs de datacenter como A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores; tambien es viable en CPU con llama.cpp a velocidades reducidas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (Modelfile incluido). No se mencionan vLLM, TGI ni otros servidores en la model card.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato publicado |
|---|---|---|---|---|
| leemonAI-1.2-GGUF | ~4,02 mil millones | No disponible | No disponible | GGUF Q4_K_M |
| Qwen3-4B-Instruct-2507 | ~4 mil millones | No disponible en la informacion | No disponible en la informacion | Safetensors (base referenciada) |
| Llama 3.2 3B Instruct | ~3,2 mil millones | No disponible en la informacion | No disponible en la informacion | Safetensors / GGUF |

La comparativa se limita a modelos de tamano similar; no hay datos de benchmarks publicados que permitan comparar rendimiento efectivo entre estas opciones.

## Limitaciones y advertencias

- No se documenta la licencia del modelo ni del fine-tuning, lo que impide confirmar si el uso comercial es permitido. Antes de usarlo en produccion es imprescindible verificar la licencia heredada de Qwen3-4B-Instruct-2507.
- No se especifican idiomas soportados; el comportamiento multilingue es incierto.
- No se han publicado benchmarks ni evaluaciones de calidad del ajuste, por lo que el impacto real del fine-tuning sobre el modelo base no puede verificarse.
- Riesgo de alucinacion inherente a modelos de ~4 mil millones de parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Longitud de contexto no documentada; no se recomienda asumir contextos largos sin validacion previa.
- La etiqueta `multimodal` no esta confirmada: la mention a `llama-mtmd-cli` en la model card puede ser plantilla generica y no implica soporte real de vision.
- Un unico archivo cuantizado en Q4_K_M limita las opciones de precision (no hay Q5, Q8 ni versiones sin cuantizar en este repositorio).
- Repositorio con cero descargas en el momento de la consulta; no existe evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leemonAI/leemonAI-1.2-GGUF
- Unsloth (herramienta de fine-tuning y conversion utilizada): https://github.com/unslothai/unsloth
