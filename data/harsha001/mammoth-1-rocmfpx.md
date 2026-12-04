# Harsha001/mammoth-1-ROCmFPX

## Resumen

mammoth-1-ROCmFPX es una coleccion de cuantizaciones GGUF del modelo base baselabs/mammoth-1, un modelo de decision de 27B parametros (26.895.998.464 exactos) desarrollado por Base Labs y post-entrenado a partir de Qwen3.5-27B. A diferencia de un modelo conversacional al uso, mammoth-1 recibe un estado (texto o JSON) y un conjunto de preguntas, y devuelve una probabilidad para cada opcion de cada pregunta a partir de un unico prefill compartido. El autor de esta publicacion, Harsha001, no es el creador del modelo: se limita a ofrecer pesos cuantizados en formatos ROCmFPX para GPUs AMD, con enfasis en el hardware Strix Halo (gfx1151).

La relevancia de esta ficha es doble. Por un lado, documenta un tipo de modelo poco habitual (clasificacion y calibracion de decisiones, no generacion libre) que resulta util para evaluar el exito de tareas robotizadas o cualquier escenario donde haya que puntuar opciones discretas. Por otro, ilustra un caso de cuantizacion experimental: los ficheros solo cargan en una bifurcacion especifica de llama.cpp (ROCmFPX) y, segun el propio autor, no se han probado todavia en hardware AMD real.

El repositorio ocupa 79 GB e incluye cuatro variantes de cuantizacion (8 bits, 6 bits y dos de 4 bits), ademas de un fichero de 3 bits no publicado. La licencia es MIT tanto para el modelo base como para la cuantizacion, lo que facilita su uso comercial, aunque con las cautelas tecnicas que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-27B, con atencion bidireccional por bloques en las capas de atencion completa y 256 etiquetas de respuesta para el modo decision |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el calibrado usa fragmentos de 512 tokens) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, etiquetado como Q6_K), Q4_0_ROCMFP4_STRIX (4 bits), Q4_0_ROCMFP4_FAST (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con tipos propietarios ROCmFPX); el modelo base esta en safetensors BF16 |
| Tamano del repositorio | 79,0 GB |
| Modelo base | baselabs/mammoth-1 |
| Herramienta de inferencia | llama-decide (bifurcacion ROCmFPX de llama.cpp) |
| Descargas | 1191 |

## Arquitectura y entrenamiento

El modelo base mammoth-1 es un transformer de 27B parametros post-entrenado desde Qwen3.5-27B por Base Labs. Su particularidad es que no se usa como chat: incorpora un modo de decision con atencion bidireccional por bloques en las capas de atencion completa y una cabeza de 256 etiquetas de respuesta, de modo que puede emitir probabilidades calibradas para opciones discretas. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se ha proporcionado.

La cuantizacion la realiza el autor de esta publicacion con un procedimiento documentado en cuatro pasos: conversion a GGUF BF16 con el script de la bifurcacion (que ademas escribe los ajustes de decision), calculo de una importance matrix desde el modelo BF16 sobre texto de calibracion general (calibration_datav3) en fragmentos de 512 tokens, cuantizacion con `llama-quantize --imatrix` una ejecucion por tipo, y evaluacion de calidad expandiendo cada cuantizacion de vuelta a F16 para puntuarla con kernels estandar. Los tipos ROCmFPX son propios de la bifurcacion y no equivalen a los tipos estandar de llama.cpp: el fichero de 6 bits, por ejemplo, almacena pesos Q6_0_ROCMFPX y no un Q6_K convencional.

## Capacidades

