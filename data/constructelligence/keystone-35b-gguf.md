# constructelligence/Keystone-35B-GGUF

## Resumen

Keystone 35B (preview) es una publicacion de Constructelligence que distribuye los pesos sin modificar de Qwen3.6-35B-A3B en cuantizacion GGUF `UD-IQ4_XS`, orientada a tareas de construccion: estimacion de costes, planificacion, contratos, calculo civil y BIM/IFC. El modelo base es un transformer MoE de Qwen con 34.660.610.688 parametros totales y, segun el nombre del checkpoint, aproximadamente 3B parametros activos por token. Esta ficha corresponde al repositorio GGUF, no a un fine-tuning: el autor indica explicitamente que no se ha aplicado entrenamiento especifico del dominio y que la runtime de tool-use de Keystone y los pesos ajustados estan pendientes.

La relevancia practica es doble. Por un lado, ofrece un punto de partida reproducible para evaluar un MoE de ~35B en hardware de consumo o un solo servidor con llama.cpp, con una ventana de contexto configurable de 32.768 tokens en el ejemplo de despliegue. Por otro, introduce ConstructBench, un conjunto de 84 tareas sinteticas de nivel experto en construccion, y reporta 63/84 aciertos (75%) ejecutando el archivo GGUF con herramientas de ejecucion de Python y respuesta estructurada, hasta 12 turnos por tarea y temperatura 0. Esa cifra mide los pesos base dentro de un harness concreto y no debe leerse como rendimiento de un modelo especializado.

La licencia Apache 2.0 y el formato GGUF lo hacen directamente desplegable en llama.cpp y compatible con endpoints OpenAI. El soporte de idiomas declarado es solo ingles, lo que limita su uso en entornos hispanohablantes sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.6-35B-A3B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3B (inferido del sufijo A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | Configurable en llama.cpp; el ejemplo de despliegue usa 32.768 tokens. Maximo nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF `UD-IQ4_XS` (imatrix, realizada por Unsloth) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo `Keystone-35B-UD-IQ4_XS.gguf`) |
| Tamano del repositorio | 17,7 GB |
| Libreria / runtime | GGUF, llama.cpp |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Relacion con el base | Cuantizado (pesos sin modificar, archivo byte-identico al de Unsloth) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por Constructelligence: los pesos son los de Qwen3.6-35B-A3B sin modificar, cuantizados a `UD-IQ4_XS` con imatrix por Unsloth. La arquitectura, por tanto, es la del modelo base de Qwen, un transformer con mezcla de expertos (MoE) de 34.660.610.688 parametros totales y aproximadamente 3B activos por token segun la nomenclatura A3B. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimensiones, numero de expertos, mecanismo de atencion ni datos de entrenamiento del modelo base (tokens, composicion del corpus, RLHF/DPO).

La cuantizacion `UD-IQ4_XS` es una cuantizacion de 4 bits con mezcla de precisiones por tensor, generada con matriz de importancia (imatrix) para reducir la perdida de calidad en pesos sensibles. El archivo resultante ocupa 17,7 GB, lo que permite ejecutar el modelo con unos 20 GB de VRAM o memoria unificada segun el autor. El autor anuncia como trabajo futuro el runtime de tool-use de Keystone y pesos ajustados para construccion; ninguno de los dos esta incluido en esta preview.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat via `--jinja` en llama.cpp.
- Razonamiento y resolucion de tareas tecnicas de construccion dentro de un harness con herramientas: el benchmark reportado usa ejecucion de Python (`run_python`) y envio de respuesta estructurada.
- Uso de herramientas (tool calling) a nivel de runtime: el ejemplo de despliegue expone una API compatible con OpenAI, apta para function calling desde clientes estandar.
- Razonamiento multi-paso: el protocolo de evaluacion permite hasta 12 turnos por tarea, lo que implica capacidad de iterar sobre resultados intermedios.
- Calculo asistido por codigo: el propio autor recomienda proporcionar una herramienta de ejecucion de codigo en lugar de confiar en aritmetica interna.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Estimacion de costes y presupuestos (quantity surveying): el modelo puede recibir partidas, mediciones y precios unitarios y devolver desgloses estructurados; su ventaja aqui es la ventana de 32.768 tokens, que permite incluir pliegos y tablas de precios extensas en un mismo prompt, siempre con verificacion humana de las cifras.
- Revision de contratos y condiciones: con 11/12 aciertos en el area de contratos del benchmark, es util como primer filtro para localizar clausulas de riesgo, plazos y penalizaciones en documentos en ingles, dejando la validacion legal a un profesional.
- Planificacion y programacion de obra: aunque el area de scheduling es la mas debil del benchmark (5/12), puede usarse para generar borradores de secuencias de tareas y dependencias que luego se revisan en software de planificacion.
- Calculo civil asistido por codigo: integrado con una herramienta de ejecucion de Python, sirve para plantear formulas de esfuerzos, areas, volumenes y conversiones de unidades, ejecutarlas y devolver el resultado; el area de calculo civil obtuvo 12/12 en el benchmark.
- Extraccion de datos de modelos BIM/IFC: el modelo esta etiquetado para BIM e IFC y puede procesar volcados textuales de propiedades de elementos para resumir cantidades, materiales o incidencias; requiere un pipeline previo que convierta el IFC a texto estructurado.
- Asistente interno de consulta documental: desplegado con llama.cpp en un servidor con unos 20 GB de memoria, puede atender consultas sobre normativa, especificaciones tecnicas y procedimientos internos en ingles mediante una API compatible con OpenAI.
- Generacion de informes y actas de reunion tecnica: a partir de notas y transcripciones en ingles, produce resumenes estructurados con acuerdos, responsables y plazos, aprovechando el contexto largo para incluir el historial completo de la reunion.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a ConstructBench, un conjunto de 84 tareas sinteticas de nivel experto generado por Constructelligence. La evaluacion se ejecuto con este mismo archivo GGUF, permitiendo `run_python` y respuesta estructurada, hasta 12 turnos por tarea y temperatura 0.

