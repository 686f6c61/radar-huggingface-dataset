# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula ("conservative language models"). No es un transformer: es un modelo de simulación semántica basado en mecánica lagrangiana, con un potencial escalar conservativo y dinámica de primer orden (flujo de gradiente puro, sin término de velocidad ni inercia), pensado para estudiar si el núcleo conservativo de estos modelos necesita dinámica de segundo orden o si basta con una formulación de primer orden.

El modelo tiene dimensión de modelo d=384 y 2 capas (según la nomenclatura `d384-l2`), carece de bloque de atención y se entrena sobre el corpus TinyStories. La versión "none" indica ausencia de pozos de potencial (wells) y "norc" que no usa recuperación de contexto adicional; "sr2" se refiere a la configuración SR2 de la arquitectura y "fob" a la variante de primer orden verdadero (first-order b), frente a la variante FO-a que mantiene rotación de modos rígidos dentro de cada capa.

Su relevancia es experimental: forma parte de un estudio pre-registrado por pares (comparación de dinámica de primer vs. segundo orden con presupuesto de tokens idéntico: 315,4 millones de tokens) que busca entender qué componente de las arquitecturas conservativas aporta capacidad. Los resultados muestran que la dinámica de segundo orden gana también sin pozos en TinyStories (5,28 frente a 5,16 de perplejidad, +2,3 %), y que el modelo queda un 18 % por detrás de un GPT-2 emparejado en tokens y calendario (4,47).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no transformer (sin bloque de atención), dinámica lagrangiana de primer orden (gradient flow), potencial gaussiano anisotrópico, geometría riemanniana / geodésicas (métrica de Jacobi), Fock space |
| Parametros totales | No disponible (la nomenclatura indica d=384 y l=2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluaciones a bloque 512) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, repo de 0,3 GB) |
| Idiomas soportados | Inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`) |

## Arquitectura y entrenamiento

El modelo pertenece al linaje de "Semantic Simulation" (SemSimula): un modelo de lenguaje de tipo energy-based con un potencial escalar conservativo que, en lugar de la atención y las capas transformer convencionales, integra una dinámica de gradiente (o lagrangiana en las variantes de segundo orden). Esta variante concreta (`fob`) relaja exactamente los modos rígidos y elimina por completo el término de velocidad, resultando en un flujo de gradiente de primer orden verdadero, frente a la variante FO-a que conserva la rotación de modos rígidos dentro de cada capa.

El entrenamiento usa 315.392.000 tokens exactos (19.250 pasos × 32 × 512) de TinyStories, con el calendario WSD del "ladder" durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima, partiendo de seed 0 y con la misma curva de learning rate que las variantes SO-TS y FO-TS. Las etiquetas de la model card indican potencial gaussiano anisotrópico, integrador BAOAB y cfc, y la model card menciona además el entrenamiento pre-registrado como parte del estudio `First_vs_Second_Order_Series`. No se documenta RLHF, DPO ni datos de instrucción; el objetivo es de modelado de lenguaje puro (perplejidad).

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`) en inglés.
- Modelado de lenguaje a nivel de token con perplejidad medida sobre TinyStories.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo "thinking".
- Naturaleza experimental: diseñado como pieza de ablación en un estudio comparativo, no como modelo de producción.

## Casos de uso

- Estudio de ablación de dinámicas: comparar este modelo con su pareja de segundo orden (SO-TS) bajo presupuesto de tokens idéntico para evaluar el impacto de la inercia en modelos conservativos.
- Investigación en modelos de energía y física informada: usar la formulación lagrangiana/riemanniana como banco de pruebas para examinar cómo la geometría del potencial afecta la calidad de la generación.
- Generación de cuentos cortos sintéticos en TinyStories: el corpus de entrenamiento está orientado a texto infantil simple, por lo que puede generar narrativas cortas coherentes dentro de ese dominio.
- Reproducción de experimentos pre-registrados: el calendario y el presupuesto de tokens están documentados y los resultados están en el repo, lo que permite replicar o extender el estudio.
- Validación de hipótesis sobre atención: al no tener bloque de atención, sirve para aislar qué capacidades emergen sin mecanismos de atención en modelos pequeños.
- Punto de referencia para arquitecturas no-transformer: comparar perplejidad y comportamiento con modelos transformer pequeños emparejados por tokens (por ejemplo, el GPT-2 emparejado del autor).

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (resultados no verificados; `verified: false`).

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Generación de texto | TinyStories (validation, primeros 2M tokens) | Perplejidad (media de las últimas tres evaluaciones de 500 pasos a bloque 512) | 5,2767 |
| Generación de texto | TinyStories (validation) | Mejor perplejidad reportada (paso 16.500) | 5,10 |
| Generación de texto | TinyStories (validation) | Perplejidad estabilizada (pasos 18.000/18.500/19.000) | 5,35 / 5,23 / 5,25 (media 5,28) |

