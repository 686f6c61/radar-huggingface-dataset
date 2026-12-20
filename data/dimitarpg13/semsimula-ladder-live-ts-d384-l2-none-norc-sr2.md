# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13` dentro de la familia SemSimula, una línea de trabajo sobre "conservative language models" que sustituye la atención por dinámicas lagrangianas de segundo orden sobre un potencial escalar. El modelo no es un transformer: es attention-free, con inferencia de memoria constante, y se enmarca en un estudio escalonado (ladder) pre-registrado que compara dinámicas de primer y segundo orden con presupuesto de tokens idéntico.

En concreto, esta ficha corresponde a la mitad de segundo orden del par de TinyStories (SO-TS), entrenado sobre 315.392.000 tokens del corpus TinyStories. Su resultado principal es una perplejidad de validación de 5,16 (media de las tres últimas evaluaciones de 500 pasos a bloque 512), que empata con la variante de primer orden que reinicia la velocidad entre capas (5,13) y supera en un 2,3% a la de primer orden verdadero (5,28). La conclusión del autor es que la dinámica de segundo orden aporta la rotación de los modos rígidos dentro de cada capa.

El modelo es relevante como evidencia experimental en la pregunta de si las arquitecturas no-transformer basadas en mecánica conservativa necesitan inercia, y no como un modelo de propósito general: su dominio es TinyStories, en inglés, con 384 dimensiones y sin capacidades de instrucción, tool calling ni agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula "conservative language model" (no transformer, attention-free), potencial gaussiano anisotrópico, dinámica de segundo orden con integrador BAOAB y métrica de Jacobi (geodésicas riemannianas) |
| Parametros totales | no disponible (dimensión de modelo d=384; el repo pesa 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; las evaluaciones se realizan a bloque 512 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); no se indica GGUF ni safetensors en la información disponible |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un "conservative language model" basado en un potencial escalar y mecánica lagrangiana. En lugar de atención, la evolución del estado se formula como dinámica hamiltoniana/lagrangiana sobre una variedad con métrica de Jacobi, integrada numéricamente con BAOAB (un integrador de dinámica molecular) y con un potencial gaussiano anisotrópico. El modelo es de segundo orden, es decir, mantiene una velocidad además de la posición, lo que introduce inercia en la evolución. La inferencia es de memoria constante, una propiedad habitual en este tipo de formulaciones sin atención.

El entrenamiento se realizó sobre TinyStories (dataset `roneneldan/TinyStories`), con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512). Los primeros 16.250 pasos siguieron el schedule WSD del ladder y los últimos 3.000 se ejecutaron al learning rate mínimo, porque la comprobación de "settling" falló a los 16.250 pasos y ambas ramas del par se extendieron por igual. El estudio está pre-registrado y forma parte de una comparación emparejada de primer frente a segundo orden con presupuesto de tokens idéntico. No se mencionan RLHF, DPO ni datos de instrucción.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a texto narrativo sencillo del dominio TinyStories.
- Modelado de lenguaje y evaluación de perplejidad a bloque 512.
- Inferencia con memoria constante (sin caché KV de atención).
- Capacidad experimental de ablación de mecanismos: el propio modelo forma parte de un par diseñado para aislar el efecto de la dinámica de segundo orden.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo "thinking".
- Multilingüismo: solo inglés.

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como punto de comparación controlado frente a su pareja de primer orden (FO-TS, FO-b-TS) para medir el efecto de la inercia en la perplejidad con el mismo presupuesto de tokens.
- Reproducción de estudios pre-registrados: permite verificar los resultados del ladder SemSimula en TinyStories, incluida la comparación con las variantes con pozos de modo Poisson (PM2-TS).
- Pruebas de inferencia de memoria constante: útil en escenarios con memoria limitada donde no se quiere mantener una caché KV creciente, aunque el modelo solo genera texto de dominio TinyStories.
- Educación y divulgación: ejemplo didáctico de cómo se formula un modelo de lenguaje como sistema lagrangiano con potencial escalar e integrador BAOAB.
- Ablación de mecanismos: base para experimentos que eliminan la velocidad entre capas o reinician el estado, tal y como hace el estudio original.
- Generación de texto sintético simple en inglés para pruebas de pipelines de evaluación de perplejidad, no para producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| TinyStories | validation | Perplejidad (bloque 512, media de las tres últimas evaluaciones de 500 pasos) | 5,16 |

