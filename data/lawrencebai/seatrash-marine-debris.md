# LawrenceBai/seatrash-marine-debris

## Resumen

SeaTrash es un conjunto de tres checkpoints de deteccion de objetos entrenados sobre MDImageNet, un dataset de 34 clases de residuos marinos publicado por el Instituto Nacional de Investigacion Oceanica de Taiwan (NAMR) bajo licencia CC BY 4.0. El modelo no es una arquitectura unica, sino un ensemble de tres detectores independientes, D-FINE-X, ECDet-X (EdgeCrafter) y RF-DETR-L, cuyas predicciones se combinan mediante Weighted Box Fusion (WBF) con pesos 2:2:1. Los tres pesos publicados corresponden exactamente a la configuracion que el autor presento a la competicion internacional de reconocimiento de imagenes de residuos marinos de 2026.

El problema que resuelve es la deteccion y clasificacion de basura marina en imagenes, una tarea con clases muy desbalanceadas y objetos pequenos o parcialmente ocluidos. La combinacion de tres detectores con sesgos distintos mejora el mAP macro de forma medible: el mejor modelo individual alcanza 0.7219 y el ensemble sube a 0.7659 sobre el split de validacion LIVE de 1.512 imagenes.

Es relevante ahora porque publica los pesos exactos del envio final junto con el contrato de fusion completo, lo que permite reproducir la inferencia sin reentrenar. El repositorio ocupa 1,9 GB y solo contiene pesos en formato PyTorch `.pth`, sin dataset, imagenes ni logs de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres detectores: D-FINE-X, ECDet-X (EdgeCrafter) y RF-DETR-L, fusionados con Weighted Box Fusion |
| Parametros totales | No disponible (tres checkpoints de 1.004.469.853 B, 799.959.213 B y 137.791.121 B en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos publicados son `.pth` en precision original |
| Idiomas soportados | zh, en (etiquetas y documentacion; el modelo procesa imagenes) |
| Licencia | Mixta: Apache-2.0 (arquitecturas D-FINE, EdgeCrafter, RF-DETR) y CC BY 4.0 (derivados de MDImageNet) |
| Formato de pesos | PyTorch `.pth` (tres ficheros) |

## Arquitectura y entrenamiento

El sistema es un ensemble de tres detectores densos basados en transformer y CNN. D-FINE-X aporta un detector con decodificacion fine-grained; ECDet-X (EdgeCrafter) es una variante orientada a eficiencia computacional; RF-DETR-L es un detector DETR-like de Roboflow con backbone escalable. Cada uno se entreno por separado sobre MDImageNet (34 clases) y se selecciono el mejor checkpoint por validacion: D-FINE-X en la epoca 35, ECDet-X en su mejor epoca y RF-DETR-L en la epoca 21 con pesos EMA.

La innovacion principal no esta en la arquitectura sino en el pipeline de fusion y en el entrenamiento con Dense Copy-Paste: se pegaron objetos de TACO y SeaClear sobre las imagenes de MDImageNet para aumentar la densidad de instancias de clases raras. SeaClear se desactivo por defecto por problemas de licencia. SAM 2.1 se uso solo en fase offline para generar 150 mascaras de clases de cola; no hay destilacion ni parametros de SAM en los checkpoints. La fusion WBF usa pesos 2:2:1 (D-FINE : ECDet : RF-DETR), `iou_thr=0.85`, `skip_box_thr=0.001`, `conf_type="avg"`, entrada letterbox de 960 px, NMS por modelo con IoU 0.85, maximo 100 cajas por imagen, suelo de confianza 0.001 y semilla 42.

## Capacidades

- Deteccion de objetos en imagenes con 34 clases de residuos marinos (macro mAP@0.5 como metrica principal).
- Localizacion de cajas delimitadoras con puntuaciones de confianza calibradas por consenso de tres modelos.
- Manejo de clases desbalanceadas gracias al entrenamiento con Dense Copy-Paste y a la fusion multi-modelo.
- Robustez ante objetos pequenos, parcialmente ocluidos o en escenas con multiples instancias.
- Inferencia por lotes (batch 8) con pipeline reproducible en PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector visual.
- Capacidades multilingues limitadas a las etiquetas de clase y documentacion en chino e ingles.

## Casos de uso

- Monitorizacion de playas y costas: procesar imagenes de camaras fijas o drones para cuantificar residuos por clase y priorizar limpieza; el ensemble a 960 px detecta objetos pequenos que un solo modelo pierde.
- Vigilancia de puertos y vias fluviales: integrar el detector en pipelines de video para alertar sobre acumulaciones de plastico o redes, usando el umbral de confianza bajo (0.001) y el top-100 de cajas para no descartar candidatos.
- Auditoria de vertederos y plantas de reciclaje: clasificar residuos en cintas transportadoras con las 34 clases y generar estadisticas por categoria.
- Investigacion oceanografica: anotar automaticamente grandes volumenes de imagenes de campanas de muestreo, reduciendo el trabajo manual de etiquetado previo a revision humana.
- Limpieza de datasets y control de calidad: usar el ensemble como preetiquetador y filtrar detecciones de baja confianza para revision.
- Despliegue en sistemas de alerta temprana: ejecutar la inferencia en servidores con GPU y enviar avisos cuando la densidad de residuos supere un umbral configurable.
- Evaluacion comparativa de detectores: servir como referencia reproducible para medir D-FINE, ECDet y RF-DETR sobre MDImageNet con el contrato de fusion documentado.

## Benchmarks y rendimiento

| Configuracion | macro mAP@0.5 (34 clases, pycocotools) |
|---|---:|
| D-FINE-X (individual) | 0.7219 |
| ECDet-X (individual) | 0.7091 |
| RF-DETR-L (individual) | 0.6829 |
| Ensemble WBF 2:2:1 (configuracion final) | 0.7659 |
| Reejecucion con puerta F3 | 0.7624 (PASS, ventana 0.7659 ± 0.005) |
| Envio al test set privado (2.092 imagenes, sin GT publico) | 0.7416315 |

La validacion se realizo sobre el split LIVE de 1.512 imagenes. La promocion de 2 a 3 fuentes se justifico con un bootstrap a nivel de imagen de 1.000 replicas: delta = +0.0068, IC 95% [+0.0019, +0.0122], P(delta > 0) = 0.9950.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano de los tres checkpoints (1,9 GB en total) se estima un consumo moderado, pero el autor no publica cifras.
- GPU recomendadas: no especificadas; por el tipo de detectores y la entrada de 960 px se recomienda una GPU con al menos 8-16 GB de VRAM para inferencia por lotes.
- Cabe en GPU consumer: probablemente si en RTX 3060/4060 o superiores, aunque no hay confirmacion del autor.
- Opciones de despliegue: PyTorch nativo con los scripts `ensemble/scripts/optimized_inference.py` e `infer_submit.py` del repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a detectores visuales).
- Latencia y throughput: no disponibles. El autor fija batch 8 y semilla 42, pero no publica tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto/entrada | mAP@0.5 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| SeaTrash (este) | Ensemble D-FINE-X + ECDet-X + RF-DETR-L | 34 | 960 px | 0.7659 (val) | Mixta Apache-2.0 / CC BY 4.0 | Pesos en HF, 1,9 GB |
| D-FINE-X individual | Detector | 34 | 960 px | 0.7219 (val) | Apache-2.0 | Incluido en el repo |
| ECDet-X individual | Detector | 34 | 960 px | 0.7091 (val) | Apache-2.0 | Incluido en el repo |
| RF-DETR-L individual | Detector | 34 | 960 px | 0.6829 (val) | Apache-2.0 | Incluido en el repo |