Comparaciones del estudio (perplejidad, presupuesto de 315 M de tokens salvo OpenWebText a 532,5 M):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---:|---:|---:|
| OpenWebText, sin pozos | 532,5 M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9 % |
| TinyStories, FO-a (entre capas), sin pozos | 315 M | SO-TS: 5,16 | FO-TS: 5,13 | −0,6 % |
| TinyStories, FO-b (primer orden verdadero), sin pozos | 315 M | SO-TS: 5,16 | **FO-b-TS: 5,28** | **+2,3 %** |
| TinyStories, con 2 pozos modo Poisson | 315 M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5 % |
| Código Python, FO-b, sin pozos | 315 M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Código Python, con 2 pozos modo Poisson | 315 M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |
| GPT-2 emparejado (mismos tokens y calendario) | 315 M | — | 4,47 | +18,0 % (este modelo, detrás) |

Nota del autor: las evaluaciones en TinyStories presentan una fluctuación de ±0,06, por lo que debe leerse la media de tres evaluaciones. La hipótesis pre-registrada TS1 (FO-b-TS dentro de ±2 % de SO-TS) resultó un fallo estrecho: +2,3 % con datos estabilizados (llamada con un 55 % de confianza).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeño (d=384, 2 capas) que cabría en cualquier GPU de consumo.
- GPU recomendadas: no especificado en la información proporcionada. Por tamaño del repo (0,3 GB), debería ejecutarse con holgura en GPUs de consumo tipo RTX 3060/4060/4090; las GPUs de centro de datos (A100/H100) serían innecesarias.
- Cabida en GPU de consumo: sí, muy probablemente en cualquier GPU moderna con al menos 1-2 GB de VRAM libre, aunque no hay cifras oficiales.
- Opciones de despliegue: librería PyTorch (`library_name: pytorch`), pipeline `text-generation`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad TinyStories (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo (FO-b-TS)** | No disponible (d384-l2) | No disponible | 5,28 (media estabilizada) | CC-BY-4.0 | Hugging Face |
| SO-TS (segundo orden, pareja) | No disponible (d384-l2) | No disponible | 5,16 | CC-BY-4.0 | Hugging Face |
| FO-TS (FO-a entre capas) | No disponible (d384-l2) | No disponible | 5,13 | CC-BY-4.0 | Hugging Face |
| FO-b-PM2-TS (con dos pozos) | No disponible (d384-l2) | No disponible | 4,96 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado del autor | No disponible | No disponible | 4,47 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado para despliegue en producción ni para tareas de instrucción o diálogo.
- Sesgos: entrenado únicamente en TinyStories (texto infantil sintético en inglés); puede presentar sesgos propios del corpus, aunque no se documentan análisis de sesgo.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo pequeño entrenado en un corpus sintético, no se espera fiabilidad factual.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada y las evaluaciones se realizan a bloques de 512 tokens.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo no tiene garantías de calidad para producción.
- Caveats: los resultados son pre-registrados y la hipótesis principal falló estrechamente; las evaluaciones fluctúan ±0,06 y la comparación emparejada por paso es débil por encima del paso 15.000 (SO-TS reanudó en una sesión de extensión). El modelo es un punto de referencia negativo en el sentido de que queda un 18 % por detrás de un GPT-2 emparejado en tokens.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección "first-vs-second-order": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Pareja de segundo orden SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Variante FO-a: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Variante con pozos FO-b-PM2-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Notas del estudio: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
