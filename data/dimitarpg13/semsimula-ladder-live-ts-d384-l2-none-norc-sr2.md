# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, con dinámica de segundo orden (velocidad e inercia) y geometría riemanniana (geodésicas con métrica de Jacobi). El modelo pertenece a la generación 3 del proyecto y forma parte de un estudio emparejado pre-registrado que compara dinámica de segundo orden frente a primer orden con el mismo presupuesto de tokens.

El modelo se ha entrenado sobre TinyStories con 315.392.000 tokens exactos (19.250 pasos × 32 × 512) y alcanza una perplejidad de validación de 5,16 en bloques de 512 tokens. Su relevancia es fundamentalmente científica: sirve como evidencia empírica sobre si la dinámica de segundo orden aporta ventajas frente a la de primer orden en el núcleo conservativo de un modelo de lenguaje, y demuestra que es posible entrenar modelos de lenguaje sin atención con memoria constante en inferencia.

El identificador del repositorio (`d384-l2-none-norc-sr2`) sugiere una dimensión de modelo de 384 y 2 capas, aunque estos datos no se detallan explícitamente en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, basado en potencial escalar, mecánica lagrangiana y geodésicas riemannianas (métrica de Jacobi); dinámica de segundo orden con integrador BAOAB |
| Parametros totales | No disponible (el identificador sugiere d384 y l2, sin confirmación explícita) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería declarada: pytorch); no se especifica safetensors ni GGUF |
| Tamano del repositorio | 0,6 GB |
| Dataset de entrenamiento | TinyStories (315.392.000 tokens) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" (PARFLM, según las etiquetas de la model card) que sustituye la atención por un potencial escalar anisotrópico gaussiano y dinámica lagrangiana de segundo orden, integrada numéricamente con el esquema BAOAB (un integrador de dinámica molecular). La inferencia se realiza sin atención y con memoria constante, lo que lo distingue de los transformers estándar. Las etiquetas indican también el uso de espacio de Fock, geometría riemanniana con geodésicas y métrica de Jacobi, y un potencial gaussiano anisotrópico. El identificador `l2` apunta a 2 capas y `d384` a una dimensión de 384, aunque no se confirma en el texto.

El entrenamiento se realizó sobre exactamente 315.392.000 tokens de TinyStories (19.250 pasos × 32 × 512), con 16.250 pasos en el calendario WSD del ladder y los últimos 3.000 pasos a la tasa de aprendizaje mínima, tras fallar la comprobación de asentamiento en el paso 16.250 (ambos brazos del par se extendieron por igual). El estudio es pre-registrado y compara este modelo de segundo orden (SO-TS) con variantes de primer orden (FO-a y FO-b) bajo el mismo presupuesto de tokens. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés, orientada a historias cortas y texto simple (dominio TinyStories).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,16 en bloques de 512 tokens.
- Inferencia sin atención y con memoria constante, lo que permite secuencias largas sin crecimiento del coste de memoria por atención.
- Dinámica de segundo orden (velocidad e inercia) dentro de cada capa, que según el autor captura la rotación de modos rígidos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como punto de comparación controlado frente a variantes de primer orden (FO-a, FO-b) para medir el efecto de la dinámica de segundo orden en la perplejidad, con presupuesto de tokens idéntico.
- Estudio de mecanismos de ablación: al ser parte de un ladder pre-registrado, se usa para reproducir y verificar las conclusiones del autor sobre qué aporta la inercia dentro de una capa.
- Generación de historias cortas sintéticas: entrenado en TinyStories, puede generar cuentos infantiles simples en inglés, útil para experimentos de evaluación de coherencia en dominios restringidos.
- Benchmark de memoria constante en inferencia: su naturaleza sin atención permite medir latencia y memoria en secuencias largas frente a transformers de tamaño comparable, en entornos de investigación.
- Docencia y divulgación: ilustra cómo un modelo de lenguaje puede formularse como sistema físico conservativo (potencial escalar, geodésicas riemannianas), útil para cursos de machine learning físico.
- Validación de integradores numéricos: el uso de BAOAB y de dinámica lagrangiana permite estudiar la estabilidad del muestreo y la calidad de la generación en función del esquema de integración.
- Reproducibilidad de estudios pre-registrados: el repositorio incluye el protocolo (`First_vs_Second_Order_Series.md`) y los pares emparejados, lo que facilita replicar el experimento completo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad de validación (bloque 512, asentado; media de las tres últimas evaluaciones de 500 pasos) | TinyStories | validation | 5,16 |