| Area | Aciertos | Porcentaje |
|---|---|---|
| Calculo civil | 12 / 12 | 100% |
| Contratos | 11 / 12 | 91,7% |
| Preconstruccion | 11 / 12 | 91,7% |
| Finanzas | 24 / 36 | 66,7% |
| Planificacion (scheduling) | 5 / 12 | 41,7% |
| Total | 63 / 84 | 75,0% |

Advertencias sobre estas cifras: es una unica ejecucion, sobre tareas sinteticas, con un harness propio del autor y con acceso a herramientas. El propio autor senala que una puntuacion sin esas herramientas seria una medida distinta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 20 GB o mas para el archivo `UD-IQ4_XS` de 17,7 GB, segun el autor, incluyendo overhead de contexto y runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de memoria, encajan tarjetas de 24 GB o superiores (por ejemplo, RTX 4090, RTX 3090, A6000) y aceleradores de centro de datos (A100 40/80 GB, H100) con holgura para contextos largos.
- GPU de consumo: cabe en tarjetas de 24 GB con contexto moderado; en tarjetas de 16 GB requeriria cuantizaciones mas agresivas no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), y por compatibilidad GGUF, cualquier runtime que lo soporte (llama.cpp, Ollama, LM Studio, entre otros). El ejemplo oficial sirve una API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con aproximadamente 3B parametros activos, el coste por token deberia ser inferior al de un modelo denso de 35B, pero no hay mediciones publicadas en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Keystone-35B-GGUF (este) | 34,66B totales, ~3B activos | 32.768 en el ejemplo de despliegue | Apache 2.0 | GGUF `UD-IQ4_XS` | Pesos sin modificar de Qwen3.6-35B-A3B; benchmark propio de construccion (63/84) |
| Qwen/Qwen3.6-35B-A3B | 34,66B totales, ~3B activos | No disponible en la informacion proporcionada | Apache 2.0 | Safetensors (formato original) | Modelo base; misma arquitectura y pesos que Keystone antes de cuantizar |
| unsloth/Qwen3.6-35B-A3B-GGUF | 34,66B totales, ~3B activos | No disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Origen del archivo `UD-IQ4_XS`; ofrece mas opciones de cuantizacion que este repo |

La comparativa con alternativas de otros fabricantes de la misma categoria (MoE de ~30-40B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo ajustado para construccion: los pesos son identicos a los del modelo base de Qwen. Cualquier mejora de dominio proviene del prompt, del harness y de las herramientas, no del entrenamiento.
- Solo ingles declarado: el rendimiento en castellano no esta evaluado y no hay garantia de calidad.
- Riesgo de alucinacion en cifras: el autor recomienda explicitamente dar al modelo una herramienta de ejecucion de codigo en lugar de confiar en aritmetica interna, y verificar cualquier numero antes de usarlo en un proyecto real.
- El benchmark es propio, sintetico y de una sola ejecucion con herramientas; no es comparable con resultados publicados de terceros.
- El area de planificacion (scheduling) muestra el rendimiento mas bajo (5/12), por lo que no es fiable como fuente unica para programaciones de obra.
- No constituye asesoramiento de ingenieria, legal ni contractual, segun el propio autor.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no hay restricciones adicionales declaradas en la ficha.
- La model card se marca como preview: el runtime de tool-use y los pesos ajustados anunciados no estan disponibles todavia.
- No hay informacion sobre sesgos, datos de entrenamiento del modelo base, ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/constructelligence/Keystone-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantizacion original de Unsloth: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio del autor: https://constructelligence.co
