# fastforks/dfine

## Resumen

D-FINE (Peng et al., 2025, USTC) es un detector de objetos en tiempo real de tipo end-to-end, en la linea de RT-DETR: emplea un backbone HGNetV2, un encoder hibrido y un decoder con atencion deformable sobre un conjunto fijo de 300 consultas seleccionadas, sin necesidad de NMS posterior. Su innovacion principal es el refinamiento fino de la distribucion de distancias: cada capa del decoder modela cada borde de la caja como una distribucion sobre distancias, lo que mejora la localizacion de forma progresiva.

El repositorio `fastforks/dfine` no aloja pesos: es una model card de integracion que apunta a los pesos originales de los autores (repositorios `ustc-community/dfine-*`) y verifica su integridad mediante SHA-256. Incluye variantes de cinco tamanos (N, S, M, L, X) entrenadas sobre COCO y sobre Obj2COCO (e25), ademas de variantes RT-DETRv4 y DEIM, con salidas de cajas, puntuaciones, etiquetas de clase y, segun la variante, mascaras de instancia.

Es relevante porque ofrece deteccion y segmentacion de instancias en tiempo real con licencia Apache-2.0, sin NMS, y con un contrato de salida estable y predecible (contrato de tier "stable" con backends `portable` y `kernels`), lo que facilita su integracion en pipelines de vision por computador en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector end-to-end tipo DETR: backbone HGNetV2 + encoder hibrido + decoder con atencion deformable sobre 300 consultas seleccionadas, sin NMS; refinamiento de distribucion de distancias en cada borde |
| Parametros totales | no disponible (varia segun variante N/S/M/L/X) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de inferencia 640x640 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | apache-2.0 (licencia de pesos Apache-2.0 en variantes `dfine-*`; Apache-2.0 asumida desde el codigo en variantes DEIM y RT-DETRv4) |
| Formato de pesos | safetensors (variantes `dfine-*`) y `.pth` (variantes DEIM y RT-DETRv4) |

## Arquitectura y entrenamiento

La red sigue el esquema de los detectores DETR modernos: un backbone HGNetV2 extrae caracteristicas, un encoder hibrido las combina y un decoder con atencion deformable opera sobre 300 consultas seleccionadas para producir cajas, puntuaciones y clases de COCO sin paso de NMS. La particularidad de D-FINE es que cada capa del decoder refina cada borde de la caja como una distribucion sobre distancias (fine-grained distribution refinement), en lugar de predecir coordenadas directas. El modulo `module()` del backend portable expone la red completa a 640x640 con logits de clase y cajas normalizadas.

De la informacion disponible no se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO (no aplica en un modelo de vision). Se infiere el uso de COCO y de Obj2COCO (variantes con sufijo `obj2coco` / `e25`), pero no se especifican hiperparametros de entrenamiento ni tecnicas de aumento. Los pesos provienen del codigo original de los autores en `Peterande/D-FINE` (commit `956d1709314c`), y la verificacion de integridad se realiza por SHA-256.

## Capacidades

