# IteraCompute/IteraCoder-27B-v2-GGUF

## Resumen

IteraCoder-27B-v2-GGUF es la distribucion en formato GGUF del modelo IteraCoder-27B-v2, un modelo de lenguaje de 27.320.697.856 parametros orientado a generacion de codigo y uso como agente, desarrollado por IteraCompute sobre el modelo base Qwen/Qwen3.8-27B. El repositorio contiene dos cuantizaciones: Q4_K_M (15,837 GiB) y Q6_K (20,891 GiB), pensadas para ejecucion local en una unica GPU de 24 GB o en equipos Apple Silicon de 32 GB.

La propuesta de valor de esta version es el despliegue en escritorio mediante Ollama, LM Studio y llama.cpp, con soporte de tool calling y modo de razonamiento con etiquetas think. La model card documenta de forma transparente un hallazgo de investigacion: el ajuste RLVR aplicado en el modelo padre (solo 2 actualizaciones de optimizador con varianza no nula) no produjo mejora medible frente al Qwen3.8-27B base en la evaluacion determinista de 36 tareas, manteniendose en paridad (66,67 % Pass@1).

El modelo es relevante ahora porque demuestra un caso de ablacion reproducible sobre el umbral minimo de actualizaciones RLVR necesarias para que el razonamiento mejore, y porque ofrece una alternativa cuantizada y ejecutable localmente dentro de la familia IteraCoder, con pesos bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantizacion | GGUF Q4_K_M (15,837 GiB / 17,01 GB) y Q6_K (20,891 GiB / 22,43 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo padre BF16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.8-27B, por lo que no se puede confirmar si es un transformer denso, un MoE o una arquitectura hibrida. Los metadatos del Hub indican 27.320.697.856 parametros de pesos completos, lo que concuerda con un modelo denso de 27B.

El proceso de entrenamiento documentado en el modelo padre IteraCoder-27B-v2 comprende 25 pasos de SFT, 20 pasos de ORPO con una precision de preferencias del 98,8 % y un ajuste RLVR posterior. Debido al presupuesto fijo de una sola GPU A100-80GB durante 45 minutos, solo se completaron 2 actualizaciones de optimizador RLVR con varianza no nula (KL medio de 0,00001). La model card compara este resultado con IteraCoder-4B-v2 (7 actualizaciones RLVR, +13,88 pp) e IteraCoder-9B-v2 (9 actualizaciones, 91,67 % Pass@1, +38,89 pp), y concluye que existe un umbral de aproximadamente 7 actualizaciones RLVR con KL en el rango 0,004-0,016 necesario para una transicion de fase en la disciplina de razonamiento. Esta distribucion GGUF es una cuantizacion del modelo padre BF16, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo think: el modelo emite etiquetas think internas antes de la respuesta final.
- Tool calling y function calling estructurado (la evaluacion del modelo padre reporta 91,67 % en 12 tareas de uso estructurado de herramientas).
- Razonamiento matematico y algoritmico (83,33 % en 12 tareas de matematicas de sistemas y algoritmos).
- Generacion de codigo ejecutable y tareas de tipo SWE (25,00 % en 12 tareas de Python ejecutable / SWE).
- Uso como agente en flujos de varios pasos, con cierre limpio del bloque think en el 75,00 % de los casos en el modelo padre.
- Compatibilidad con endpoints y runtimes locales (Ollama, LM Studio, llama.cpp con `--jinja`).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de programacion local en escritorio: el modelo puede ejecutarse con Ollama en una RTX 4090 de 24 GB usando Q4_K_M (15,837 GiB) y responder consultas de codigo sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Agente de edicion de repositorios en local: gracias al soporte de tool calling estructurado (91,67 % en la evaluacion del padre) y al modo think, puede encadenar lecturas de archivos, propuestas de parche y verificacion en un bucle de varios pasos.
- Generacion de codigo en pipelines de CI/CD: con llama-server expuesto en un puerto local y `--jinja` activado, puede integrarse como servicio HTTP para generar pruebas, documentacion o correcciones automaticas de bajo riesgo.
- Prototipado de herramientas de razonamiento en investigacion: el modelo permite reproducir la ablacion RLVR documentada (2 actualizaciones frente a 7-9 en las variantes 4B y 9B) y estudiar el efecto del umbral de actualizaciones sobre el cierre limpio de las etiquetas think.
- Atencion tecnica bilingue ingles-chino: el soporte nativo de ambos idiomas permite atender consultas tecnicas en un unico despliegue sin modelos adicionales.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q4_K_M y Q6_K del mismo modelo padre, lo que permite medir el impacto de la cuantizacion en latencia y calidad sobre una misma carga de tareas deterministas.
- Despliegue en Apple Silicon: la version Q4_K_M cabe en Macs de 32 GB y la Q6_K en Macs de 32-48 GB, habilitando inferencia local en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo padre IteraCoder-27B-v2 en BF16 fusionado, evaluado con `IteraCoder-36-Deterministic-Eval-v1`, `do_sample=False` y `max_new_tokens=768`. No se publican resultados especificos para las cuantizaciones GGUF.

| Metrica | Qwen3.8-27B base | IteraCoder-27B-v2 | Delta |
|---|---|---|---|
| Overall Pass@1 (36 tareas) | 66,67 % | 66,67 % | 0,00 pp |
| Matematicas algoritmicas / de sistemas (12 tareas) | 83,33 % | 83,33 % | 0,00 pp |
| Uso estructurado de herramientas (12 tareas) | 91,67 % | 91,67 % | 0,00 pp |
| Python ejecutable / SWE (12 tareas) | 25,00 % | 25,00 % | 0,00 pp |
| Tasa de cierre limpio de etiquetas think | 80,56 % | 75,00 % | -5,56 pp |
| Media de tokens think en nivel profundo | 425,2 | 409,6 | -3,69 % |
| Media de tokens totales generados | 442,0 | 419,6 | -5,08 % |
| Latencia media en BF16 fusionado | 52,18 s | 51,22 s | 1,02x |

No se han publicado resultados de benchmarks para las versiones GGUF Q4_K_M y Q6_K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 15,837 GiB (17,01 GB) y Q6_K ocupa 20,891 GiB (22,43 GB); a esto hay que anadir la memoria del contexto KV, que depende de la longitud de contexto configurada.
- GPU recomendadas: una RTX 4090 de 24 GB para Q4_K_M; una RTX 5090 de 32 GB para Q6_K. La model card tambien menciona 32 GB Apple Silicon para Q4_K_M y 32-48 GB para Q6_K.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M y en RTX 5090 (32 GB) con Q6_K.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-27B-v2-GGUF:Q4_K_M`), LM Studio, llama.cpp (`llama-server -hf ... -c 32768 -ngl 99 --jinja`). Para el modelo padre BF16 se citan vLLM, SGLang y Transformers; para la version FP8, vLLM y SGLang.
- Latencia y throughput: la unica cifra publicada es la latencia media de 51,22 s del modelo padre BF16 fusionado en la evaluacion determinista (36 tareas, `max_new_tokens=768`). No hay datos de throughput para las cuantizaciones GGUF.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Rendimiento documentado | Licencia |
|---|---|---|---|---|---|
| IteraCoder-27B-v2-GGUF (Q4_K_M) | GGUF | 15,837 GiB | no disponible | no disponible en GGUF | Apache 2.0 |
| IteraCoder-27B-v2 (BF16) | safetensors | 51,75 GiB | no disponible | 66,67 % Pass@1 en 36 tareas | Apache 2.0 |
| IteraCoder-27B-v2-FP8 | FP8 E4M3 | 29,10 GiB | no disponible | no disponible | Apache 2.0 |
| IteraCoder-9B-v2 | GGUF | 5,43 GiB | no disponible | 91,67 % Pass@1 | no disponible |
| IteraCoder-4B-v2 | GGUF | 2,62 GiB | no disponible | 69,4 % Pass@1 | no disponible |

La comparativa se limita a la propia familia IteraCoder, ya que la informacion proporcionada no incluye datos de modelos externos comparables. Resulta destacable que, segun la propia model card, IteraCoder-9B-v2 obtiene un Pass@1 de 91,67 % frente al 66,67 % del modelo de 27B, atribuido al mayor numero de actualizaciones RLVR efectivas.

## Limitaciones y advertencias

- El ajuste RLVR del modelo padre no produjo mejora medible frente al Qwen3.8-27B base: la evaluacion determinista muestra paridad exacta en las 36 tareas (0,00 pp de delta).
- La tasa de cierre limpio de las etiquetas think empeoro 5,56 pp respecto al modelo base (de 80,56 % a 75,00 %), lo que puede afectar a la fiabilidad del modo de razonamiento en produccion.
- El rendimiento en tareas de Python ejecutable y SWE es bajo: 25,00 % Pass@1 en 12 tareas, por lo que no es adecuado como agente autonomo de edicion de codigo sin supervision.
- Idiomas: solo se declaran ingles y chino; no hay soporte documentado de castellano.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de tasas de alucinacion.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las obligaciones de atribucion del modelo base Qwen3.8-27B.
- No se publican resultados de benchmarks para las cuantizaciones GGUF, por lo que la perdida de calidad respecto al BF16 es desconocida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v2-GGUF
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-27B-v2
- Version FP8: https://huggingface.co/IteraCompute/IteraCoder-27B-v2-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 9B: https://huggingface.co/IteraCompute/IteraCoder-9B-v2
- Variante 4B: https://huggingface.co/IteraCompute/IteraCoder-4B-v2
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Web del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
