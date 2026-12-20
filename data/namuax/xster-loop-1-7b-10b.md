# namuax/Xster-Loop-1.7B-10B

## Resumen

Xster-Loop-1.7B-10B es un modelo de lenguaje de 1.720 millones de parametros desarrollado por el usuario namuax, que parte de Qwen/Qwen3-1.7B-Base y aplica una modificacion estructural conocida como *looped retrofit*: sustituye un bloque contiguo de 14 capas decoder intermedias (capas 7 a 20) por un unico bloque compartido que se ejecuta `r` veces. El modelo se entrenó de forma continua sobre 9.900 millones de tokens en inglés del dataset FineWeb-Edu (`sample-10BT`), con una curricula de bucles que va de `r=1` a `r=4`.

La innovacion principal es la combinacion del bloque recurrente con **mHC (multi-stream hyper-connections)** en la frontera del bucle: el estado oculto se copia en 4 flujos, cada pasada lee una mezcla ponderada de ellos y escribe su incremento mediante una matriz de mezcla normalizada con Sinkhorn. Con `r=1` y los valores iniciales de mHC, el bloque reproduce exactamente el modelo original, de modo que el entrenamiento arranca desde los pesos preentrenados de Qwen3 en lugar de desde cero.

Es relevante porque demuestra que un *retrofit* recurrente de bajo coste computacional puede mejorar el promedio en inglés del modelo base (65,0 frente a 64,0) y superar a un control no recurrente con el mismo presupuesto de calculo en razonamiento multi-paso, a cambio de un coste de inferencia de aproximadamente 2,2 veces las FLOPs de `r=1`. El modelo es base, sin ajuste por instrucciones ni alineamiento de seguridad, y esta licenciado bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con bloque recurrente compartido (looped transformer, recurrent-depth) y mHC (multi-stream hyper-connections); capas 7-20 sustituidas por un bloque compartido repetido `r` veces |
| Parametros totales | 1.720.575.000 (mismos que el modelo base, mas 24 escalares mHC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; parametros mHC en FP32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base y reemplaza las capas 7 a 20 (14 capas) por un unico bloque compartido que se ejecuta `r` veces, con un valor recomendado de `r=4`. En la frontera del bucle se anaden las mHC: el estado oculto se replica en 4 flujos, cada pasada lee una mezcla ponderada de los flujos y escribe su incremento a traves de una matriz de mezcla normalizada con Sinkhorn. Los parametros mHC (`res`, `pre`, `post`) se mantienen en FP32 y el resto de pesos en BF16. Cada pasada del bucle utiliza sus propias entradas de KV-cache. El codigo del bloque esta en `modeling_loop_qwen3.py`, en PyTorch plano, sin acceso a red ni a ficheros, y se ha probado con transformers 5.25.

El entrenamiento continuo se realizo sobre FineWeb-Edu `sample-10BT`, una epoca, 9.900 millones de tokens, secuencia de 2.048 tokens, 262.144 tokens por paso y 37.769 pasos. La curricula de bucles fue `r=1` durante el primer 33 % de los pasos, `r=2` durante el siguiente 33 % y `r=4` durante el 34 % final. Se uso el optimizador AdamW con learning rate 3e-5 (1e-2 para los parametros mHC), 500 pasos de warm-up y FSDP2 con precision mixta BF16 sobre NVIDIA B300.

## Capacidades

- Generacion de texto autoregresiva en ingles, con decodificacion greedy verificada como identica con y sin KV-cache.
- Razonamiento multi-paso mediante la repeticion del bloque (`r=4`), con mejora medida en cadenas de copia multi-paso (profundidad 2: 0,78; profundidad 3: 0,40; 1.000 tokens, n=500) frente al control con el mismo calculo (0,66 / 0,35).
- Matematicas basicas y problemas aritmeticos de varios pasos (GSM8K: 60,3 con match exacto estricto).
- Conocimiento general y sentido comun en ingles (ARC, PIQA, WinoGrande, HellaSwag, MMLU).
- Capacidad de ejecutar el bloque recurrente un numero variable de veces mediante `model.set_loops(r)`.
- No dispone de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) documentado.
- No es un modelo instruido: no hay ajuste por instrucciones ni alineamiento de seguridad.