- Deteccion de objetos en tiempo real con cajas, etiquetas de clase y puntuaciones (clases COCO).
- Segmentacion de instancias (mascaras), segun la model card ("instance masks").
- Deteccion end-to-end sin NMS posterior.
- Inferencia sobre una imagen RGB a 640x640.
- Multiples tamanos de modelo (N, S, M, L, X) para ajustar precision frente a coste.
- Variantes Obj2COCO orientadas a objetos pequenos.
- Backends `portable` y `kernels` (kernels CUDA en `fastforks/kernel-libs`).
- Sin soporte de tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Vigilancia y analitica de video: el detector puede procesar fotogramas RGB con 300 consultas fijas y sin NMS, lo que simplifica el pipeline y reduce la latencia en escenarios de deteccion en tiempo real.
- Conteo y localizacion de objetos en imagenes industriales: las variantes Obj2COCO estan orientadas a objetos pequenos, utiles en inspeccion de componentes en cadenas de montaje.
- Segmentacion de instancias en imagenes medicas o de microscopia: la salida de mascaras permite aislar regiones de interes tras la deteccion, con la variante que mejor se ajuste al presupuesto de computo.
- Deteccion en aplicaciones de robotica o drones: los tamanos N y S minimizan el coste de inferencia, adecuados para hardware embebido con CUDA.
- Retencion o analisis de imagenes en edge con GPU consumer: el modelo cabe en GPU de gama media segun variante, lo que permite procesar flujos de camara sin servidor central.
- Evaluacion comparativa sobre COCO y Obj2COCO: al incluir variantes DEIM, RT-DETRv4 y D-FINE, el repositorio sirve de punto de entrada para seleccionar el backbone y el tamano adecuados a un objetivo de precision/latencia.
- Integracion en pipelines de vision con verificacion de integridad: los SHA-256 publicados permiten auditar la descarga de pesos antes del despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1-2 GB en las variantes N y S con entrada 640x640; mayor en L y X (no se publican cifras exactas).
- GPU recomendadas: no disponible en la informacion; el backend `kernels` esta orientado a CUDA.
- Capacidad en GPU consumer: las variantes N y S son las mas plausibles para GPU consumer por su menor numero de parametros (sin confirmacion explicita de VRAM).
- Opciones de despliegue: backends `portable` (PyTorch) y `kernels` (CUDA) del ecosistema `fastforks` (https://github.com/kleinicke/fastforks). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | NMS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D-FINE (esta card) | Deteccion end-to-end, 5 tamanos | HGNetV2 | No | Apache-2.0 | Pesos de autores, via links en la card |
| RT-DETRv4 (misma card) | Deteccion end-to-end | HGNetV2 | No | Apache-2.0 (asumida del codigo) | Pesos de autores via Google Drive |
| DEIM (misma card) | Deteccion end-to-end | HGNetV2 | No | Apache-2.0 (asumida del codigo) | Pesos de autores via Google Drive |

No se dispone de datos de terceros para una comparativa de rendimiento (VER/AP, latencia). La unica comparativa objetiva que provee la card es que D-FINE, DEIM y RT-DETRv4 comparten backbone y esquema sin NMS, difiriendo en el mecanismo de refinamiento del decoder.

## Limitaciones y advertencias

- La informacion disponible no reporta metricas de sesgo; en un detector, los sesgos provienen de la distribucion de COCO y de Obj2COCO y no se ha publicado un analisis al respecto.
- Riesgo de falsos positivos y de degradacion fuera de las clases COCO; no se ha publicado evaluacion de robustez.
- La resolucion de inferencia indicada es 640x640; el comportamiento con otras resoluciones no se detalla.
- La licencia Apache-2.0 de las variantes DEIM y RT-DETRv4 se indica como "asumida del codigo", no confirmada en la card.
- El repositorio no aloja pesos: la descarga depende de enlaces externos (Google Drive y `ustc-community`), susceptibles de romperse; la verificacion SHA-256 es imprescindible.
- No es un modelo de lenguaje: carece de capacidades de texto, tool calling o multilingues.
- La seccion de demos, benchmarks y requisitos de hardware no estan cubiertos en la card original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/dfine
- Codigo de integracion fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Google Drive (pesos DEIM): https://drive.usercontent.google.com/download?id=1PIRf02XkrA2xAD3wEiKE2FaamZgSGTAr&export=download&confirm=t
- Google Drive (pesos RT-DETRv4): https://drive.usercontent.google.com/download?id=1shO9EzZvXZyKedE2urLsN4dwEv8Jqa_8&export=download&confirm=t
- Codigo original D-FINE: https://github.com/Peterande/D-FINE
- Pesos `ustc-community/dfine-large-coco`: https://huggingface.co/ustc-community/dfine-large-coco
- Pesos `ustc-community/dfine-medium-coco`: https://huggingface.co/ustc-community/dfine-medium-coco
- Pesos `ustc-community/dfine-nano-coco`: https://huggingface.co/ustc-community/dfine-nano-coco
- Pesos `ustc-community/dfine-small-coco`: https://huggingface.co/ustc-community/dfine-small-coco
- Pesos `ustc-community/dfine-xlarge-coco`: https://huggingface.co/ustc-community/dfine-xlarge-coco
- Pesos `ustc-community/dfine-large-obj2coco-e25`: https://huggingface.co/ustc-community/dfine-large-obj2coco-e25
- Pesos `ustc-community/dfine-medium-obj2coco`: https://huggingface.co/ustc-community/dfine-medium-obj2coco
- Pesos `ustc-community/dfine-small-obj2coco`: https://huggingface.co/ustc-community/dfine-small-obj2coco
- Pesos `ustc-community/dfine-xlarge-obj2coco`: https://huggingface.co/ustc-community/dfine-xlarge-obj2coco
