# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix

## Resumen

Este modelo, identificado como `semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix`, es un modelo de lenguaje para generación de código Python desarrollado por el usuario dimitarpg13 dentro de su línea de investigación "semsimula". No es un transformer: se trata de un modelo de lenguaje conservativo de primer orden (FO, first-order) con un potencial escalar, entrenado con mecánica lagrangiana y sin mecanismo de atención. Forma parte de un estudio escalonado ("ladder") pre-registrado que compara variantes de un mecanismo de "pair force" (fuerza de pares) sobre el mismo presupuesto de tokens.

La variante concreta que nos ocupa sustituye el enrutado top-16 por una mezcla de tres términos gaussianos calculada sobre todos los tokens anteriores mediante 256 características aleatorias (random Fourier features) en tiempo lineal, sin red de puntuación ni router. Con 76.586.366 parámetros, entrena sobre 315.392.000 tokens de `codeparrot-clean` y alcanza una perplejidad de validación de 5,69 en bloques de 512 tokens, un 1,26 % por detrás de la variante con fuerza enrutada (5,62) y un 14,76 % por detrás de un GPT-2 emparejado (4,96).

Su relevancia es fundamentalmente de investigación: explora alternativas no-transformer con memoria constante en inferencia y física conservativa, y documenta de forma muy exhaustiva el protocolo experimental (predicciones pre-registradas, comparación emparejada por semilla y batches). No obstante, su rendimiento está por debajo de un transformer de referencia del mismo presupuesto de tokens y no está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo de primer orden (no-transformer, sin atención); potencial escalar con mecánica lagrangiana, dos pozos de modo Poisson, fuerza de pares por mezcla de tres gaussianos mediante random Fourier features (256 características fijas) |
| Parametros totales | 76.586.366 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones usan bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifica formato de fichero concreto |

## Arquitectura y entrenamiento

El modelo pertenece a la familia "semsimula" de modelos de lenguaje conservativos: en lugar de la atención de un transformer, utiliza un potencial escalar con formulación lagrangiana de primer orden, integrado con un esquema BAOAB y geometría riemanniana (geodésicas, métrica de Jacobi). Incorpora dos pozos de modo Poisson ("PM2", poisson-mode registers) y una fuerza de pares ("pair force") que, en esta variante, es una mezcla de tres términos gaussianos sobre la distancia entre cada token y todos los anteriores, evaluada a través de 256 random Fourier features en tiempo lineal. Se elimina así el router top-16 de la variante enrutada, aunque la cabeza de puntuación y la red de distancias de las cabezas permanecen en el modelo sin usarse. El modelo tiene dimensión 384 y 2 capas.

El entrenamiento se realizó en una sola sesión sobre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) del dataset `codeparrot/codeparrot-clean-train`, con el mismo schedule WSD (16.250 pasos más 3.000 pasos a la tasa de aprendizaje mínima), los mismos batches y la misma semilla (seed 0) que la variante enrutada, lo que permite comparaciones emparejadas paso a paso. Se registraron 19.250 pasos en 4,4 horas en una A100 de 80 GB, con un tiempo mediano de 0,80 s por paso y un pico de memoria de 18,9 GB. No se menciona RLHF ni DPO; el entrenamiento es de lenguaje autorregresivo estándar sobre código.

## Capacidades

- Generación de texto y código Python (entrenado exclusivamente sobre código Python de CodeParrot).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,69 en bloques de 512 tokens.
- Inferencia con memoria constante (constant-memory inference) por su naturaleza sin atención.
- Capacidad de razonamiento de primer orden mediante integración conservativa con esquema BAOAB.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Multilingüe: no; solo inglés (y, de hecho, entrenado solo con código Python).

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como punto de comparación controlado frente a transformers del mismo presupuesto de tokens para estudiar si los mecanismos conservativos pueden igualar la perplejidad de la atención.
- Estudio de ablaciones de mecanismos: al compartir datos, schedule, batches y semilla con la variante enrutada y con la variante sin fuerza de pares, permite aislar el efecto de la fuerza de pares por mezcla frente al enrutado top-16.
- Validación de modelos de lenguaje con memoria constante: útil para experimentos donde la memoria de inferencia debe ser fija independientemente de la longitud de la secuencia.
- Reproducción de protocolos pre-registrados: el modelo documenta predicciones hechas antes del entrenamiento, lo que lo hace adecuado para estudios de reproducibilidad y metodología experimental.
- Análisis de dinámica de entrenamiento: sus curvas de perplejidad emparejadas con la variante enrutada permiten estudiar cuándo y cómo se abre la brecha entre mecanismos (en este caso, durante la fase de decaimiento del learning rate).
- Docencia e ilustración de modelos basados en energía: como ejemplo didáctico de modelos de lenguaje conservativos con potencial escalar y fuerzas de pares.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | Fuerza de pares | Parámetros | PPL asentada | Diferencia frente a este modelo |
|---|---|---:|---:|---:|
| **Este modelo** | Mezcla sobre todos los tokens anteriores | 76.586.366 | **5,69** | — |
| FO-b-PM2-CODE | Enrutada: 16 tokens anteriores elegidos por una cabeza de puntuación | 76.572.886 | 5,62 | +1,26 % |
| GPT-2 emparejado (mismos tokens de código, L=8, no en el Hub) | Transformer | No disponible | 4,96 | +14,76 % |