## Casos de uso

- **Investigacion en arquitecturas recurrentes y looped transformers**: el modelo sirve como referencia reproducible para estudiar el efecto del numero de pasadas `r` sobre tareas de razonamiento, comparando directamente contra Qwen3-1.7B-Base y contra el control no recurrente con el mismo calculo.
- **Fine-tuning de dominio en ingles**: al ser un modelo base con licencia Apache-2.0 y pesos safetensors, puede adaptarse con SFT o LoRA a tareas concretas (clasificacion, extraccion, resumen) partiendo de un checkpoint ya entrenado en 9.900 millones de tokens adicionales de FineWeb-Edu.
- **Evaluacion de eficiencia computacional**: permite medir el compromiso entre calidad y coste de inferencia, ya que `r=4` cuesta aproximadamente 2,2 veces las FLOPs de `r=1` por consulta, lo que lo hace util para calibrar presupuestos de despliegue.
- **Generacion de texto en ingles con ventanas cortas**: con contexto de 2.048 tokens, es adecuado para completar textos, generar resumenes de documentos breves o producir respuestas en pipelines por lotes donde la longitud de entrada esta acotada.
- **Prototipado de decodificacion con KV-cache por pasada**: al asignar entradas de KV-cache propias a cada pasada del bucle, el modelo permite experimentar con estrategias de cache y comparar latencias entre `r=1`, `r=2` y `r=4`.
- **Banco de pruebas de tecnicas de mezcla de estados (mHC)**: los 24 escalares mHC en FP32 y la matriz de mezcla normalizada con Sinkhorn son un punto de partida para estudiar tecnicas de conexiones hiper-residuales en modelos pequenos.
- **Generacion de datos sinteticos en ingles para entrenamiento**: como modelo base sin alineamiento, puede usarse para muestrear completaciones que luego se filtran y se emplean en datasets de destilacion o aumento de datos.

## Benchmarks y rendimiento

Resultados medidos con lm-evaluation-harness (prompts y shots por defecto, batch 32, longitud maxima 4.096, BF16, conjuntos de test completos). Metricas: `acc_norm` para ARC, PIQA, HellaSwag y HAE-RAE; `acc` para WinoGrande, MMLU y KMMLU; match exacto estricto para GSM8K (%). EN avg es la media de las siete primeras tareas; KO avg es la media de KMMLU y HAE-RAE.

| Modelo | r | arc_easy | arc_challenge | piqa | winogrande | hellaswag | mmlu | gsm8k | kmmlu | haerae | EN avg | KO avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Xster-Loop-1.7B-10B (este modelo) | 4 | 75,6 | 50,1 | 76,2 | 66,5 | 67,5 | 58,7 | 60,3 | 22,4 | 35,7 | 65,0 | 29,0 |
| Qwen3-1.7B-Base | 1 | 68,6 | 44,9 | 75,5 | 64,4 | 66,4 | 60,4 | 67,6 | 35,5 | 46,7 | 64,0 | 41,1 |
| Xster-Loop-1.7B-15B-R1-cm (control con el mismo calculo, solo r=1) | 1 | 75,0 | 48,3 | 74,9 | 64,9 | 65,9 | 56,8 | 53,5 | 30,4 | 32,8 | 62,7 | 31,6 |

