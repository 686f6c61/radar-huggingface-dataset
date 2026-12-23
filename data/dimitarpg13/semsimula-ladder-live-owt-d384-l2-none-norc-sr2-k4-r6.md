# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6

## Resumen
semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6 es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por dimitarpg13 dentro de su línea de investigación semsimula. No es un transformer: carece de bloques de atención y se basa en un potencial escalar V_θ que impulsa cada token a lo largo de direcciones definidas por un banco de pozos (well bank) con mecánica lagrangiana y geometría riemanniana. El modelo corresponde a la Generación 3 de la escalera de ablaciones del autor, que investiga si un banco más pequeño de pozos de mayor rango puede sustituir al banco de SR2.

Concretamente, esta variante K4-R6 usa cuatro pozos de rango 6 (24 direcciones) en lugar de los ocho pozos de rango 4 (32 direcciones) de SR2, lo que reduce los parámetros del potencial en 11.810.308 y sitúa el total en 64.761.802 parámetros. Se entrenó sobre OpenWebText con un presupuesto de 532.480.000 tokens y alcanza una perplejidad de validación de 59,61 (frente a 58,32 de SR2, un +2,2%). Su relevancia es puramente investigadora: sirve como brazo de un estudio preregistrado sobre el papel de los pozos en modelos conservativos no-transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, "conservative language model" con potencial escalar V_θ, mecánica lagrangiana, integrador exacto damped-oscillator (BAOAB), geometría riemanniana (métrica de Jacobi); sin bloque de atención |
| Parametros totales | 64.761.802 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluación a block 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,5 GB |

## Arquitectura y entrenamiento
El modelo pertenece a la familia "semsimula" y se describe como un modelo de lenguaje conservativo: en lugar de una pila de bloques transformer con atención, la dinámica de generación se formula como un sistema físico con un potencial escalar V_θ. Los modos rígidos se integran como osciladores amortiguados exactos mediante el integrador BAOAB (del esquema CFC), y el potencial se organiza en un banco de pozos (wells) que empujan el token a lo largo de un conjunto de direcciones. En esta variante K4-R6 hay 4 pozos de rango 6, es decir, 24 direcciones, frente a las 32 de SR2 (8 pozos de rango 4). El banco de pozos concentra la mayor parte de los parámetros del modelo: 23.616.772 parámetros en V_θ, frente a 35.427.080 en SR2.

El entrenamiento usó OpenWebText con el mismo corpus, tokenizador, semilla y planificación que el resto de modelos de la escalera, con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512). Se ejecutó en una A100 de 40 GB durante 9,95 horas (1,10 s por paso), con memoria pico de 31,2 GB en entrenamiento y 30,6 GB en evaluación. No hubo pasos omitidos; la norma global del gradiente superó 1,0 en 1 de 650 pasos registrados (paso 300, valor 1,04, en warm-up). El autor documenta un estudio preregistrado (llamadas KS1–KS5, confirmadas el 2026-11-15 antes del entrenamiento) sobre el papel de los pozos y las direcciones en cada capa.

## Capacidades
- Generación de texto en inglés mediante dinámica conservativa con integrador exacto.
- Modelo de investigación para ablaciones de mecanismo (well screen) y estudios de escalera (ladder study).
- Evaluación de perplejidad sobre OpenWebText (split de validación).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking" (etiquetas think) en la información disponible.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso
- Investigación en arquitecturas no-transformer: sirve como punto de comparación controlado frente a SR2 (8×4) y K2-R6 (2×6) para medir el efecto del número de pozos y su rango en la perplejidad, con presupuesto de tokens idéntico.
- Estudios de ablación de mecanismos: las lecturas de eliminación de pozos y proyección de direcciones (por ejemplo, mantener 3 pozos en la capa 0 cuesta +29,5%) permiten analizar qué componentes del potencial son críticos.
- Reproducción de experimentos preregistrados: el modelo forma parte de una escalera con llamadas KS1–KS5 documentadas, útil para validar metodologías de investigación reproducible.
- Benchmarking de modelos energy-based y physics-informed: como referencia de perplejidad (59,61) frente a un modelo GPT-2-matched (49,81) en el mismo corpus y presupuesto.
- Docencia y divulgación sobre modelos conservativos: ilustra cómo se integra un potencial escalar con mecánica lagrangiana y geometría riemanniana en generación de texto.
- Análisis de eficiencia de parámetros: con 64,76 M de parámetros y 0,5 GB de repo, es ligero para experimentos de laboratorio en una sola GPU A100.

