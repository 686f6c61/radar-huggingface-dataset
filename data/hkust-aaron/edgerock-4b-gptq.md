# hkust-aaron/EdgeRock-4B-GPTQ

## Resumen

EdgeRock-4B-GPTQ es la version cuantizada a 4 bits del modelo EdgeRock-4B de Rock Matrix, un transformer de 4.578 millones de parametros disenado especificamente para inferencia en dispositivos edge con memoria constante. La innovacion central del modelo reside en su mecanica de memoria: combina estado recurrente, atencion de ventana deslizante y Rock Memory Anchors (RMA) para mantener un historial persistente de capacidad fija independientemente de la longitud del contexto generado.

Este paquete de despliegue, publicado por hkust-aaron, aplica cuantizacion GPTQ W4A16 (pesos INT4, activaciones BF16) sobre las 256 matrices lineales principales del backbone y las RMA, reduciendo el checkpoint a 3.4 GB e incluyendo un runtime Triton empaquetado que decodifica los pesos por tiles sin expandir el modelo completo a BF16 en memoria.

Es relevante porque aborda dos cuellos de botella simultaneos en despliegues de razonamiento de larga duracion: el crecimiento del KV cache con el contexto y el coste de memoria de los pesos. El modelo esta disponible en ingles y chino, con licencia propietaria EdgeRock Model License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con estado recurrente, atencion de ventana deslizante y Rock Memory Anchors (RMA) |
| Parametros totales | 4.578.061.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana local de 1.024 tokens; 1.024 anclas por grupo KV; limites de commit de 256 tokens; historial persistente de capacidad fija |
| Tipos de cuantizacion | GPTQ W4A16 (INT4 pesos / BF16 activaciones), group size 128, escalas FP32, zero point simetrico de 8 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | EdgeRock Model License 1.0 (pesos); Apache-2.0 (codigo) |
| Formato de pesos | safetensors con layout GPTQ v1 (qweight / qzeros / scales / g_idx), empaquetado INT4 |

## Arquitectura y entrenamiento

EdgeRock-4B se construye sobre un transformer hibrido que sustituye el KV cache de crecimiento lineal por un mecanismo de memoria persistente de tamano fijo. La arquitectura mantiene tres componentes: un estado recurrente que comprime el historial, una atencion local de ventana deslizante de 1.024 tokens para el contexto inmediato, y las Rock Memory Anchors (RMA), que retienen informacion distante seleccionada mediante redes de admision con 1.024 anclas por grupo KV. Los limites de commit de 256 tokens determinan cuando el estado recurrente se actualiza con el contenido reciente.

La cuantizacion aplicada en este paquete es GPTQ secuencial basado en Hessiano con damping del 1% y block size de 128, calibrado sobre 128 secuencias de 512 tokens del split de entrenamiento de WikiText-2. Se cuantizaron 256 matrices lineales grandes del backbone y las RMA. Permanecen en precision original (BF16) el embedding y la cabeza de salida, las redes de admision, las compuertas recurrentes pequenas y los parametros de normalizacion. El paquete incluye un runtime Triton que decodifica cada tile INT4 a BF16 durante la multiplicacion matricial, con acumulacion FP32, evitando materializar el checkpoint completo en memoria.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento de multiples pasos con memoria de largo alcance: el estado persistente de capacidad fija permite mantener informacion de turnos anteriores sin crecimiento del uso de memoria.
- Generacion de larga duracion: el modelo puede generar hasta 2.048 tokens nuevos por defecto en los ejemplos de la model card manteniendo memoria constante.
- Capacidades matematicas basicas y aritmetica (el ejemplo de la model card resuelve `17 * 23`).
- Soporte bilingue ingles-chino.
- Capacidad visual: la model card indica que el frontend visual original permanece en el proyecto fuente, aunque esta version solo acepta entrada de texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-step explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales de larga duracion en dispositivos edge: el modelo mantiene un historial persistente de capacidad fija, por lo que una conversacion de miles de turnos no incrementa el consumo de memoria del estado recurrente, a diferencia de un transformer con KV cache convencional.
- Razonamiento sobre documentos extensos con memoria acotada: las RMA permiten retener fragmentos distantes seleccionados (hasta 1.024 anclas por grupo KV) mientras la ventana local de 1.024 tokens procesa el contexto inmediato, adecuado para resumen iterativo o QA sobre corpus largos en hardware limitado.
- Despliegue en GPUs de consumo: con 3.4 GB de pesos INT4, el modelo cabe en GPUs consumer de 8 GB o mas, lo que permite ejecutar razonamiento de contexto largo en estaciones de trabajo sin aceleradores de datacenter.
- Agentes autonomos con sesiones prolongadas: la memoria de capacidad fija evita el crecimiento progresivo de VRAM en bucles de agente de muchos pasos, simplificando el dimensionamiento del servidor.
- Procesamiento de flujos de texto continuos (logs, transcripciones, telemetria): el estado recurrente con limites de commit de 256 tokens permite actualizar el contexto de forma incremental sin recompilar todo el historial.
- Aplicaciones bilingues ingles-chino en el borde: atencion al cliente o asistencia documental para mercados angloparlantes y sinofonos en dispositivos con recursos restringidos.
- Investigacion en arquitecturas de memoria eficiente: el paquete incluye scripts de conversion (`quantize.py`), calibracion reproducible y validacion, util para reproducir y extender el enfoque RMA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del paquete cuantizado en la informacion disponible. La model card indica explicitamente que "this quantized package has not been evaluated on the complete benchmark suite" y remite al informe tecnico del modelo original para los resultados de referencia.

