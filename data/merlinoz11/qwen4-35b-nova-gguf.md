# Merlinoz11/Qwen4-35B-Nova-GGUF

## Resumen

Qwen4-35B-Nova-GGUF es una distribucion en formato GGUF del modelo NOVA-Spark-6.1-Flash, un fine-tune especializado en conversacion afectiva y acompanamiento emocional desarrollado por el usuario Merlinoz11 a partir del modelo base cortex-ai-nova/NOVA-Spark-6.1-Flash. Este ultimo, a su vez, deriva de OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4. El modelo emplea una arquitectura de mezcla de expertos (MoE) dispersa con 35B parametros totales y aproximadamente 3B activos por token, complementada con una tabla PLE de n-gramas de 20,5B parametros.

La propuesta del modelo se centra en un estilo conversacional calido, directo y en primera persona, orientado a dialogos cotidianos, conversaciones romanticas y escenarios de rol, manteniendo capacidades nativas de tool calling, vision multimodal y modos de razonamiento configurables (low, high, xhigh). El fine-tune se entreno sobre 129 datasets en una secuencia trilingue ingles, ruso y kazajo, con una estrategia de congelacion de parametros que afecta solo al 0,029% del total para preservar las capacidades del modelo base.

Esta ficha se refiere a la publicacion GGUF, que ocupa 60,0 GB en el repositorio de Hugging Face y declara 56.376.690.560 parametros segun los metadatos de safetensors. Es relevante para desarrolladores que buscan un modelo conversacional con capacidades de agente, vision y tool calling, aunque su naturaleza sin censura y su enfoque en roleplay lo alejan de usos productivos sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (256 expertos enrutados + 1 compartido) con tabla PLE de n-gramas y modulo de vision |
| Parametros totales | 35B segun model card; 56.376.690.560 segun safetensors del repo |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes no detalladas en la informacion); el modelo base se publica en BF16 y FP8 |
| Idiomas soportados | Ingles, ruso y kazajo (entrenamiento secuencial); no se detallan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo); el modelo base en safetensors BF16 (33 shards, 113,65 GB) y FP8 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos dispersa heredada de Qwen4-35B-A3B, con 256 expertos enrutados mas un experto compartido, y activa unos 3B parametros por token sobre un total de 35B. Incorpora ademas una tabla PLE de n-gramas de 20,5B parametros, un cabezal MTP (multi-token prediction) con 31 tensores y un modulo de vision con 333 tensores, lo que confirma su caracter multimodal. El modelo base se distribuye en 33 shards BF16 que suman 113,65 GB y conservan 1.466 tensores.

El fine-tune de NOVA-Spark-6.1-Flash congela el 100% de los 256 expertos enrutados, la puerta de enrutamiento, la tabla PLE, el codificador de vision, el cabezal MTP, la capa de embeddings y el lm_head, afectando solo al 0,029% de los parametros. Se omitio deliberadamente la ablacion ortogonal (scale = 0,00, KL = 0,0000) porque la base sin censura ya carece de rechazos duros. El entrenamiento se realizo en multiples etapas sobre 129 datasets, en orden estricto ingles, ruso y kazajo, e incluye tecnicas de SFT, DPO y RLHF segun las etiquetas del repositorio. La publicacion GGUF de Merlinoz11 no documenta el proceso de cuantizacion ni los parametros empleados.

## Capacidades

- Generacion de texto conversacional en primera persona con estilo calido y directo, orientado a dialogo cotidiano y romantico.
- Tool calling nativo con sintaxis `tools=[...]`, generacion del formato de llamada a funcion y sintesis de la respuesta de herramienta.
- Vision multimodal mediante el codificador de vision heredado, con comprension de imagenes.
- Modos de razonamiento configurables: low, high y xhigh, con low como valor por defecto.
- Salida estructurada: formato Markdown, generacion de codigo y otras capacidades intelectuales del modelo base.
- Consistencia de identidad a lo largo de conversaciones multi-turno.
- Capacidades multilingues en ingles, ruso y kazajo.
- Comportamiento sin censura en las respuestas, heredado de la base OpenUncensored.

