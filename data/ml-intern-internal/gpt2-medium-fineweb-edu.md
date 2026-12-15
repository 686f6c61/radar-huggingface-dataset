# ml-intern-internal/gpt2-medium-fineweb-edu

## Resumen

`ml-intern-internal/gpt2-medium-fineweb-edu` es un modelo de lenguaje de arquitectura GPT-2 estilo decoder-only, con aproximadamente 350 millones de parametros (24 capas, `d_model` 1024, 16 cabezas de atencion, vocabulario de 50257 tokens con embeddings atados), entrenado desde cero sobre el subconjunto `sample-10BT` del dataset FineWeb-Edu. Lo publica la organizacion `ml-intern-internal` como parte de una iniciativa de preentrenamiento reproducible ligada a la herramienta ML Intern.

El modelo se distribuye como una ejecucion piloto (pilot run): la receta completa contemplaba 20.000 millones de tokens (presupuesto Chinchilla-optimal para 350M de parametros, aproximadamente 4,2e19 FLOPs y entre 12 y 15 horas en un nodo de 8x A100), pero la ejecucion publicada se limita a unos 79 millones de tokens en 600 pasos. El propio autor advierte explicitamente de que este checkpoint sirve para validar el pipeline de datos, el empaquetado de secuencias y la subida al Hub, no para producir texto fluido.

Su relevancia es, por tanto, metodologica y de infraestructura mas que de rendimiento: documenta de forma transparente una receta de preentrenamiento completa (tokenizador GPT-2, secuencia de 2048, AdamW con betas 0.9/0.95, decaimiento coseno, bf16 con activation checkpointing) y permite reproducir tanto el piloto como la ejecucion completa mediante un unico script con presets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 estilo decoder-only (transformer denso), 24 capas, `d_model` 1024, 16 cabezas, embeddings atados |
| Parametros totales | ~350M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (no se publican artefactos cuantizados) |
| Idiomas soportados | no disponible (el dataset FineWeb-Edu es predominantemente ingles) |
| Licencia | ODC-By |
| Formato de pesos | no disponible (el repositorio no detalla el formato; se asume safetensors/PyTorch por el flujo de `transformers`, pero no se confirma) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de la familia GPT-2, con 24 capas, dimension de modelo 1024, 16 cabezas de atencion y vocabulario de 50257 tokens usando el tokenizador GPT-2 original. Los embeddings de entrada y salida estan atados (tied embeddings), lo que reduce el recuento de parametros hasta aproximadamente 350M. No emplea mezcla de expertos ni mecanismos de atencion lineal: es un transformer clasico con atencion causal completa sobre ventanas de 2048 tokens.

El entrenamiento se realiza desde cero sobre `HuggingFaceFW/fineweb-edu` en su configuracion `sample-10BT`, columna `text`, con lectura en streaming, buffer de shuffle de 10.000 elementos y empaquetado cross-document hasta 2048 tokens. El optimizador es AdamW con betas (0.9, 0.95), epsilon 1e-8, weight decay 0.1 y grad clip 1.0; el schedule es decaimiento coseno con LR 3e-4 y warmup de 60 pasos en el piloto (2000 en la ejecucion completa). La precision es bf16 con activation checkpointing. El piloto usa batch de 16x4x2048 (131k tokens por paso) durante 600 pasos, unos 79M de tokens; la ejecucion completa prevista usa 16x16x2048 (524k tokens por paso) durante unas 38.000 iteraciones, unos 20B de tokens. La receta de datos y escala sigue el paper FineWeb (Penedo et al., 2024, arXiv:2406.17557), que entreno modelos de esta clase desde cero sobre el mismo subconjunto `sample-10BT` para sus ablaciones.

## Capacidades

- Generacion de texto autoregresiva basica con tokenizador GPT-2 y ventana de 2048 tokens.
- Capacidad de continuacion de texto (language modeling) en el sentido estricto de modelado de lenguaje; el checkpoint piloto no alcanza fluidez.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el dataset de entrenamiento es de web filtrada en ingles.
- No se documenta modo thinking, vision, audio ni ninguna capacidad multimodal.
- El interes practico del checkpoint es como artefacto de validacion de pipeline, no como modelo desplegable.

## Casos de uso

