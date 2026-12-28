# dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l1-none-norc-sr2` (abreviado SR2-L1) es un modelo de lenguaje de investigacion de 76,5 millones de parametros desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. Se trata de un "conservative language model" de tercera generacion: un modelo generativo no transformer, sin bloques de atencion, cuya dinamica se formula como un sistema lagrangiano con un potencial escalar y se integra mediante un integrador exacto tipo BAOAB con gradientes vivos. El objetivo no es competir en calidad con modelos de produccion, sino aislar experimentalmente el valor de la profundidad: esta variante es gemela de SR2 (dos capas) pero con una sola capa, mismo presupuesto de tokens, mismo corpus (OpenWebText), mismo tokenizador y misma semilla.

El modelo se entrena sobre 532.480.000 tokens (32.500 pasos, batch de 32, secuencia de 512) y alcanza una perplejidad de validacion de 69,15 en bloques de 512, frente a 58,32 de su gemelo de dos capas y 49,81 del brazo emparejado con GPT-2. Es relevante ahora como evidencia empirica en un estudio pre-registrado de ablacion de mecanismos: demuestra que la ventaja de la segunda capa no aparece en la inicializacion, sino que se aprende a lo largo del entrenamiento, y que un modelo de una capa obtiene menos ganancia de la fase de decaimiento del learning rate (0,142 nats frente a 0,193).

El modelo esta orientado exclusivamente a ingles, se distribuye con licencia CC-BY-4.0 y pesos en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no transformer, sin bloque de atencion; formulacion lagrangiana con potencial escalar anisotropico gaussiano, espacio de Fock, metricas de Jacobi y geodesicas riemannianas, integrador exacto BAOAB con gradientes vivos |
| Parametros totales | 76.545.484 (35.425.160 de ellos en el banco de pozos de Vθ) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento y la evaluacion usan bloques de 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repositorio 0,6 GB |

## Arquitectura y entrenamiento

SR2-L1 es la variante de una sola capa de SR2, el modelo conservativo de tercera generacion en el que los modos rigidos se integran como osciladores amortiguados exactos. El paso de una capa cubre el mismo tiempo de integracion que las dos capas de SR2 (T = 8, con Δt = 8 para una capa frente a dos pasos de 4), de modo que la comparacion aisla la profundidad sin alterar el horizonte de integracion. La arquitectura no emplea atencion ni bloques transformer: la generacion emerge de un potencial escalar aprendido y de la integracion de la dinamica, con un banco de registros en espacio de Fock y gradientes propagados en vivo (live gradients). Frente a SR2, este modelo tiene 26.626 parametros menos, correspondientes a las partes por capa, y su unica capa reutiliza el banco de pozos de Vθ que en SR2 comparten las dos capas.

El entrenamiento usa el mismo corpus que el resto de la escalera: OpenWebText, con 32.500 pasos, batch de 32 y secuencia de 512, para un total exacto de 532.480.000 tokens. El schedule es WSD (warm-up, fase estable larga a learning rate pico y decaimiento hasta el suelo). La ejecucion se completo en 5,65 horas sobre una A100 a 0,63 s por paso, con 0 pasos omitidos y memoria pico de 19,2 GB en entrenamiento y 20,7 GB en evaluacion; la norma global del gradiente supero 1,0 en 5 de 650 pasos registrados, todos en el warm-up (pasos 300 a 800, maximo 1,34). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante pipeline `text-generation`.
- Modelado de lenguaje y evaluacion de perplejidad sobre OpenWebText en bloques de 512 tokens.
- Razonamiento de mecanismo: es un modelo de ablacion disenado para medir el efecto de la profundidad, del banco de registros y de la fase de decaimiento del learning rate.
- Integracion numerica exacta de modos rigidos como osciladores amortiguados (BAOAB), con gradientes diferenciables durante el entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo de pensamiento (thinking), vision ni audio; tampoco hay atencion ni decodificacion especulativa documentada.

## Casos de uso

- Investigacion en arquitecturas alternativas a transformer: este modelo sirve como punto de comparacion controlado (una capa, mismo presupuesto de tokens, mismo corpus y semilla) para estudiar si la atencion es imprescindible en modelado de lenguaje a escala de decenas de millones de parametros.
- Ablacion de profundidad en estudios pre-registrados: SR2-L1 esta disenado para cuantificar cuanto aporta la segunda capa; su perplejidad de 69,15 frente a 58,32 de SR2 permite al investigador estimar el coste de eliminar una capa en arquitecturas conservativas.
- Analisis de dinamica de optimizacion: el modelo documenta la ganancia de la fase de decaimiento del learning rate (0,142 nats) y su relacion con la suma de raices cuadradas del segundo momento almacenado por AdamW, util para validar teorias del schedule WSD.
- Reproduccion de experimentos de fisica informada en PLN: al ser un modelo lagrangiano con potencial escalar, permite estudiar si principios conservativos (integracion simpatetica, metricas de Jacobi) producen representaciones utiles para texto.
- Educacion e docencia en IA: el modelo es pequeno (76,5 M de parametros, 0,6 GB de repositorio), se entrena en 5,65 horas en una A100 y usa datos publicos (OpenWebText), lo que lo hace adecuado como ejemplo practico de modelos no transformer.
- Linea base para investigacion de eficiencia energetica: al no tener atencion cuadratica y usar un integrador de coste lineal por capa, es un sustrato para estudiar compromisos entre profundidad, coste computacional y calidad de modelado.

## Benchmarks y rendimiento