Observaciones: la mayor parte de la ganancia en ingles procede de GSM8K (60,3 frente a 53,5 en el control y 67,6 en el base, que aun asi es superior en esta tarea). En MMLU el modelo base mantiene la delantera (60,4 frente a 58,7). En tareas en coreano el modelo cae de forma notable respecto al base (KO avg 29,0 frente a 41,1).

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repositorio ocupa 3,4 GB en BF16, por lo que la inferencia en BF16 requiere aproximadamente 3,5-4 GB de VRAM mas el espacio de KV-cache. En cuantizacion de 8 bits se estima en torno a 2 GB y en 4 bits en torno a 1,2 GB (estimaciones a partir del tamano de los pesos; el autor no publica cifras de VRAM).
- **GPU recomendadas**: el entrenamiento se realizo sobre NVIDIA B300 con FSDP2. Para inferencia, cualquier GPU con al menos 4 GB de VRAM en BF16 es suficiente, incluidas RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100.
- **Cabe en GPU de consumo**: si, en tarjetas consumer con 4 GB o mas en BF16 y en tarjetas con 2 GB o mas si se cuantiza.
- **Opciones de despliegue**: transformers con `trust_remote_code=True` (unica ruta documentada por el autor, probada con transformers 5.25). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el bloque recurrente esta definido en codigo personalizado (`modeling_loop_qwen3.py`).
- **Latencia y throughput**: no se han publicado mediciones. El autor indica que `r=4` cuesta aproximadamente 2,2 veces las FLOPs de `r=1` por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EN avg | KO avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xster-Loop-1.7B-10B | 1,72 B | 2.048 | 65,0 | 29,0 | Apache-2.0 | Hugging Face, requiere `trust_remote_code` |
| Qwen3-1.7B-Base | 1,72 B | No disponible en la informacion proporcionada | 64,0 | 41,1 | Apache-2.0 | Hugging Face, transformers estandar |
| Xster-Loop-1.7B-15B-R1-cm (control) | 1,72 B | 2.048 | 62,7 | 31,6 | Apache-2.0 | No publicado como modelo independiente en la informacion disponible |

Frente al modelo base, Xster-Loop-1.7B-10B mejora el promedio en ingles en 1,0 punto y pierde 12,1 puntos en coreano, con un coste de inferencia de 2,2 veces las FLOPs. Frente al control con el mismo calculo, mejora 2,3 puntos en ingles y 2,6 en tareas multi-paso. No se dispone de comparativas con otros modelos de 1,7 B en la informacion proporcionada.

## Limitaciones y advertencias

- **Usar `r=4` obligatoriamente**: la curricula escalonada elimino la capacidad de `r=1`; en ese modo el promedio en ingles cae a aproximadamente 47.
- **Coste de inferencia**: `r=4` supone aproximadamente 2,2 veces las FLOPs de `r=1` por consulta, lo que reduce el throughput frente a un modelo no recurrente del mismo tamano.
- **Idioma**: entrenado solo en ingles; las puntuaciones en coreano (KMMLU 22,4; HAE-RAE 35,7) son muy inferiores a las del modelo base, por lo que no es adecuado para ese idioma.
- **Contexto corto**: solo se entreno con secuencias de 2.048 tokens; no hay evidencia de generalizacion a contextos mas largos.
- **Modelo base sin alineamiento**: no tiene ajuste por instrucciones ni alineamiento de seguridad, por lo que puede producir contenido sesgado, ofensivo o incorrecto y no debe desplegarse directamente en atencion al cliente sin una capa de moderacion y SFT previo.
- **Riesgo de alucinacion**: como cualquier modelo preentrenado, no tiene mecanismo de verificacion factual; en MMLU obtiene 58,7, por debajo del base (60,4), lo que sugiere que el conocimiento enciclopedico no se ha reforzado.
- **Dependencia de codigo remoto**: requiere `trust_remote_code=True` para cargar `modeling_loop_qwen3.py`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar el fichero antes de usarlo en produccion.
- **Soporte de herramientas limitado**: no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, lo que complica el despliegue en infraestructura de produccion estandar.
- **Repositorio sin traccion**: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado los resultados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuax/Xster-Loop-1.7B-10B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
