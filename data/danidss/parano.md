# danidss/ParaNO

## Resumen

ParaNO es una familia de operadores neuronales basados en Fourier desarrollados por Daniel Sánchez y colaboradores (Imperial College London y otros), presentados en el artículo *Paradifferential Neural Operators: Better Call Bony for Non-Linear PDEs* (arXiv:2612.19029). El modelo resuelve un problema clásico en el aprendizaje de ecuaciones en derivadas parciales (PDE): los operadores neuronales estándar basados en Fourier tienen dificultades para capturar las interacciones entre escalas de frecuencia que introducen las no linealidades.

ParaNO aborda esta limitación apoyándose en el cálculo paradiferencial y en la descomposición de Bony, lo que le permite modelar de forma eficiente las interacciones inter-escala. El repositorio de Hugging Face publica los pesos entrenados para los 13 benchmarks de las tablas 1 a 3 del artículo (GeoPDE, The Well y TheNL6), cada uno con tres semillas (42, 1 y 2). Cada modelo ronda los 2 millones de parámetros reales, con rejillas que van de 64×64 a 221×51 y canales de entrada/salida adaptados a cada tarea.

Es relevante porque ofrece una alternativa ligera (≈2M de parámetros, repo de 0,3 GB) y de código abierto (MIT) para simulación de PDEs no lineales, con pesos, normalizadores y métricas de evaluación por muestra incluidos en cada checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal basado en Fourier con cálculo paradiferencial (descomposición de Bony) |
| Parametros totales | Aproximadamente 2M por modelo (variable según tarea) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre rejillas espaciales de 64×64 a 221×51) |
| Tipos de cuantizacion | No disponible; los registros usan IEEE fp32 |
| Idiomas soportados | No aplica (modelo numérico para PDEs) |
| Licencia | MIT |
| Formato de pesos | safetensors (con `config.json` formato `parano/2` y `record.json`) |

## Arquitectura y entrenamiento

ParaNO es un operador neuronal basado en Fourier que incorpora cálculo paradiferencial mediante la descomposición de Bony. Esta formulación descompone las interacciones entre frecuencias de distinta escala, lo que permite capturar de forma explícita los acoplamientos no lineales que los operadores de Fourier clásicos aproximan de manera menos eficiente. Cada checkpoint incluye su configuración completa (`ParaNOConfig`), los normalizadores estadísticos entrenados y un `record.json` con el error relativo L2 por muestra del split de test.

Se publican 13 modelos correspondientes a los benchmarks de las tablas 1–3 del artículo, entrenados con las semillas 42, 1 y 2. Las tareas cubren GeoPDE (Navier–Stokes, Darcy, plasticidad, perfil aerodinámico, flujo en tubería), The Well (Rayleigh–Bénard, flujo cortante) y TheNL6 (operador de Dirichlet–Neumann, hiperelasticidad, Kuramoto–Sivashinsky, turbulencia de superficie cuasi-geostrófica, flujo adelgazante, ondas viscoacústicas). Los modelos de tipo rollout predicen un frame por llamada a partir de los 10 anteriores apilados en canales (incluyendo los dos canales del medio en `nl6/vaw`), y se ejecutan de forma autorregresiva sobre sus propias predicciones. Dos modelos (`nl6/hyp` y `the_well/shear_flow`) usan FFT inversa `packed`; el resto usa `hermitian`, según se indica en `config.json`.

## Capacidades

- Aproximación de operadores de PDEs no lineales sobre rejillas 2D (64×64, 85×85, 101×31, 128×32, 64×128, 129×129, 128×128, 221×51).
- Predicción de campos físicos: vorticidad, presión, perfil de plasticidad, número de Mach, velocidad horizontal, flujo normal, desplazamiento hiperelástico, etc.
- Rollouts autorregresivos de 10 frames a partir de 10 frames previos apilados en canales.
- Evaluación integrada con métrica de error relativo L2 medio mediante `parano.evaluate`.
- Normalizadores estadísticos embebidos en los pesos para cada checkpoint.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, capacidades multilingües ni visión/audio.

