# Laurie/Sams

## Resumen

Laurie/Sams es un repositorio de pesos del modelo SAM3 (Segment Anything Model 3) de Meta, publicado por el usuario Laurie para dar soporte al servicio de segmentacion del proyecto png2pptx. Contiene dos checkpoints: el original `sam3.pt` de Meta (3,45 GB), sin modificar, y un checkpoint afinado por el autor del repositorio, `sam3_best_epoch7/best.pt` (10,08 GB), entrenado sobre categorias de formas de diagrama para dividir figuras en sus componentes. El repositorio ocupa 13,5 GB en total.

No es un modelo de lenguaje, sino un modelo de segmentacion de imagenes. Su relevancia radica en que el checkpoint afinado esta especializado en la descomposicion de diagramas y figuras, una tarea poco cubierta por los segmentadores generalistas, y se integra directamente en un pipeline de conversion de PNG a PPTX. La licencia es la SAM License, que restringe el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM3 (Segment Anything Model 3); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible; solo se distribuyen pesos en `.pt` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | SAM License (`sam-license`, categoria `other`) |
| Formato de pesos | PyTorch `.pt` (checkpoints) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de SAM3 ni el numero de parametros. Se trata de un modelo de segmentacion de imagenes, no de un transformer de lenguaje. El repositorio incluye dos variantes:

- `sam3.pt` (3.450.062.241 bytes, SHA-256 `9999e2341ceef5e136daa386eecb55cb414446a00ac2b55eb2dfd2f7c3cf8c9e`): el checkpoint original de Meta, `facebook/sam3`, sin cambios. Se usa para localizar fotografias dentro de una imagen.
- `sam3_best_epoch7/best.pt` (10.081.250.502 bytes, SHA-256 `a9dc4a2a9752165feac412f961c6fa6e017f60fb8f178621d9caba93aa0276ed`): SAM3 afinado sobre categorias de formas de diagrama, en la epoca 7, seleccionado como el mejor por AP de segmentacion. Se usa para dividir una figura en sus partes.

El afinamiento se realizo por el autor del repositorio (Laurie) y no se detallan en la model card el numero de tokens, la composicion del dataset ni si hubo tecnicas como RLHF o DPO, que no aplican a un modelo de segmentacion.

## Capacidades

- Segmentacion de imagenes: localizacion de fotografias dentro de una imagen con el checkpoint original.
- Segmentacion de diagramas: division de figuras en sus partes constituyentes con el checkpoint afinado.
- Deteccion de formas por categoria (categorias de formas de diagrama, segun el afinamiento).
- Integracion con el servicio SAM3 del proyecto png2pptx mediante el campo `"weights": "original"` o `"weights": "finetuned"`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Conversion de PNG a PPTX: el checkpoint afinado permite dividir una figura en sus componentes para reconstruirla como objetos editables en PowerPoint, que es el proposito declarado del proyecto png2pptx.
- Extraccion de diagramas tecnicos: separar cajas, flechas y etiquetas de un diagrama para su posterior procesamiento o vectorizacion.
- Localizacion de fotografias en maquetas: el checkpoint original identifica las regiones fotograficas de una composicion para tratarlas de forma diferenciada.
- Automatizacion de documentacion tecnica: procesar figuras de manuales y separar sus partes para generar versiones editables.
- Post-procesado de capturas de pantalla: segmentar elementos de interfaz en capturas para su reutilizacion en presentaciones.
- Pipeline de edicion grafica: usar la segmentacion por partes como paso previo a la reordenacion o recoloreado de componentes de una figura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que `best.pt` corresponde a la epoca 7 y que fue el mejor por AP de segmentacion, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el checkpoint original pesa 3,45 GB y el afinado 10,08 GB en `.pt`, por lo que la inferencia requiere al menos varios GB de VRAM en funcion de la resolucion de entrada y del lote.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el checkpoint afinado (10,08 GB) no cabe en GPUs de 8 GB en precision completa.
- Opciones de despliegue: servicio SAM3 del proyecto png2pptx; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laurie/Sams (SAM3) | Segmentacion de imagenes | no disponible | no aplica | SAM License | Hugging Face |
| SAM2 (Meta) | Segmentacion de imagenes | no disponible | no aplica | SAM License | Hugging Face |
| SAM (Meta) | Segmentacion de imagenes | no disponible | no aplica | SAM License | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La SAM License restringe el uso comercial y la redistribucion; usar o redistribuir los pesos implica aceptar dicho acuerdo.
- El checkpoint afinado esta especializado en categorias de formas de diagrama; su rendimiento fuera de ese dominio no esta documentado.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma (no es un modelo de lenguaje).
- El repositorio no incluye pipeline ni metadatos de idioma; la integracion depende del servicio SAM3 de png2pptx.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Laurie/Sams
- Proyecto png2pptx: https://github.com/Lauorie/png2pptx
- Checkpoint original de Meta: https://huggingface.co/facebook/sam3
