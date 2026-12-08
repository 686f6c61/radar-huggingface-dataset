# alifejon/kanana-1.5-2.1b-looped-ttc-v2

## Resumen

Kanana-1.5-2.1B Looped-TTC-v2 es una variante experimental del modelo Kanana-1.5-2.1B-Instruct-2505 de Kakao Corp, publicada por el usuario alifejon. El modelo original es un transformer Llama de 32 capas con 2.087 millones de parametros; esta version lo transforma en un transformer con bucle (looped transformer) en el que las capas centrales se ejecutan un numero variable de veces (`k`) en tiempo de inferencia, aplicando lo que el autor denomina test-time compute sobre una arquitectura congelada en gran parte.

La innovacion central es que, con `k = 1`, el modelo es matematicamente identico al original (diferencia maxima de logits de 0.000000), mientras que con `k = 2` y `k = 3` se activan compuertas selectivas por token (`SelectiveLoopGate`) y una LoRA recurrente compartida de rango 32, lo que anade solo 12,41 millones de parametros (+0,59 %). El entrenamiento se realizo con un anclaje KL a la distribucion de `k = 1` sobre datos bilingues fuera de dominio.

El modelo esta empaquetado exclusivamente para MLX (Apple Silicon) y se distribuye con licencia Apache-2.0, heredada del modelo base. Su relevancia actual radica en que demuestra que es posible aumentar la profundidad efectiva de un modelo pequeno en tiempo de inferencia con un coste parametral minimo, obteniendo mejoras medibles en benchmarks de razonamiento y ciencia en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Llama de 32 capas con nucleo recurrente L15..L22) |
| Parametros totales | 2.099.391.232 (2.099,4 M) |
| Parametros activos | No aplica (no es MoE); overhead del bucle: +12,41 M (+0,59 %) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; el repo ocupa 4,2 GB) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, libreria MLX |

## Arquitectura y entrenamiento

El modelo parte de un transformer Llama estandar de 32 capas. Mediante diagnosticos de Block Influence se identifico el bloque central L15..L22 como el de menor influencia (BI medio en coreano de 0,0987) y se convirtio en un nucleo recurrente de 8 capas compartidas que se ejecuta `k` veces. La estructura queda dividida en un prelude congelado (L0..L14, 15 capas), el nucleo recurrente (L15..L22) y una coda congelada (L23..L31, 9 capas). Con `k = 1` se ejecutan 32 capas efectivas y el resultado es identico al modelo original; con `k = 2` y `k = 3` se alcanzan 40 y 48 capas efectivas respectivamente, activando una compuerta selectiva por token inicializada a identidad exacta, inyeccion de entrada y una LoRA recurrente compartida de rango 32.

El entrenamiento (uptraining) consistio en 350 pasos sobre datos estrictamente fuera de dominio de razonamiento y QA cientifico bilingue (AlpacaGPT4-Ko, KOpen-Platypus, SciQ-train y GSM8K-train), sin usar ko_wikidata, WikiText-2 ni ningun benchmark de evaluacion. La funcion de perdida combina un termino de anclaje KL (`0.75 · KL(p_{k=1} || p_k)`) sobre todos los tokens y una entropia cruzada (`0.25 · CE`) sobre los tokens de respuesta, lo que preserva el comportamiento del modelo base mientras se ensena al nucleo a aprovechar las iteraciones adicionales.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento multi-paso mediante profundidad efectiva variable en tiempo de inferencia (`k = 1`, `k = 2`, `k = 3`).
- Razonamiento matematico basico (el ejemplo de la model card es un problema aritmetico de suma y resta).
- QA de ciencia y conocimiento general (evaluado en ARC-Easy y HAE-RAE).
- Comprension lectora y tareas de inferencia linguistica (KoBEST, con subconjuntos BoolQ y WiC).
- Ajuste de velocidad/calidad en tiempo de ejecucion seleccionando el numero de bucles.
- No se documenta soporte de tool calling, function calling ni modo thinking explicito.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Razonamiento aritmetico y problemas de palabras en coreano: usar `k = 2` o `k = 3` permite al modelo iterar sobre el nucleo recurrente y resolver problemas de varios pasos con mayor precision que el modelo base, segun los resultados en ARC-Easy (+9,75 puntos porcentuales con `k = 2`).
- QA cientifico en coreano: el modelo fue entrenado con SciQ-train y evaluado en HAE-RAE y ARC-Easy, por lo que es adecuado para asistentes de estudio o tutoria en materias cientificas.
- Evaluacion de investigacion sobre test-time compute: sirve como banco de pruebas reproducible para estudiar el efecto de la profundidad efectiva en modelos pequenos, con codigo y 10 hipotesis publicadas en el repositorio de GitHub del autor.
- Prototipado local en Apple Silicon: al estar empaquetado en MLX, permite ejecutar inferencia en un Mac con M2 Max a 51,5 tok/s con `k = 2`, util para demos y desarrollo sin GPU dedicada.
- Clasificacion y respuesta a preguntas de opcion multiple: los benchmarks KMMLU y KoBEST sugieren utilidad en tareas de examen y evaluacion de conocimiento.
- Generacion de texto bilingue coreano-ingles en entornos con restricciones de memoria: con 2,1 mil millones de parametros y 4,2 GB en bfloat16, cabe en equipos de gama alta de consumo.
- Comparacion controlada de profundidad: el fallback exacto a `k = 1` permite usar el mismo checkpoint como baseline y como modelo aumentado, util en experimentos de ablacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion 100 % fuera de dominio):

