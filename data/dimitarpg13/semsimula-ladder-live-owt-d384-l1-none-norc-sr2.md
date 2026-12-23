# dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l1-none-norc-sr2` (abreviado SR2-L1) es un modelo de lenguaje de investigacion desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana, sin bloques de atencion, entrenado sobre OpenWebText en ingles. Forma parte de un estudio de ablacion en escalera ("ladder study") preregistrado que compara variantes de la misma arquitectura cambiando la profundidad, el integrador y el presupuesto de tokens.

La variante SR2-L1 es la version de una sola capa del modelo SR2 (dos capas), con el mismo presupuesto de entrenamiento (532,48 millones de tokens), el mismo corpus, tokenizador y semilla. Su proposito es medir el valor marginal de la segunda capa de la arquitectura conservativa. Con 76.545.484 parametros, alcanza una perplejidad de validacion de 69,15 en el bloque 512 de OpenWebText, frente a 58,32 de SR2 y 49,81 de la variante emparejada con GPT-2.

Es relevante para investigadores interesados en arquitecturas alternativas al transformer (energy-based models, modelos fisico-informados, integradores exactos de osciladores amortiguados) y en metodologia de ablacion controlada con presupuesto de tokens igualado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (scalar-potential, lagrangian mechanics, energy-based); sin bloques de atencion; integrador exacto (BAOAB) de osciladores amortiguados; espacio de Fock; potencial gaussiano anisotropo; metrica de Jacobi / geodesicas riemannianas |
| Parametros totales | 76.545.484 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (libreria pytorch; repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la generacion 3 de SemSimula y usa una formulacion conservativa: el estado se integra como un sistema de osciladores amortiguados con un integrador exacto (BAOAB) en lugar de apilar capas de atencion. Incluye un banco de pozos en el potencial Vθ (35.425.160 parametros, compartido entre capas en SR2 y usado por la unica capa en SR2-L1), un banco de registro en espacio de Fock y una metrica de Jacobi para geodesicas riemannianas. La etiqueta "l1" indica una capa, con un unico paso de integracion de tiempo T = 8 (Δt = 8), frente a dos pasos de 4 en SR2.

El entrenamiento se realizo sobre OpenWebText (split de entrenamiento) con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo que el resto de modelos de la tabla comparativa. El schedule es WSD (warm-up, fase estable larga al learning rate pico y decaimiento hasta el suelo). No se menciona RLHF ni DPO. El run completo duro 5,65 horas en una A100 (0,63 s por paso), con pico de memoria de 19,2 GB en entrenamiento y 20,7 GB en evaluacion, 0 pasos descartados y 5 de 650 pasos registrados con norma de gradiente global superior a 1,0 (todos en el warm-up, maximo 1,34).

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Modelado de lenguaje a nivel de token con evaluacion de perplejidad sobre OpenWebText.
- Capacidad de investigacion: sirve como brazo de ablacion para medir el efecto de la profundidad en modelos conservativos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue (solo ingles).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: el modelo permite reproducir y extender el estudio de escalera de SemSimula comparando profundidad, integrador y presupuesto de tokens bajo condiciones controladas.
- Ablacion de profundidad en modelos conservativos: al compartir datos, semilla y presupuesto con SR2, se usa para cuantificar el valor de la segunda capa (0,170 nats de perplejidad en el resultado publicado).
- Estudio de schedules de learning rate: el modelo forma parte de la comparacion de ganancia por decaimiento (0,142 nats frente a 0,193 de SR2), util para validar predicciones teoricas sobre ruido de gradiente en AdamW.
- Analisis de integradores fisicos: al usar BAOAB con un paso unico de T = 8, sirve para estudiar estabilidad y precision de integradores exactos en modelos de lenguaje.
- Generacion de texto de proposito general en ingles: aunque su perplejidad es superior a la de GPT-2 emparejado (1,388×), puede usarse en tareas de generacion sin requisitos de calidad de produccion.
- Docencia y divulgacion: como ejemplo reproducible de modelo de lenguaje no transformer con pesos publicos y codigo de entrenamiento asociado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Perplejidad de validacion (bloque 512, settled) | Relativo a este modelo | Relativo a GPT-2 |
|---|---:|---:|---:|
| SR2-L1 (este modelo, L = 1) | 69,15 | — | 1,388× |
| SR2 (L = 2, Gen 3) | 58,32 | +18,6% | 1,171× |
| gpt2-matched | 49,81 | +38,8% | 1,000× |

Notas del autor: "settled" es la media de las tres ultimas evaluaciones (68,96; 68,71; 69,78); el mejor valor fue 67,77 en el paso 31.000. Antes del decaimiento (media de los pasos 19.000 a 21.000), este modelo registro 79,67 frente a 70,73 de SR2 (+12,6%). La ganancia por decaimiento fue de 0,142 nats frente a 0,193 de SR2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta 20,7 GB de pico durante la evaluacion en entrenamiento, lo que da una referencia del orden de magnitud para pesos en precision de entrenamiento.
- GPU recomendadas: A100 (usada en el entrenamiento, 19,2 GB de pico en entrenamiento).
- Cabe en GPU consumer: no disponible; con 76,5 M de parametros, en cuantizacion de 16 bits los pesos ocuparian aproximadamente 153 MB, pero no se documentan formatos de cuantizacion ni pruebas en GPU consumer.
- Opciones de despliegue: no disponible (libreria pytorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible; el unico dato de rendimiento es 0,63 s por paso de entrenamiento en una A100 con lote de 32 × 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-L1 (este modelo) | 76.545.484 | no disponible | 69,15 | cc-by-4.0 | Hugging Face |
| SR2 (L = 2) | 76.572.110 (26.626 mas que SR2-L1) | no disponible | 58,32 | no disponible en la informacion | Hugging Face |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible en la informacion | Hugging Face |
| GPT-2 (referencia del autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todas las comparaciones se limitan a perplejidad sobre OpenWebText.

## Limitaciones y advertencias

- Es un modelo de investigacion: la model card lo etiqueta como "research" y forma parte de un estudio de ablacion, no de un producto listo para produccion.
- Perplejidad notablemente superior a la de GPT-2 emparejado (1,388×), lo que indica una calidad de generacion inferior en tareas generales.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documenta longitud de contexto maxima; las evaluaciones se realizan a bloque 512, por lo que el uso con contextos largos no esta validado.
- No se documentan cuantizaciones ni formatos de despliegue optimizados, lo que complica la integracion en stacks de inferencia habituales.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al entrenarse sobre OpenWebText, hereda los sesgos del corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se documentan terminos adicionales ni garantias.
- Los resultados de benchmarks estan marcados como no verificados ("verified": false) en el model-index.
- Las predicciones del estudio (calls L1a, L1b, L1c) se declaran no confirmadas por el autor antes del decaimiento, lo que introduce incertidumbre metodologica en la interpretacion de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- Modelo SR2 (L = 2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota SR2-L1 y ruido de decaimiento (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR2_L1_and_Decay_Noise.md#sr2-l1-setup
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