- Clasificacion y decision: dado un estado y un conjunto de preguntas, devuelve probabilidades para cada opcion de cada pregunta en un unico prefill compartido.
- Tres tipos de pregunta: `noul` (si/no, con probabilidad de "si"), `choice` (una entre opciones nombradas con descripcion) y `score` (niveles ordenados de menor a mayor).
- Calibracion de probabilidades: el modelo esta entrenado para producir probabilidades interpretables, no solo etiquetas.
- Entrada de estado flexible: acepta texto libre o JSON estructurado (por ejemplo, observaciones de un robot y fuerzas del gripper).
- Atencion bidireccional por bloques en las capas de atencion completa, entrenada especificamente para la tarea de decision.
- Opciones de inferencia: `--debias N` para promediar sobre N desplazamientos ciclicos de las etiquetas de respuesta y `--causal` para usar atencion causal estandar en lugar de la mascara entrenada.
- No es un modelo conversacional: no esta pensado para generacion de texto libre, codigo, matematicas ni vision.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de tareas de robotica: se le pasa el estado de la tarea (instruccion, observaciones, fuerza del gripper) y devuelve la probabilidad de exito, el modo de fallo mas probable y el nivel de progreso alcanzado. El ejemplo de la model card (mug roja, deslizamiento del gripper) ilustra exactamente este flujo.
- Monitorizacion de pipelines de agentes: dado el registro de una ejecucion, preguntar si la tarea se completo, que tipo de error se produjo y en que fase se quedo, con probabilidades calibradas para umbralizar alertas.
- Clasificacion de incidencias con opciones cerradas: definir un conjunto de categorias con descripcion y obtener la distribucion de probabilidad sobre ellas, util en triaje de tickets o moderacion con criterios predefinidos.
- Puntuacion ordinal de calidad: usar preguntas de tipo `score` para asignar niveles ordenados (por ejemplo, "no iniciado", "agarrado", "elevado", "colocado") y obtener la probabilidad de cada nivel, no solo el mas probable.
- Control de calidad en entornos simulados: integrar `llama-decide` en un bucle de evaluacion que puntue episodios de simulacion antes de desplegar politicas en hardware real.
- Investigacion en calibracion: comparar las probabilidades del modelo con las de su variante 9B (elephant-1) o con el runtime PyTorch original para estudiar el efecto de la cuantizacion en la calibracion.
- Despliegue en hardware AMD de gama consumer: las variantes de 4 bits (14,3 y 14,8 GB) caben en GPUs con 16 GB o mas de VRAM y estan pensadas para Strix Halo, aunque el autor advierte que no se han probado en hardware AMD real.

## Benchmarks y rendimiento

Las unicas metricas publicadas son las de calidad de cuantizacion frente al modelo BF16 (55 GB, perplejidad 6,8738) sobre WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribucion del siguiente token respecto a BF16 (menor es mejor) y "same top" es la frecuencia con la que la cuantizacion elige el mismo siguiente token que BF16. El autor advierte que estas cifras miden el cambio en los pesos, no la precision en decisiones, que no se evaluo.

