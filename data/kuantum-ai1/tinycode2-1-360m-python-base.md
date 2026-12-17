# Kuantum-ai1/TinyCode2.1-360M-Python-Base

## Resumen

TinyCode2.1-360M-Python-Base es un modelo de generacion de codigo Python de 362 millones de parametros desarrollado por Kuantum-ai1. Se trata de un ajuste fino completo (full fine-tune) del modelo base TinyCode2-360M-Python-Base, entrenado sobre 100 millones de tokens de pares de instrucciones en Python, codigo Python plano y texto general. Su proposito es responder a una peticion del usuario con un unico bloque de codigo Python delimitado.

El modelo emplea una arquitectura transformer de tipo Llama con 361.821.120 parametros y una longitud de contexto de 1024 tokens, heredada del ajuste fino. La relevancia de este lanzamiento radica en su enfoque de entrenamiento reproducible y con licencias permisivas: todos los datasets utilizados permiten uso comercial, y se aplico un filtrado anti-contaminacion contra HumanEval, MBPP y MBPP+ antes del entrenamiento.

Con solo 362M de parametros, el modelo esta pensado para entornos con recursos muy limitados, inferencia en CPU o GPU de gama baja, y tareas acotadas de generacion de funciones Python. No es un modelo de proposito general ni compite con modelos de mayor escala, pero ofrece una mejora medible respecto a su version anterior en los benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (no disponible el detalle de capas y dimensiones) |
| Parametros totales | 361.821.120 (362M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Llama con 362M de parametros, ajustado completamente (todos los parametros) a partir de Kuantum-ai1/TinyCode2-360M-Python-Base. El entrenamiento se realizo con 2 GPU NVIDIA T4 en modo DDP con precision mixta fp16, longitud de secuencia de 1024 tokens, batch de 32k tokens, LR pico de 3e-05 y schedule coseno.

Los datos de entrenamiento suman 100 millones de tokens en una sola epoca y proceden exclusivamente de datasets con licencias que permiten uso comercial: 30M tokens de pares de instruccion (respuesta = bloque de codigo Python, con la perdida calculada solo sobre la respuesta) de bigcode/self-oss-instruct-sc2-exec-filter-50k (ODC-By) y nvidia/OpenCodeInstruct (CC BY 4.0); 50M tokens de Python plano de jon-tow/starcoderdata-python-edu (CC BY 4.0); y 20M tokens de texto general del mix de preentrenamiento de SmolLM2 (cosmopedia-v2, Apache-2.0; fineweb-edu-dedup, ODC-By). El filtrado incluyo validacion sintactica con ast.parse, limites de longitud y de longitud de linea, comprobacion de ratio alfabetico, deduplicacion exacta y eliminacion de muestras que compartieran lineas normalizadas (40+ caracteres, excluyendo imports) con HumanEval, cualquier split de MBPP, MBPP+ o descripciones de tareas MBPP (59 muestras candidatas eliminadas). Tras la tokenizacion se reescaneo el dataset empaquetado como comprobacion final.

El formato de prompt es de tipo instruccion con secciones "### Instruction:" y "### Response:", donde la respuesta comienza con una valla de codigo Python; el modelo escribe el codigo, cierra la valla y termina con EOS. El autor recomienda pre-rellenar la valla de apertura y usar tokenizer.apply_chat_template para generar este formato.

## Capacidades

- Generacion de codigo Python: responde a una peticion con un unico bloque de codigo Python delimitado, sin explicaciones.
- Razonamiento sobre instrucciones: entrenado en pares de instruccion-respuesta, con perdida solo sobre la respuesta.
- Capacidad de completado de codigo Python: los 50M tokens de Python plano preservan la habilidad de autocompletado.
- Generacion de texto general: los 20M tokens de texto general mantienen una capacidad basica de lenguaje.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- Capacidades multilingues: solo ingles (en); el codigo generado es Python.
- No dispone de modo de pensamiento (thinking), vision ni audio.
- No se documenta soporte de decodificacion especulativa ni atencion lineal.

## Casos de uso

- Generacion de funciones Python en entornos con recursos minimos: el modelo produce un bloque de codigo Python a partir de una instruccion, por lo que puede desplegarse en CPU o en GPU de gama baja para tareas de autocompletado de funciones sencillas, donde su tamano de 362M parametros permite baja latencia y bajo consumo de memoria.
- Asistencia de codigo en editores ligeros: integrado mediante transformers con apply_chat_template y pre-rellenado de la valla de codigo, puede ofrecer sugerencias de funciones Python en herramientas de desarrollo con presupuesto de computo reducido.
- Generacion de scripts de utilidad: para tareas acotadas como scripts de procesamiento de ficheros, funciones de calculo o utilidades de linea de comandos, el modelo puede generar el codigo sin necesidad de explicaciones adicionales.
- Prototipado rapido de funciones: sirve para obtener una primera version de una funcion Python que luego se revisa y corrige manualmente, aprovechando su coste de inferencia muy bajo.
- Evaluacion de pipelines de generacion de codigo: por su licencia Apache-2.0 y su entrenamiento con datasets permisivos, puede usarse como modelo de referencia en investigacion sobre ajuste fino de modelos pequenos para codigo.
- Educacion y demostraciones: permite ilustrar el funcionamiento de un ajuste fino de instruccion sobre un modelo base pequeno, con un caso de estudio reproducible y con datos de entrenamiento publicos y documentados.
- Inferencia en entornos sin GPU: al ser un modelo de 362M parametros, puede ejecutarse en CPU con transformers para tareas de generacion de codigo de baja frecuencia y latencia no critica.

## Benchmarks y rendimiento

Los resultados publicados por el autor usan decodificacion greedy para pass@1 (%) con un harness identico para todas las filas (maximo 200 tokens nuevos). MBPP (500 problemas de test) es zero-shot con la tarea y el primer test en el prompt; la fila "instruct template" envuelve el mismo prompt en el formato de entrenamiento. MBPP pass@3 usa el estimador no sesgado de Chen et al. (2021) a partir de 5 completados muestreados por problema (temperatura 0.8, top_p 0.95). MBPP+ (378 problemas) se ejecuta con el harness oficial de EvalPlus (pass@1 greedy; "base tests" = tests originales, "base + extra" = conjunto de tests MBPP+ mas estricto), con el mismo estilo de prompt que MBPP. Las filas de MBPP usan un harness ligero (asserts en subproceso, timeout de 10 s, solo librerias preinstaladas en Kaggle); los prompts de mas de 1024 tokens cuentan como fallidos.

| Modelo | Parametros | MBPP pass@1 | MBPP pass@3 | MBPP+ (base tests) | MBPP+ (base + extra tests) |
|---|---|---|---|---|---|
| Kuantum-ai1/TinyCode2.1-360M-Python-Base (instruct template) | 362M | 25.8 | 30.62 | 40.21 | 32.8 |
| Kuantum-ai1/TinyCode2-360M-Python-Base (version anterior) | 362M | 25.2 | 24.86 | 35.45 | 29.63 |
| Kuantum-ai1/TinyCode2.1-360M-Python-Base (raw prompt) | 362M | 24.4 | 30.18 | 34.92 | 28.04 |

Mejora de la version instruct (template) frente a la version anterior: MBPP pass@1 +0.60, pass@3 +5.76 y MBPP+ +3.17 puntos absolutos. No se han publicado resultados de HumanEval, MMLU ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 362M de parametros en fp16 serian aproximadamente 0,72 GB de pesos, y en cuantizacion de 8 bits o 4 bits alrededor de 0,36 GB o 0,18 GB respectivamente (estimacion a partir del numero de parametros, no publicada por el autor).
- GPU recomendadas: no disponibles en la documentacion; el entrenamiento se realizo en 2x NVIDIA T4, lo que sugiere que la inferencia cabe holgadamente en T4 o GPU inferiores.
- Cabe en GPU de consumo: si, por el tamano de 362M parametros cabe en cualquier GPU de consumo moderna (por ejemplo RTX 3060, RTX 4090) y probablemente en CPU.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference y endpoints compatibles (segun los tags del Hub). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuantum-ai1/TinyCode2.1-360M-Python-Base | 362M | 1024 | 25.8 | Apache-2.0 | Hugging Face |
| Kuantum-ai1/TinyCode2-360M-Python-Base | 362M | 1024 (heredado) | 25.2 | Apache-2.0 | Hugging Face |
| Otros modelos de codigo de ~360M | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada por el autor es frente a la version anterior del mismo modelo. No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno: comete errores frecuentes y no debe usarse como codigo de produccion sin revision; el codigo generado debe revisarse antes de su uso.
- Solo responde con codigo Python, sin explicaciones.
- Ajustado con secuencias de 1024 tokens, por lo que los prompts mas largos que esa longitud no se manejan correctamente (en los benchmarks cuentan como fallidos).
- Solo ingles: no se documenta soporte de otros idiomas.
- Riesgo de alucinacion: al ser un modelo de 362M parametros entrenado con 100M tokens, la probabilidad de generar codigo incorrecto o no funcional es alta.
- Restricciones de licencia: Apache-2.0 permite uso comercial; los datasets de entrenamiento tienen licencias permisivas (ODC-By, CC BY 4.0, Apache-2.0), con atribucion requerida a NVIDIA OpenCodeInstruct, BigCode self-oss-instruct, starcoderdata-python-edu, Cosmopedia-v2 y FineWeb-Edu.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines complejos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan sesgos conocidos especificos; al entrenarse sobre datos de codigo y texto general en ingles, puede heredar sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode2.1-360M-Python-Base
- Modelo base: https://huggingface.co/Kuantum-ai1/TinyCode2-360M-Python-Base
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset jon-tow/starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Harness EvalPlus: https://github.com/evalplus/evalplus
