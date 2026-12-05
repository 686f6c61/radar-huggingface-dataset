# dfed24/Qwen2.5-1.5B-Instruct-gptq-4bit-mlx

## Resumen

Qwen2.5-1.5B-Instruct-gptq-4bit-mlx es una cuantizacion de 4 bits del modelo Qwen/Qwen2.5-1.5B-Instruct de Alibaba, realizada por Domenic Federico (usuario dfed24) mediante una implementacion propia de GPTQ adaptada al formato MLX de Apple. No se trata de un modelo nuevo, sino de una version comprimida del instruct de 1.500 millones de parametros de la familia Qwen2.5, pensada para ejecutarse en Macs con chip Apple Silicon mediante la libreria mlx-lm.

Su relevancia reside en el metodo de cuantizacion: en lugar del redondeo al vecino mas cercano que aplica por defecto `mlx_lm convert -q`, el autor emplea GPTQ con retroalimentacion de error (Frantar et al., 2022) y una busqueda de rejilla por grupo optimizada por minimos cuadrados. El resultado es un artefacto de 951 MB que alcanza una perplejidad de 9,586 en WikiText-2 test, frente a 10,669 del redondeo estandar, y un pass@1 de 39,0% en HumanEval, ligeramente por encima del modelo original en fp16 (38,4%).

El modelo conserva la licencia Apache 2.0 del base y esta disponible unicamente en formato MLX (safetensors con cuantizacion afin), por lo que su uso queda restringido al ecosistema de Apple Silicon. No incluye pesos GGUF ni versiones para CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado a 4 bits con GPTQ |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para esta cuantizacion) |
| Tipos de cuantizacion | 4 bits con grupo de tamano 64, embedding de 8 bits, float16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (cuantizacion afin) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-1.5B-Instruct original: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm y sesgos QKV, entrenado por Alibaba con datos multilingues y ajustado por instrucciones. Sobre esa base, este repositorio aplica un proceso de cuantizacion post-entrenamiento sin reentrenamiento adicional.

El procedimiento de cuantizacion descrito en la model card emplea 128 secuencias de calibracion de 512 tokens extraidas de WikiText-2 train. Para cada capa lineal se calcula la matriz de Hessiana H = XᵀX con un amortiguamiento del 1%, se redondean las columnas en orden propagando el error a las columnas restantes mediante el factor de Cholesky de H⁻¹ con bloques de 128, y se calibra cada capa sobre las salidas de las capas ya cuantizadas. El rango de cada grupo se busca minimizando el error cuadratico, alternando asignacion al nivel mas cercano con un ajuste por minimos cuadrados. La receta completa combina las opciones `--mse --lloyd --refine 3 --refit 2`. El codigo y los scripts de medicion estan publicos en github.com/dfed25/mlx-gptq.

No hay informacion sobre el volumen de tokens de entrenamiento del modelo base ni sobre las etapas de RLHF o DPO aplicadas por Alibaba, mas alla de lo que corresponde al Qwen2.5-1.5B-Instruct original.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del ajuste instruct del modelo base.
- Generacion de codigo: el autor reporta un pass@1 de 39,0% en HumanEval, superior al 38,4% del fp16 original en su medicion.
- Razonamiento basico y matematicas de nivel medio, limitado por el tamano de 1.500 millones de parametros.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Qwen2.5.
- Capacidades multilingues: no confirmadas en la model card; dependen del modelo base, que declara soporte para varios idiomas, pero esta cuantizacion no aporta datos propios.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en la informacion disponible.
- No dispone de vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Prototipado local en Mac: desarrollar y probar asistentes conversacionales directamente en un MacBook con Apple Silicon, sin GPU dedicada, gracias al formato MLX y al tamano de 951 MB.
- Generacion de codigo asistida en el editor: integrar el modelo en flujos de autocompletado o generacion de funciones cortas en entornos de desarrollo sobre macOS, donde la latencia de decodificacion es aceptable para un modelo de 1.5B.
- Clasificacion y extraccion de informacion: procesar lotes de textos (resenas, correos, tickets) para etiquetar sentimiento, extraer entidades o resumir en pipelines por lotes ejecutados en local.
- Chatbot de soporte de bajo coste: desplegar un asistente de primera linea para preguntas frecuentes con contexto moderado, aprovechando que el modelo cabe en memoria unificada de equipos consumer.
- Educacion y experimentacion: usar el modelo como banco de pruebas para estudiar el impacto de la cuantizacion GPTQ frente al redondeo estandar, ya que el autor publica scripts reproducibles y mediciones de perplejidad.
- Filtrado y reescritura de contenido: tareas de post-procesado linguistico (normalizacion, reformulacion, traduccion de textos cortos) en aplicaciones de escritorio que requieren inferencia offline y sin envio de datos a la nube.
- Evaluacion comparativa de tecnicas de cuantizacion: servir como referencia para comparar recetas (`mlx_lm.gptq`, AWQ, round-to-nearest) sobre el mismo modelo base en hardware Apple.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 test (20 ventanas de 2048 tokens, MacBook Pro M4 Pro, MLX 0.32; menor es mejor):

