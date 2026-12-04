# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2

## Resumen

semsimula-ladder-live-ts-d384-l2-none-norc-sr2 (abreviado SO-TS) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del programa SemSimula, una línea de trabajo que explora modelos de lenguaje "conservativos" basados en mecánica lagrangiana en lugar de la atención transformer convencional. Este modelo concreto es la mitad de segundo orden (con velocidad e inercia) de un par experimental entrenado sobre TinyStories, cuyo objetivo es aislar si la dinámica de segundo orden aporta ventajas frente a una dinámica de primer orden entrenada en condiciones idénticas.

El modelo emplea una arquitectura no-transformer, libre de atención, con un potencial escalar conservativo y dinámica de segundo orden integrada mediante esquemas tipo BAOAB, con inferencia de memoria constante. Tiene 384 dimensiones de modelo y 2 capas, y fue entrenado con exactamente 315.392.000 tokens sobre el corpus TinyStories. Forma parte de un estudio pre-registrado de ablación de mecanismos (generación 3) que compara pares de modelos de primer y segundo orden con presupuesto de tokens igualado.

Su relevancia es fundamentalmente metodológica: no es un modelo destinado a producción, sino una pieza de un experimento controlado que evalúa si la dinámica de segundo orden mejora la perplejidad en corpus pequeños. El resultado declarado es que el modelo de segundo orden iguala a la variante de primer orden que reinicia la velocidad entre capas (5,16 frente a 5,13) y supera a la de primer orden pura (5,28) en un 2,3%.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer, libre de atención; modelo de lenguaje conservativo con potencial escalar, mecánica lagrangiana y dinámica de segundo orden (BAOAB, CfC) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (librería pytorch; repo de 0,6 GB) |

Otros datos: dimensión del modelo d384, 2 capas, sin mecanismo de atención, inferencia de memoria constante, potencial gaussiano anisotrópico, geometría riemanniana con métrica de Jacobi.

## Arquitectura y entrenamiento

El modelo abandona el transformer estándar y la atención. En su lugar implementa un sistema dinámico conservativo: un potencial escalar define un campo de fuerzas, y la generación se produce mediante la integración de ecuaciones de movimiento de segundo orden (posición y velocidad) con el integrador BAOAB, un esquema de dinámica molecular. La arquitectura incorpora un potencial gaussiano anisotrópico y formulaciones de geometría riemanniana (geodésicas riemannianas, métrica de Jacobi), así como componentes CfC (closed-form continuous-time). Esto da lugar a una inferencia de memoria constante, sin el crecimiento cuadrático típico de la atención.

El entrenamiento se realizó sobre TinyStories con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), de los cuales los primeros 16.250 siguieron el schedule WSD del ladder y los últimos 3.000 se ejecutaron a la tasa de aprendizaje mínima (floor). El experimento está pre-registrado y forma parte de un estudio de ablación de mecanismos con presupuesto de tokens igualado entre las dos variantes (primer y segundo orden). La comparación se diseñó para aislar el efecto de la dinámica de segundo orden: la variante de primer orden con reinicio de velocidad entre capas (FO-a) conserva la rotación de modos rígidos dentro de cada capa, mientras que la de primer orden pura (FO-b) elimina la velocidad por completo.

## Capacidades

- Generación de texto en inglés sobre dominios simples y narrativos (TinyStories), con perplejidad de validación de 5,16.
- Modelado de lenguaje autorregresivo con bloques de 512 tokens.
- Inferencia de memoria constante gracias a la ausencia de atención.
- Capacidad de investigación: sirve como artefacto reproducible para estudiar dinámicas de segundo orden frente a primer orden.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo permite reproducir y auditar el experimento pre-registrado de comparación entre dinámica de primer y segundo orden, con presupuesto de tokens igualado y resultados publicados.
- Estudio de eficiencia de memoria en inferencia: al carecer de atención, sirve para medir el coste de memoria de un modelo generativo con contexto de 512 tokens en comparación con un transformer de tamaño similar.
- Docencia y divulgación sobre modelos físicos: ilustra cómo un potencial escalar y un integrador BAOAB pueden sustituir a la atención en un modelo de lenguaje pequeño.
- Experimentos de ablación controlada: la serie completa de pares (OWT, TS, CODE, con y sin pozos de modo Poisson) permite analizar el efecto de mecanismos concretos sobre la perplejidad.
- Generación de narrativa simple en inglés: dado su entrenamiento en TinyStories, puede producir cuentos cortos coherentes dentro de ese dominio acotado.
- Reproducibilidad de resultados: el repositorio de 0,6 GB y la licencia CC-BY-4.0 facilitan la réplica de los resultados de perplejidad declarados (5,13–5,19 en las últimas evaluaciones).

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Generación de texto | TinyStories (validation) | Perplejidad (bloque 512, asentado, media de las últimas tres evaluaciones de 500 pasos) | 5,16 |

Resultados comparativos del par declarados en la model card:

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| TinyStories, primer orden entre capas (FO-a) | 315M | SO-TS 5,16 | FO-TS 5,13 | −0,6% |
| TinyStories, primer orden puro (FO-b) | 315M | SO-TS 5,16 | FO-b-TS 5,28 | +2,3% |
| TinyStories con 2 pozos de modo Poisson | 315M | PM2-TS 4,99 | FO-b-PM2-TS 4,96 | −0,5% |
| OpenWebText | 532,5M | SR2 58,32 | FO-b-OWT 61,16 | +4,9% |
| Código Python, primer orden puro (FO-b) | 315M | SO-CODE 6,00 | FO-b-CODE 6,55 | +9,2% |

Mejor perplejidad observada: 5,13 en el paso 18.000. Evaluaciones asentadas: 5,13, 5,16 y 5,19.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,6 GB, lo que sugiere un modelo pequeño que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio y las 384 dimensiones con 2 capas, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: no disponible; la librería es PyTorch y no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (TinyStories) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-TS (este modelo) | no disponible (d384, 2 capas) | no disponible (bloques de 512) | 5,16 | CC-BY-4.0 | Hugging Face |
| FO-TS (primer orden entre capas) | no disponible (d384, 2 capas) | no disponible | 5,13 | CC-BY-4.0 | Hugging Face |
| FO-b-TS (primer orden puro) | no disponible (d384, 2 capas) | no disponible | 5,28 | CC-BY-4.0 | Hugging Face |
| PM2-TS (con pozos de modo Poisson) | no disponible (d384, 2 capas) | no disponible | 4,99 | CC-BY-4.0 | Hugging Face |

Las alternativas comparables son las variantes del mismo programa SemSimula; no se dispone de comparación con modelos transformer convencionales de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas generales.
- Entrenado exclusivamente sobre TinyStories, un corpus sintético y simple; su competencia lingüística fuera de ese dominio es muy limitada.
- Solo soporta inglés.
- Riesgo elevado de alucinación y de generación incoherente fuera del dominio narrativo simple.
- Sin atención ni contexto largo documentado; el entrenamiento usa bloques de 512 tokens.
- No dispone de tool calling, agentes ni capacidades multimodales.
- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false).
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no es adecuado para ello por sus limitaciones técnicas.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Variante de primer orden entre capas (FO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Variante de primer orden pura (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (ladder OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del programa (documento de pre-registro): https://github.com/dimitarpg13/semsimula-
