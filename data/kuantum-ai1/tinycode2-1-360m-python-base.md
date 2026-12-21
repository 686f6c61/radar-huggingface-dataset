# Kuantum-ai1/TinyCode2.1-360M-Python-Base

## Resumen

TinyCode2.1-360M-Python-Base es un modelo de generacion de codigo Python de 361,8 millones de parametros desarrollado por Kuantum-ai1. Se trata de un ajuste fino completo (full fine-tune) del modelo Kuantum-ai1/TinyCode2-360M-Python-Base, entrenado sobre 100 millones de tokens de pares de instrucciones en Python, codigo Python plano y texto general. Su proposito es responder a una peticion del usuario con un unico bloque de codigo Python delimitado por vallas de codigo, sin explicaciones adicionales.

El modelo emplea una arquitectura transformer de tipo Llama, con una longitud de contexto de 1024 tokens, y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que demuestra que un modelo de menos de 400 millones de parametros puede obtener resultados razonables en tareas de generacion de codigo Python (25,8 % de pass@1 en MBPP) cuando se entrena con datos cuidadosamente filtrados y con licencias permisivas para uso comercial.

El entrenamiento se realizo con un unico epoch sobre un dataset compuesto por 30 millones de tokens de pares de instrucciones, 50 millones de tokens de Python plano y 20 millones de tokens de texto general, todo ello filtrado para eliminar contaminacion con benchmarks como HumanEval, MBPP y MBPP+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (llama) |
| Parametros totales | 361.821.120 (362M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en fp16/bf16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, con 361,8 millones de parametros y una ventana de contexto de 1024 tokens. El ajuste fino se realizo sobre todos los parametros (full fine-tune) del modelo base Kuantum-ai1/TinyCode2-360M-Python-Base, utilizando 2 GPU NVIDIA T4 con entrenamiento distribuido (DDP) en precision mixta fp16, longitud de secuencia 1024, tamano de batch de 32.000 tokens, learning rate maximo de 3e-05 y un schedule coseno durante un unico epoch.

Los datos de entrenamiento suman 100 millones de tokens y proceden exclusivamente de datasets con licencias que permiten uso comercial: 30 millones de tokens de pares de instrucciones (la respuesta es el bloque de codigo Python de la respuesta, con la perdida calculada solo sobre la respuesta) extraidos de bigcode/self-oss-instruct-sc2-exec-filter-50k (ODC-By) y nvidia/OpenCodeInstruct (CC BY 4.0); 50 millones de tokens de Python plano de jon-tow/starcoderdata-python-edu (CC BY 4.0) para mantener la capacidad de completado; y 20 millones de tokens de texto general del mix de preentrenamiento de SmolLM2 (HuggingFaceTB/smollm-corpus, con cosmopedia-v2 y fineweb-edu-dedup).

El filtrado de datos incluyo validacion sintactica de Python mediante ast.parse, limites de longitud y de longitud de linea, comprobacion de ratio alfabetico, deduplicacion exacta y eliminacion de cualquier muestra que compartiera una linea normalizada (de 40 o mas caracteres, excluyendo imports) con HumanEval, cualquier split de MBPP o MBPP+, o que contuviera una descripcion de tarea de MBPP (se eliminaron 59 muestras candidatas). Tras la tokenizacion se volvio a escanear el conjunto empaquetado como comprobacion final.

## Capacidades

- Generacion de codigo Python a partir de instrucciones en lenguaje natural, devolviendo un unico bloque de codigo delimitado por vallas de codigo.
- Capacidad de completado de codigo Python mantenida gracias a los 50 millones de tokens de Python plano incluidos en el entrenamiento.
- Razonamiento basico de programacion y resolucion de tareas sencillas de sintaxis y logica en Python.
- Soporte de plantilla de chat mediante tokenizer.apply_chat_template, con formato Instruction/Response.
- Generacion determinista con decodificacion greedy (do_sample=False) y tambien muestreo (temperatura 0.8, top_p 0.95) para pass@k.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- No soporta vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidad multilingue limitada al ingles en las instrucciones; el codigo generado es Python.

## Casos de uso

- Autocompletado de funciones Python en entornos de desarrollo: el modelo puede recibir una instruccion en formato Instruction/Response y devolver una funcion completa, util como asistente de codigo en editores o notebooks para tareas acotadas y de baja criticidad.
- Generacion de snippets de codigo en pipelines de documentacion tecnica: dado que devuelve unicamente codigo Python delimitado, puede integrarse en generadores de ejemplos de codigo para documentacion o tutoriales, con revision humana posterior.
- Prototipado rapido de utilidades Python: para funciones sencillas (parseo de cadenas, calculos matematicos basicos, iteracion sobre listas), el modelo puede generar una primera version que el desarrollador refina, aprovechando su bajo coste de inferencia.
- Educacion y formacion en programacion: el modelo puede generar ejemplos de codigo Python a partir de enunciados simples, util en entornos de aprendizaje donde se revisa el resultado del alumno o del modelo.
- Generacion de tests unitarios basicos: el modelo puede producir codigo Python que incluya aserciones o funciones de prueba sencillas, siempre que el desarrollador las valide antes de integrarlas.
- Evaluacion comparativa de modelos pequenos de codigo: por su tamano reducido (362M) y su licencia Apache 2.0, es adecuado como linea base en experimentos academicos de generacion de codigo o en estudios de destilacion y ajuste fino.
- Despliegue en entornos con recursos muy limitados: al caber en una unica GPU consumer, puede ejecutarse en portatiles o dispositivos edge para tareas de generacion de codigo de baja latencia y sin requisitos de alta calidad.

## Benchmarks y rendimiento

Los resultados publicados en la model card emplean decodificacion greedy para pass@1 (%), con un harness identico para todas las filas y un maximo de 200 tokens nuevos. MBPP (500 problemas de test) se evalua en modo zero-shot con la tarea y el primer test en el prompt; la fila "instruct template" envuelve el mismo prompt en el formato de entrenamiento. MBPP pass@3 usa el estimador no sesgado de Chen et al. (2021) a partir de 5 completados muestreados por problema (temperatura 0.8, top_p 0.95). MBPP+ (378 problemas) se ejecuta con el harness oficial de EvalPlus (greedy pass@1; "base tests" = tests originales, "base + extra" = conjunto de tests mas estricto de MBPP+), con el mismo estilo de prompt que MBPP. Las filas de MBPP usan un harness ligero (las aserciones se ejecutan en un subproceso, timeout de 10 s, solo las librerias preinstaladas en Kaggle); los prompts de mas de 1024 tokens cuentan como fallidos.

| Modelo | Parametros | MBPP pass@1 | MBPP pass@3 |
|---|---|---|---|
| Kuantum-ai1/TinyCode2.1-360M-Python-Base (instruct template) | 362M | 25.8 | 30.62 |
| Kuantum-ai1/TinyCode2-360M-Python-Base (version anterior) | 362M | 25.2 | 24.86 |
| Kuantum-ai1/TinyCode2.1-360M-Python-Base (raw prompt) | 362M | 24.4 | 30.18 |

Respecto a la version anterior, la variante instruct (template) mejora en MBPP pass@1 +0,60 puntos, pass@3 +5,76 puntos y MBPP+ +3,17 puntos absolutos. No se han publicado resultados de benchmarks para MMLU, HumanEval, GSM8K ni otros conjuntos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en fp16 para los pesos (362M parametros a 2 bytes por parametro), mas el overhead de activaciones y KV cache para contexto de 1024 tokens; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: NVIDIA T4, RTX 3060, RTX 4060, RTX 4090, A100, H100. El modelo se entreno en 2x NVIDIA T4, lo que indica que ese hardware es suficiente para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 30/40 series, incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers (libreria nativa del modelo), text-generation-inference (etiqueta endpoints_compatible en el Hub), vLLM y llama.cpp/Ollama si se convierte a GGUF (no se distribuyen pesos GGUF oficiales, pero la arquitectura Llama es compatible con esas herramientas).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuantum-ai1/TinyCode2.1-360M-Python-Base | 362M | 1024 | 25.8 | Apache 2.0 | Hugging Face |
| Kuantum-ai1/TinyCode2-360M-Python-Base | 362M | 1024 | 25.2 | Apache 2.0 | Hugging Face |
| Alternativas de ~360M especializadas en Python | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria (modelos de ~360M especializados en Python) en la informacion proporcionada. La unica comparativa directa disponible es con la version anterior del mismo modelo, que mejora en 0,60 puntos de pass@1 y 5,76 puntos de pass@3 en MBPP.

## Limitaciones y advertencias

- Modelo pequeno (362M parametros): comete errores frecuentes y no debe usarse como codigo de produccion sin revision humana.
- Solo responde con codigo Python, sin explicaciones; no admite peticiones que requieran otro lenguaje o formato de salida.
- Entrenado con secuencias de 1024 tokens: los prompts mas largos que ese limite se truncan o cuentan como fallidos en evaluacion.
- Riesgo de alucinacion: puede generar APIs, funciones o imports inexistentes; el codigo generado debe revisarse siempre antes de su uso.
- Sesgos conocidos: no se documentan sesgos especificos en la model card, pero al entrenarse con datos de codigo y texto general en ingles puede heredar sesgos de esas fuentes.
- Limitacion de idioma: las instrucciones solo se soportan en ingles; no hay soporte documentado para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias especificas (ODC-By, CC BY 4.0, Apache 2.0) que exigen atribucion; la model card incluye la atribucion correspondiente.
- Caveat para produccion: el harness de evaluacion es ligero (subproceso, timeout de 10 s, solo librerias preinstaladas en Kaggle), por lo que los resultados de MBPP pueden no ser directamente comparables con harnesses mas estrictos.
- No soporta tool calling, agentes, vision ni modo de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode2.1-360M-Python-Base
- Modelo base: https://huggingface.co/Kuantum-ai1/TinyCode2-360M-Python-Base
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset jon-tow/starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Harness EvalPlus: https://github.com/evalplus/evalplus