- Validacion de pipelines de preentrenamiento: el checkpoint sirve para comprobar de extremo a extremo que la lectura en streaming de FineWeb-Edu, el empaquetado cross-document a 2048 tokens, el bucle de entrenamiento con bf16 y activation checkpointing y la subida al Hub funcionan antes de lanzar la ejecucion completa de 20B de tokens.
- Reproduccion de ablaciones del paper FineWeb: al usar exactamente el subconjunto `sample-10BT` y el tokenizador GPT-2, permite comparar curvas de perdida con las ablaciones publicadas por Penedo et al. (2024) sobre modelos de la misma clase.
- Banco de pruebas de infraestructura de entrenamiento distribuido: el preset `full` esta pensado para `torchrun --nproc-per-node 8` en un nodo de 8 GPU, de modo que el mismo script sirve para medir escalado, throughput y uso de memoria antes de invertir en el run definitivo.
- Docencia y formacion en preentrenamiento: la receta completa (optimizador, schedule, batch, precision, empaquetado) esta documentada de forma explicita, lo que la convierte en material didactico para explicar el presupuesto Chinchilla (6·N·D) en un modelo de 350M.
- Punto de partida para fine-tuning experimental: al ser un checkpoint pequeno (350M) y con licencia ODC-By, puede usarse como inicializacion en experimentos de ajuste sobre tareas concretas, siempre que se asuma que la base esta muy por debajo del presupuesto de entrenamiento previsto.
- Evaluacion de perplejidad sobre muestras retenidas de FineWeb-Edu: el propio autor propone evaluar el checkpoint piloto en perplejidad sobre una muestra held-out del dataset para caracterizar el estado del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tabla de resultados de la model card incluye una unica fila para el piloto (~79M tokens, 600 pasos) con la perdida final marcada como pendiente de la primera ejecucion de entrenamiento. No hay datos de MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo denso de ~350M en bf16 el peso ocupa del orden de 700 MB, y en fp32 unos 1,4 GB, mas la cache KV para 2048 tokens.
- GPU recomendadas: no se especifican para inferencia. Para el entrenamiento completo el autor indica un nodo de 8x A100 (12-15 horas para 20B de tokens).
- Cabe en GPU de consumo: si, por tamano de pesos (~350M) es compatible con GPU de consumo con suficiente VRAM, aunque no se publican requisitos oficiales.
- Opciones de despliegue: no se documentan; el flujo de entrenamiento usa `transformers` y `torchrun`, pero no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-medium-fineweb-edu (este) | ~350M | 2048 | ~79M tokens (piloto); 20B previstos | ODC-By | Hub, checkpoint piloto |
| GPT-2 medium (OpenAI) | ~355M | 1024 | ~40 GB de texto web | MIT (pesos publicados) | Hub / `transformers` |
| Modelos from-scratch de FineWeb (Penedo et al., 2024) | clase ~350M | 2048 | `sample-10BT` (ablaciones del paper) | segun paper | referencia en el paper |

La comparativa se limita a estos tres porque la informacion disponible no incluye otros modelos de la misma categoria con datos verificables. Frente a GPT-2 medium, este checkpoint comparte arquitectura y escala pero usa un dataset filtrado por calidad educativa y una ventana de 2048; sin embargo, al haberse entrenado solo con ~79M de tokens, su calidad de generacion es previsiblemente muy inferior a la de GPT-2 medium, que se entreno con ordenes de magnitud mas de datos.

## Limitaciones y advertencias

- El checkpoint es un piloto de ~79M de tokens frente a los 20B previstos: el autor advierte de que no produce texto fluido y que solo valida el pipeline, no un modelo utilizable.
- La perdida final del piloto figura como pendiente en la model card, por lo que no hay evidencia publicada de convergencia.
- Riesgo de alucinacion: no aplica en el sentido habitual porque el modelo no es capaz de generar texto coherente en este estado; cualquier uso generativo dara salidas degeneradas.
- Sesgos: no documentados, pero el dataset FineWeb-Edu es web filtrada en ingles, con los sesgos propios de datos web; no hay evaluacion de sesgos ni de toxicidad.
- Idiomas: no se documenta soporte multilingue; el entrenamiento es en ingles.
- Licencia ODC-By: permite uso comercial con atribucion, pero conviene verificar las obligaciones de atribucion del dataset FineWeb-Edu subyacente.
- No hay informacion sobre formato de pesos, cuantizaciones ni recetas de despliegue, lo que complica su integracion directa en produccion.
- No debe presentarse como alternativa a modelos de la misma escala ya entrenados; su valor es de reproducibilidad e infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/gpt2-medium-fineweb-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb (Penedo et al., 2024): https://arxiv.org/abs/2406.17557
- ML Intern (herramienta asociada): https://hf.co/chat?mode=ml-intern
