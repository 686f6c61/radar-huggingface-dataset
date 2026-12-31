# chorem18/SmolLM2-1.7B-thinking-function_calling-V0

## Resumen

SmolLM2-1.7B-thinking-function_calling-V0 es un adaptador LoRA publicado por el usuario chorem18 sobre el modelo base HuggingFaceTB/SmolLM2-1.7B-Instruct, orientado a generacion de texto conversacional con enfasis en el uso de herramientas (function calling) y en un modo de razonamiento intermedio. El repositorio contiene unicamente los pesos del adaptador (0,5 GB), por lo que para ejecutarlo es necesario cargar tambien el modelo base de 1.700 millones de parametros.

El modelo se distribuye como repo de tipo PEFT con libreria `peft`, etiquetado con `lora`, `sft`, `transformers` y `trl`, lo que indica que fue entrenado mediante ajuste supervisado (SFT) empleando la libreria TRL sobre el modelo de Hugging Face. Su relevancia practica es acotada: se trata de un experimento de ajuste fino de un modelo pequeno para tareas de invocacion de funciones, un nicho donde los modelos de 1-2 B pueden ser utiles para despliegues en local o en entornos con recursos limitados.

La model card no aporta informacion tecnica relevante: la mayoria de secciones contienen la plantilla sin rellenar ("More Information Needed"), por lo que datos como licencia, idiomas, datos de entrenamiento o hiperparametros no estan disponibles y se indican como tal a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (base: 1.700 millones; tamano del adaptador no especificado, repo de 0,5 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la del modelo base SmolLM2 es 8.192 tokens) |
| Tipos de cuantizacion | No disponible (compatible con cuantizacion del modelo base: bf16/fp16, int8, GGUF 4/8 bits) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.22.0, transformers, trl |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B-Instruct: un transformer decoder-only de 1.700 millones de parametros con contexto de 8.192 tokens, entrenado por Hugging Face. Sobre esa base se ha aplicado un adaptador LoRA de bajo rango, entrenado con TRL y librerias de SFT, que modifica los pesos de atencion/proyeccion sin alterar el modelo completo. El nombre del repositorio sugiere que el ajuste busca dos competencias: un comportamiento de "pensamiento" (razonamiento intermedio, probablemente con etiquetas think) y la generacion de llamadas a funciones.

No hay informacion publicada sobre el dataset de entrenamiento, el numero de tokens vistos durante el SFT, la mezcla de datos, el rango de LoRA, la tasa de aprendizaje ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales. El unico dato concreto de entrenamiento es la version de PEFT usada (0.22.0) y el registro en los metadatos de `lora` y `sft`.

## Capacidades

- Generacion de texto conversacional multi-turno heredada del modelo base.
- Invocacion de funciones (function calling): el adaptador se ha entrenado especificamente para esta tarea segun el nombre del repositorio y la etiqueta de pipeline.
- Modo de razonamiento intermedio: el nombre incluye "thinking", lo que sugiere salida con etiquetas think antes de la herramienta; no documentado en la model card.
- Capacidad de agentes simple: al soportar function calling, puede encadenar llamadas en un bucle de agente, aunque el contexto de 8K limita el numero de pasos.
- Multilingue: no disponible en la informacion proporcionada; el modelo base SmolLM2 se entreno principalmente en ingles con algo de otros idiomas, pero no se especifica para este adaptador.
- Codigo y matematicas: capacidades generales del modelo base, no evaluadas para este adaptador.

## Casos de uso

