# Larrymoonas/Dolphin3.0-Llama3.2-3B

## Resumen

Dolphin3.0-Llama3.2-3B es un ajuste fino de instrucciones (SFT) sobre `meta-llama/Llama-3.2-3B`, dentro de la colección Dolphin 3.0 de Cognitive Computations (Eric Hartford, Ben Gitter y BlouseJury). El modelo sigue la filosofía Dolphin: un asistente generalista y "steerable", sin una capa de alineación rígida impuesta por el proveedor, de modo que el propietario del sistema define el prompt de sistema, las reglas y el tono de las respuestas. Esta réplica concreta, publicada por el usuario Larrymoonas, se distribuye en formato safetensors con 3.212.755.968 parámetros (unos 6,4 GB de repositorio).

El objetivo del modelo es cubrir en un único checkpoint de 3B tareas de código, matemáticas, function calling y uso agéntico, además de conversación general. Frente a las APIs cerradas, Dolphin no cambia silenciosamente el prompt de sistema ni retira versiones, y el usuario conserva el control del despliegue y de los datos. Su relevancia práctica radica en que cabe en GPUs de consumo y se sirve con Ollama, LM Studio, Transformers, vLLM, SGLang o TGI.

La model card no publica evaluaciones ni número de tokens de entrenamiento; la información disponible se limita a la lista de datasets de ajuste fino y a las plantillas de chat (ChatML).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (derivado de Llama 3.2 3B; detalles internos no disponibles en la model card) |
| Parametros totales | 3.212.755.968 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en el repositorio (solo safetensors; conversiones a GGUF/AWQ/INT4 no publicadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 (`license: llama3.2`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es la de `meta-llama/Llama-3.2-3B`, un transformer denso de 3.212.755.968 parámetros. El modelo es el resultado de un ajuste fino supervisado (SFT) sobre ese backbone, no de un preentrenamiento propio ni de un proceso de RLHF/DPO documentado. La model card no indica el número de tokens de entrenamiento, la composición porcentual del dataset ni la hiperparametrización utilizada.

Los datasets usados para el SFT son `OpenCoder-LLM/opc-sft-stage1` y `opc-sft-stage2`, `microsoft/orca-agentinstruct-1M-v1`, `microsoft/orca-math-word-problems-200k`, `NousResearch/hermes-function-calling-v1`, `AI-MO/NuminaMath-CoT`, `AI-MO/NuminaMath-TIR`, `allenai/tulu-3-sft-mixture`, `cognitivecomputations/dolphin-coder`, `HuggingFaceTB/smoltalk`, `cognitivecomputations/samantha-data`, `m-a-p/CodeFeedback-Filtered-Instruction` y `m-a-p/Code-Feedback`. La plantilla de chat es ChatML, con el formato `<|im_start|>` / `<|im_end|>`, y el prompt de sistema es el mecanismo documentado para controlar el tono y las reglas. El entrenamiento se apoyó en hardware de Crusoe Cloud (16x L40s) y en instancias 8x H100 de Akash y 16x H100 de Lazarus; la vuelta de anotación y filtrado de datos utilizó servicios de inferencia de Cerebras y Deepseek-V3, y un modelo de recompensa de RLHFlow para filtrar. No se mencionan innovaciones de decodificación especulativa, atención lineal ni modos de razonamiento explícitos.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y control mediante prompt de sistema.
- Generación y edición de código, con datasets dedicados de OpenCoder y CodeFeedback.
- Matemáticas, tanto con solución paso a paso (NuminaMath-CoT) como con final answer y traza de razonamiento (NuminaMath-TIR).
- Function calling y tool calling, con `hermes-function-calling-v1` como fuente del ajuste.
- Uso agéntico básico y multi-step, con orca-agentinstruct como dataset de entrenamiento; la cardinalidad de pasos no está especificada.
- Conversación general e instrucciones de dominio abierto (SmolTalk, Samantha Data).
- Inglés como único idioma declarado; no se documenta soporte multilingüe.
- No se documentan visión, audio, modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Asistente de código local en el IDE: el modelo puede completar y explicar funciones con prompts de sistema restringidos a un lenguaje concreto, útil en entornos donde el código no debe salir de la estación de trabajo.
- Enrutador y function calling en automatización: con `hermes-function-calling-v1` en el SFT, puede emitir llamadas estructuradas a APIs internas (buscar en CRM, crear tareas) en pipelines de automatización con reglas propias en el prompt de sistema.
- Tutor de matemáticas paso a paso: los datos de NuminaMath-CoT permiten generar resoluciones detalladas que se validan con un comprobador simbólico externo antes de mostrarlas al estudiante.
- Generación de ejercicios y variantes: para plataformas educativas que necesitan problemas derivados de un temario, con validación posterior por filtros y pruebas automáticas.
- Agente acotado de back office: en flujos de varias etapas (extracción de datos, consulta a herramientas, resumen), el modelo cabe en una GPU de consumo y evita costes por token de APIs cerradas.
- Asistente con prompt de sistema personalizado: para sectores regulados que necesitan elegir el tono y las reglas de forma explícita y auditable, sin dependencia de cambios de alineación del proveedor.
- Copiloto en pipelines de integración: la variante de código y function calling permite generar y revisar borradores de scripts y pruebas unitarias en un entorno CI con revisión humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La sección `Evals` de la model card figura como `TBD`.

## Requisitos de hardware

- VRAM estimada para inferencia en safetensors bf16/fp16: unos 6,4 GB de pesos más overhead de contexto y KV cache; en la práctica se recomienda disponer de 8 a 10 GB en ese formato.
- Cuantización a 8 bits: en torno a 3,5-4 GB de pesos; a 4 bits, aproximadamente 2-2,5 GB. Estas cuantizaciones no están publicadas en el repositorio y habría que generarlas.
- GPU consumer: cabe en GPUs con 8 GB o más (RTX 3060 Ti/3070/4060 Ti 8 GB, RTX 4070/4080/4090 y superiores) siempre que se cuantice o se use bf16 con 10 GB libres.
- GPU de datacenter: A100 40/80 GB, H100, L40s y similares, con holgura amplia para batching.
- Opciones de despliegue documentadas por el autor: Ollama, LM Studio, Transformers, vLLM, SGLang y TGI.
- Latencia y throughput estimados: no disponibles en la model card ni en los metadatos del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato principal |
|---|---|---|---|---|---|
| Dolphin3.0-Llama3.2-3B (esta ficha) | 3,21 mil millones | no disponible | en | Llama 3.2 | safetensors |
| meta-llama/Llama-3.2-3B (base) | 3,21 mil millones | no disponible en la información de esta ficha | en (y otras según la ficha de Meta) | Llama 3.2 | safetensors |
| Otros Dolphin 3.0 de la colección Cognitive Computations | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

Comparación de rendimiento: no disponible, porque ni esta ficha ni la model card publican evaluaciones que permitan contrastar con los modelos base o con otras variantes Dolphin.

## Limitaciones y advertencias

- El modelo declara únicamente inglés (`en`); no se ha ajustado ni evaluado en castellano, por lo que el rendimiento multilingüe es incierto.
- No hay benchmarks publicados: no se puede acreditar la mejora frente al Llama-3.2-3B base ni frente a otras variantes de la colección Dolphin 3.0.
- Al no estar documentada la ventana de contexto en la model card, no conviene asumir conversaciones largas sin medir el comportamiento real del despliegue.
- La alineación deliberadamente permisiva ("steerable") traslada la responsabilidad del contenido generado al operador; conviene añadir filtros, moderación y revisión humana en usos de cara al público.
- Un modelo de 3B es propenso a alucinaciones en tareas factuales, matemáticas sin verificación externa y código en lenguajes poco representados en los datasets; es necesario validar con pruebas unitarias y herramientas.
- La licencia Llama 3.2 impone condiciones de uso adicionales frente a licencias permisivas como Apache 2.0 o MIT, incluidas obligaciones de atribución y la política de uso aceptable de Meta; conviene revisarla antes de un despliegue comercial.
- El repositorio analizado es una réplica publicada por un usuario (Larrymoonas) con 0 descargas y 0 me gusta en los metadatos, separada de la cuenta oficial de Cognitive Computations, y creado el 2026-12-31. No hay verificación independiente de que los pesos coincidan con el ajuste fino original; para producción debe preferirse el repositorio oficial de la colección Dolphin 3.0.
- No hay información sobre sesgos demográficos, de género o de representación en el dataset empleado.
- No se documentan versiones cuantizadas ni scripts de conversión en el repositorio.

## Enlaces

- Repositorio analizado en Hugging Face: https://huggingface.co/Larrymoonas/Dolphin3.0-Llama3.2-3B
- Colección Dolphin 3.0 (Cognitive Computations): https://huggingface.co/collections/cognitivecomputations/dolphin-30-677ab47f73d7ff66743979a3
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Artículo de Eric Hartford sobre modelos sin censura: https://erichartford.com/uncensored-models
- Discord de Cognitive Computations: https://discord.gg/tCMkMDDHwm
- Datasets citados en la model card: https://huggingface.co/OpenCoder-LLM, https://huggingface.co/microsoft, https://huggingface.co/NousResearch, https://huggingface.co/AI-MO, https://huggingface.co/allenai, https://huggingface.co/HuggingFaceTB, https://huggingface.co/m-a-p, https://huggingface.co/RLHFlow, https://huggingface.co/ehartford, https://huggingface.co/bigstorm, https://huggingface.co/BlouseJury, https://huggingface.co/cognitivecomputations
- Patrocinadores mencionados: https://crusoe.ai/, https://akash.network/, https://www.lazarusai.com/, https://www.cerebras.ai/, https://a16z.com/supporting-the-open-source-ai-community/
