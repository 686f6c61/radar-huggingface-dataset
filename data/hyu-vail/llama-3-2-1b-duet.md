# HYU-VAIL/Llama-3.2-1B-DUET

## Resumen

Llama-3.2-1B-DUET es una variante ternaria del modelo Llama-3.2-1B de Meta, desarrollada por HYU-VAIL (Universidad de Hanyang) mediante el metodo DUET (Discrete Weight Updates for Extreme Low-Bit Training without Master Weights). El modelo sustituye los pesos de las capas lineales de atencion y MLP por valores ternarios (-1, 0, +1), con una escala por cada 128 pesos, y se entrena sobre 10.000 millones de tokens de Ultra-FineWeb sin mantener pesos maestros en precision completa.

La propuesta es relevante porque demuestra que es posible afinar un modelo de 1.000 millones de parametros en formato ternario sin pesos maestros, reduciendo el almacenamiento a 0,7 GB frente a los 2,5 GB de la version bf16, y manteniendo una precision media de 52,0 puntos en los benchmarks evaluados, muy por encima de otros metodos ternarios como DQT (41,3) o ECO (42,6) y a solo 3,8 puntos de la version bf16 original (55,8).

El modelo esta pensado para escenarios de despliegue con restricciones severas de memoria, investigacion en cuantizacion extrema y experimentacion con tecnicas de entrenamiento de bajo bit. La arquitectura subyacente es la de Llama-3.2-1B (transformer decoder-only), con embeddings y normas en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con capas lineales ternarias |
| Parametros totales | 1.000 millones (aproximado, heredado de Llama-3.2-1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama-3.2-1B) |
| Tipos de cuantizacion | Ternaria (-1, 0, +1) en capas lineales de atencion y MLP, con una escala por cada 128 pesos; embeddings y normas en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Formato ternario empaquetado propio (carga con codigo DUET) y conversion a bf16 mediante script `unpack.py` |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-1B redondeado a ternario. Las capas lineales de atencion y MLP almacenan pesos en {-1, 0, +1} con una escala compartida por cada grupo de 128 pesos. Los embeddings (compartidos con la cabeza de salida) y las capas de normalizacion se mantienen en precision completa y se almacenan como bf16. El entrenamiento utiliza 10.000 millones de tokens de Ultra-FineWeb.

La innovacion principal es el metodo DUET, descrito en el paper "Discrete Weight Updates for Extreme Low-Bit Training without Master Weights" (arXiv:2612.18371, Kim y Yun, 2026). A diferencia de enfoques como STE, DQT o ECO, DUET actualiza directamente los pesos ternarios sin mantener copias maestras en precision completa y con estados del optimizador comprimidos, lo que reduce drasticamente los requisitos de memoria durante el entrenamiento. El repositorio ocupa 0,8 GB, frente a los 2,5 GB que ocuparia el modelo en bf16.

## Capacidades

