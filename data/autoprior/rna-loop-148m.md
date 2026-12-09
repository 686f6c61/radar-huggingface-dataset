# Autoprior/rna-loop-148m

## Resumen

Autoprior/rna-loop-148m (Loop-148M) es un transformer con bucles ("looped transformer") de 152,3 millones de parametros desarrollado por Autoprior para la prediccion de estructura secundaria de ARN en regimen de fuerte cambio de distribucion (out-of-distribution, OOD) a nivel de familia. El modelo aborda un problema conocido de los grandes modelos de lenguaje de ARN: la alta puntuacion F1 en distribucion se obtiene a menudo memorizando motivos de las familias de entrenamiento, mientras que el rendimiento se desploma en familias no vistas. Loop-148M redistribuye capacidad desde el ancho del modelo hacia pasadas iterativas de refinamiento con pesos compartidos, logrando un mejor compromiso entre tamano y generalizacion.

El modelo se evalua sobre el benchmark CHANRG (arXiv:2603.22330) con separacion estricta entre prueba en distribucion (n=13.696) y familias OOD no vistas (n=18.718: GenA=12.497, GenC=4.424, GenF=1.797). Alcanza 0.3403 de F1 exacto supervisado (0.3994 flex) y 0.3854 exacto en transferencia zero-shot bpRNA -> CHANRG, superando a RiNALMo-651M (0.2140) con 4,4 veces menos parametros.

Es relevante porque demuestra que un modelo compacto con refinamiento iterativo puede superar a modelos de lenguaje de ARN fundacionales mucho mayores en generalizacion OOD, un escenario critico para el diseno de ARN y la anotacion de estructuras en genomas poco caracterizados. La licencia Apache-2.0 facilita su adopcion comercial e investigadora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer): tronco 1D con pesos compartidos + cabeza 2D de contactos por pares |
| Parametros totales | 152.304.589 (147.631.350 tronco 1D + 4.673.239 cabeza 2D) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de biologia computacional, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

Loop-148M combina un tronco 1D de 147,6M de parametros que aplica pasadas iterativas de refinamiento con pesos compartidos (K en {1, 3, 5}, evaluadas mediante `test_ensemble` y en modo de pasada unica K=1) con una cabeza 2D ligera de 4,67M de parametros que predice mapas de contactos de pares de bases simetricos. El umbral de decision es th=0.22 para Loop-148M y th=0.06 para su hermano Loop-33M. La innovacion clave es desplazar capacidad del ancho del modelo hacia la profundidad efectiva mediante iteracion, lo que mejora la generalizacion a familias no vistas.

El entrenamiento incorpora regularizacion explicita contra el sobreajuste a familias sobrerrepresentadas: limite de muestreo por familia (fam_cap=64) y ponderacion de pares positivos (pos_weight=10.0) para que las geometrias de apareamiento poco frecuentes no queden ahogadas. La evaluacion usa F1 exacto de pares de bases (mean_f1_exact) como metrica principal y F1 flex (±1 nt de deslizamiento) como metrica secundaria. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO (no aplicable a esta tarea, probablemente).

## Capacidades

- Prediccion de estructura secundaria de ARN: genera mapas de contactos de pares de bases simetricos a partir de secuencia.
- Generalizacion OOD a familias de ARN no vistas durante el entrenamiento.
- Refinamiento iterativo configurable (K=1, 3, 5) y modo ensemble.
- Transferencia zero-shot entre dominios (bpRNA -> CHANRG).
- Salida de mapas de contactos con umbral ajustable (th=0.22).
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingues de lenguaje natural ni modo thinking.
- No dispone de vision ni audio.

## Casos de uso

- Anotacion de estructura secundaria de ARN en genomas poco caracterizados: el modelo mantiene F1 OOD de 0.3403 en familias no vistas, lo que permite predecir estructuras en organismos sin datos de entrenamiento especificos.
- Diseno de ARN terapeutico: la prediccion fiable de apareamientos en secuencias novedosas ayuda a evaluar candidatos antes de sintesis.
- Filtrado de candidatos en pipelines de diseno generativo: usar el mapa de contactos como prior para descartar secuencias con estructuras inestables o no deseadas.
- Transferencia zero-shot a nuevos conjuntos de datos: con F1 exacto de 0.3854 en bpRNA -> CHANRG, sirve como modelo base para dominios sin anotaciones.
- Investigacion en generalizacion de modelos biologicos: el modelo es un caso de estudio de como el refinamiento iterativo mejora la retencion OOD (51,4% frente a 23,5%-28,2% de la familia RiNALMo).
- Despliegue en entornos con recursos limitados: con 152,3M de parametros y licencia Apache-2.0, puede ejecutarse en GPU de consumo para experimentacion.
- Comparacion de arquitecturas en benchmarks de ARN: util como linea base compacta frente a modelos fundacionales de mayor tamano.