Comparaciones declaradas por el autor en la model card (perplejidad de validación, bloque 512):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---:|---:|---:|---:|
| OpenWebText | 532,5M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9% |
| TinyStories, primer orden entre capas (FO-a) | 315M | SO-TS: 5,16 | FO-TS: 5,13 | −0,6% |
| OpenWebText, 64 pozos de modo Poisson | 532,5M | PMX: 54,63 | FO-b-PMX: 54,02 | −1,1% |
| OpenWebText, 16 pozos de modo Poisson | 532,5M | PMX-K16: 54,24 | FO-b-PMX-K16: 53,73 | −0,9% |
| OpenWebText, 2 pozos de modo Poisson | 532,5M | PM2-PMX16: 54,71 | FO-b-PM2-PMX16: 53,81 | −1,6% |
| TinyStories, primer orden verdadero (FO-b), sin pozos | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3% |
| TinyStories, 2 pozos de modo Poisson | 315M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5% |
| Código Python, primer orden verdadero (FO-b), sin pozos | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2% |
| Código Python, 2 pozos de modo Poisson | 315M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6% |

Detalles adicionales declarados: la perplejidad "settled" de este modelo es 5,16 (media de 5,13, 5,16 y 5,19) y la mejor observada es 5,13 en el paso 18.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,6 GB, por lo que la inferencia en precisión nativa debería caber holgadamente en GPU de consumo, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. Por tamaño de repo, cualquier GPU con al menos unos pocos GB de VRAM sería suficiente, pero el autor no publica requisitos.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, sin dato oficial.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería declarada es `pytorch`, lo que sugiere ejecución con código propio del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad TinyStories (val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2 (este) | no disponible (d=384) | no disponible (eval a 512) | 5,16 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo (FO-TS, primer orden entre capas) | no disponible | no disponible | 5,13 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob (FO-b-TS, primer orden verdadero) | no disponible | no disponible | 5,28 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2 (PM2-TS, con pozos) | no disponible | no disponible | 4,99 | cc-by-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer de referencia en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado para instrucciones, diálogo ni uso en producción.
- Dominio muy restringido: entrenado exclusivamente con TinyStories, en inglés, por lo que generaliza mal fuera de ese registro.
- Sin datos de sesgo documentados; al entrenar con TinyStories es esperable un sesgo hacia narrativas infantiles simples, aunque no se cuantifica.
- Riesgo de alucinación no evaluado; no hay benchmarks de fidelidad ni de QA.
- El resultado de perplejidad está marcado como `verified: false` en el `model-index`: son cifras declaradas por el autor, no verificadas de forma independiente.
- No se documentan cuantizaciones ni formatos de despliegue estándar (GGUF, safetensors), lo que dificulta su uso con herramientas habituales.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero el modelo no es adecuado para producción por su dominio y ausencia de ajuste.
- El autor indica que la comprobación de "settling" falló a los 16.250 pasos y que el entrenamiento se extendió 3.000 pasos adicionales al learning rate mínimo; conviene tenerlo en cuenta al interpretar la curva de entrenamiento.
- No hay soporte multilingüe ni de tool calling, agentes o visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Pareja de primer orden (FO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Pareja de primer orden verdadero (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Variante con pozos de modo Poisson (PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Colección "First vs Second Order" (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección "Gen 3 CFC-BAOAB live gradients" (ladder OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del estudio pre-registrado (referenciado en la model card): https://github.com/dimitarpg13/semsimula- (URL truncada en la información disponible)
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
