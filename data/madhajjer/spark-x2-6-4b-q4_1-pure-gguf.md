# madhajjer/Spark-X2.6-4B-Q4_1-pure-GGUF

## Resumen

Spark-X2.6-4B-Q4_1-pure es una cuantizacion GGUF del modelo base XHToken/Spark-X2.6-4B, publicada por el usuario madhajjer. El repositorio contiene dos variantes empaquetadas en formato Q4_1-pure (todos los tensores, incluidos embedding y capa de salida, en Q4_1): una del modelo base sin modificar, cuantizada directamente desde BF16, y otra de un ajuste fino con LoRA orientado a tareas de programacion en Go de un solo fichero. El objetivo declarado es la inferencia rapida en una GPU Pascal de 4 GiB (GTX 1050, sm_61).

El modelo base tiene 4.112.079.360 parametros y arquitectura Spark2_5ForCausalLM, una variante de transformer causal con pesos atados y soporte de decodificacion especulativa mediante un drafter dedicado (DSpark). La cuantizacion Q4_1-pure reduce el peso a 2,58 GB en disco y 2,39 GiB en VRAM, lo que permite ejecutarlo en GPUs de gama baja con llama.cpp.

La relevancia de esta publicacion es practica: documenta el impacto medible de cuantizar una sola vez desde BF16 frente a la doble cuantizacion (BF16 a Q4_0 a Q4_1), con mejoras de divergencia KL del 44 % en texto Go y del 27 % en wikitext, y ofrece un banco de pruebas reproducible sobre tareas de generacion de codigo Go con un arnes agentico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformer causal, pesos atados) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (configuracion de ejemplo del autor con `-c 16384`); maxima no disponible |
| Tipos de cuantizacion | Q4_1-pure (todos los tensores, incluidos token embedding y output, en Q4_1) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base; adaptador PEFT LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 4,1 mil millones de parametros con pesos atados entre embedding y capa de salida, identificado en la model card como Spark2_5ForCausalLM. La inferencia requiere una compilacion especifica de llama.cpp (XHToken/llama.cpp, probada en el commit `22c0ae187`) que anade soporte para la arquitectura Spark y para el drafter DSpark de decodificacion especulativa.

La variante SFT se entreno con PEFT LoRA (r 16, alpha 32, dropout 0,05, todas las capas lineales) sobre el modelo en BF16, con 175 filas de entrenamiento y 20 de validacion, consistentes en soluciones Go oracle de un solo turno derivadas de 164 objetivos, con el modo de razonamiento desactivado. Se uso optimizador con lr 1e-4 coseno, 3 epocas, batch 1 con acumulacion de gradiente 16 (33 pasos) y longitud maxima de 2048. La perdida final de entrenamiento fue 0,143 y la mejor de evaluacion 0,1256, en 15 minutos sobre una Colab L4. El pipeline posterior fue `merge_and_unload()`, conversion a GGUF en BF16 y cuantizacion a Q4_1 con `--token-embedding-type q4_1 --output-tensor-type q4_1`. El entrenamiento requirio dos adaptaciones de compatibilidad con transformers v5 para Spark2_5ForCausalLM. Los conjuntos de evaluacion Dev-61 y Holdout-43 se excluyeron explicitamente del entrenamiento para evitar fugas de datos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de codigo, con enfasis especifico en Go de un solo fichero: parsers, calculo de precios, validadores y maquinas de estado.
- Razonamiento agentico multi-paso dentro de un arnes de verificacion (el banco de pruebas del autor ejecuta bucles de generacion y verificacion).
- Decodificacion especulativa con drafter DSpark, con una tasa de aceptacion del 70-72 %.
- Ejecucion en hardware de gama baja (Pascal, 4 GiB de VRAM).
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Generacion de logica de negocio en Go: el modelo SFT esta ajustado para producir funciones autocontenidas como calculo de precios, conversores de unidades o validadores, que es exactamente el dominio de su conjunto de entrenamiento.
- Asistentes de codigo en entornos con GPU limitada: con 2,39 GiB de VRAM cabe en una GTX 1050 de 4 GiB, lo que permite desplegar un asistente local en estaciones de trabajo antiguas sin conexion a la nube.
- Pipelines de verificacion automatica de codigo: el arnes agentico del autor (generacion, compilacion y verificacion en bucle) sirve como plantilla para integrar el modelo en flujos de CI que validen codigo Go generado.
- Prototipado rapido de tareas de parseo y transformacion de datos: los benchmarks del autor cubren parsers y maquinas de estado, tareas donde el modelo alcanza tasas de exito medibles (27/43 en Holdout-43 con la variante base).
- Investigacion sobre cuantizacion: el repositorio incluye mediciones de divergencia KL frente a BF16 en dos corpus, util para estudiar el impacto de Q4_1-pure con y sin doble cuantizacion.
- Despliegue embebido o de borde: el formato GGUF y el peso reducido permiten servir el modelo con llama.cpp en dispositivos con poca memoria, aceptando el coste de calidad documentado (KLD de 0,300 en wikitext).