Los unicos datos de validacion disponibles son de conversion y runtime:

| Verificacion | Resultado |
|---|---|
| Comprobaciones funcionales de generacion | 3/3 |
| Tensores sin cuantizar identicos al origen | 290 |
| Recarga en proceso nuevo, diferencia maxima de logits de prueba | 0 |
| Error relativo maximo del kernel lineal en conversion | 0,004673 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.4 GB para los pesos empaquetados INT4, mas overhead de activaciones BF16, estado recurrente y anclas RMA. El runtime no expande el checkpoint a BF16 persistente.
- GPU recomendadas: el runtime esta verificado en NVIDIA Hopper (H100); por el tamano, deberia funcionar en GPUs Ampere y Ada (A100, RTX 3090, RTX 4090) con suficiente VRAM.
- GPU de consumo: si, cabe en GPUs con 8 GB o mas de VRAM (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.), siempre que el runtime Triton sea compatible.
- Opciones de despliegue: el paquete incluye un loader propio (`packed_int4.load_int4`) y un runtime Triton especifico. La model card advierte que la carga con motores AWQ/GPTQ genericos (vLLM, TGI, llama.cpp, Ollama) no ha sido validada.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Sistema operativo verificado: Linux.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo original ni del cuantizado en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible. Se ofrece una comparacion estructural con alternativas de tamano y proposito similares:

| Modelo | Parametros | Contexto | Memoria en generacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeRock-4B-GPTQ | 4.578 M | Ventana local 1.024 + historial fijo | Constante (estado recurrente + RMA) | EdgeRock Model License 1.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens | KV cache lineal con el contexto | Apache-2.0 | Hugging Face, vLLM, Ollama |
| Llama-3.2-3B-Instruct | 3.210 M | 131.072 tokens | KV cache lineal con el contexto | Llama 3.2 Community License | Hugging Face, vLLM, Ollama |
| Phi-3.5-mini-instruct | 3.820 M | 131.072 tokens | KV cache lineal con el contexto | MIT | Hugging Face, vLLM, Ollama |

La diferencia clave de EdgeRock frente a estas alternativas es la memoria constante en generacion larga, a costa de un ecosistema de despliegue mucho mas restringido (runtime propio, sin soporte validado en motores estandar) y una licencia propietaria.

## Limitaciones y advertencias

- El paquete cuantizado no ha sido evaluado en la suite completa de benchmarks; el rendimiento real frente al modelo original en tareas de razonamiento no esta cuantificado.
- La carga con motores GPTQ/AWQ genericos (vLLM, TGI, llama.cpp, Ollama) no ha sido validada; solo se garantiza el runtime Triton incluido en Linux sobre GPU NVIDIA Hopper.
- Solo entrada de texto: el frontend visual del proyecto original no esta incluido en este paquete.
- Cobertura linguistica limitada a ingles y chino; no se ha verificado el rendimiento en castellano ni en otros idiomas.
- La ventana de atencion local es de solo 1.024 tokens; el acceso a informacion distante depende de la seleccion de las RMA y puede perder detalles no anclados.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia propietaria EdgeRock Model License 1.0 para los pesos: es necesario revisar los terminos antes de cualquier uso comercial. El codigo se distribuye bajo Apache-2.0.
- Requiere `trust_remote_code=True` y carga codigo personalizado del repositorio, lo que implica revisar el codigo antes de ejecutarlo en produccion.
- La cuantizacion se calibro unicamente con WikiText-2 (128 secuencias de 512 tokens), lo que puede no representar dominios especializados como codigo o matematicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hkust-aaron/EdgeRock-4B-GPTQ
- Modelo original: https://huggingface.co/rockmatrix-ai/EdgeRock
- Coleccion de modelos EdgeRock: https://huggingface.co/collections/hkust-aaron/edgerock-models-and-quantized-releases-6ad672506320a5546779b18c
- Repositorio GitHub: https://github.com/rockmatrix-ai/EdgeRock
- Directorio de modelos en GitHub: https://github.com/rockmatrix-ai/EdgeRock#model-directory
- Informe tecnico: https://github.com/rockmatrix-ai/EdgeRock/blob/main/docs/report/EdgeRock_Technical_Report.pdf
- Articulo arXiv: https://arxiv.org/abs/2610.10118
- Whitepaper Rock Matrix (ingles): https://rockmatrix.ai/documents/rock-matrix-whitepaper-en.pdf
- Whitepaper Rock Matrix (chino): https://rockmatrix.ai/documents/rock-matrix-whitepaper-zh.pdf
- Copias del whitepaper en GitHub: https://github.com/rockmatrix-ai/EdgeRock/tree/main/docs/whitepaper