## Benchmarks y rendimiento

Resultados sobre CHANRG (F1 exacto de pares de bases):

| Modelo | Parametros | ID test (exacto) | OOD medio (exacto) | GenA (n=12.497) | GenC (n=4.424) | GenF (n=1.797) | Retencion OOD/ID |
|---|---|---|---|---|---|---|---|
| Loop-148M (pass=1) | 152,3M | 0.6509 | 0.3403 | no disponible | no disponible | no disponible | 52,3% |
| Loop-148M (ens [1,3,5]) | 152,3M | 0.6552 | 0.3365 | 0.3705 | 0.2796 | 0.2404 | 51,4% |
| Loop-33M (ens [1,3,5]) | 37,8M | 0.5934 | 0.3175 | 0.3205 | 0.3397 | 0.2420 | 53,5% |
| RiNALMo-651M | 651M | 0.7579 | 0.2140 | no disponible | no disponible | no disponible | 28,2% |
| ERNIE-RNA | no disponible | no disponible | 0.2807 | no disponible | no disponible | no disponible | no disponible |
| EternaFold | no disponible | no disponible | 0.3064 | no disponible | no disponible | no disponible | no disponible |
| structRFM | no disponible | no disponible | 0.3124 | no disponible | no disponible | no disponible | no disponible |
| OFoldNA-SS (referencia) | no disponible | no disponible | 0.3898 | no disponible | no disponible | no disponible | no disponible |
| RiNALMo-mega-148M | 148M | no disponible | 0.1697 | no disponible | no disponible | no disponible | no disponible |

Transferencia zero-shot bpRNA -> CHANRG (153,5M, ens3): 0.3854 exacto / 0.4556 flex, frente a 0.3733 exacto del base-148M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 152,3M de parametros en fp16 serian aproximadamente 305 MB de pesos, mas activaciones.
- GPU recomendadas: no especificadas; por tamano, cabe en GPU de consumo como RTX 4090, RTX 3090 o incluso inferiores.
- Cabe en GPU de consumo: si, por el reducido numero de parametros.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato de pesos no esta indicado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD F1 exacto (CHANRG) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-148M | 152,3M | no disponible | 0.3403 | Apache-2.0 | Hugging Face |
| RiNALMo-651M | 651M | no disponible | 0.2140 | no disponible | no disponible |
| RiNALMo-mega-148M | 148M | no disponible | 0.1697 | no disponible | no disponible |
| ERNIE-RNA | no disponible | no disponible | 0.2807 | no disponible | no disponible |
| EternaFold | no disponible | no disponible | 0.3064 | no disponible | no disponible |
| structRFM | no disponible | no disponible | 0.3124 | no disponible | no disponible |

Loop-148M lidera el OOD F1 exacto entre los modelos fundacionales y termodinamicos comparados, con casi el doble de retencion OOD/ID que la familia RiNALMo.

## Limitaciones y advertencias

- Modelo especializado en estructura secundaria de ARN; no es un modelo de lenguaje general ni soporta tareas de texto, codigo o vision.
- El rendimiento OOD depende del benchmark CHANRG; no se han publicado resultados en otros conjuntos OOD.
- Riesgo de sobreajuste a las familias de entrenamiento pese a las regularizaciones (fam_cap=64, pos_weight=10.0).
- No se dispone de informacion sobre sesgos, composicion del dataset ni cobertura taxonomica.
- Longitud de contexto no documentada; secuencias muy largas pueden quedar fuera de las capacidades del modelo.
- Licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales ni patentes asociadas.
- El tamano del repositorio es 0.0 GB y no se indica el formato de pesos, lo que puede complicar la carga directa.
- Sin datos de latencia ni throughput para produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Autoprior/rna-loop-148m
- Organizacion Autoprior en Hugging Face: https://huggingface.co/Autoprior
- Paper de referencia: arXiv:2603.22330 (citado en la model card)
