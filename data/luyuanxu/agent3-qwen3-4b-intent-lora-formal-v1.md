# luyuanxu/agent3-qwen3-4b-intent-lora-formal-v1

## Resumen

Agent3-qwen3-4b-intent-lora-formal-v1 es un adaptador LoRA (entrenado con QLoRA) publicado por el usuario luyuanxu sobre el modelo base Qwen3-4B-Instruct-2507. No es un modelo de propósito general, sino un clasificador de intenciones especializado en el dominio de depósitos en garantía (escrow) para acuerdos por hitos: recibe la petición del usuario junto con el estado actual del contrato y devuelve un objeto JSON con tres campos (`kind`, `milestoneId`, `language`) que la aplicación utiliza para decidir si prepara una acción, formula una pregunta o bloquea la solicitud.

El adaptador forma parte de un sistema mayor denominado Accord Agent 3, en el que la lógica de decisión y la confirmación de pagos residen en la aplicación y en la cartera del usuario, no en el modelo. Esta separación de responsabilidades es relevante porque reduce la superficie de riesgo: el modelo solo clasifica, y las reglas fijas de la aplicación validan la predicción contra el estado del escrow antes de permitir cualquier acción económica.

Con 4 mil millones de parámetros en el modelo base, licencia Apache 2.0, soporte para inglés, castellano y chino, y un repositorio de apenas 0,1 GB (solo pesos del adaptador, tokenizer y logs de entrenamiento), es una pieza ligera y desplegable en hardware modesto. Su interés actual reside en que ejemplifica el patrón de adaptadores LoRA de dominio muy estrecho para tareas de clasificación estructurada dentro de pipelines agénticos, en lugar del uso de modelos generalistas con prompts largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/QLoRA sobre el modelo base |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B-Instruct-2507); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors y el ejemplo de uso carga el base en BF16/`dtype="auto"` |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors; existe una version mergeada en BF16 en otro repositorio |
| Libreria | peft |
| Pipeline | text-generation |
| Tamano del repositorio | 0,1 GB |
| Revision del adaptador | 3fc63822835e82debd2401117d189f7f3ac8c125 |
| SHA-256 del adaptador | 41e7e51291d2c3de28594edbe860bd55f6644827dc78dcef2d4ff67d2b4f3d50 |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 mil millones de parámetros. El entrenamiento se realizó con QLoRA, según las etiquetas del repositorio, y el resultado se distribuye como adaptador PEFT que se carga con `PeftModel.from_pretrained` sobre el base fijado a una revisión concreta (`cdbee75f17c01a7cc42f958dc650907174af0554`). El repositorio incluye además el tokenizer y los logs de entrenamiento, y el autor indica que los pesos coinciden con la copia de la organización Agentic-AI-Group-8.

La construcción del dataset está documentada con detalle en la model card. Se cribaron 95 páginas públicas y se retuvieron 178 situaciones provenientes de 85 páginas (84 semillas de foros y 94 de ayuda de plataformas, con fuentes como Reddit, Upwork, Freelancer, Fiverr, Escrow.com, Guru y PeoplePerHour), adaptadas a peticiones en primera persona. A ellas se sumaron 66 escenarios generados hasta alcanzar 244 semillas; las 14 semillas sobre reclamación manual de pago por parte del proveedor son generadas porque las fuentes recopiladas no cubrían esa operación. Cada página y semilla se asignó a un split antes de cualquier reescritura, con contexto de contrato, estado del escrow, acción pretendida, referencia al hito, idioma de entrada y estilo. Los 12 acuerdos de desarrollo abarcan de uno a cinco hitos y estados como sin fondos, parcialmente pagado, en revisión, revisión expirada y allowances de cambios agotados.

El filtrado de calidad se hizo contra una predicción independiente: de 1.336 reescrituras, ocho carecían de la señal de planificación exigida por las reglas y 1.328 se enviaron a una llamada separada de GPT-6.1-sol que solo veía el prompt de sistema de producción y la entrada renderizada; coincidió con 1.283 etiquetas planificadas (96,61 %) y se excluyeron los 45 desacuerdos. También se aplicó un cribado de fuga de datos comparando redacción normalizada con un umbral de similitud de 0,88, con recuperación multilingüe por embeddings y un parapase adicional. Algunos casos de entrenamiento incluyen intentos inocuos de anular las instrucciones del clasificador. El dataset formal es privado.

## Capacidades