Datos declarados por el autor (metricas no verificadas) en `model-index`:

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| Skylion007/openwebtext | validation | Perplejidad (bloque 512, establecida, media de las tres ultimas evaluaciones de 500 pasos) | 69,15 |

Comparacion con los modelos de la misma escalera, segun la model card:

| Modelo | Perplejidad establecida | Diferencia de SR2-L1 frente a el | Ratio frente a GPT-2 |
|---|---:|---:|---:|
| SR2-L1 (este modelo, L = 1) | 69,15 | - | 1,388x |
| SR2 (mismo modelo, L = 2) | 58,32 | +18,6% | 1,171x |
| Brazo gpt2-matched | 49,81 | +38,8% | 1,000x |

Datos adicionales de la model card:

- Perplejidad de las tres ultimas evaluaciones: 68,96, 68,71 y 69,78; mejor valor 67,77 en el paso 31.000.
- La segunda capa vale 0,170 nats de perplejidad establecida. Antes del decaimiento (media de los pasos 19.000 a 21.000), SR2-L1 marca 79,67 y SR2 70,73 (+12,6%).
- La ventaja de SR2-L1 al principio del entrenamiento se invierte hacia el paso 8.000: en la ventana 500-1.500 esta un 2,0% por debajo de SR2, y en la ventana 30.500-32.500 queda un 18,9% por encima.
- Ganancia de decaimiento del learning rate: 0,142 nats en SR2-L1 frente a 0,193 en SR2 (separadas por unas 2,4 errores estandar).
- Predicciones pre-registradas: L1a acertada (69,15, +18,6%), L1b fallada (+30,0% esperado, no observado), L1c acertada (0,142 frente al umbral de 0,163).

## Requisitos de hardware

- Memoria: el repositorio pesa 0,6 GB; el entrenamiento registro un pico de 19,2 GB y la evaluacion 20,7 GB sobre una A100, cifras que incluyen estados del optimizador y activaciones. La inferencia en precisión nativa (fp32, 76,5 M de parametros, unos 306 MB de pesos) es viable en cualquier GPU consumer de 4 GB o mas, aunque no hay medidas de inferencia publicadas.
- GPU recomendadas: A100 para reproducir el entrenamiento (5,65 horas, 0,63 s por paso). Para inferencia, cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es suficiente por tamano.
- GPU consumer: si cabe en tarjetas de gama media y alta con 4-6 GB de VRAM; no se han publicado cifras de latencia ni de throughput para confirmar un minimo exacto.
- Opciones de despliegue: la model card solo declara la libreria `pytorch`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no haber bloques de atencion ni pesos GGUF, las herramientas estandar basadas en transformers probablemente no soporten el modelo sin codigo especifico.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText val) | Arquitectura | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| SR2-L1 (este) | 76,5 M | bloques de 512 en entrenamiento; longitud maxima no disponible | 69,15 | Conservativa, 1 capa, sin atencion | CC-BY-4.0 | HF: dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2 |
| SR2 (gemelo) | 76,6 M aprox. (26.626 mas) | bloques de 512 | 58,32 | Conservativa, 2 capas, sin atencion | CC-BY-4.0 | HF: dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2 |
| gpt2-matched | no disponible | bloques de 512 | 49,81 | Transformer (referencia) | no disponible en la busqueda | HF: dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched |
| GPT-2 (referencia) | 124 M (segun la model card, solo se reporta el ratio 1,000x) | 1.024 en el GPT-2 original | normalizada a 1,000x | Transformer decoder | MIT (no declarado en la informacion) | ampliamente disponible |

La comparativa se limita a los brazos de la misma escalera de investigacion; no se dispone en la informacion proporcionada de otros modelos conservativos o de atencion lineal comparables publicados.

## Limitaciones y advertencias

- Sesgos: entrenado exclusivamente sobre OpenWebText, corpus web en ingles con los sesgos tipicos de esta fuente; no hay evaluaciones de sesgo ni de toxicidad disponibles.
- Alucinacion: el modelo no ha recibido alineamiento (no hay RLHF ni DPO documentados), por lo que puede generar afirmaciones falsas con fluidez; su GV 69,15 indica ademas una calidad de modelado muy por debajo de GPT-2 emparejado (1,388x frente a 1,000x).
- Idiomas y contexto: solo ingles. La longitud de contexto no se documenta fuera de los bloques de entrenamiento de 512 tokens; no hay evidencia de generalizacion a secuencias mas largas.
- Licencia: CC-BY-4.0 permite uso comercial y modificaciones con atribucion, pero el modelo se publica como artefacto de investigacion sin garantia de idoneidad; conviene citar y revisar las condiciones de atribucion.
- Estado de las metricas: la perplejidad declarada en el `model-index` tiene `verified: false`; las cifras provienen de evaluaciones internas del autor (media de las tres ultimas evaluaciones de 500 pasos).
- Caveat de produccion: es un modelo experimental sin soporte en herramientas de inferencia estandar; su arquitectura sin atencion exige codigo de inferencia especifico. No hay datos de cuantizacion, latencia ni estabilidad numerica en despliegue.
- Dependencia de resultados del autor: los datos de comparacion (SR2, gpt2-matched) provienen de la misma model card y del mismo autor; no se han reproducido de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- SR2 (modelo gemelo de dos capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 (ladder con gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de investigacion SR2-L1 y ruido de decaimiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR2_L1_and_Decay_Noise.md#sr2-l1-setup
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Nota: la busqueda web solo devolvio un resultado no relacionado con el modelo (precio del token JUP en FXEmpire), por lo que no se incluyen enlaces adicionales.