## Casos de uso

- Simulación rápida de flujos incompresibles: usar `geo_pde/navier_stokes` para predecir 10 frames de vorticidad a partir de 10 previos en rejillas 64×64, útil como surrogate de CFD en fases de diseño iterativo.
- Caracterización de medios porosos: emplear `geo_pde/darcy` para mapear permeabilidad a presión en rejillas 85×85, acelerando estudios de yacimientos o materiales compuestos.
- Análisis de procesos de conformado: aplicar `geo_pde/plasticity` para predecir 4 campos en 20 consultas temporales a partir del perfil de matriz, útil en simulación de fabricación.
- Aerodinámica preliminar: usar `geo_pde/airfoil` y `geo_pde/pipe` para estimar número de Mach o velocidad horizontal desde coordenadas de malla, integrable en pipelines de optimización de geometría.
- Turbulencia atmosférica y oceánica: emplear `the_well/rayleigh_benard` y `the_well/shear_flow` para rollouts de 10 frames con 4 campos, útil en estudios climáticos o de convección.
- Problemas inversos y de contorno: usar `nl6/dno` para obtener el flujo normal desde la superficie, o `nl6/hyp` para hiperelasticidad a partir del desplazamiento.
- Simulación de dinámicas caóticas: `nl6/ks` (Kuramoto–Sivashinsky) y `nl6/sqg` (turbulencia SQG) permiten rollouts autorregresivos de 10 frames en rejillas 64×64.
- Sismología y propagación de ondas: `nl6/vaw` predice 10 frames y el medio en 22 canales de entrada, útil para modelado de ondas viscoacústicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los errores por muestra del split de test se almacenan en cada `record.json` dentro del repositorio, y el artículo (arXiv:2612.19029, tablas 1–3) contiene las métricas comparativas; no se han transcrito aquí cifras concretas.

## Requisitos de hardware

- VRAM estimada: muy reducida (≈2M de parámetros en fp32 ≈ 8 MB de pesos por modelo, más activaciones de rejilla y normalizadores); el repo completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no requiere A100/H100.
- Cabe en GPU de consumo (RTX 4090, RTX 3090, incluso GPUs de gama media) y también en CPU.
- Opciones de despliegue: paquete `parano` + `nl6` (`pip install parano nl6`), con `from_pretrained(name, seed=42, device="cuda")`; no hay integración publicada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Los registros se calcularon en IEEE fp32 y el autor advierte que las matmuls en precisión reducida o `autocast` alteran los errores.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros operadores neuronales (FNO, DeepONet, etc.) más allá de las referencias del artículo.

## Limitaciones y advertencias

- Los registros publicados corresponden a evaluaciones en IEEE fp32; usar matmuls de precisión reducida o `autocast` modifica los errores reportados.
- Cada modelo está especializado en una única tarea y rejilla; no hay un modelo generalista.
- No es un modelo de lenguaje: no dispone de capacidades de texto, tool calling, agentes ni multilingüismo.
- El número de canales de entrada/salida y la resolución de rejilla están fijados por checkpoint; no se documenta soporte para rejillas arbitrarias.
- Los rollouts autorregresivos de 10 frames pueden acumular error; el autor no reporta análisis de estabilidad a largo plazo en la información disponible.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero se solicita citar el artículo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto reciente (creado en diciembre de 2026) y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/danidss/ParaNO
- Artículo: https://arxiv.org/abs/2612.19029
- Página del proyecto: https://circle-group.github.io/research/ParaNO
- Código: https://github.com/danidss/ParaNO
- Datasets: https://huggingface.co/datasets/danidss/TheNL6, https://huggingface.co/datasets/danidss/TheWell-ParaNO, https://huggingface.co/datasets/danidss/GeoPDE-ParaNO