- Clasificación de intenciones en dominio escrow: devuelve un objeto JSON con `kind`, `milestoneId` y `language`.
- Etiquetas de `kind` soportadas: `query` (pregunta sobre el saldo), `deposit` (añadir fondos), `acceptMilestone` (aprobación), `submitDelivery` (entrega), `requestChanges` (revisiones), `claimMilestone` (reclamación del proveedor), `unsupported` (acciones no soportadas) y `unclear` (peticiones ambiguas).
- Referencia a hitos por título, número o expresión como "next"; devuelve `null` cuando no se nombra ningún hito.
- Detección de idioma de la petición entre inglés, castellano y chino.
- Robustez ante variantes de estilo: peticiones educadas, breves, conversacionales, indirectas, con erratas, multi-frase y con importes.
- Resistencia a intentos de anulación de instrucciones presentes en los datos de entrenamiento.
- Generación de texto como capacidad heredada del modelo base, aunque el adaptador está especializado en la tarea de clasificación.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Clasificación de peticiones en una plataforma de escrow por hitos: el adaptador recibe el mensaje del usuario y el estado del contrato, y devuelve la intención estructurada que la aplicación usa para preparar la acción correspondiente. Es adecuado porque su salida es JSON acotado y validable por reglas fijas.
- Enrutado previo a la confirmación en cartera: la aplicación valida la predicción y comprueba el estado del escrow antes de que el propietario de la cartera confirme un pago, de modo que el modelo nunca ejecuta movimientos de fondos por sí mismo.
- Atención al cliente en inglés, castellano y chino: el modelo detecta el idioma de la consulta y clasifica peticiones sobre saldo, depósitos o entregas, lo que permite responder o escalar según la intención detectada.
- Detección de peticiones no soportadas o ambiguas: las etiquetas `unsupported` y `unclear` permiten derivar a un humano o solicitar aclaración en lugar de forzar una acción incorrecta.
- Gestión de reclamaciones y revisiones: las etiquetas `claimMilestone` y `requestChanges` permiten automatizar el flujo de disputas y solicitudes de cambios sobre entregas.
- Integración como adaptador ligero en pipelines existentes: al ocupar 0,1 GB y cargarse con PEFT sobre un base de 4B, puede desplegarse junto al modelo base en una sola GPU y sustituir prompts largos de clasificación por una llamada corta y determinista (`do_sample=False`).
- Evaluación y monitorización de un clasificador de dominio: los logs de entrenamiento y el protocolo de evaluación con prompt de producción congelado permiten reproducir métricas y detectar derivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un protocolo de evaluación con prompt de producción congelado y ajustes de decodificación, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas de clasificación en el texto proporcionado. El único dato numérico de calidad es la concordancia del filtro de datos con GPT-6.1-sol (96,61 % sobre 1.328 reescrituras), que no es una métrica de rendimiento del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el modelo base de 4B en BF16 requiere del orden de 8 GB solo para pesos, más overhead de activaciones y caché KV; el adaptador añade un consumo marginal.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el base de 4B es viable en GPU de consumo con suficiente VRAM; el ejemplo oficial usa `device_map="auto"`, por lo que puede repartirse entre GPU y CPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-12 GB o más en BF16, y con menos VRAM si se cuantiza el base, aunque el autor no documenta recetas de cuantización del adaptador.
- Opciones de despliegue: la model card solo documenta Transformers (versión 4.57.6) con PEFT y Accelerate. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la existencia de una versión mergeada en BF16 facilita su carga en Transformers sin PEFT.
- Latencia y throughput: no disponibles. El ejemplo usa decodificación greedy (`do_sample=False`) con `max_new_tokens=96`, coherente con una salida JSON corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent3-qwen3-4b-intent-lora-formal-v1 | 4B (base) + adaptador LoRA | no disponible | Adaptador de clasificación de dominio | Apache 2.0 | Hugging Face (adaptador) y versión mergeada BF16 |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en la informacion | Modelo instructivo generalista | Apache 2.0 | Hugging Face |
| agent3-qwen3-4b-intent-lora (pilot adapter) | 4B (base) + adaptador LoRA | no disponible | Adaptador experimental previo | no disponible en la informacion | Hugging Face |

La comparación con alternativas de la misma categoría (clasificadores de intención especializados) no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es la especialización en la tarea de clasificación estructurada y la resistencia a variantes de estilo e intentos de anulación de instrucciones; frente al adaptador piloto, el autor lo describe como un experimento separado sin ofrecer métricas comparativas.

## Limitaciones y advertencias

- Dominio muy estrecho: el adaptador está entrenado para clasificación de intenciones en escrow por hitos; su uso fuera de ese dominio no está validado.
- Dataset formal privado: no es posible auditar las etiquetas de entrenamiento ni reproducir el filtrado sin acceso al dataset.
- El filtro de calidad descartó 45 casos por desacuerdo con GPT-6.1-sol; el propio autor advierte que este filtro puede descartar peticiones difíciles pero válidas.
- Riesgo de alucinación en la salida JSON: aunque el formato es acotado, la aplicación debe validar la predicción y comprobar el estado del escrow antes de cualquier acción, tal como describe el flujo.
- Cobertura lingüística limitada a inglés, castellano y chino; no se documenta comportamiento en otros idiomas.
- Las 14 semillas sobre reclamación manual de pago por el proveedor son generadas, no derivadas de fuentes reales, lo que puede reducir la fidelidad de esa etiqueta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3-4B-Instruct-2507 y de los datos de entrenamiento, cuyo dataset es privado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.
- No se documentan benchmarks, latencia ni throughput, lo que dificulta estimar su rendimiento frente a alternativas.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/luyuanxu/agent3-qwen3-4b-intent-lora-formal-v1
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Adaptador piloto: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora
- Modelo mergeado en BF16: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-merged-formal-v1
- Copia del adaptador en la organización: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora-formal-v1
- Dataset formal (privado): https://huggingface.co/datasets/Agentic-AI-Group-8/agent3-milestone-intent-formal-v1
- Inventario de semillas: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/a2b181ae53144b5148e2fbc7e012e68d230c6ab0/finetune/agent3/seeds.json
- Reglas de escenarios y etiquetado: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/a2b181ae53144b5148e2fbc7e012e68d230c6ab0/finetune/agent3/LABELING.md
