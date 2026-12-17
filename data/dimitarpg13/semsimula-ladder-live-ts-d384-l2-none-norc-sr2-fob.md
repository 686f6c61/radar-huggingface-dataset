# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula, un estudio sistemático (ladder study) sobre modelos de lenguaje conservativos basados en mecánica lagrangiana. El modelo emplea una arquitectura no transformer, sin mecanismo de atención, con inferencia de memoria constante y un potencial escalar que rige la dinámica de las representaciones. Tiene 384 dimensiones de modelo (d384) y 2 capas (l2), y se entrena sobre el corpus TinyStories.

Este checkpoint concreto forma parte de un experimento pre-registrado que compara dinámicas de primer orden frente a segundo orden. En concreto, es la variante de primer orden verdadero (FO-b, "true first-order gradient flow") de la arquitectura SR2 sobre TinyStories, sin pozos de potencial ("no wells") y con semilla 0. El objetivo del estudio es determinar si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma rinde igual. La conclusión declarada por el autor es que el segundo orden gana también en TinyStories sin pozos (5,28 frente a 5,16 de perplejidad, un +2,3 %).

El modelo es relevante como evidencia empírica en la investigación de arquitecturas alternativas a los transformers: demuestra que es posible entrenar modelos de lenguaje sin atención con memoria constante, y cuantifica el coste de eliminar la dinámica de segundo orden. No obstante, es un artefacto de investigación con 315 millones de tokens de entrenamiento y un rendimiento muy inferior a un GPT-2 emparejado en los mismos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula SR2: modelo de lenguaje conservativo, no transformer, sin atención, con potencial escalar y dinámica de primer orden (gradient flow), inferencia de memoria constante |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos PyTorch (librería pytorch); tamaño del repositorio 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un "conservative language model" basado en un potencial escalar dentro de un marco de mecánica lagrangiana. Sus etiquetas indican geometría riemanniana (geodésicas de Riemann, métrica de Jacobi), potencial gaussiano anisótropo, espacio de Fock, integrador BAOAB y formulación completamente conservativa. La variante FO-b impone un flujo de gradiente de primer orden verdadero: los modos rígidos se relajan de forma exacta y no existe variable de velocidad en ningún punto de la red. Esto se diferencia de la variante FO-a, que mantiene la rotación de los modos rígidos dentro de cada capa.

El entrenamiento se realizó sobre TinyStories con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión, usando el schedule WSD del ladder durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. La curva de aprendizaje es idéntica a la de SO-TS y FO-TS, comenzando en el paso 0 con semilla 0. No se menciona RLHF ni DPO; el entrenamiento es de modelado de lenguaje autoregresivo puro. Las etiquetas también mencionan OpenWebText y ablaciones de mecanismo dentro del estudio global, aunque este checkpoint concreto se entrena solo con TinyStories.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a narrativas cortas y simples propias del corpus TinyStories.
- Modelado de lenguaje con perplejidad de validación de 5,2767 en bloque de 512 tokens (media de las tres últimas evaluaciones cada 500 pasos).
- Inferencia de memoria constante gracias a la ausencia de mecanismo de atención.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declara capacidad multilingüe: solo inglés.
- No se declara visión, audio, modo de pensamiento ni capacidades multimodales.
- El modelo está diseñado como objeto de estudio experimental (ablación de primer frente a segundo orden), no como asistente generalista.

## Casos de uso

- Investigación en arquitecturas alternativas a transformers: sirve como punto de referencia controlado para medir el efecto de eliminar la dinámica de segundo orden en un modelo conservativo, manteniendo constante el presupuesto de tokens y el schedule de aprendizaje.
- Reproducción de experimentos pre-registrados: el checkpoint permite verificar la predicción TS1 del estudio First_vs_Second_Order_Series, que anticipaba que FO-b-TS quedaría dentro de ±2 % de SO-TS y que resultó fallida por un margen estrecho.
- Estudio de inferencia de memoria constante: al no usar atención, el modelo es útil para analizar el coste de memoria y el comportamiento de la generación en contextos de recursos muy limitados.
- Generación de texto sintético para TinyStories: puede emplearse para producir continuaciones de cuentos simples en inglés y comparar la calidad narrativa frente a la variante de segundo orden SO-TS.
- Ablaciones de mecanismo: su condición "no wells" (sin pozos de potencial) lo convierte en la línea base contra la que se mide el efecto de añadir pozos de modo Poisson (PM2) en los modelos emparejados.
- Docencia y divulgación sobre modelos basados en energía: ilustra de forma concreta cómo un potencial escalar y una dinámica de gradiente pueden sustituir al mecanismo de atención en un modelo de lenguaje.
- Evaluación comparativa con transformers emparejados: permite cuantificar la brecha de rendimiento frente a un GPT-2 entrenado con los mismos tokens y schedule (4,47 de perplejidad, un 18,0 % por delante de este modelo).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| text-generation | TinyStories | validation | Perplejidad (bloque 512, asentada; media de las tres últimas evaluaciones cada 500 pasos) | 5,2767 |