No se dispone de comparaciones publicadas con otros detectores de residuos marinos sobre MDImageNet en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el dataset MDImageNet, que debe solicitarse por registro en la web de NAMR; sin el no se puede reentrenar ni validar de forma completa.
- La licencia es mixta y exige conservar la atribucion de MDImageNet (CC BY 4.0) y de los upstreams Apache-2.0 (D-FINE, EdgeCrafter, RF-DETR) en cualquier redistribucion o derivado.
- El autor no conserva evidencia de la posicion final ni de informacion de la fase de finales; las cifras solo cubren hasta el envio del 31 de agosto de 2026.
- El test set privado (2.092 imagenes) no tiene ground truth publico, por lo que el 0.7416315 no es verificable de forma independiente.
- Riesgo de falsos positivos por el suelo de confianza 0.001 y el top-100 de cajas; en produccion conviene filtrar por umbral superior.
- El ensemble triplica el coste de inferencia frente a un modelo individual; el autor no publica latencias.
- Los sesgos del dataset MDImageNet (distribucion geografica y de clases) se heredan; el rendimiento puede degradarse en escenarios fuera de distribucion.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; usarlo fuera de deteccion visual no es adecuado.
- SeaClear esta desactivado por defecto por incertidumbre de licencia, lo que puede afectar a clases de cola que dependian de esas instancias.

## Enlaces

- Hugging Face: https://huggingface.co/LawrenceBai/seatrash-marine-debris
- Repositorio GitHub: https://github.com/NextBai/seatrash-marine-debris
- Resultados y metodologia: https://github.com/NextBai/seatrash-marine-debris/blob/main/docs/results.md
- D-FINE (upstream): no disponible en la informacion proporcionada
- EdgeCrafter / ECDet (upstream): no disponible en la informacion proporcionada
- RF-DETR (upstream): no disponible en la informacion proporcionada
- MDImageNet (NAMR, CC BY 4.0): no disponible enlace directo en la informacion proporcionada
