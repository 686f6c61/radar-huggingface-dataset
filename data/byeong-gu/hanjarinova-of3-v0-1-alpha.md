# Byeong-gu/HanjariNova-OF3-v0.1-alpha

## Resumen

HanjariNova-OF3 v0.1-alpha es un checkpoint de ajuste fino (fine-tuning) de prueba de concepto construido sobre la arquitectura de codigo abierto OpenFold3, en concreto sobre el modelo base `of3-ob-2025-06-30-174k`. Lo desarrolla el usuario Byeong-gu y explora la adaptacion post-entrenamiento de pesos de prediccion de estructura atomica completa (all-atom) hacia una mejor geometria local de la cadena principal (backbone) y un muestreo de conformaciones extendidas o no globulares. El modelo se publica bajo licencia Apache 2.0 y esta etiquetado para tareas de biologia y prediccion de estructura de proteinas.

Se trata de un PoC temprano entrenado durante 485 pasos de optimizador en precision mixta bf16 con un decaimiento EMA de 0.999. Su alcance declarado es la evaluacion comparativa en investigacion y la reproducibilidad, no el diseno de complejos multi-cadena ni interfaces proteina-ligando o GPCR. El repositorio ocupa 4,6 GB y contiene los pesos EMA de inferencia en formato PyTorch (`.pt`), compatibles con los runners estandar de OpenFold3 mediante `init_from_ema_weights: true`.

Su relevancia radica en que demuestra que un ajuste fino corto y acotado sobre OpenFold3 puede reducir de forma estadisticamente significativa el error de longitud de enlace Cα–Cα y desplazar la compacidad global (radio de giro) en objetivos no vistos, lo que resulta interesante para estudios de reproducibilidad y para quienes quieran explorar el post-entrenamiento de modelos de prediccion estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenFold3 (base `of3-ob-2025-06-30-174k`), prediccion de estructura atomica completa (all-atom) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos EMA en `.pt`, precision mixta bf16 en entrenamiento) |
| Idiomas soportados | no disponible (modelo no linguistico; tarea de estructura de proteinas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, compatible con `weights_only=True`); repo de 4,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenFold3, orientada a la prediccion de estructura de proteinas con representacion atomica completa. El checkpoint se obtiene por ajuste fino del modelo base `of3-ob-2025-06-30-174k` durante 485 pasos de optimizador en precision mixta `bf16-mixed`, con un decaimiento EMA de 0.999. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelo.

El foco del ajuste es la geometria local del backbone y el muestreo de conformaciones no globulares o extendidas. La evaluacion se realizo en 30 objetivos de cadena unica no vistos, con 3 semillas aleatorias por objetivo, aplicando pruebas de Wilcoxon de rangos con signo y pruebas t pareadas bilaterales. La innovacion destacable es la propia metodologia de adaptacion post-entrenamiento y su evaluacion estadistica rigurosa, mas que cambios arquitectonicos nuevos.

## Capacidades

- Prediccion de estructura de proteinas de cadena unica con representacion atomica completa.
- Mejora de la geometria local del backbone: reduccion del error de longitud de enlace Cα–Cα.
- Muestreo de conformaciones extendidas o no globulares (desplazamiento del radio de giro).
- Compatibilidad con los runners de inferencia estandar de OpenFold3 (`init_from_ema_weights: true`).
- Carga de pesos en modo seguro (`weights_only=True`).
- No dispone de capacidades de generacion de texto, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue (no es un modelo linguistico).

## Casos de uso