Datos adicionales aportados en la model card:

| Comparacion | Segundo orden | Primer orden | Diferencia del primer orden frente al segundo |
|---|---:|---:|---:|
| OpenWebText, sin pozos (532,5M tokens) | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9 % |
| TinyStories, primer orden entre capas FO-a, sin pozos (315M tokens) | SO-TS: 5,16 | FO-TS: 5,13 | −0,6 % |
| TinyStories, primer orden verdadero FO-b, sin pozos (315M tokens) | SO-TS: 5,16 | FO-b-TS (este modelo): 5,28 | +2,3 % |
| TinyStories, con 2 pozos de modo Poisson (315M tokens) | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5 % |
| Código Python, primer orden verdadero FO-b, sin pozos (315M tokens) | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Código Python, con 2 pozos de modo Poisson (315M tokens) | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |

Notas del autor: la perplejidad asentada de este modelo es 5,28 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,35, 5,23 y 5,25); el mejor valor fue 5,10 en el paso 16.500. La evaluación se hace sobre los primeros 2 millones de tokens del split de validación de TinyStories, con una variabilidad de aproximadamente ±0,06. El emparejamiento por paso frente a SO-TS da +1,97 % durante la fase estable y +1,4 % tras el paso 15.000, donde el emparejamiento es débil. Frente a un GPT-2 emparejado en los mismos tokens y schedule (4,47), este modelo queda un 18,0 % por detrás. La predicción pre-registrada TS1 (FO-b-TS dentro de ±2 % de SO-TS) se declaró fallida por un margen estrecho.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que los pesos en precisión original caben holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no disponibles; por el tamaño del repositorio, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (el tamaño del checkpoint es de 0,3 GB).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo se distribuye como pesos PyTorch y su arquitectura no transformer probablemente requiera código propio del autor.
- Latencia y throughput estimados: no disponibles. La arquitectura declara inferencia de memoria constante, pero no se aportan cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad TinyStories (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-TS) | no disponible | no disponible | 5,28 (asentada) | cc-by-4.0 | Hugging Face |
| SO-TS (segundo orden, mismo estudio) | no disponible | no disponible | 5,16 | cc-by-4.0 | Hugging Face |
| FO-TS (primer orden entre capas, FO-a) | no disponible | no disponible | 5,13 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado (mismos tokens y schedule) | no disponible | no disponible | 4,47 | no disponible | Hugging Face |

La comparación relevante es interna al estudio: este modelo queda un 2,3 % por detrás de su pareja de segundo orden SO-TS, es ligeramente peor que la variante FO-a (5,13) y queda un 18,0 % por detrás del GPT-2 emparejado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento con TinyStories produce un modelo de vocabulario y estilo muy restringidos, con narrativas infantiles simples.
- Riesgo de alucinación: no se evalúa; el modelo está entrenado con 315 millones de tokens y su capacidad de conocimiento factual es mínima.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no se documenta y las evaluaciones se realizan a bloque de 512 tokens.
- Restricciones de licencia: cc-by-4.0 permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Caveats para producción: es un checkpoint experimental de un estudio de ablación, con perplejidad un 18 % peor que un GPT-2 emparejado; no se documentan formatos de cuantización, integraciones de despliegue ni soporte de tool calling. Las métricas del model-index están marcadas como no verificadas y proceden del propio autor. La evaluación de TinyStories tiene una variabilidad de ±0,06, y parte del emparejamiento por paso con SO-TS es débil tras el paso 15.000.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Pareja de segundo orden SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Variante FO-a (primer orden entre capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Variante con pozos de modo Poisson (PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Variante FO-b con pozos (FO-b-PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Pareja OpenWebText sin pozos (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante FO-b OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Pareja de código Python (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante FO-b de código Python: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Variante PM2 de código Python: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante FO-b-PM2 de código Python: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Colección First-vs-Second-Order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas del estudio (pre-registro): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