Detalles adicionales del resultado: la PPL asentada es la media de las tres últimas evaluaciones (5,59, 5,70 y 5,79) en los pasos 18.000, 18.500 y 19.000; el mejor valor fue 5,59 en el paso 18.000. La predicción pre-registrada CX1 era aterrizar entre 5,56 y 5,68 (dentro del 1 % de la variante enrutada), y se incumplió (5,69, +1,3 %). Las predicciones CX2 y CX3 quedan pendientes de la variante gemela sin fuerza de pares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico de memoria registrado durante el entrenamiento fue de 18,9 GB en una A100 de 80 GB. Con 76,6 M de parámetros, la inferencia en precisión nativa debería ocupar del orden de unos pocos cientos de MB de pesos, pero no se han publicado mediciones de inferencia.
- GPU recomendadas: el entrenamiento se realizó en una A100 de 80 GB (Colab). No se documentan recomendaciones para inferencia.
- Cabida en GPU de consumo: no se especifica, aunque por el tamaño del modelo (76,6 M de parámetros) es previsible que quepa en GPU de consumo; no hay datos publicados que lo confirmen.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la librería indicada es PyTorch y el pipeline es text-generation.
- Latencia y throughput: no disponible para inferencia. En entrenamiento, 0,80 s por paso (mediana) en A100 80 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (CodeParrot clean, val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (mezcla de fuerza de pares) | 76.586.366 | No disponible (evaluado a 512) | 5,69 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| FO-b-PM2-CODE (fuerza enrutada) | 76.572.886 | No disponible (evaluado a 512) | 5,62 | No disponible en la información | Hugging Face (dimitarpg13) |
| GPT-2 emparejado (L=8, mismos tokens) | No disponible | No disponible | 4,96 | No disponible en la información | No está en el Hub |

No se dispone de comparativas con otros modelos de la misma categoría (modelos conservativos no-transformer) más allá de las variantes de la propia familia semsimula.

## Limitaciones y advertencias

- Rendimiento inferior al transformer de referencia: queda un 14,76 % por detrás del GPT-2 emparejado en perplejidad, y un 1,26 % por detrás de la variante con fuerza enrutada.
- Una sola semilla: la variación entre semillas de entrenamiento no se ha medido; en otra receta de la familia, dos semillas difirieron en 0,016 nats a los 2.000 pasos, más que la brecha observada aquí.
- Predicción pre-registrada incumplida (CX1): el resultado quedó fuera de la banda esperada; las predicciones CX2 y CX3 están pendientes de la variante gemela sin fuerza de pares.
- Entrenado exclusivamente sobre código Python en inglés: no se espera buen rendimiento en lenguaje natural general ni en otros idiomas.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es de investigación y no está validado para producción.
- Riesgo de alucinación: no se ha evaluado; al ser un modelo de 76 M de parámetros entrenado solo con código, es previsible que genere código sintácticamente plausible pero incorrecto con frecuencia.
- Longitud de contexto: no documentada; las evaluaciones se limitan a bloques de 512 tokens.
- No hay soporte documentado de tool calling, agentes, visión ni otras capacidades avanzadas.
- El modelo conserva en su arquitectura la cabeza de puntuación del router y la red de distancias de las cabezas, que no se usan en esta variante, lo que añade parámetros inertes.
- No se han publicado mediciones de inferencia (latencia, throughput, VRAM), solo de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix
- Variante con fuerza enrutada: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Colección "mean-field pair force" (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota de configuración del brazo de mezcla: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