- Generacion de texto autoregresiva en ingles (idiomas no confirmados en la informacion disponible).
- Razonamiento basico y respuesta a preguntas de conocimiento general, evaluado en ARC-e, ARC-c, HellaSwag, PIQA y WinoGrande.
- Capacidad de inferencia en memoria reducida gracias a los pesos ternarios empaquetados (0,7 GB).
- Compatibilidad con el ecosistema `transformers` tras convertir los pesos a bf16 con el script incluido.
- Carga directa mediante la libreria DUET (`duet.inference.load`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en cuantizacion extrema: el modelo sirve como referencia reproducible para comparar metodos de entrenamiento ternario sin pesos maestros (DUET frente a DQT, ECO o STE) sobre una arquitectura conocida como Llama-3.2-1B.
- Despliegue en dispositivos con memoria muy limitada: con 0,7 GB de pesos empaquetados, el modelo puede cargarse en entornos embebidos o contenedores con presupuesto de RAM inferior a 1 GB, algo inviable con la version bf16 de 2,5 GB.
- Experimentacion academica con tecnicas de bajo bit: util como punto de partida para estudiar el impacto de la granularidad de escalas (128 pesos por escala) o la combinacion de embeddings en bf16 con capas ternarias.
- Evaluacion comparativa de metodos de cuantizacion: los resultados publicados en cinco tareas de lm-evaluation-harness permiten usar el modelo como baseline en estudios de cuantizacion.
- Prototipado de pipelines de generacion de texto en CPU: tras convertir a bf16 o cargar con el runtime DUET, puede ejecutarse en equipos sin GPU para pruebas de integracion.
- Educacion y demostraciones: su tamano reducido y su origen academico lo hacen adecuado para explicar en clase el funcionamiento de pesos ternarios y escalas por grupo en transformers.

## Benchmarks y rendimiento

Resultados de precision zero-shot (%, `acc`) con lm-evaluation-harness, extraidos de la Tabla 3 del paper:

| Modelo | ARC-e | ARC-c | HellaSwag | PIQA | WinoGrande | Media |
|---|---:|---:|---:|---:|---:|---:|
| Llama-3.2-1B (bf16) | 65,4 | 31,3 | 47,7 | 74,2 | 60,3 | 55,8 |
| DQT | 49,8 | 18,1 | 27,5 | 61,3 | 49,8 | 41,3 |
| ECO | 49,2 | 22,4 | 28,4 | 62,6 | 50,4 | 42,6 |
| DUET (este modelo) | 63,7 | 30,0 | 39,4 | 71,0 | 55,7 | 52,0 |

La mayor caida respecto al modelo bf16 se produce en HellaSwag (47,7 a 39,4, -8,3 puntos), mientras que en ARC-e y ARC-c la perdida es inferior a 2 puntos. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni tareas generativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB con pesos ternarios empaquetados y runtime DUET; alrededor de 2,5 GB tras convertir a bf16 (mas overhead de activaciones y cache KV).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en bf16 (GTX 1650, RTX 3050, RTX 4060, RTX 4090); en formato ternario empaquetado el requisito baja por debajo de 1 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna y tambien en CPU.
- Opciones de despliegue: libreria DUET (`duet.inference.load`) para pesos empaquetados; `transformers` tras ejecutar `unpack.py` para convertir a bf16. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Media (5 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B (bf16) | 1.000 M | bf16 (2,5 GB) | 55,8 | Llama 3.2 Community | Hugging Face (meta-llama) |
| DQT | 1.000 M | Ternario | 41,3 | No disponible | No disponible |
| ECO | 1.000 M | Ternario | 42,6 | No disponible | No disponible |
| Llama-3.2-1B-DUET | 1.000 M | Ternario empaquetado (0,7 GB) | 52,0 | Llama 3.2 Community | Hugging Face (HYU-VAIL) |

DUET supera a DQT y ECO en 10,7 y 9,4 puntos respectivamente en la media de las cinco tareas, y se queda a 3,8 puntos del modelo bf16 original con una huella de almacenamiento aproximadamente 3,5 veces menor.

## Limitaciones y advertencias

- Degradacion medible frente al modelo bf16 original, especialmente en HellaSwag (-8,3 puntos) y en la media global (-3,8 puntos); no es equivalente en calidad al modelo base.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion no cuantificado; al ser un modelo de 1.000 millones de parametros, la fiabilidad factual es limitada.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy de Llama 3.2; es necesario revisar ambas antes de cualquier despliegue en produccion.
- Los pesos estan en un formato ternario empaquetado propietario: sin el codigo DUET o sin ejecutar `unpack.py` no son utilizables en `transformers` ni en otros runtimes estandar.
- El proceso de conversion a bf16 requiere 3 GB de disco adicionales y se ejecuta en CPU.
- No se documenta soporte en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su integracion directa en infraestructura de produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- La fecha de creacion del repositorio (diciembre de 2026) y la referencia al paper arXiv:2612.18371 deben verificarse antes de citar el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HYU-VAIL/Llama-3.2-1B-DUET
- Paper: https://arxiv.org/abs/2612.18371
- Codigo DUET: https://github.com/HYU-VAIL/DUET
- Modelo base Llama-3.2-1B: https://huggingface.co/meta-llama/Llama-3.2-1B
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Politica de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy
