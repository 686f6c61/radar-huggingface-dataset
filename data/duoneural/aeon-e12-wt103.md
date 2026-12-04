# DuoNeural/aeon-e12-wt103

## Resumen

AEON-72M (`wt103_72M_e12_W2048`) es un checkpoint experimental desarrollado por DuoNeural Lab dentro de su linea de investigacion AEON, centrada en arquitecturas no euclidianas de tipo hiperbolico para el modelado de lenguaje. Con 72.178.476 parametros, `d_model=512`, 16 capas y 8 cabezas de atencion, el modelo se entrena sobre WikiText-103 y se publica como artefacto cientifico reproducible, no como modelo de produccion.

El modelo incorpora innovaciones poco habituales en transformers convencionales: atencion intercalada cada 2 capas (`attn_every=2`), un mecanismo de "throat" en las capas 6 y 10, ventana de contexto de 2048 tokens y un mecanismo de computacion adaptativa ("ponder") que decide dinamicamente cuantas iteraciones internas aplicar por token. Su interes actual reside en que documenta resultados verificables de perplejidad y extrapolacion de longitud que sirven para estudiar leyes de escalado y dinamicas de computacion en arquitecturas alternativas.

La relevancia practica es limitada: no es un modelo conversacional, no tiene pipeline declarado, no documenta idiomas soportados y su repo pesa 0,9 GB. Su valor es fundamentalmente de investigacion en interpretabilidad mecanistica y en el estudio de representaciones hiperbolicas del lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AEON (transformer no euclidiano/hiperbolico con atencion intercalada y ponder) |
| Parametros totales | 72.178.476 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (ventana nativa, `window_size=2048`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre WikiText-103, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`aeon_best.pt`) |
| Dimension del modelo | `d_model=512` |
| Numero de capas | 16 |
| Cabezas de atencion | 8 |
| Dimension feed-forward | `d_ff=1024` |
| Atencion intercalada | cada 2 capas (`attn_every=2`) |
| Capas "throat" | [6, 10] |
| Dataset de entrenamiento | WikiText-103 (106,1 M tokens de train, 248.461 de validacion) |
| Checkpoint | step 116.500 |

## Arquitectura y entrenamiento

AEON es una arquitectura de transformer modificada que opera en un espacio no euclidiano (hiperbolico) en lugar del espacio euclidiano estandar. La configuracion publicada incluye 16 capas con `d_model=512`, `d_ff=1024` y 8 cabezas de atencion, pero solo aplica atencion completa cada 2 capas (`attn_every=2`), lo que reduce el coste cuadratico en las capas intermedias. Las capas 6 y 10 actuan como "throat", un cuello de botella estructural cuyo papel exacto no se detalla en la model card. Ademas, el modelo incorpora un mecanismo de computacion adaptativa ("ponder") que asigna un numero variable de iteraciones internas por token; las metricas reportadas muestran `mean=1.8858` y `std=0.2465`, con correlacion negativa debil entre el numero de iteraciones (`k`) y la sorpresa (`-0.2690`), la entropia (`-0.0962`) y la cross-entropy (`-0.0640`).

El entrenamiento se realizo sobre WikiText-103 con 106,1 M tokens de entrenamiento y 248.461 de validacion, partiendo de un checkpoint previo (`wt103_72M_e11_W2048/aeon_best.pt`) y reanudando hasta el step 116.500, con `lr=4.0e-4` y `seed=53`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion; se trata de un modelo de preentrenamiento puro orientado a modelado de lenguaje. La model card menciona "soliton layers" (capas 0, 1, 4 y 14, con `pr_p_rel < 0.35`), un concepto propio del laboratorio sin definicion publica en la informacion proporcionada.

## Capacidades