| Modelo | Perplejidad | Tamano |
|---|---|---|
| Original fp16 | 9,379 | no indicado |
| 4-bit round-to-nearest (`mlx_lm convert -q`, grupo 64, embedding 4 bits) | 10,669 | ~1,0 GB |
| Version anterior de este modelo (solo ajuste de rejilla) | 9,596 | 951 MB |
| **Este modelo** (receta completa, embedding 8 bits) | **9,586** | 951 MB |
| Mismo metodo solo con busqueda de rango (`--mse`) | 9,658 | 951 MB |
| `mlx_lm.gptq`, main actual, embedding 6 bits | 10,408 (semilla 7: 10,152) | 903 MB |
| `mlx_lm.gptq`, main actual, embedding 4 bits | 10,878 | no indicado |
| `mlx_lm.awq` (embedding 4 bits) | 10,498 | 853 MB |

Generacion de codigo en HumanEval (pass@1, 164 problemas, greedy, 1 ejecucion, error estandar aproximado de 3,5 puntos):

| Modelo | pass@1 |
|---|---|
| fp16 original | 38,4% |
| **Este modelo** | **39,0%** |
| Version anterior de este modelo | 32,3% |
| AWQ 4-bit oficial de Qwen | 34,1% |
| GPTQ-Int4 oficial de Qwen | 27,4% |

Las mediciones de AWQ y GPTQ oficiales se realizaron por separado en una NVIDIA A10G mediante vLLM. El autor indica que tres semillas de calibracion de la receta completa dan 9,575–9,586 de perplejidad, y que la mejora del refit en 4 bits esta en el umbral de ruido del pipeline (0,02), mientras que la mejora en codigo equivale a unas dos desviaciones estandar. Calibrado con el texto generico de mlx-lm en lugar de WikiText-2 train, el mismo metodo obtiene 9,945.

## Requisitos de hardware

- VRAM/memoria estimada: unos 951 MB de pesos; con overhead de ejecucion en MLX, el consumo practico ronda 1,5–2 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El autor valida en un MacBook Pro M4 Pro.
- No cabe en GPUs NVIDIA ni AMD por el formato: los pesos estan en cuantizacion afin MLX, no en GGUF ni en formato compatible con CUDA.
- Despliegue: `mlx-lm` (comando `python -m mlx_lm generate` o API Python). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica que el embedding de 8 bits hace el modelo aproximadamente un 5% mas grande y un 5% mas lento en decodificacion que la variante round-to-nearest. No se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-1.5B-Instruct GPTQ 4-bit MLX) | 1,54B | no disponible | Apache 2.0 | MLX safetensors | Perplejidad 9,586; HumanEval 39,0% |
| Qwen2.5-1.5B-Instruct fp16 | 1,54B | 32.768 (segun modelo base) | Apache 2.0 | safetensors | Perplejidad 9,379; HumanEval 38,4% |
| Qwen2.5-1.5B-Instruct AWQ 4-bit oficial | 1,54B | 32.768 (segun modelo base) | Apache 2.0 | safetensors (NVIDIA) | Perplejidad 10,498; HumanEval 34,1% |
| Qwen2.5-1.5B-Instruct GPTQ-Int4 oficial | 1,54B | 32.768 (segun modelo base) | Apache 2.0 | safetensors (NVIDIA) | Perplejidad 10,878; HumanEval 27,4% |

La comparacion directa solo es valida dentro del ecosistema Apple Silicon: las versiones oficiales AWQ y GPTQ estan pensadas para GPUs NVIDIA y no se ejecutan en MLX, mientras que esta cuantizacion no se ejecuta en CUDA.

## Limitaciones y advertencias

- La calibracion se realizo sobre WikiText-2 train y se evalua sobre WikiText-2 test, lo que constituye una evaluacion en dominio; las cifras de perplejidad pueden ser optimistas respecto a dominios distintos.
- El tamano de 1,5B limita el razonamiento complejo, las matematicas avanzadas y el codigo de gran extension; las tareas de varios pasos requieren modelos mayores.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, sin mecanismos de verificacion propios.
- No hay datos publicados sobre sesgos especificos de esta cuantizacion; los sesgos del modelo base no se han evaluado en la model card.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino puede degradarse.
- La cuantizacion a 4 bits introduce perdida de precision adicional respecto al fp16, aunque las mediciones del autor muestran una degradacion minima en WikiText-2 y HumanEval.
- Uso comercial permitido por la licencia Apache 2.0, sujeta a los terminos del modelo base.
- El repositorio tiene 105 descargas y 0 likes en el momento de la consulta, y el autor es un estudiante universitario; no hay garantia de mantenimiento ni soporte.
- El formato MLX limita el despliegue a hardware Apple; no hay conversion oficial a GGUF ni a CUDA en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dfed24/Qwen2.5-1.5B-Instruct-gptq-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Codigo y scripts de cuantizacion: https://github.com/dfed25/mlx-gptq
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
