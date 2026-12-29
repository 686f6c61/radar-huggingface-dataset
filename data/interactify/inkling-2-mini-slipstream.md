# Interactify/Inkling-2-Mini-Slipstream

## Resumen

Inkling-2-Mini-Slipstream es un reempaquetado de pesos del modelo base thinkingmachines/Inkling-2-Mini (26.400 millones de parametros totales, 3.400 millones activos) realizado por Interactify para su motor de inferencia Slipstream. No es un ajuste fino ni un modelo nuevo: son los mismos pesos del modelo base, transformados en ficheros `weights.vbin` e `index.json` que se cargan directamente en Slipstream sin reempaquetado en tiempo de ejecucion.

El modelo es un transformer MoE con bucle recurrente de tres pasadas (48 visitas) y una arquitectura de expertos mixtos que combina cuantizacion NVFP4 en las capas L0-L19, MXFP8 en L20-L23 y capas densas en BF16. Incluye un borrador MTP nativo de bloques de 8 tokens para decodificacion especulativa.

La relevancia de esta publicacion es operativa: reduce el peso total a 19,67 GB, incluyendo el borrador MTP y los metadatos, lo que permite ejecutar el modelo en una unica NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada). Segun los datos medidos por el autor, alcanza 64,4 tok/s en generacion de codigo con MTP activo y 33,7 tok/s en modo serie, con una ventana de contexto de 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente de 3 pasadas (48 visitas), capas L0-L19 NVFP4 expertos, L20-L23 MXFP8 expertos, densas BF16 |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (expertos L0-L19), MXFP8 (expertos L20-L23), BF16 (capas densas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.vbin` + `index.json` (formato propietario del motor Slipstream; no safetensors) |
| Borrador MTP | Bloque nativo de 8 tokens |
| Huella total | 19,67 GB (incluye borrador MTP, tokenizer y config) |
| Despliegue soportado | TP1 en 1 x NVIDIA DGX Spark (GB10, sm_121a, 128 GB memoria unificada) |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo MoE con bucle recurrente (looped transformer): aplica tres pasadas sobre un bloque recurrente, lo que da lugar a 48 visitas en total. El reparto de cuantizacion es heterogeneo: las capas L0-L19 usan expertos en NVFP4, las capas L20-L23 en MXFP8 y las capas densas en BF16. Esta combinacion es precisamente la que se afirma "lossless" frente al modelo base original de Thinking Machines.

No se dispone de informacion en la documentacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. Tampoco se documentan innovaciones adicionales de entrenamiento. El unico dato adicional sobre el pipeline es que el modelo se distribuye como snapshot separado (`inkling2_mini_orig`) con tokenizer, chat template y config, y que el fichero `config.json` raiz solo sirve para el seguimiento de descargas de Hugging Face.

## Capacidades

- Generacion de texto autoregresiva, con el pipeline `text-generation`.
- Razonamiento y generacion de codigo, segun indica el propio autor en las mediciones de rendimiento ("decode on 1x DGX Spark ... on code").
- Decodificacion especulativa mediante borrador MTP nativo de 8 tokens, con paridad greedy bit a bit frente a la referencia PyTorch.
- Ventana de contexto larga de 131.072 tokens, adecuada para tareas con documentos extensos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible; no se listan idiomas.
- Modo de razonamiento explicito o capacidades de vision/audio: no disponible.

## Casos de uso

- Generacion de codigo en local: el modelo se ejecuta en una unica DGX Spark con 19,67 GB de huella y 64,4 tok/s en codigo, lo que permite usarlo como asistente de autocompletado y generacion de funciones sin depender de una API externa.
- Procesamiento de repositorios completos: con 131.072 tokens de contexto se pueden cargar ficheros y trazas de error extensas para revisiones de codigo o analisis de fallos en una sola pasada.
- Asistentes conversacionales de contexto largo: la ventana de 131.072 tokens permite mantener historiales prolongados sin truncar, util en soporte tecnico interno o tutoria con documentos adjuntos.
- Despliegue multiusuario en un router local: el repositorio documenta un router multi-modelo (`server/router-ctl.sh`) que expone un endpoint unico compatible con OpenAI y Anthropic en el puerto 8080, con carga de modelos bajo demanda; el modelo cabe holgadamente en la memoria unificada de 128 GB junto con otros modelos.
- Experimentacion con decodificacion especulativa: el borrador MTP de 8 tokens incluido permite medir el efecto de la especulacion sobre el rendimiento y estudiar variantes de arbol de propuesta.
- Evaluacion comparativa frente al modelo base: el snapshot `inkling2_mini_orig` conserva tokenizer, plantilla de chat y configuracion, lo que facilita validar que las salidas coinciden con la implementacion PyTorch de referencia.
- Inferencia de baja latencia en entornos embebidos o de borde: el modo serie (33,7 tok/s) ofrece una alternativa sin especulacion cuando se requiere determinismo estricto y menor uso de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada por el autor es de rendimiento y fidelidad de inferencia en hardware NVIDIA DGX Spark:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion en 1x DGX Spark (TP1) | 64,4 tok/s | Codigo, MTP nativo de 8 tokens (3,18 aceptados / 4,18 tok/ronda), greedy identico bit a bit |
| Decodificacion en modo serie | 33,7 tok/s | Sin decodificacion especulativa |
| Paridad de tokens greedy | 16/16 exactos | Frente a referencia PyTorch |
| Orden top-5 de logits | 5/5 | Frente a referencia PyTorch |
| Paridad del borrador MTP | 21/21 exactos | Frente a referencia PyTorch |
| Huella total | 19,67 GB | Incluye borrador MTP, tokenizer y config |
| Contexto | 131.072 tokens | - |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 19,67 GB para pesos, borrador MTP y metadatos; el uso real en ejecucion es superior y debe considerarse en el presupuesto de memoria.
- Hardware previsto: 1 x NVIDIA DGX Spark (GB10, arquitectura sm_121a, 128 GB de memoria unificada). Es el unico perfil soportado segun el autor (TP1).
- GPU consumer: no disponible. El motor Slipstream es CUDA/C++ y los pesos estan en NVFP4/MXFP8, por lo que no se indica compatibilidad con tarjetas GeForce de consumo; la compilacion de referencia es sm_121a.
- Opciones de despliegue: exclusivamente el motor Slipstream del autor (`server/slipstream.py`), con perfiles de servicio (`--profile balanced`) y un router multi-modelo con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI; los pesos no estan en safetensors ni GGUF.
- Latencia y throughput: 64,4 tok/s con MTP y 33,7 tok/s en serie en DGX Spark TP1; no se publican cifras de latencia por peticion ni de prefill.
- Carga de modelos: el repositorio ocupa 19,7 GB en disco; la descarga se hace con `hf download` o con el CLI de Slipstream.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Inkling-2-Mini-Slipstream | 26,4B | 3,4B | 131.072 | Apache 2.0 | Slipstream en 1x DGX Spark (TP1), pesos `weights.vbin` |
| thinkingmachines/Inkling-2-Mini | 26,4B | 3,4B | no disponible en esta ficha | Apache 2.0 | Implementacion PyTorch de referencia del modelo base |
| Otros modelos del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de modelos alternativos equivalen­tes.

## Limitaciones y advertencias

- Los pesos no estan en safetensors ni GGUF: son ficheros propietarios `weights.vbin` + `index.json` que solo funcionan en Slipstream; no son portables a vLLM, llama.cpp, Ollama ni TGI sin reconversion.
- El despliegue esta restringido al perfil TP1 en una unica DGX Spark con sm_121a; no se documenta soporte para otras GPU ni para configuraciones tensor-parallel mayores.
- Los tags del repositorio incluyen `safetensors`, pero la model card afirma explicitamente que los ficheros no son safetensors; el tag es engañoso.
- No se especifican idiomas soportados ni datos sobre sesgos; el modelo base es de terceros y las evaluaciones de calidad publicadas se limitan a paridad greedy y logits frente a PyTorch.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de exactitud (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creo el 2026-12-29, por lo que no existe validacion comunitaria del empaquetado.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero deben revisarse las condiciones que Thinking Machines aplique al modelo base.
- La ficha de Slipstream afirma que el reempaquetado es "lossless"; la evidencia aportada es la paridad greedy (16/16), top-5 de logits (5/5) y del borrador MTP (21/21), sin una evaluacion de perplejidad ni de conjuntos de referencia completos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Interactify/Inkling-2-Mini-Slipstream
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de inferencia Slipstream: https://github.com/Interactify/slipstream