- Modelado de lenguaje autoregresivo sobre texto en ingles (dominio WikiText-103).
- Extrapolacion de longitud: la perplejidad `last-64` mejora de 25,05 a 256 tokens hasta 23,64 a 2048 tokens (-5,60% al multiplicar por 8 el contexto).
- Computacion adaptativa por token mediante el mecanismo "ponder" (media de 1,89 iteraciones por token).
- Evaluacion de dinamicas internas de computacion (correlaciones entre iteraciones y sorpresa/entropia).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el corpus de entrenamiento es fundamentalmente ingles.
- Capacidades especiales: representaciones hiperbolicas y capas "soliton" orientadas a interpretabilidad mecanistica.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el checkpoint permite analizar las representaciones hiperbolicas y las capas "soliton" (0, 1, 4, 14) para estudiar como se organiza la informacion en un espacio no euclidiano, comparandolo con transformers euclidianos equivalentes en parametros.
- Estudios de leyes de escalado: con 72 M de parametros y metricas de perplejidad verificadas en WikiText-103, sirve como punto de referencia reproducible para ajustar curvas de escalado en arquitecturas alternativas.
- Analisis de computacion adaptativa: el mecanismo "ponder" y sus correlaciones con sorpresa y entropia permiten investigar politicas de computacion variable por token y su impacto en la perplejidad.
- Reproduccion de experimentos: los scripts de entrenamiento y los resultados de sonda (`wt103_72M_e12_W2048_probe.json`) publicados en el repositorio de GitHub permiten replicar el entrenamiento y las evaluaciones.
- Benchmark de extrapolacion de contexto: las metricas `last-64` a 256, 512, 1024 y 2048 tokens permiten evaluar tecnicas de extension de contexto en modelos pequenos antes de aplicarlas a modelos mayores.
- Docencia y formacion: como artefacto cientifico de 0,9 GB y 72 M de parametros, es viable ejecutarlo en hardware modesto para demostrar conceptos de geometria hiperbolica y atencion intercalada en cursos de aprendizaje profundo.
- Comparacion de arquitecturas no euclidianas: sirve como linea base para contrastar con transformers estandar de tamano similar en tareas de modelado de lenguaje sobre WikiText-103.

## Benchmarks y rendimiento

| Metrica | Configuracion | Resultado |
|---|---|---|
| Perplejidad nativa (mejor) | `T=2048`, `W=2048` | 26,43 |
| Perplejidad evaluacion completa sin solapamiento | `T=256` | 31,59 (`val_loss=3,4528`) |
| Perplejidad `last-64` | `T=256` | 25,05 |
| Perplejidad `last-64` | `T=512` | 24,66 |
| Perplejidad `last-64` | `T=1024` | 23,98 |
| Perplejidad `last-64` | `T=2048` | 23,64 (-5,60% respecto a `T=256`) |
| Ponder (media de iteraciones) | - | 1,8858 |
| Ponder (desviacion tipica) | - | 0,2465 |
| Correlacion `k` vs sorpresa | - | -0,2690 |
| Correlacion `k` vs entropia | - | -0,0962 |
| Correlacion `k` vs cross-entropy | - | -0,0640 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,9 GB en precision original; en FP16 requiere aproximadamente 0,15 GB de pesos, y en FP32 unos 0,29 GB. Con overhead de activaciones y contexto de 2048 tokens, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para entrenamiento o evaluacion por lotes se recomienda A100 o H100 por throughput, no por memoria.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un checkpoint PyTorch (`aeon_best.pt`) con arquitectura propia, requiere los scripts del repositorio DuoNeural/AEON para cargarlo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-103 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON-72M (`wt103_72M_e12_W2048`) | 72,2 M | 2048 | 26,43 (nativa, `T=2048`) | Apache 2.0 | Hugging Face + GitHub |
| GPT-2 small | 124 M | 1024 | no comparable directamente (no reportada en la informacion) | MIT | Hugging Face |
| Transformer estandar de ~72 M | ~72 M | variable | no disponible | variable | no disponible |

No se dispone en la informacion proporcionada de resultados de perplejidad de modelos comparables bajo la misma configuracion de evaluacion, por lo que la comparacion cuantitativa directa no es posible. La comparacion con GPT-2 small se ofrece solo como referencia de tamano y contexto.

## Limitaciones y advertencias

- Artefacto cientifico experimental: el propio autor lo declara explicitamente no apto para produccion.
- Entrenado unicamente sobre WikiText-103 (106,1 M tokens), un corpus pequeno y de dominio acotado; el conocimiento del mundo y la cobertura linguistica son muy limitados.
- Idiomas soportados no documentados; el corpus es predominantemente ingles, por lo que el rendimiento en castellano es previsiblemente pobre.
- Riesgo elevado de alucinacion y de generacion incoherente fuera del dominio de entrenamiento.
- No dispone de pipeline declarado en Hugging Face, ni de integracion con frameworks de inferencia estandar; requiere codigo propio del repositorio.
- Ausencia de datos sobre sesgos, filtrado de datos o evaluaciones de seguridad.
- No se documentan procesos de alineacion (RLHF/DPO), por lo que no cabe esperar comportamiento conversacional util.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de garantias hacen desaconsejable cualquier despliegue en produccion.
- Conceptos como "soliton layers" o "throat" no estan definidos en la informacion disponible, lo que dificulta la reproducibilidad independiente sin consultar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/aeon-e12-wt103
- Repositorio GitHub (scripts de entrenamiento y logs): https://github.com/DuoNeural/AEON
- Paper, blog o demo: no disponible en la informacion proporcionada.
