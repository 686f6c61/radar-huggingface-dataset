# IteraCompute/IteraCoder-4B-Adaptive

## Resumen

IteraCoder-4B-Adaptive es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B desarrollado por IteraCompute, orientado a tareas de ingenieria de software (SWE), generacion de codigo y uso estructurado de herramientas (tool calling). El modelo parte de la arquitectura multimodal de Qwen3.5-4B, que combina un backbone de lenguaje con un encoder visual de 27 bloques y una cabeza de decodificacion especulativa Multi-Token Prediction (MTP), y anade un post-entrenamiento en dos fases (LoRA SFT seguido de ORPO) sobre un dataset propio de ventanas de agente y pares contrastivos.

La propuesta central del modelo es el "razonamiento adaptativo": bajo la plantilla de chat por defecto de Qwen3.5 con thinking activado, el modelo cierra las etiquetas think de forma inmediata en invocaciones de herramientas de un solo paso, mientras mantiene razonamiento estructurado en tareas de depuracion SWE y problemas algoritmicos. Segun la model card, esto reduce el numero medio de tokens de razonamiento en un 15,6 % (y un 32,6 % en tareas "fast") sin degradar la precision en tool calling.

Con 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones), licencia Apache-2.0 y pesos en BF16 de 8,68 GiB, el modelo se posiciona como una opcion ligera para agentes de codigo y automatizacion de pipelines, con variantes cuantizadas NVFP4 y MXFP4 para despliegue en GPUs de consumo y aceleradores Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5 (backbone de lenguaje + Vision Encoder de 27 bloques + cabeza MTP de decodificacion especulativa) |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM; no se especifica el maximo nativo del modelo base) |
| Tipos de cuantizacion | BF16 (referencia), NVFP4 (group_size=16), OCP MXFP4 (group_size=32) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (738 tensores, 8,68 GiB en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B: un backbone de lenguaje transformer con proyecciones lineales, un encoder visual de 27 bloques (297 tensores `model.visual.*`) y una cabeza de decodificacion especulativa Multi-Token Prediction (15 tensores `mtp.*`). El ajuste fino se aplico exclusivamente sobre las 200 proyecciones del backbone de lenguaje mediante LoRA con r=32 y alpha=64, fusionando los deltas directamente sobre los shards de safetensors en lugar de usar el flujo estandar `merge_and_unload().save_pretrained()`, que segun el autor elimina silenciosamente los pesos de `mtp.*` no instanciados. De este modo se preservan de forma bit-exacta los tensores de vision y de decodificacion especulativa.

El post-entrenamiento consta de dos etapas: un SFT con LoRA sobre 1199 ventanas de agente y una fase posterior de ORPO monolitico con 505 pares contrastivos orientados a eficiencia de longitud. El dataset, IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, se construyo a partir del commit fijado `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen/Qwen3.5-4B. La innovacion tecnica principal es la disciplina adaptativa de las etiquetas think: el modelo aprende a prescindir del razonamiento extendido en acciones rapidas de un solo paso y a mantenerlo en tareas de multiples restricciones, lo que se traduce en menor latencia y menor coste de tokens.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable mediante la plantilla de chat de Qwen3.5.
- Generacion y depuracion de codigo Python, incluyendo tareas de bug-fixing tipo SWE con ejecucion de tests en subproceso.
- Razonamiento matematico y algoritmico cuantitativo (sistemas y algoritmos).
- Tool calling y function calling con esquema OpenAI, parseable con `qwen3_xml` en vLLM.
- Razonamiento agente multi-paso con presupuesto de razonamiento adaptativo por tipo de tarea.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text), con encoder visual preservado integramente.
- Decodificacion especulativa MTP para acelerar la inferencia.
- Soporte bilingue en ingles y chino.
- Razonamiento adaptativo: cierre temprano de etiquetas think en tareas simples y razonamiento quirurgico en tareas complejas.

## Casos de uso

- Agentes de correccion de bugs en repositorios: el modelo puede recibir un fallo, inspeccionar el codigo y proponer un parche ejecutable; su mejora en Pass@1 de tareas SWE (de 8,3 % a 16,7 % segun la model card) lo hace adecuado para pipelines de revision automatizada.
- Automatizacion de tool calling en produccion: con precision del 100 % en tareas estructuradas de invocacion de herramientas, encaja en orquestadores que necesitan llamadas fiables a APIs con esquema OpenAI.
- Asistentes de codigo en IDE: su modo adaptativo reduce los tokens de razonamiento en autocompletado y acciones rapidas, disminuyendo la latencia percibida por el desarrollador.
- Razonamiento algoritmico y matematico: util para resolver problemas de sistemas, estimaciones cuantitativas y explicaciones paso a paso en entornos educativos o de analisis tecnico.
- Procesamiento de documentacion tecnica con imagenes: al conservar el encoder visual, puede responder preguntas sobre diagramas, capturas de pantalla o diagramas de arquitectura junto con texto.
- Despliegue en hardware de consumo: las variantes NVFP4 y MXFP4 permiten ejecutar el modelo en GPUs de 8-12 GB, habilitando prototipos locales de agentes de codigo.
- Servidores compatibles con OpenAI: gracias al soporte de vLLM con `--enable-auto-tool-choice` y `--reasoning-parser qwen3`, se puede integrar como backend en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

Resultados de la evaluacion determinista `IteraCoder-36-Deterministic-Eval-v1` (36 tareas, `do_sample=False`, `max_new_tokens=768`, thinking activado):

| Metrica | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-Adaptive | Cambio |
|---|---:|---:|---:|
| Pass@1 / precision global (36 tareas) | 41,7 % | 52,8 % | +11,1 pp |
| Precision en tool calling estructurado (12 tareas) | 100,0 % | 100,0 % | +0,0 pp |
| Pass@1 en Python ejecutable y bug-fix SWE (12 tareas) | 8,3 % | 16,7 % | +8,3 pp |
| Precision en matematicas de sistemas y algoritmos (12 tareas) | 16,7 % | 41,7 % | +25,0 pp |
| Media de tokens think (todas las tareas) | 347,5 | 293,3 | -15,6 % |
| Media de tokens think (nivel fast) | 262,5 | 176,8 | -32,6 % |
| Media de tokens think (nivel deep SWE/algo) | 401,6 | 367,4 | presupuesto quirurgico |
| Latencia media por peticion | 27,27 s | 24,44 s | 1,12x mas rapido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores corresponden a la evaluacion interna del autor.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 16-24 GB para contexto largo.
- VRAM estimada en NVFP4 o MXFP4: aproximadamente 2,5-3 GB para pesos, con margen para cache KV; la model card apunta a GPUs de 8-12 GB.
- GPUs recomendadas: NVIDIA Blackwell (RTX 50-series, B200) para NVFP4; Hopper/Ampere con Marlin y AMD ROCm para MXFP4; A100/H100 para BF16 en produccion.
- Cabe en GPU de consumo: si, especialmente en las variantes cuantizadas de 4 bits; en BF16 requiere GPUs de 16 GB o mas.
- Opciones de despliegue: vLLM (con `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3`, `--max-model-len 32768`), transformers con `AutoModelForImageTextToText`; no se mencionan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 24,44 s por peticion en la evaluacion del autor (36 tareas, generacion de hasta 768 tokens); no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IteraCoder-4B-Adaptive | ~4,66 B | 32.768 tokens (config. de despliegue) | Apache-2.0 | Fine-tune de Qwen3.5-4B con razonamiento adaptativo, vision y MTP |
| Qwen/Qwen3.5-4B (base) | ~4,66 B | no disponible en la informacion | Apache-2.0 | Modelo base; mismo backbone multimodal y MTP |
| Alternativas de ~4B para codigo | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3.5-4B, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: presente como en cualquier LLM; la mejora en tareas SWE es moderada (Pass@1 de 16,7 %), por lo que los parches generados deben validarse con tests.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; el contexto maximo nativo no se especifica y el valor de 32.768 tokens corresponde a la configuracion de ejemplo, no necesariamente al limite del modelo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los datos de entrenamiento.
- Caveat de produccion: el modelo se distribuye como fine-tune con LoRA fusionado sobre safetensors; los flujos estandar de exportacion con transformers pueden eliminar los tensores `mtp.*`, por lo que se recomienda usar los checkpoints publicados tal cual.
- El modelo tiene muy pocas descargas y likes en el momento de la ficha (1 descarga, 0 likes), lo que limita la validacion independiente de sus resultados.
- Los benchmarks proceden de una evaluacion interna del autor con 36 tareas; no hay resultados en suites estandar que permitan comparacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio del autor: https://iteracompute.com/