| Fichero | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| mammoth-1-Q8_0_ROCMFPX.gguf | 27,8 GB | 6,8803 | 0,0058 | 97,26% | 8 bits, el mas cercano a BF16 |
| mammoth-1-Q6_K_ROCMFPX.gguf | 22,2 GB | 6,8779 | 0,0065 | 96,74% | 6 bits, casi tan cercano como el de 8 |
| mammoth-1-Q4_0_ROCMFP4_STRIX.gguf | 14,8 GB | 6,9821 | 0,0370 | 90,98% | Recomendado; receta 4 bits para Strix Halo (gfx1151) |
| mammoth-1-Q4_0_ROCMFP4_FAST.gguf | 14,3 GB | 6,9557 | 0,0379 | 91,21% | El mas pequeno; 4 bits orientado a velocidad (una escala por bloque) |
| Q3_0_ROCMFPX (no publicado) | 14,9 GB | 7,0924 | 0,0549 | 89,54% | Mayor que los dos de 4 bits y mas lejos de BF16 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor senala ademas que los kernels CUDA de la bifurcacion para estos tipos no son correctos en NVIDIA, por lo que la evaluacion se hizo expandiendo a F16; como comprobacion, ese metodo dio KLD 0,0050 para el Q8_0_ROCMFPX de elephant-1 frente a 0,0054 en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28 GB para la variante de 8 bits, 22 GB para la de 6 bits y 14-15 GB para las dos de 4 bits, mas el espacio de trabajo del contexto.
- GPU recomendadas: el autor apunta a AMD Strix Halo (gfx1151) para la receta STRIX y a gfx1100 (RX 7900) como objetivo alternativo de compilacion. No hay recomendaciones publicadas para NVIDIA, y de hecho los kernels CUDA de la bifurcacion no son correctos para estos tipos.
- Cabe en GPU consumer: las variantes de 4 bits si, en GPUs con 16 GB o mas de VRAM. La de 8 bits requiere 32 GB o mas.
- Opciones de despliegue: exclusivamente `llama-decide` compilado desde la bifurcacion ROCmFPX de llama.cpp, con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (o gfx1100). No es compatible con vLLM, TGI, Ollama ni llama.cpp estandar, y un servidor de chat convencional no es la forma adecuada de usarlo.
- Latencia y throughput: no disponibles. El modelo procesa todas las preguntas en un unico prefill compartido, lo que reduce coste frente a evaluar cada pregunta por separado, pero no se publican cifras.
- Advertencia del autor: los ficheros solo cargan en una compilacion ROCmFPX de llama.cpp y no se han probado todavia en hardware AMD.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con el modelo base y con su hermano menor, no con alternativas de otros fabricantes.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|
| mammoth-1 (BF16) | 27B | no disponible | safetensors | MIT | Referencia de calidad; PPL 6,8738 en WikiText-2 |
| mammoth-1-ROCmFPX (esta ficha) | 27B | no disponible | GGUF ROCmFPX | MIT | Cuantizaciones de 8, 6 y 4 bits; solo llama-decide |
| elephant-1 (hermano 9B) | 9B | no disponible | no disponible | MIT (segun el modelo base) | Usado por el autor para validar llama-decide frente al runtime PyTorch (diferencias de probabilidad dentro de 0,004) |

Comparativa con modelos de clasificacion o decision de otros fabricantes: no disponible.

## Limitaciones y advertencias

- No es un modelo de chat: usarlo con un servidor conversacional convencional no es la forma prevista y probablemente produzca resultados incorrectos.
- Dependencia de una bifurcacion: los ficheros solo cargan en una compilacion ROCmFPX de llama.cpp; no funcionan en llama.cpp estandar, Ollama, vLLM ni TGI.
- Sin probar en hardware AMD: el propio autor indica que los ficheros no se han probado en GPUs AMD, pese a estar disenados para ellas.
- Calidad de decision no medida: las metricas publicadas (PPL, KLD, same top) miden el cambio en los pesos sobre texto plano, no la precision en tareas de decision. Solo se ejecuto el ejemplo de la model card para mammoth-1.
- Los kernels CUDA de la bifurcacion no son correctos en NVIDIA, lo que limita la validacion y el uso en esa plataforma.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos del modelo base ni sobre su tasa de alucinacion en tareas de decision.
- Cobertura idiomatica desconocida: no se declaran idiomas soportados.
- Contexto maximo no documentado: el calibrado usa fragmentos de 512 tokens, pero no se especifica la ventana real del modelo.
- Licencia MIT: permite uso comercial, pero el autor aclara que esta publicacion no es un lanzamiento oficial de Base Labs ni de Baseten y que todo el credito del modelo corresponde a Base Labs.
- El fichero de 3 bits existe pero no se publica por ser mayor que los de 4 bits y estar mas lejos de BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/mammoth-1-ROCmFPX
- Modelo base: https://huggingface.co/baselabs/mammoth-1
- Repositorio ROCmFPX (herramienta llama-decide): https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX referenciado en la model card: https://github.com/charlie12345/ROCmFPX
- Paper, blog o demo oficiales: no disponibles en la informacion proporcionada.
