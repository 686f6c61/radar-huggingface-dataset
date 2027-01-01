# BurnyCoder/collider-ml-qg-slim-followup-s42

## Resumen

`collider-ml-qg-slim-followup-s42` es un clasificador binario de jets de quarks ligeros y gluones entrenado sobre simulaciones de Pythia 8.226 por BurnyCoder (Hypercurious Lab). Se trata de un modelo experimental de la arquitectura L-GATr-slim, una red de grafos con atención Lorentz-equivariante orientada a física de colisionadores, con 2.014.786 parámetros entrenables (2.031.202 totales). Su tarea es discriminar, a partir de las componentes de un jet, si proviene de un quark (etiqueta 1) o de un gluón (etiqueta 0), devolviendo dos logits.

El modelo es un baseline de ancho fijo entrenado desde cero con entropía cruzada, semilla 42 y 100.000 actualizaciones del optimizador, seleccionando el paso 95.000 por AUC de validación (0,913104 sobre los primeros 64.000 jets de validación). Su relevancia radica en que documenta de forma inusualmente detallada la comparación frente a otra configuración (M4a) y la transferencia entre generadores (Pythia frente a Herwig), con intervalos de confianza por remuestreo.

El repositorio ocupa 0,0 GB y no distribuye estado del optimizador; los pesos se publican en `model_weights.pt` junto a `config.yaml`, `fit.json` y `examples.json`. Está pensado exclusivamente para estudios de simulación: el propio autor advierte de que no hay validación sobre datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr-slim (red de grafos con atención Lorentz-equivariante), configuración `qg_slim_followup_s42` |
| Parametros totales | 2.031.202 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de hasta 128 constituyentes por jet |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | no disponible en los metadatos; el material de jets derivado se adapta bajo CC BY 4.0 |
| Formato de pesos | PyTorch (`model_weights.pt`), con `config.yaml` para restaurar el state dict |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura L-GATr-slim descrita en el paper arXiv:2512.17011 y en el repositorio upstream `heidelberg-hepml/lgatr`. Trabaja sobre grafos de constituyentes de jet: cada entrada incluye momentos de constituyentes sin masa, categorías de partícula y carga, además de vectores fijos de haz y de tiempo. Se conservan como máximo 128 constituyentes por jet y la salida son dos logits (gluón = 0, quark = 1), con probabilidades obtenidas mediante softmax.

El entrenamiento se realizó desde cero con pérdida de entropía cruzada, semilla 42 y 100.000 actualizaciones del optimizador. El paso 95.000 maximizó el AUC de validación (0,913104) sobre los primeros 64.000 jets de validación. Los datos proceden de una muestra de sabor ligero de Pythia 8.226, dividida localmente por fichero. El autor documenta que un reinicio de la aplicación interrumpió el entrenamiento antes de la primera validación (último paso registrado: 2.400 tras 392,91 segundos de entrenamiento) y que la repetición desde la inicialización coincidió en los 9 campos comprobados de las 13 entradas de log a la precisión registrada. No se distribuye estado del optimizador.

## Capacidades

- Clasificación binaria de jets (quark frente a gluón) a partir de hasta 128 constituyentes.
- Puntuación de quark mediante la diferencia entre el segundo y el primer logit.
- Manejo de entradas físicas estructuradas: momentos sin masa, categorías de partícula, carga y vectores de haz y tiempo.
- Salida de logits calibrables (el autor reporta ECE y ECE(T)).
- Evaluación de transferencia entre generadores (Pythia 8.226 y Herwig).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un clasificador numérico especializado.

## Casos de uso