- Evaluacion comparativa de reproducibilidad: el modelo sirve como referencia para replicar el experimento de ajuste fino sobre OpenFold3 y verificar las diferencias medidas frente al baseline en los 30 objetivos de holdout.
- Estudio de geometria de backbone: puede emplearse para analizar como un ajuste fino corto afecta al error de enlace Cα–Cα en predicciones de cadena unica, con fines de investigacion metodologica.
- Exploracion de conformaciones extendidas: util para investigacion sobre muestreo de estados no globulares, dado el desplazamiento significativo observado en el radio de giro.
- Benchmarking de pipelines de inferencia OpenFold3: sirve para validar la integracion de checkpoints finetuned en runners estandar y comprobar la carga de pesos EMA.
- Investigacion academica en prediccion estructural: uso como punto de partida para experimentos controlados sobre post-entrenamiento de modelos all-atom.
- Comparacion de metricas de calidad estructural: permite reproducir las pruebas estadisticas (Wilcoxon, t pareada) sobre metricas como Rg, error de enlace y choques estericos.
- No se recomienda para diseno de complejos multi-cadena, interfaces proteina-ligando ni GPCR, segun el alcance declarado del autor.

## Benchmarks y rendimiento

Evaluacion pareada sobre N = 30 objetivos de cadena unica no vistos (3 semillas por objetivo):

| Metrica | Baseline OpenFold3 (media) | Fine-tuned v0.1-alpha (media) | Delta | Valor p (Wilcoxon) |
|---|---|---|---|---|
| Radio de giro (Rg, Å) | 21,9918 | 21,2912 | -0,7006 | 0,00256 |
| Error de longitud de enlace Cα–Cα (Å) | 0,0393 | 0,0369 | -0,0025 | 0,00123 |
| Choques estericos leves (< 2,5 Å) | 667,7333 | 671,4000 | +3,6667 | 0,01009 |
| Choques estericos severos (< 2,0 Å) | 170,8667 | 170,3667 | -0,5000 | 0,56010 |

Observacion clave del autor: el error de geometria local Cα–Cα disminuye de forma significativa (0,0393 Å a 0,0369 Å, p = 0,00123) junto con un desplazamiento significativo de la compacidad global (Rg, p = 0,00256), mientras que los choques estericos severos no cambian de forma significativa (p = 0,5601).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 4,6 GB, lo que da una referencia del orden de magnitud del checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: runners estandar de OpenFold3 con `init_from_ema_weights: true`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base / arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HanjariNova-OF3 v0.1-alpha | OpenFold3 (`of3-ob-2025-06-30-174k`) | no disponible | no disponible | Mejora en Cα–Cα y Rg frente al baseline en 30 objetivos | Apache 2.0 | Hugging Face |
| OpenFold3 (baseline `of3-ob-2025-06-30-174k`) | OpenFold3 | no disponible | no disponible | Referencia del estudio (valores baseline de la tabla) | Apache 2.0 (upstream) | Codigo abierto |
| Otros modelos de prediccion estructural (p. ej. AlphaFold2/3, ESMFold) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un proof-of-concept temprano (v0.1-alpha) entrenado solo 485 pasos; no esta destinado a produccion.
- No esta ajustado para complejos multi-cadena, interfaces proteina-binder ni GPCR.
- Los choques estericos severos no mejoran de forma significativa (p = 0,5601); de hecho, los choques leves aumentan ligeramente (+3,6667, p = 0,01009).
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion estructural: no evaluado de forma especifica; el modelo puede generar conformaciones plausibles pero incorrectas en objetivos fuera de su dominio de entrenamiento.
- La licencia Apache 2.0 cubre codigo, documentacion y pesos (`hanjarinova_of3_v0.1_alpha.pt`), permitiendo uso academico y comercial de I+D en benchmarking; el motor propietario `HanjariFold` y el ajuste fino comercial requieren contacto con Hanjari (`hanjarifold.net`).
- No se dispone de informacion sobre idiomas, contexto ni cuantizaciones, por lo que no debe asumirse compatibilidad con flujos de inferencia distintos de OpenFold3.

## Enlaces

- Hugging Face: https://huggingface.co/Byeong-gu/HanjariNova-OF3-v0.1-alpha
- Sitio del autor (licencias comerciales): hanjarifold.net
- Repositorio de OpenFold3: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