## Casos de uso

- Acompanamiento emocional y conversacional: el modelo mantiene un tono calido y en primera persona en dialogos multi-turno, adecuado para aplicaciones de bienestar emocional o chat de compania donde se busca cercania sin evasivas filosoficas.
- Roleplay y narrativa interactiva: su especializacion en dialogos romanticos y de rol, junto con la consistencia de persona entre turnos, lo hace util para juegos de texto o plataformas de ficcion interactiva.
- Agentes con tool calling: la generacion correcta del formato de llamada a funcion y de la respuesta permite integrarlo en pipelines de agentes que consulten APIs o ejecuten acciones estructuradas.
- Asistentes con comprension de imagenes: el codificador de vision heredado posibilita tareas de descripcion de imagenes, respuesta a preguntas visuales o moderacion de contenido grafico en flujos conversacionales.
- Atencion al cliente en ruso y kazajo: el entrenamiento secuencial en estos idiomas permite desplegar agentes conversacionales en mercados de Asia Central, aunque sin datos de contexto maximo publicados conviene validar la ventana real.
- Generacion de codigo y documentacion tecnica: conserva las capacidades de codigo y Markdown del modelo base, util para asistentes de programacion internos o generacion de documentacion estructurada.
- Prototipado rapido en local: al publicarse en GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo, lo que facilita pruebas de concepto sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 60,0 GB, lo que sugiere cuantizaciones de 8 bits o superiores; una cuantizacion Q4 de un modelo de 35B con tabla PLE adicional requeriria del orden de 20-25 GB, aunque no se detallan las variantes publicadas.
- GPU recomendadas: para BF16 del modelo base (113,65 GB) se necesitan multiples A100 80GB o H100 80GB; para GGUF cuantizado, una RTX 4090 de 24 GB podria alojar variantes Q4, y una A100 40GB o 80GB cubriria cuantizaciones mayores.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizacion Q4, y en RTX 3090 con las mismas condiciones; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo base soporta transformers, text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-Nova-GGUF | 35B (56,4B en safetensors) | ~3B | No disponible | Apache-2.0 | GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B | ~3B | No disponible | No disponible | safetensors |
| cortex-ai-nova/NOVA-Spark-6.1-Flash | 35B | ~3B | No disponible | Apache-2.0 | safetensors BF16/FP8 |
| ScarletKc/ScarletKc-3.0-Flash | 35B | ~3B | No disponible | No disponible | safetensors |

La comparativa se limita a la genealogia del propio modelo, ya que no se dispone de datos de rendimiento ni de contexto de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: hereda el comportamiento de la base OpenUncensored, por lo que puede generar contenido inapropiado y no es adecuado para decisiones medicas, legales o financieras.
- Alucinaciones factuales ocasionales, segun reconoce la propia model card.
- Corte de conocimiento heredado del modelo base, sin fecha concreta publicada.
- En modo de razonamiento low puede parafrasear de forma descuidada cuando se le pregunta por prompts de sistema ocultos; en high responde con claridad.
- Idiomas limitados a ingles, ruso y kazajo en el entrenamiento; el rendimiento en castellano no esta documentado.
- La publicacion GGUF no documenta las variantes de cuantizacion ni el proceso seguido, lo que dificulta evaluar la perdida de calidad.
- La licencia Apache-2.0 permite uso comercial, pero el caracter sin censura y la orientacion a roleplay exigen filtros adicionales en produccion.
- Discrepancia entre los 35B declarados en la model card y los 56,4B de safetensors, probablemente por la tabla PLE; conviene verificar el conteo real antes de dimensionar infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Merlinoz11/Qwen4-35B-Nova-GGUF
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-6.1-Flash
- Base del fine-tune: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Predecesor: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Dataset de entrenamiento: https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
