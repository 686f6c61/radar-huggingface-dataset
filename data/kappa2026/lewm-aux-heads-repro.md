# kappa2026/lewm-aux-heads-repro

## Resumen

`kappa2026/lewm-aux-heads-repro` es un repositorio de reproduccion independiente del modelo LeWorldModel (LeWM, arXiv:2603.19312) con las cabezas auxiliares de entrenamiento propuestas en DA-LeWM (arXiv:2608.18746). No es un modelo de lenguaje, sino un world model latente orientado a planificacion en el entorno PushT: un encoder ViT-tiny de 12 capas y 192 dimensiones, un predictor autorregresivo de 6 capas y 18.034.478 parametros totales (el paper cita ~15M), entrenado con el objetivo SIGReg.

El valor del repositorio no esta en los pesos en si, sino en su protocolo de evaluacion controlado: todas las variantes se entrenan con el mismo script y se evaluan sobre los mismos 200 problemas de PushT con las mismas semillas de CEM. Con esa configuracion, las cabezas auxiliares (inverse-dynamics y goal-conditioned action) elevan la tasa de exito a 20k pasos del 43,5% al 78,0% (p = 2,2e-14, McNemar emparejado), y a 40k pasos alcanzan el 90,0% (180/200), estadisticamente empatado con los pesos oficiales congelados (87,0%, p = 0,263).

Es relevante ahora porque documenta dos resultados negativos pre-registrados (el coste de consistencia ACID no ayuda: 86,5% frente a 90,0%, p = 0,092; y la generalizacion out-of-distribution no mejora en 3 de 4 ejes) y porque expone discrepancias entre el paper y el repositorio oficial en el numero de epocas y en el tamano del dataset de PushT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model latente tipo JEPA: encoder ViT-tiny (12 capas, 3 cabezas, hidden 192) + predictor autorregresivo de 6 capas (historial 3, 16 cabezas, MLP 2048), embeddings de 192 dimensiones |
| Parametros totales | 18.034.478 (recuento propio del autor incluyendo todos los submodulos; el paper cita ~15M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de historial de 3 frames, `num_steps=4`, `frameskip=5`, imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision y control, no linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,3 GB; no se detalla el formato de los checkpoints) |

## Arquitectura y entrenamiento

El modelo sigue el diseno LeWM: un encoder ViT-tiny que proyecta observaciones de 224x224 a embeddings de 192 dimensiones, y un predictor autorregresivo de 6 capas con 16 cabezas de atencion y MLP de 2048 que modela la dinamica latente con un historial de 3 frames. El objetivo de entrenamiento es SIGReg con peso 0,09, junto con la perdida del world model. Se anaden dos cabezas MLP de 2 capas ocultas (anchura 256, GELU + LayerNorm, entrada 2x192, salida 10) que solo se usan en entrenamiento y se descartan en evaluacion: una cabeza de dinamica inversa (`L_inv` sobre `t = 0..T-2` de cada ventana de 4 frames) y una cabeza de accion condicionada por objetivo (`L_goal` sobre `k = 0..T-2`). La perdida total es `L = L_WM + 0,1·L_inv + 0,1·L_goal`.

El entrenamiento usa AdamW con learning rate 5e-5, weight decay 1e-3, batch 128, bf16, grad clip 1,0 y schedule cosine con warmup lineal. Los datos provienen de `quentinll/lewm-pusht` (`pusht_expert_train.h5`, 2.336.736 frames, 18.685 episodios), con `num_steps=4`, `frameskip=5` y split de entrenamiento 0,9 con semilla fija 3072. Cada ejecucion de 20k pasos tarda 63-65 minutos en una unica RTX 4090 a 4,6-5,7 iteraciones por segundo. La planificacion en evaluacion usa CEM con 300 candidatos, 30 iteraciones, 30 elites, varianza inicial 1, horizonte de 5 chunks x 5 pasos de entorno (25 pasos) y horizonte deslizante 5.

## Capacidades

- Modelado de dinamica latente para planificacion: predice embeddings futuros a partir de observaciones y permite optimizar secuencias de acciones en espacio latente.
- Planificacion por CEM (Cross-Entropy Method) con coste de distancia latente al objetivo.
- Entrenamiento auto-supervisado sobre trayectorias de PushT sin necesidad de recompensas.
- Cabezas auxiliares de dinamica inversa y accion condicionada por objetivo, utiles como senal de entrenamiento.
- Evaluacion reproducible con escenarios y semillas fijos (200 problemas, semilla 20261223).
- Soporte de un modulo IDM externo (MLP de 167.946 parametros) para el coste de consistencia ACID en tiempo de planificacion.
- No dispone de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Planificacion de control en PushT: el modelo sirve como world model para un planificador CEM que optimiza acciones en espacio latente; con 90,0% de exito a 40k pasos es adecuado para experimentos de control basado en modelo.
- Reproduccion de resultados academicos: permite verificar de forma independiente el efecto de las cabezas auxiliares de DA-LeWM con un protocolo emparejado y semillas fijas.
- Estudio de escalado de pasos de entrenamiento: la curva 5k/10k/15k/20k/40k cuantifica como crece la tasa de exito y donde se satura la ganancia de las cabezas.
- Ablacion controlada de componentes: el mismo script con `--heads 1` y `--heads 0` permite aislar el efecto de las cabezas sin cambiar datos ni evaluacion.
- Analisis de generalizacion out-of-distribution: el repositorio documenta 4 ejes OOD donde el modelo con cabezas no supera al oficial en 3 de ellos, util para disenar evaluaciones de robustez.
- Investigacion de costes de consistencia en planificacion: el modulo IDM (R² de validacion 0,794 sobre 9.314 transiciones) permite probar el termino ACID y medir su impacto real (86,5% frente a 90,0%).
- Referencia para diseno de protocolos de evaluacion: el uso de 200 escenarios fijos, semilla de CEM determinista (`seed*1000 + solves*17 + 1`) y McNemar emparejado sirve como plantilla metodologica.