## Benchmarks y rendimiento

Resultados del arnes agentico de Go del autor, misma configuracion y semilla en todas las filas:

| Modelo | Holdout-43 | Holdout fuera de envelope | Dev-61 |
|---|---:|---:|---:|
| Base, Q4_1-pure doble-cuantizado (no publicado) | 24/43 (55,8 %) | 1/13 | 39/61 |
| bf16src (base, Q4_1-pure desde BF16) | 27/43 (62,8 %) | 2/13 | 34/61 |
| SFT (LoRA Go, Q4_1-pure) | 26/43 (60,5 %) | 4/13 | 34/61 |

Fidelidad frente a BF16 (divergencia KL, 12 fragmentos de 512 tokens por corpus):

| Modelo | KLD Go | Go same top-1 | KLD wiki | Wiki same top-1 |
|---|---:|---:|---:|---:|
| bf16src | 0,134 | 87,0 % | 0,300 | 74,0 % |
| SFT | 0,141 | 86,9 % | 0,301 | 74,2 % |
| Doble-cuantizado Q4_1-pure (no publicado) | 0,240 | 81,2 % | 0,411 | 71,1 % |

Velocidad en GTX 1050 Mobile 4 GiB (Pascal): `llama-bench` pp512/tg128 de 347,1/33,89 t/s para bf16src y 314,6/33,44 t/s para SFT. Con el drafter DSpark Q4_1 (`--spec-draft-n-max 2`) se alcanzan aproximadamente 39-40 t/s en ambos, con una aceptacion de borrador del 70-72 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,39 GiB para los pesos en Q4_1-pure; el autor ejecuta con `-c 16384`, por lo que la KV cache anade memoria adicional no cuantificada en la informacion disponible.
- GPU recomendadas: GTX 1050 Mobile 4 GiB (objetivo declarado, sm_61); cualquier GPU con al menos 4 GiB de VRAM.
- Cabe en GPU de consumo: si, en GTX 1050 y superiores; el modelo esta disenado especificamente para Pascal.
- Opciones de despliegue: llama.cpp con la compilacion XHToken (obligatoria por el soporte de la arquitectura Spark y del drafter DSpark), mediante `llama-server`. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 33-34 t/s en generacion sin drafter y 39-40 t/s con decodificacion especulativa en GTX 1050 Mobile. Q4_1-pure es aproximadamente un 9 % mas rapido que Q4_0 y un 40-45 % mas rapido que cuantizaciones K/I en Pascal (Q4_K_M, Q2_K e IQ2_M rinden 18-20 t/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B Q4_1-pure (este) | 4,1 B | 16.384 (config. de ejemplo) | GGUF Q4_1 | Apache 2.0 | Optimizado para Pascal; 27/43 en Holdout-43 Go |
| Spark-X2.6-4B Q4_1-pure doble-cuantizado | 4,1 B | no disponible | GGUF Q4_1 | Apache 2.0 | No publicado; 24/43 en Holdout-43, KLD Go 0,240 |
| Spark-X2.6-4B BF16 (base original) | 4,1 B | no disponible | safetensors | Apache 2.0 | Referencia de fidelidad para las metricas KL |

No se dispone de datos de benchmarks comparables con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- La cuantizacion Q4_1-pure degrada la fidelidad de forma notable en texto general: KLD de 0,300 en wikitext frente a BF16, que el propio autor califica de alta para un modelo de 4 bits por la cuantizacion de embedding y salida y la ausencia de imatrix.
- Los resultados del arnes Go muestran alta varianza por tarea; las puntuaciones combinadas se situan en 60-63 sobre 104 entre variantes, por lo que las diferencias entre bf16src y SFT no son concluyentes salvo en tareas fuera de envelope (4/13 frente a 2/13).
- El ajuste SFT se entreno con solo 175 filas y 33 pasos; su dominio esta limitado a logica de negocio Go de un solo fichero y no debe extrapolarse a otros lenguajes o a proyectos multi-fichero.
- Requiere una compilacion no estandar de llama.cpp (XHToken/llama.cpp en el commit `22c0ae187`); las compilaciones estandar pueden no cargar la arquitectura o el drafter.
- Las velocidades reportadas incluyen un ajuste local de decodificacion para Pascal; las compilaciones estandar pueden ser algo mas lentas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los habituales de un modelo de 4 B entrenado principalmente en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base subyacente (XHToken/Spark-X2.6-4B) debe verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/madhajjer/Spark-X2.6-4B-Q4_1-pure-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Drafter DSpark: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark
- Dataset de tareas Go: https://huggingface.co/datasets/madhajjer/go-verify-loop-tasks
- Fork de llama.cpp requerido: https://github.com/XHToken/llama.cpp