| Modelo / profundidad | Parametros | Profundidad efectiva | Ko-Wiki PPL | WikiText-2 PPL | KMMLU (800) | KoBEST Avg (1250) | KoBEST BoolQ / WiC | HAE-RAE 1.1 (600) | ARC-Easy (400) | Media 4-bench | Decodificacion (tok/s, M2 Max) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Standard-32L (`k=1`, original) | 2.087,0 M | 32L | 4,37 | 17,98 | 43,25 % | 79,76 % | 87,6 / 74,0 % | 68,83 % | 64,25 % | 64,02 % | 66,3 |
| Looped-TTC v2 (`k=2`) | 2.099,4 M (+0,59 %) | 40L | 3,80 (-13,1 %) | 17,15 (-4,6 %) | 43,12 % | 80,08 % (+0,32) | 88,0 / 75,6 % | 68,00 % | 74,00 % (+9,75) | 66,30 % (+2,28 pp) | 51,5 |
| Looped-TTC v2 (`k=3`) | 2.099,4 M (+0,59 %) | 48L | 3,79 (-13,4 %) | 17,14 (-4,7 %) | 43,12 % | 80,08 % (+0,32) | 88,0 / 75,6 % | 68,00 % | 74,25 % (+10,00) | 66,36 % (+2,34 pp) | 41,7 |

Segun el autor, `k = 2` captura aproximadamente el 97 % de la ganancia de precision con una velocidad de 51,5 tok/s, mientras que `k = 3` anade una mejora marginal a costa de bajar a 41,7 tok/s.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 4,2 GB en bfloat16; en inferencia se necesita espacio adicional para cache KV, no cuantificado en la informacion disponible.
- GPU recomendadas: el modelo esta empaquetado para MLX, por lo que el hardware objetivo es Apple Silicon (M1, M2, M3, M4); los benchmarks se realizaron en un M2 Max.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM si se convierte a otros formatos, aunque no se documenta dicha conversion.
- Opciones de despliegue: MLX con el codigo `looped_llama.py` incluido en el repo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 66,3 tok/s (`k = 1`), 51,5 tok/s (`k = 2`) y 41,7 tok/s (`k = 3`) en M2 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-1.5-2.1B Looped-TTC-v2 | 2.099,4 M | No disponible | Looped transformer con test-time compute (MLX) | Apache-2.0 | Hugging Face (MLX) |
| Kanana-1.5-2.1B-Instruct-2505 (base) | 2.087,0 M | No disponible | Transformer Llama estandar de 32 capas | Apache-2.0 | Hugging Face |
| Modelos looped comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de otras alternativas de la misma categoria para una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo experimental de un autor individual (alifejon), no una publicacion oficial de Kakao Corp; el modelo base si es de Kakao.
- Solo soporta coreano e ingles; no se documenta cobertura de otros idiomas.
- Empaquetado exclusivamente para MLX y Apple Silicon; no hay pesos GGUF ni safetensors genericos listos para vLLM o llama.cpp.
- La longitud de contexto no se especifica en la model card.
- Riesgo de alucinacion inherente a un modelo de 2,1 mil millones de parametros, especialmente en tareas de conocimiento factual.
- El entrenamiento se realizo con solo 350 pasos sobre un conjunto limitado de datos; el autor no documenta evaluaciones de sesgo.
- La ganancia en KMMLU es ligeramente negativa con `k = 2` y `k = 3` (43,12 % frente a 43,25 %), lo que indica que el bucle no mejora todas las tareas.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos del checkpoint original de Kakao.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El rendimiento medido corresponde a un unico hardware (M2 Max); no hay datos de latencia en otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alifejon/kanana-1.5-2.1b-looped-ttc-v2
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Repositorio de codigo, hipotesis H1-H10 e informe cross-scale: https://github.com/alifejon/looped-transformer