## Benchmarks y rendimiento

| Pasos | B1 con cabezas | B0 sin cabezas | Delta | McNemar (W/L) | p (bilateral) |
|---|---|---|---|---|---|
| 5k | 13,5% (27/200) | 8,5% (17/200) | +5,0 pp | 21 / 11 | 0,110 |
| 10k | 38,0% (76/200) | 20,5% (41/200) | +17,5 pp | 55 / 20 | 1,1e-4 |
| 15k | 73,0% (146/200) | 39,0% (78/200) | +34,0 pp | 80 / 12 | <1e-12 |
| 20k | 78,0% (156/200) | 43,5% (87/200) | +34,5 pp | 80 / 11 | 2,2e-14 |

Resultados adicionales reportados:

| Configuracion | Exito | Comparacion |
|---|---|---|
| B1r (40k pasos) | 90,0% (180/200) | Empate estadistico con pesos oficiales congelados (87,0%, 174/200; p = 0,263) |
| B1 + ACID (planificacion) | 86,5% | Frente a 90,0% sin ACID, p = 0,092 (no significativo) |
| Paper LeWM (referencia) | 96,0 ± 2,83% | Resultado del paper original, no reproducido en este protocolo |
| Generalizacion OOD | No mejor en 3 de 4 ejes | Frente al modelo oficial |

## Requisitos de hardware

- Entrenamiento: una unica RTX 4090, 63-65 minutos por ejecucion de 20k pasos a 4,6-5,7 iteraciones por segundo en bf16.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo tiene 18,03M de parametros y el repositorio ocupa 0,3 GB.
- GPU recomendadas: RTX 4090 para entrenamiento; para inferencia y planificacion CEM no se especifican requisitos, pero el coste computacional dominante es el bucle de 300 candidatos x 30 iteraciones de CEM.
- Cabe en GPU de consumo: si, el entrenamiento completo cabe en una RTX 4090.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; es un world model, no un modelo de lenguaje).
- Latencia y throughput: 4,6-5,7 iteraciones por segundo en entrenamiento con RTX 4090; no se reporta latencia de planificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento PushT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kappa2026/lewm-aux-heads-repro` (B1r, 40k) | 18,03M | Historial 3 frames, horizonte 25 pasos | 90,0% (180/200) | MIT | Hugging Face |
| LeWM oficial (pesos congelados) | ~15M segun paper | Historial 3 frames, horizonte 25 pasos | 87,0% (174/200) en este protocolo; 96,0 ± 2,83% en el paper | no disponible | Repositorio oficial |
| DA-LeWM (paper) | no disponible | no disponible | Ganancias reportadas por el paper, no reproducidas aqui | no disponible | Paper arXiv:2608.18746 |

## Limitaciones y advertencias

- Modelo especifico de PushT: no es un modelo de lenguaje ni de vision general; no soporta texto, codigo ni conversacion.
- El resultado de 90,0% a 40k pasos no supera de forma estadisticamente significativa a los pesos oficiales (p = 0,263); la diferencia de +3 pp es solo una estimacion puntual.
- El coste de consistencia ACID no aporta mejora (86,5% frente a 90,0%, p = 0,092).
- La generalizacion out-of-distribution no mejora en 3 de 4 ejes frente al modelo oficial.
- Discrepancias documentadas con el paper: el paper usa 10 epocas para PushT (Apéndice E) mientras el config del repositorio oficial tiene `max_epochs: 100`; el dataset del paper tiene 20.000 episodios frente a los 18.685 distribuidos en Hugging Face (media de 125 pasos frente a 196).
- El recuento de parametros (18.034.478) difiere del citado en el paper (~15M) porque incluye todos los submodulos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de reproduccion, no un modelo con soporte de la comunidad.
- No se especifican formatos de pesos ni opciones de cuantizacion, lo que dificulta el despliegue fuera del script de entrenamiento original.
- La licencia MIT permite uso comercial, pero el modelo solo es aplicable a tareas de control en PushT.

## Enlaces

- Hugging Face: https://huggingface.co/kappa2026/lewm-aux-heads-repro
- DOI Zenodo: https://zenodo.org/badge/DOI/10.5281/zenodo.25381788.svg (DOI 10.5281/zenodo.25381788)
- Paper DA-LeWM: arXiv:2608.18746
- Paper LeWM: arXiv:2603.19312
- Dataset: `quentinll/lewm-pusht` (`pusht_expert_train.h5`)
