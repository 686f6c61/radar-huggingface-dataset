# BurnyCoder/collider-ml-t1-m2-c3-top-muon-reg-s42

## Resumen

M2v3 (también referenciado como `collider-ml-t1-m2-c3-top-muon-reg-s42`) es un modelo de *jet tagging* para física de altas energías desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de su estudio de simulación *Collider Physics ML Hillclimbing*, Track 1. Resuelve la clasificación binaria de jets: distingue jets QCD (etiqueta 0) de jets de top hadrónico (etiqueta 1) a partir de los cuadrimomentos de hasta 128 partículas constituyentes por jet.

Arquitectura de tipo transformer con atención Lorentz-equivariante: 12 bloques, 8 cabezas, 32 canales vectoriales y 96 escalares, 2.327.284 parámetros totales (2.310.900 entrenables), entrenado en FP32 con entropía cruzada y optimizador SplitBlockMuon. El checkpoint seleccionado (paso 100.000) alcanza un AUC de 0.986785 en validación completa y 0.987298 en el conjunto de test Top, superando a la línea base B2 en accuracy, AUC, NLL y Brier.

Su relevancia radica en ser una implementación abierta y reproducible (licencia MIT) que compara variantes arquitectónicas sobre el *Top Tagging Reference Dataset* con análisis estadístico pareado, y en que introduce un acoplamiento GLU vector-escalar y un sesgo de pares en el sistema de reposo, evaluados frente a L-GATr-slim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Lorentz-equivariante con GLU acoplado vector-escalar y sesgo de pares suave en reposo; 12 bloques, 8 cabezas |
| Parametros totales | 2.327.284 (2.310.900 entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128 partículas por jet |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | No aplica (modelo de clasificación numérica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint nativo); safetensors/GGUF no disponibles |
| Tarea | Clasificación binaria de jets (QCD = 0, top hadrónico = 1) |
| Entrada | Cuadrimomentos de constituyentes (hasta 128 partículas por jet) |
| Framework | PyTorch |

## Arquitectura y entrenamiento

El modelo es un transformer equivariante bajo el grupo de Lorentz con 12 bloques y 8 cabezas de atención. Cada bloque procesa 32 canales vectoriales (representaciones vectoriales bajo Lorentz) y 96 canales escalares, con dropout 0.05. Las dos innovaciones respecto a la línea base L-GATr-slim de Petitjean et al. son un GLU (gated linear unit) que acopla las reps vectoriales y escalares de forma conjunta, y un sesgo de pares en el sistema de reposo del jet, suavizado. La equivarianza se refiere a la acción conjunta pretendida sobre las partículas retenidas y los vectores de referencia; la precisión finita, la selección de partículas y las referencias fijas limitan la simetría efectiva.

Se entrenó con entropía cruzada en FP32, semilla 42, usando SplitBlockMuon con tasa 0.0005 y decaimiento 0.15, más AdamW auxiliar con tasa 0.0003 y decaimiento 0.01. Microbatch de 32 × 4 lotes acumulados, warmup lineal durante 1.000 actualizaciones y decaimiento coseno planificado a 100.000 pasos. Se validó cada 5.000 pasos sobre los primeros 64.000 jets de validación; el mejor AUC registrado correspondió al paso 100.000, que es también el último guardado. Tiempo de entrenamiento: 23.662,05 s (6,573 h); pico máximo de asignación de PyTorch: 2,314 GiB. El dataset de referencia es el *Top Tagging Reference Dataset* (Zenodo, registro 2603256).

## Capacidades

- Clasificación binaria de jets: QCD frente a top hadrónico.
- Procesamiento de hasta 128 constituyentes por jet mediante cuadrimomentos.
- Sesgo inductivo Lorentz-equivariante sobre partículas retenidas y vectores de referencia.
- Manejo de salida probabilística calibrada (se reportan ECE y ECE con temperatura, NLL y NLL con temperatura).
- No dispone de capacidades de lenguaje, generación de texto, visión, audio, tool calling ni razonamiento multi-paso.
- No es un modelo conversacional ni soporta agentes.

## Casos de uso

- **Clasificación de jets en análisis offline de HEP**: se ejecuta sobre conjuntos de jets simulados (por ejemplo, producción de top a LHC) para puntuar cada jet con una probabilidad de ser top hadrónico; el modelo se adecúa porque está entrenado específicamente sobre el *Top Tagging Reference Dataset* y su formulación Lorentz-equivariante preserva las propiedades cinemáticas de los constituyentes.
- **Estudio comparativo de arquitecturas equivariantes**: sirve como referencia reproducible en pipelines de evaluación de modelos alternativos (L-GATr-slim, variantes B1/B2) gracias a los registros de entrenamiento y los scripts publicados en el repositorio Track 1.
- **Simulación de eficiencia de selección (rejection R30/R50)**: la salida probabilística permite fijar umbrales y calcular curvas de rechazo de QCD para estimar tasas de selección de señal en estudios de investigación; el modelo reporta R50 de 573,62 y R30 de 2347,84 en el test Top.
- **Calibración de clasificadores en física experimental**: las métricas ECE y ECE(T) permiten usar el modelo como bloque de calibración en cadenas de clasificación de jets, siempre que se tenga en cuenta el ECE observado (0,007588) y la disponibilidad de NLL con temperatura.
- **Investigación metodológica sobre estimaciones pareadas**: los intervalos bootstrap publicados permiten reutilizar el modelo como caso de estudio para comparar estimadores de diferencia (accuracy en pp, AUC, NLL, R50/R30) bajo control de pesos fijos.
- **Base para experimentos de *hill climbing* reproducibles**: al publicar pesos, logs y configuraciones (semilla 42, SplitBlockMuon), el modelo es un punto de partida para reproducir o extender el estudio en nuevos conjuntos de datos de jets.
- **Validación de estabilidad de entrenamiento**: su contraste frente a baselines que corrieron sin reinicio intermedio documenta cómo el reinicio a mitad de pase afecta el presupuesto de visitas a filas, útil para diseñar protocolos de entrenamiento comparables.

## Benchmarks y rendimiento

Resultados en el conjunto de test Top completo (negrita = mejor valor observado; las diferencias restan el modelo derecho al izquierdo; pp = puntos porcentuales):

| Metrica | M2v3 (ours) | B2 (prior, ampliado) | Diferencia (izq.−der.) | Rango pareado 95% |
|---|---:|---:|---:|---:|
| Accuracy ↑ | **94,295 %** | 94,168 % | +0,127 pp | [+0,087 pp, +0,166 pp] |
| AUC ↑ | **0,987298** | 0,986720 | +0,000578 | [+0,000506, +0,000648] |
| NLL ↓ | **0,142859** | 0,145948 | −0,003089 | [−0,003481, −0,002686] |
| NLL(T) ↓ | **0,141886** | 0,144969 | −0,003083 | [−0,003430, −0,002721] |
| R50 ↑ | **573,62** | 531,35 | +42,27 | [0,00, +84,35]; 100.000 sorteos [+3,01, +84,67] |
| R30 ↑ | **2347,84** | 2294,48 | +53,36 | [−335,91, +506,96]; 100.000 sorteos [−336,96, +496,02] |
| Brier ↓ | **0,042175** | 0,043110 | −0,000934 | [−0,001071, −0,000803] |
| ECE ↓ | 0,007588 | **0,007426** | +0,000162 | [−0,000229, +0,000551] |
| ECE(T) ↓ | 0,001435 | **0,001386** | +0,000049 | [−0,000522, +0,000719] |
| Tiempo de entrenamiento ↓ | 6,573 h | **4,589 h** | +1,984 h | — |

Validación completa del checkpoint seleccionado: AUC 0,986785. En el análisis pareado original, los intervalos de muestra completa para ambas medidas de rechazo frente a cualquier control incluían cero; con 100.000 sorteos los límites de R50 frente a B2 son positivos, mientras que R30 y las comparaciones de rechazo frente a B1 siguen sin conclusión.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 2,33 M de parámetros en FP32 (≈9,3 MB de pesos); el pico de asignación registrado durante el entrenamiento fue de 2,314 GiB, que incluye buffers de entrenamiento, no solo inferencia. No se publica una cifra específica de VRAM de inferencia.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos ~1-2 GB de memoria libre debería poder ejecutar la inferencia en FP32, pero el autor no publica una recomendación.
- GPU de consumo: presumiblemente cabe en cualquier GPU de consumo modernas (RTX 30xx/40xx, incluso integradas con suficiente memoria), aunque no hay medida publicada.
- Opciones de despliegue: carga directa en PyTorch (el modelo se distribuye como pesos PyTorch); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El único dato temporal es el del entrenamiento (23.662,05 s; pico 2,314 GiB).
- Coste de entrenamiento documentado: 6,573 h con SplitBlockMuon y AdamW auxiliar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Test Top AUC | Test Top Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| M2v3 (ours) | 2.327.284 | Hasta 128 partículas por jet | 0,987298 | 94,295 % | MIT | Pesos y código en Hugging Face + GitHub |
| B2 (prior, ampliado aquí) | No disponible | Hasta 128 partículas por jet | 0,986720 | 94,168 % | No disponible | Reproducido localmente en el mismo estudio |
| B1 (prior) | No disponible | Hasta 128 partículas por jet | No disponible | No disponible | No disponible | Línea base del estudio |
| L-GATr-slim (Petitjean et al., arXiv:2512.17011) | No disponible | No disponible | No disponible | No disponible | No disponible | Paper arXiv |

La comparación cuantitativa publicada es frente a B2 y B1; L-GATr-slim es la arquitectura de referencia de la que derivan los modelos extendidos. No hay datos públicos de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje porque la tarea es clasificación de jets.

## Limitaciones y advertencias

- Los resultados son exploratorios y provienen de un único checkpoint seleccionado a posteriori; no implican un efecto arquitectónico confirmado.
- El estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre splits de Top y falló un control de etiquetas permutadas.
- Los cambios combinados (GLU acoplado + sesgo de pares + reorganización a mitad de pase ausente en las líneas base) impiden atribuir la mejora a un componente concreto.
- Una única semilla (42) limita la generalización; no se garantiza sensibilidad a detectores reales.
- Las comparaciones de rechazo R30 frente a B2 y de R50/R30 frente a B1 no son concluyentes (intervalos que incluyen cero).
- La equivarianza Lorentz es solo pretendida: la precisión finita, la selección de partículas y las referencias fijas limitan la simetría.
- El modelo está entrenado sobre simulación (*Top Tagging Reference Dataset*) y no se ha validado en datos reales de detector.
- ECE y ECE(T) son ligeramente peores que en B2; la diferencia no es estadísticamente significativa según el rango pareado.
- El entrenamiento de M2v3 consumió 6,573 h frente a 4,589 h de B2, por lo que el presupuesto de cómputo no es equivalente en distribución de visitas a filas.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías de idoneidad para producción; el autor no ha publicado validación en producción.
- El tamaño del repositorio es de 0,0 GB según la ficha, lo que sugiere que los pesos pueden no estar efectivamente subidos o que el cálculo está redondeado; conviene verificar antes de descargar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/BurnyCoder/collider-ml-t1-m2-c3-top-muon-reg-s42)
- [Repositorio Track 1 (GitHub)](https://github.com/BurnyCoder/collider-physics-machine-learning)
- [Paper (PDF)](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf)
- [Colección Collider Physics ML Hillclimbing](https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb)
- [Resultados interactivos](https://burnycoder.github.io/collider-physics-machine-learning/)
- [Top Tagging Reference Dataset (Zenodo)](https://zenodo.org/records/2603256)
- [Definiciones de entradas y splits](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md)
- [Detalles de arquitectura](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md)
- [Registro de la ejecución](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_m2_c3_top_muon_reg_s42.json)
- [Logs de entrenamiento e identificadores de checkpoint](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json)
- [Revisión independiente](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md)
- [Registros de entrenamiento](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md)
- [Todas las comparaciones pareadas](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md)
- [Exclusiones estrictas (solapamiento de fuentes Top)](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md)
- [L-GATr-slim (Petitjean et al., arXiv:2512.17011)](https://arxiv.org/abs/2512.17011)