## Benchmarks y rendimiento

| Modelo | Pozos × rango | Direcciones | Parámetros V_θ | PPL settled (OpenWebText val) | vs GPT-2 |
|---|---:|---:|---:|---:|---:|
| Este modelo (K4-R6) | 4 × 6 | 24 | 23.616.772 | 59,61 | 1,197× |
| SR2 (Gen 3) | 8 × 4 | 32 | 35.427.080 | 58,32 | 1,171× |
| K2-R6 (Gen 3) | 2 × 6 | 12 | 11.810.306 | 65,12 | 1,307× |
| gpt2-matched | — | — | — | 49,81 | 1,000× |

- PPL settled = media de las tres últimas evaluaciones de 500 pasos a block 512 (59,52; 59,68; 59,65). Mejor valor: 57,71 en el paso 31.000 (SR2: 56,49 en el mismo paso).
- La brecha frente a SR2 es de +0,0219 nats con desviación estándar de 0,0007 en las últimas siete evaluaciones.
- El modelo lidera en la fase estable (−0,017 nats de media entre los pasos 5.000 y 21.000) y SR2 lo supera a partir de aproximadamente el paso 10.000.
- Lecturas de eliminación en el mejor checkpoint (paso 31.000, 16 ventanas de validación): capa 0, mantener 1/2/3 pozos más fuertes cuesta +1.293% / +249% / +29,5%; forzar peso del pozo 0 al 89,7% y los demás al 3,4–3,5%; proyectar sobre 16/18/20/22 direcciones compartidas cuesta +12,3% / +7,0% / +3,7% / +1,4%. Capa 1: mantener 1 pozo −0,0%; proyectar sobre 4 direcciones +17,2%, sobre 6 −0,0% (SR2 necesita 8).

## Requisitos de hardware
- Entrenamiento: una A100 40 GB, 9,95 horas para 32.500 pasos (1,10 s/paso), memoria pico 31,2 GB.
- Evaluación: memoria pico 30,6 GB.
- Inferencia: no se documenta VRAM estimada para inferencia en la información disponible; con 64,76 M de parámetros y repo de 0,5 GB, el peso en precisión completa es del orden de cientos de MB, pero no hay datos oficiales de cuantización ni de despliegue.
- GPU recomendadas: A100 40 GB para entrenamiento; no se especifican GPU consumer compatibles.
- Opciones de despliegue: no disponible (solo se indica librería pytorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (K4-R6) | 64,76 M | no disponible (eval a 512) | 59,61 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| SR2 (Gen 3) | 76,57 M (implícito: 64,76 M + 11,81 M) | no disponible | 58,32 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| K2-R6 (Gen 3) | no disponible | no disponible | 65,12 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face (dimitarpg13) |

## Limitaciones y advertencias
- Modelo de investigación: no está pensado para producción ni para tareas generales; su uso principal es la ablación de mecanismos.
- Solo inglés; no hay evidencia de capacidades multilingües.
- Perplejidad peor que SR2 (+2,2%) y que gpt2-matched (+19,7%); la llamada preregistrada KS1 (quedar dentro del +2% de SR2) resultó MISS por 0,12.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de 64,76 M de parámetros entrenado con 532,48 M de tokens, su calidad de generación es limitada.
- Las lecturas de eliminación de pozos y direcciones sin reentrenamiento sobreestiman lo que perdería un modelo entrenado con el banco más pequeño, según advierte el propio autor.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo es experimental y no se documentan garantías de estabilidad.
- No se documentan métodos de cuantización ni formatos GGUF, lo que dificulta el despliegue en hardware consumer.
- La longitud de contexto efectiva no está especificada; la evaluación se realiza a block 512.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- SR2 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- K2-R6 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6
- gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de well screen y precisión: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Well_Screen_and_Precision.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
