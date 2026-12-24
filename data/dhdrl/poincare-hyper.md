# DHDRL/poincare-hyper

## Resumen

poincare-hyper es un modelo de investigación en curso desarrollado por DHDRL que compara dos geometrías de representación —espacio hiperbólico de Poincaré (P) frente a espacio euclídeo (E)— para un modelo de tallo multimodal de genómica y epigenómica. El objetivo es comprobar si codificar la jerarquía de biosamples (ontologías Cell Ontology y UBERON, más grafos auxiliares de taxonomía) en la bola de Poincaré mejora la predicción de señal genómica respecto a un control euclídeo idéntico en todo lo demás.

El modelo predice 7 ensayos epigenómicos (DNase, H3K27ac, H3K27me3, H3K36me3, H3K4me1, H3K4me3 y CTCF) a partir únicamente de secuencia de ADN en ventanas de 8.192 pb, condicionado por el punto jerárquico del biosample. Con aproximadamente 3,13 M de parámetros por brazo, es un modelo pequeño pensado para ablación controlada, no para producción.

Su relevancia actual es metodológica: documenta de forma transparente un protocolo pre-registrado con particiones cromosómicas bloqueadas (chr9 como test y chr10 como confirmación, ambas sin leer), y reporta una ventaja pequeña pero estadísticamente significativa de la geometría de Poincaré en biosamples vistos (+0,0037 de Pearson, p = 0,0041) y un empate en biosamples no vistos. El estado declarado por el autor es "investigación en progreso, no un modelo publicado ni congelado".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional 1-D dilatado sobre ADN (torre DNA) + tallo jerárquico compartido multi-campo con núcleo MLP y cabeza residual condicionada por FiLM; geometría de Poincaré o euclídea según el brazo |
| Parametros totales | ~3,13 M por brazo (6,26 M en el checkpoint, que incluye copia EMA de los pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 8.192 pb con bins de 32 pb; dimensión latente/de condicionamiento de 8 |
| Tipos de cuantizacion | no disponible (entrenado con fp16 AMP; operaciones de la bola en fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entrada de secuencia de ADN) |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoint de PyTorch (librería pytorch); tamano del repo 0,0 GB indicado en Hugging Face, sin detalle adicional de formato |

## Arquitectura y entrenamiento

La torre de ADN es un codificador convolucional 1-D dilatado que procesa ventanas one-hot de 8.192 pb con un tallo de anchura 256 y LayerNorm pre-norm por canales dentro de cada bloque dilatado, produciendo características por bin de 32 pb. Sobre esa salida actúa un tallo jerárquico compartido multi-campo: un único embedding de jerarquía común a varios campos (ontología de biosamples Cell Ontology + UBERON y grafos auxiliares de taxonomía PBDB, metadatos taxonómicos de The Well y una taxonomía de procesos del CERN), donde cada nodo tiene un código aprendido mapeado por un MLP núcleo compartido.

La única diferencia entre los dos brazos es la geometría: en el brazo P la salida del núcleo se mapea a la bola de Poincaré con curvatura c = 0,455 y recorte radial en 1,408 (0,95 / sqrt(c)); en el brazo E se usa como vector euclídeo. El punto jerárquico del biosample condiciona una cabeza residual mediante FiLM con condicionamiento normalizado por RMS para igualar escalas entre geometrías. La predicción final es media de la señal de los biosamples de entrenamiento más residual condicionado. El objetivo de jerarquía (enmienda A4) es una pérdida de ranking por margen (margen 1,0) más un prior radial de profundidad (peso 1,0), idéntico en ambos brazos.

La receta de entrenamiento es idéntica para P y E: batch 64, learning rate 1e-3, schedule coseno sobre 19 M muestras (296.875 pasos), fp16 AMP, semilla 1, sobre Kaggle T4 x2. Los datos son señal procesada ENCODE GRCh38 (política de uso sin restricciones) y secuencia de referencia hg38, con 7 ensayos y 37 biosamples de entrenamiento más 14 biosamples no vistos para generalización. Se excluyen fuentes de acceso controlado o solo investigación, y sistemas como AlphaGenome son únicamente de evaluación, nunca fuente de entrenamiento, profesor ni transferencia de pesos. Partición: chr1 entrenamiento, chr8 validación/desarrollo (usado para todos los resultados reportados), chr9 test bloqueado sin leer y chr10 confirmación bloqueado sin leer.

## Capacidades

- Predicción de señal epigenómica (7 ensayos: DNase, H3K27ac, H3K27me3, H3K36me3, H3K4me1, H3K4me3, CTCF) a partir solo de secuencia de ADN.
- Condicionamiento por identidad de biosample mediante jerarquía ontológica (Cell Ontology y UBERON).
- Representación jerárquica multi-campo con geometría hiperbólica de Poincaré o euclídea (brazos comparables).
- Generalización a tipos celulares no vistos durante el entrenamiento (evaluada en 14 biosamples).
- Modo de tarea: DNA-only, sin datos de donante ni entradas adicionales.
- No dispone de tool calling, capacidades de agente, visión, audio ni generación de texto: el pipeline declarado es "other".

## Casos de uso

- Estudio de ablación de geometrías de representación: comparar Poincaré frente a euclídeo en un modelo genómico pequeño con protocolo pre-registrado, replicando la receta de 296.875 pasos para validar si la jerarquía ontológica codificada en geometría hiperbólica mejora la correlación por biosample.
- Predicción de perfiles epigenómicos en tipos celulares pobres en datos: entrenar con 37 biosamples y evaluar la transferencia a los 14 no vistos, útil para priorizar ensayos experimentales en células raras.
- Integración de ontologías biomédicas como nodos jerárquicos: usar Cell Ontology y UBERON como códigos aprendidos para que el modelo comparta información entre tipos celulares relacionados taxonómicamente.
- Prototipado de modelos de secuencia de bajo coste: con ~3,13 M de parámetros y entrenamiento en dos T4, sirve para experimentos académicos con presupuesto de cómputo reducido antes de escalar a backbones de ADN preentrenados.
- Evaluación reproducible con particiones bloqueadas: chr9 y chr10 sin leer permiten un test limpio de un solo uso tras el congelado, un patrón útil para equipos que publican metodología genómica.
- Análisis de correlación por biosample y ensayo: el evaluador mide Pearson `own` por biosample y proporciona desglose por ensayo, aplicable a estudios de fiabilidad de predicciones epigenómicas.

## Benchmarks y rendimiento

Métrica: Pearson `own` medio por biosample (correlación entre la predicción de un biosample y su señal medida, promediada sobre sus ensayos evaluados). Checkpoints finales en el paso 296.875, semilla 1. Wilcoxon de dos colas emparejado entre biosamples; se exige p < 0,05 para declarar victoria, en caso contrario empate.

| Comparacion | P | E | P − E | IC 95% | Wilcoxon p | Resultado |
|---|---|---|---|---|---|---|
| 37 biosamples de entrenamiento en chr8 | 0,6642 | 0,6605 | +0,0037 | [+0,0018, +0,0059] | 0,0041 | P ligeramente superior, efecto pequeno |
| 14 biosamples no vistos en chr8 | 0,5358 | 0,5465 | −0,0107 | [−0,0453, +0,0211] | 0,54 | empate |

La comparación primaria pre-registrada (B1) es el Pearson `own` medio sobre los 14 biosamples no vistos en chr8, cuyo resultado es empate. El autor reporta además la ventaja en los 37 biosamples de entrenamiento. No se ha leído el resultado de chr9 (test bloqueado) ni chr10 (confirmación bloqueada), por lo que ambos siguen pendientes tras el congelado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja para un modelo de ~3,13 M de parámetros (del orden de decenas de MB en pesos y activaciones); no se publica una cifra oficial.
- GPU recomendadas: entrenado en Kaggle T4 x2 con fp16 AMP; el código está escrito para mantenerse compatible con TPU/XLA.
- Cabe en cualquier GPU de consumo actual, incluidas GPU integradas y CPU para inferencia; no se requiere A100/H100.
- Opciones de despliegue: PyTorch (librería declarada); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poincare-hyper (DHDRL) | ~3,13 M por brazo | 8.192 pb (bins de 32 pb) | Convolucional 1-D + tallo jerárquico hiperbólico/euclídeo, DNA-only, 7 ensayos | apache-2.0 | Repo de Hugging Face, investigación en progreso |
| AlphaGenome (mencionado por el autor) | no disponible | no disponible | Sistema de deep learning genómico; excluido como fuente de entrenamiento y usado solo para evaluación | no disponible | no disponible |
| Control euclídeo E (mismo repo) | ~3,13 M | 8.192 pb | Misma arquitectura sin geometría de Poincaré | apache-2.0 | Incluido en el mismo proyecto |

No se dispone de datos comparativos adicionales con otros modelos genómicos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado explícitamente declarado por el autor: investigación en progreso, no un modelo publicado ni congelado; los pesos y resultados pueden cambiar.
- Los resultados reportados no se han verificado de forma independiente más allá de los ficheros de evaluación del proyecto.
- La comparación primaria pre-registrada (biosamples no vistos) resulta en empate; la ventaja de Poincaré es pequeña (+0,0037) y solo sobre biosamples de entrenamiento.
- El autor documenta un cambio de etiqueta posterior sin enmienda: se llamó "B1-style" al resultado sobre 37 biosamples en lugar de al conjunto no visto de 14; conviene leer ambos números.
- Los resultados de test (chr9) y confirmación (chr10) no existen aún en abierto; cualquier afirmación de superioridad general no está respaldada hasta el congelado.
- El modelo predice 7 ensayos en un único modo DNA-only; no incorpora datos de donante, y los biosamples se identifican solo por términos ontológicos.
- Licencia Apache 2.0 permite uso comercial de los pesos, pero las fuentes de datos tienen políticas propias (ENCODE sin restricciones; PBDB y taxonomía CERN CC0; The Well CC-BY 4.0 requiere atribución).
- Exclusión de fuentes de acceso controlado o solo investigación; no usar como sustituto de sistemas genómicos licenciados sin evaluar derechos de datos.
- Sesgo y riesgo de alucinación no evaluados ni reportados en la información disponible; en predicción de señal genómica debe interpretarse como estimación con incertidumbre, no como medida experimental.

## Enlaces

- Hugging Face: https://huggingface.co/DHDRL/poincare-hyper
- PROJECT.md (citado en la model card): https://huggingface.co/DHDRL/poincare-hyper/blob/main/PROJECT.md (ruta referenciada; no se proporciona URL directa en la información disponible)
- Paper, blog, demo o repositorio adicionales: no disponible en la información proporcionada.