- Etiquetado de sabor en estudios de simulación: clasificar jets simulados de Pythia como quark o gluón para construir muestras etiquetadas y comparar configuraciones de red con un baseline reproducible.
- Análisis de transferencia entre generadores: evaluar cómo degrada el clasificador al aplicarse a jets de Herwig sin reentrenar, cuantificando el desplazamiento de la pérdida (el autor reporta +0,239453 nats para M4a al pasar de Pythia a Herwig).
- Calibración de probabilidades en pipelines de física de colisionadores: usar los logits y las métricas ECE/Brier para estudiar la fiabilidad de las puntuaciones antes de combinarlas con otras variables.
- Reproducción de experimentos: restaurar el state dict con `model_weights.pt` y `config.yaml` para verificar resultados de `fit.json` y `examples.json` en entornos de investigación.
- Estudio de estabilidad de entrenamiento: emplear el registro de recuperación tras interrupción (paso 2.400) como referencia para analizar determinismo y reanudación de entrenamientos.
- Comparación de arquitecturas en física de altas energías: usar este checkpoint como baseline de ancho fijo frente a M4a en métricas de AUC, NLL, R50, R30, Brier y ECE.
- Docencia y prototipado en ML para física: ejemplo compacto (2 M de parámetros) para ilustrar grafos equivariantes aplicados a jets sin requerir infraestructura GPU grande.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 200.000 jets de Pythia y 200.000 jets de Herwig.

| Pythia | Accuracy | AUC | NLL | NLL(T) | R50 | R30 | T | Brier | ECE | ECE(T) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M4a | 0,843015 | 0,914528 | 0,370976 | 0,370205 | 41,88 | 105,15 | 1,078389 | 0,114686 | 0,011986 | 0,003101 |
| Slim | 0,843090 | 0,914699 | 0,370019 | 0,369864 | 42,00 | 109,29 | 1,039211 | 0,114503 | 0,006288 | 0,002675 |

| Herwig | Accuracy | AUC | NLL | NLL(T) | R50 | R30 | T | Brier | ECE | ECE(T) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M4a | 0,713760 | 0,809190 | 0,610429 | 0,596302 | 12,92 | 39,11 | 1,078389 | 0,200418 | 0,102902 | 0,091409 |
| Slim | 0,713100 | 0,809370 | 0,603566 | 0,596615 | 12,93 | 39,79 | 1,039211 | 0,199314 | 0,098744 | 0,092838 |

Diferencias reportadas (M4a menos slim):

- Pythia: +0,000957 nats por jet [+0,000538, +0,001411]. El autor señala que la pérdida observada menor para slim contradice la predicción direccional del estudio, aunque ambos extremos del intervalo favorecen a slim.
- Herwig: +0,006863 nats [+0,006260, +0,007466]. El cambio en esta brecha es de +0,005906 nats [+0,005161, +0,006631].
- Aplicar los mismos pesos de M4a a 200.000 jets de Herwig cambia la pérdida bruta en +0,239453 nats [+0,234955, +0,243910] respecto a Pythia; ambos extremos favorecen a Pythia.
- Los corchetes son intervalos de confianza puntuales al 95 % por remuestreo para clasificadores fijos; no cubren la variabilidad de entrenamiento ni la incertidumbre sobre la concordancia de los simuladores con jets reales.

En validación, el modelo alcanzó un AUC de 0,913104 en el paso 95.000 sobre los primeros 64.000 jets de validación del conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 2,03 M de parámetros el peso en fp32 ronda los 8 MB, pero el consumo real depende del grafo de hasta 128 constituyentes y no se ha medido.
- GPU recomendadas: no disponible. El autor menciona una comprobación separada en CPU (`independent-2026-12-29.md`), lo que indica que la inferencia es viable sin GPU.
- ¿Cabe en GPU de consumo? Prácticamente con seguridad sí, dado el tamaño del modelo, aunque no hay cifras publicadas de VRAM ni de precisión.
- Opciones de despliegue: carga directa en PyTorch restaurando el state dict desde `model_weights.pt` y `config.yaml`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son orientados a LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponibles. Solo se conoce el tiempo de entrenamiento inicial (392,91 segundos hasta el paso 2.400 tras la interrupción).
- Advertencia del autor: en una comprobación separada en CPU el checkpoint conservó las clases muestreadas de validación pero superó la tolerancia fija de logits; esa comprobación pequeña no permite estimar la tasa de discrepancia.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | AUC Pythia | AUC Herwig | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| collider-ml-qg-slim-followup-s42 | 2,03 M | Clasificación q/g | 0,914699 | 0,809370 | no disponible | Hugging Face (253 descargas) |
| M4a (configuración del mismo autor) | no disponible | Clasificación q/g | 0,914528 | 0,809190 | no disponible | Comparado en el mismo informe |
| L-GATr-slim (arquitectura prior, upstream `heidelberg-hepml/lgatr`) | no disponible | Clasificación q/g | no disponible | no disponible | no disponible | Repositorio GitHub upstream |
| Otras baselines de tagging q/g (Komiske, Metodiev y Thaler) | no disponible | Clasificación q/g | no disponible | no disponible | CC BY 4.0 (material adaptado) | Zenodo |

