# BurnyCoder/collider-ml-top-early-factorial

## Resumen

`BurnyCoder/collider-ml-top-early-factorial` es un conjunto de 32 modelos de clasificación de jets (top tagging) entrenados por BurnyCoder como parte de un estudio factorial de ablación sobre el dataset Top Tagging Reference Dataset. Cada modelo clasifica jets simulados como fondo QCD (clase 0) o top hadrónico (clase 1) y corresponde a una celda de un diseño factorial 2×2 (proyecciones escalar-vector adicionales y sesgo de atención extra) replicado en 8 bloques de semilla.

El propósito declarado no es ofrecer un tagger de producción, sino estudiar la optimización en un punto final temprano fijo: 32/32 ajustes a 2.500 actualizaciones. La métrica objetivo es la pérdida de validación en nats por jet, con resultados de NLL entre 0,172432 y 0,188807 y AUC entre 0,977225 y 0,981369 según la celda.

Su relevancia es metodológica: publica pesos, configuraciones y logits verificables (se reprodujeron exactamente 1.024.000 de 1.024.000 predicciones sobre 32.000 jets de validación) para auditar conclusiones estadísticas sobre interacciones entre componentes. El autor advierte explícitamente que estos pesos no son aptos para datos de detector ni para afirmaciones de descubrimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de jets con proyecciones escalar-vector y sesgo de atención adicional (familia transformer/atención sobre constituyentes del jet); detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada variable de constituyentes del jet) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `model_weights.pt`) |
| Idiomas soportados | no aplica (modelo de física de partículas, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model_weights.pt`), acompañado de `config.json`, `fit.json` y `examples.json` por carpeta |
| Tamano del repo | 0,3 GB |
| Dataset | Top Tagging Reference Dataset (DOI 10.5281/zenodo.2603256) |
| Numero de modelos | 32 (8 bloques de semilla × 4 celdas factoriales) |
| Actualizaciones de entrenamiento | 2.500 por ajuste |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de jets construido con PyTorch que incorpora dos componentes controlados por el diseño factorial: proyecciones escalar-vector adicionales (controladas por el primer dígito de la celda) y un sesgo de atención extra (controlado por el segundo dígito). Los multiplicadores prescritos se instalan en el constructor del modelo y no forman parte del estado de tensores, por lo que cada configuración debe mantenerse junto a su archivo de pesos correspondiente.

El entrenamiento se realizó sobre el Top Tagging Reference Dataset con 2.500 actualizaciones por ajuste, en un diseño de 8 bloques de semilla completos (32/32 ajustes). El punto final es la pérdida de validación en nats por jet. El panel de validación original tiene 32.000 jets (15.650 QCD, 16.350 top); el panel estricto tiene 31.675 jets (15.650 QCD, 16.025 top), tras eliminar 299 jets de señal que coinciden con un cuadrimomento top almacenado en entrenamiento y 26 jets vistos por primera vez en filas de validación anteriores. Solo la señal tiene esa clave, por lo que la dificultad y el equilibrio de clases pueden cambiar.

Los resultados del análisis factorial indican: acoplamiento con media −0,002928 (7/8 negativos entre no empates, Holm p = 0,1406, dirección no resuelta); sesgo de par con media +0,001666 (1/8 negativos entre no empates, Holm p = 0,1406, dirección no resuelta y media contradictoria con la reducción predicha); interacción con media −0,004325 (8/8 negativos entre no empates, Holm p = 0,02344, interacción negativa). Ninguna media cambia de signo en el panel más estricto, y el autor subraya que esto no establece equivalencia.

## Capacidades

- Clasificación binaria de jets simulados: QCD (0) frente a top hadrónico (1).
- Inferencia determinista y reproducible: los logits publicados se reproducen exactamente sobre el panel de validación.
- Evaluación de ablaciones: cada celda factorial permite comparar el efecto de los dos componentes del diseño.
- Suministro de logits por celda en formato NPZ para análisis estadístico posterior.
- Ejemplos incluidos (`examples.json`) con los cuatro primeros jets de cada clase en el panel filtrado.
- No dispone de capacidades de generación de texto, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Auditoría de estudios de ablación: usar los 32 ajustes y sus logits para reproducir los tests de signo y los valores p de Holm reportados, verificando consistencia entre semillas sobre datos fijos.
- Investigación de optimización temprana: estudiar el comportamiento de la pérdida de validación a 2.500 actualizaciones como punto final controlado, comparando celdas factoriales sin necesidad de reentrenar.
- Docencia en física de partículas y machine learning: ilustrar un diseño factorial 2×2 con réplicas por semilla sobre un dataset público de referencia (Top Tagging Reference Dataset).
- Desarrollo de metodología estadística: emplear los pares de paneles (original de 32.000 jets y estricto de 31.675) para evaluar el impacto de la fuga de señal por cuadrimomentos repetidos.
- Verificación de reproducibilidad de pipelines: comprobar que una implementación de inferencia reproduce los 1.024.000 logits publicados sobre los 32.000 jets de validación.
- Análisis de sesgo de atención en arquitecturas de tagging: aislar el efecto del sesgo de atención adicional (segundo dígito de celda) sobre NLL y AUC en un horizonte corto de entrenamiento.

## Benchmarks y rendimiento

Resultados por celda sobre el panel de validación (NLL en nats por jet, menor es mejor; AUC):

| Celda | CP | Validation NLL | AUC |
| --- | ---: | ---: | ---: |
| 1 | 11 | 0,175161 | 0,980491 |
| 2 | 00 | 0,175074 | 0,980504 |
| 3 | 10 | 0,176587 | 0,979933 |
| 4 | 01 | 0,177830 | 0,979657 |
| 5 | 00 | 0,181666 | 0,980846 |
| 6 | 10 | 0,179425 | 0,980689 |
| 7 | 01 | 0,179012 | 0,980586 |
| 8 | 11 | 0,173259 | 0,981270 |
| 9 | 10 | 0,186511 | 0,979151 |
| 10 | 01 | 0,188807 | 0,977225 |
| 11 | 11 | 0,185734 | 0,979075 |
| 12 | 00 | 0,182774 | 0,980651 |
| 13 | 01 | 0,177749 | 0,979746 |
| 14 | 11 | 0,175214 | 0,980529 |
| 15 | 00 | 0,173682 | 0,980242 |
| 16 | 10 | 0,172432 | 0,981369 |
| 17 | 11 | 0,176364 | 0,981299 |

Las celdas 18 a 32 no aparecen en el fragmento de model card disponible. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparación con taggers de referencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,3 GB para 32 modelos, lo que sugiere pesos del orden de pocos MB por ajuste.
- GPU recomendadas: no disponible; por el tamaño del repositorio, la inferencia es viable en GPU consumer (por ejemplo, RTX 3090 o RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se especifican mínimos.
- Opciones de despliegue: PyTorch nativo (los pesos son `model_weights.pt` con `config.json`); no se documentan exportaciones a ONNX, TorchScript ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros taggers de top en la información disponible. Como referencia de categoría, el dataset empleado es el Top Tagging Reference Dataset (DOI 10.5281/zenodo.2603256), sobre el que existen otros modelos de la literatura; no obstante, no se aportan datos comparativos de parámetros, contexto, rendimiento ni licencia para establecer una tabla.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| collider-ml-top-early-factorial | no disponible | no disponible | NLL 0,172432–0,188807; AUC 0,977225–0,981369 | no disponible | Hugging Face (repo 0,3 GB) |
| Alternativas de top tagging | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos están pensados para estudiar optimización en un punto final temprano fijo; el autor indica que no son aptos para datos de detector, afirmaciones de descubrimiento ni para elegir hiperparámetros sobre este panel.
- Los ajustes cortos (2.500 actualizaciones) no permiten establecer ganancias tras entrenamiento completo ni resolver las hipótesis originales.
- Limitaciones de generalización: acceso temprano a validación, horizonte corto, fallo del control de etiquetas de entrenamiento original y dependencia entre jets relacionados.
- Los tests de signo solo abordan la consistencia entre semillas sobre datos fijos; no establecen equivalencia.
- El panel estricto elimina 299 jets de señal con cuadrimomento top repetido en entrenamiento y 26 vistos antes en validación; solo la señal tiene esa clave, por lo que la dificultad y el equilibrio de clases pueden variar.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Cada configuración debe emparejarse con su archivo de pesos; los multiplicadores prescritos no forman parte del estado de tensores y un emparejamiento incorrecto invalida la inferencia.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-top-early-factorial
- Protocolo del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/early-factorial-plan.md
- Resultados y condiciones: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/early-factorial.md
- Datos y uso (reproducibilidad): https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/reproducibility.md
- Dataset Top Tagging Reference: https://doi.org/10.5281/zenodo.2603256
- Logits por celda (ejemplo, celda 1): https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/early_top/cell-01.npz