- Asistentes conversacionales locales con acceso a herramientas: el adaptador puede emitir llamadas a APIs en formato de funcion, permitiendo integrar un bot ligero en un portatil con una sola GPU de consumo.
- Enrutamiento de peticiones tipo chatbot: usar la salida del function calling para decidir si el usuario pide una accion (buscar, reservar, calcular) o una respuesta directa, en entornos de bajo presupuesto computacional.
- Prototipado de agentes en investigacion: por su tamano de 1,7 B, permite experimentar con LoRA adicionales y estudiar el comportamiento de function calling en modelos pequenos.
- Herramientas de calculo via API: el modelo dirige operaciones a una funcion de calculo externa, util en tutores o notebooks interactivos.
- Asistentes en entornos con restricciones de memoria: modelos de 1,7 B cuantizados a int4 caben en 1-2 GB de VRAM, utiles en Raspberry Pi o mini-PCs para tareas de invocacion simple.
- Evaluacion de tecnicas de ajuste fino: sirve como caso de estudio para medir cuanto puede mejorarse el function calling de un modelo pequeno solo con LoRA SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos incluyen cifras de MMLU, HumanEval, GSM8K, BFCL (Berkeley Function Calling Leaderboard) ni evaluacion especifica de funcionamiento con etiquetas think. El modelo base SmolLM2-1.7B-Instruct si tiene benchmarks publicados por Hugging Face, pero esta ficha no los reproduce por no estar en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia con el modelo base en bf16: aproximadamente 3,4 GB de pesos mas activaciones (4-6 GB en total). Con el adaptador sumado, el coste adicional es marginal (< 0,5 GB).
- Con cuantizacion int8: ~1,8 GB de pesos; int4/GGUF Q4_K_M: ~1,1 GB. Esa es la opcion recomendada para hardware modesto.
- GPUs recomendadas: RTX 3060/4060 (8 GB) o superiores ejecutan el modelo completo en bf16; RTX 4090 / A100 / H100 lo sobrealimentan y permiten mayor batch. En iGPU o CPU, la cuantizacion a 4 bits permite inferencia por debajo de 8 GB de RAM.
- Cabe en GPU de consumo: si, desde una RTX 3050 8 GB o incluso GPUs de 4-6 GB con int4.
- Opciones de despliegue: `transformers` + PEFT (cargando el adaptador con `PeftModel.from_pretrained`), vLLM (soportando LoRA o fusionando adaptador), llama.cpp/Ollama si se fusionan pesos y se convierten a GGUF, TGI en caso de convertir el adaptador.
- Latencia y throughput estimados: no publicados. Orden de magnitud esperado para 1,7 B en bf16 sobre A100: cientos de tokens/s por request; en RTX 4090 decenas de tokens/s por request; en CPU con int4 varios tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Function calling | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct (base) | 1,7 B | 8.192 | Apache 2.0 en el modelo base | Limitado | HF: HuggingFaceTB/SmolLM2-1.7B-Instruct |
| chorem18/SmolLM2-1.7B-thinking-function_calling-V0 | 1,7 B + LoRA | No disponible en la ficha | No disponible | Especializado (segun nombre) | HF: chorem18/... (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | Apache 2.0 | Si, bien soportado | HF: Qwen/Qwen2.5-1.5B-Instruct |
| Llama 3.2 1B Instruct | 1,2 B | 128.000 | Licencia comunitaria Llama 3.2 | Si | HF: meta-llama/Llama-3.2-1B-Instruct |

La ficha no incluye datos de rendimiento para comparar numéricamente. En terminos de disponibilidad, el modelo de chorem18 carece de licencia declarada y de soporte comunitario (0 descargas, 0 likes), lo que lo hace menos indicado para produccion que los modelos comparables con licencia y benchmarking publico.

## Limitaciones y advertencias

- Model card vacia: no documenta datos de entrenamiento, licencia ni uso previsto, lo que impide asumir derechos de uso comercial.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; consultar con el autor y con la licencia del modelo base (Apache 2.0) antes de desplegar.
- Riesgo de alucinacion: al ser un modelo de 1,7 B, la tendencia a inventar nombres de funciones, parametros o argumentos es alta en function calling.
- Etiquetas think: el modo de razonamiento no esta especificado en la ficha; en modelos pequenos es especialmente sensible a la longitud de la cadena de razonamiento y puede degradar la salida JSON de la llamada.
- Sin evaluacion: no hay benchmarks de BFCL ni de robustez de function calling, por lo que no se puede garantizar tasas de exito en produccion.
- Contexto limitado (8K heredados del base): no adecuado para conversaciones o documentos largos.
- Idiomas: no documentados; probablemente comportamiento aceptable solo en ingles con deriva en castellano.
- Repositorio de un solo autor, 0 descargas y 0 likes: sin mantenimiento ni soporte, riesgo de abandono.
- Solo adaptador: hay que gestionar la carga conjunta con el modelo base, anadiendo una dependencia extra en el pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/chorem18/SmolLM2-1.7B-thinking-function_calling-V0
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- TRL (entrenamiento SFT): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Calculadora de impacto de carbono citada en la model card: https://mlco2.github.io/impact
- Articulo de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