## Limitaciones y advertencias

- Modelo exclusivamente para estudios de simulación: no hay validación sobre datos reales, y el propio autor advierte de que las priors de clase, la selección de eventos, el generador, las definiciones de entrada y la respuesta del detector pueden alterar el rendimiento.
- Sensibilidad al generador: al pasar de Pythia a Herwig, la pérdida de M4a cambia en +0,239453 nats y el AUC cae de 0,9145 a 0,8092 en M4a (0,9147 a 0,8094 en slim).
- Una única semilla (42) no permite medir la variabilidad de entrenamiento; los intervalos por remuestreo solo cuantifican variación de muestra finita y omiten incertidumbre de los simuladores.
- Los resultados de test de Pythia para M4a eran conocidos antes de este estudio, lo que introduce un sesgo de diseño experimental en la comparación.
- Comprobación en CPU separada: el checkpoint superó la tolerancia fija de logits documentada, aunque conservó las clases muestreadas; la tasa de discrepancia no está estimada.
- Licencia del modelo no disponible en los metadatos de Hugging Face: no puede asumirse uso comercial sin consultar al autor. El material de jets adaptado de Komiske, Metodiev y Thaler y de Pathak, Komiske, Metodiev y Schwartz está bajo CC BY 4.0.
- No se distribuye estado del optimizador, lo que impide reanudar el entrenamiento con exactitud; solo se documenta una recuperación parcial tras el paso 2.400.
- Semilla única, configuración experimental `qg_slim_followup_s42` y nomenclatura ("slim") procedente de una configuración anterior B5a que permanece en pausa: puede haber ambigüedad entre el nombre visible y la configuración real.
- No hay métricas de latencia, ni de memoria, ni de despliegue en producción; el modelo no está pensado para servir tráfico en línea.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-qg-slim-followup-s42
- Colección (Collider Physics ML Hillclimbing): https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Estudio en GitHub: https://github.com/BurnyCoder/collider-physics-machine-learning
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Método y resultados (comparación q/g): https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-comparison.md
- Reproductibilidad: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/reproducibility.md
- Implementación de entrenamiento (commit fijado): https://github.com/BurnyCoder/collider-physics-machine-learning/tree/bc10096241620177e6103325a7f476c589f69310
- Paper de la arquitectura original: https://arxiv.org/abs/2512.17011
- Repositorio upstream L-GATr: https://github.com/heidelberg-hepml/lgatr
- Comprobación independiente en CPU (2026-12-29): https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-2026-12-29.md
- Plan de muestreo de validación: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/validation-sample-plan.md
- Evidencia de recuperación tras interrupción: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-precheckpoint.md
- Intervalos emparejados: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/paired-readouts.md
- Muestra de sabor ligero de Pythia 8.226 (Zenodo): https://doi.org/10.5281/zenodo.3164691
- Material de jets de Pathak, Komiske, Metodiev y Schwartz: https://doi.org/10.5281/zenodo.3066475
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- SHA-256 de `model_weights.pt`: 758d5316e08624c40fa1e75be82173d0df52f02539d9f324aa15742faa87ddad