Comparativa del par primer vs segundo orden declarada por el autor (perplejidad de validación):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText | 532,5M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9% |
| TinyStories, primer orden entre capas (FO-a) | 315M | SO-TS: 5,16 | FO-TS: 5,13 | −0,6% |
| OpenWebText, con 64 pozos de modo Poisson | 532,5M | PMX: 54,63 | FO-b-PMX: 54,02 | −1,1% |
| OpenWebText, con 16 pozos de modo Poisson | 532,5M | PMX-K16: 54,24 | FO-b-PMX-K16: 53,73 | −0,9% |
| OpenWebText, con 2 pozos de modo Poisson | 532,5M | PM2-PMX16: 54,71 | FO-b-PM2-PMX16: 53,81 | −1,6% |
| TinyStories, primer orden verdadero (FO-b), sin pozos | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3% |
| TinyStories, con 2 pozos de modo Poisson | 315M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5% |
| Código Python, primer orden verdadero (FO-b), sin pozos | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2% |
| Código Python, con 2 pozos de modo Poisson | 315M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6% |

Notas del autor: este modelo tiene una perplejidad asentada de 5,16 (media de las tres últimas evaluaciones: 5,13, 5,16, 5,19) y un mejor valor de 5,13 en el paso 18.000. El veredicto declarado es "nivel con primer orden entre capas, por delante del primer orden verdadero": reiniciar la velocidad al inicio de cada capa (FO-a) lo iguala (5,13 frente a 5,16, −0,6%), pero eliminar la velocidad por completo (FO-b, 5,28) queda un 2,3% por detrás.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 0,6 GB, lo que sugiere que el modelo completo cabe con holgura en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del repositorio (0,6 GB), cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) debería poder cargarlo, aunque no hay datos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, sin confirmación del autor.
- Opciones de despliegue: la librería declarada es PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo no-transformer con integrador BAOAB, es improbable que funcione en motores de inferencia estándar para transformers sin código específico.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoría (modelos de lenguaje conservativos no-transformer con dinámica lagrangiana) fuera del propio proyecto SemSimula. La comparativa más directa es con los pares del mismo estudio:

| Modelo | Orden | Dataset | Tokens | Perplejidad | Licencia |
|---|---|---|---|---|---|
| SO-TS (este modelo) | Segundo orden | TinyStories | 315M | 5,16 | CC-BY-4.0 |
| FO-TS (FO-a) | Primer orden, reinicio de velocidad entre capas | TinyStories | 315M | 5,13 | CC-BY-4.0 |
| FO-b-TS | Primer orden verdadero | TinyStories | 315M | 5,28 | CC-BY-4.0 |
| SR2 | Segundo orden | OpenWebText | 532,5M | 58,32 | CC-BY-4.0 |
| FO-b-OWT | Primer orden verdadero | OpenWebText | 532,5M | 61,16 | CC-BY-4.0 |

Frente a transformers convencionales de tamaño similar, no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso general; su dominio es TinyStories (inglés, historias cortas y simples).
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo pequeño y de dominio restringido, la generación fuera de dominio será de baja calidad.
- Sesgos conocidos: no documentados, pero hereda los del dataset TinyStories (texto sintético y simplificado).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay garantías ni soporte del autor.
- Restricciones técnicas: al ser un modelo no-transformer con integrador BAOAB, requiere código específico del proyecto para la inferencia; no es compatible con los motores estándar (vLLM, llama.cpp, Ollama, TGI) sin adaptación.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El identificador sugiere 384 dimensiones y 2 capas, pero estos datos no se confirman explícitamente; no se dispone de número de parámetros.
- La comprobación de asentamiento falló en el paso 16.250 y el entrenamiento se extendió 3.000 pasos adicionales a tasa de aprendizaje mínima; la perplejidad asentada (5,16) es ligeramente superior a la mejor observada (5,13).
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Par de primer orden (FO-a): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Par de primer orden verdadero (FO-b): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Modelo SR2 en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo FO-b-OWT: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Colección Gen 3 (primer vs segundo orden): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio GitHub del proyecto (protocolo pre-registrado): https://github.com/dimitarpg13/semsimula-
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
