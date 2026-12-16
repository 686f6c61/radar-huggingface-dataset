# MirilAI/WALDO40-YOLOv26

## Resumen

WALDO40-YOLOv26 es un conjunto de detectores de objetos de la familia YOLOv26, en sus variantes N y S, entrenados específicamente para imágenes aéreas de dron sobre un contrato de doce clases (vehículos ligeros, personas, edificios, postes, barcos, bicicletas, contenedores, camiones, depósitos de gas, excavadoras, paneles solares y autobuses). Lo publica MirilAI y forma parte de la línea WALDO 4.0, una familia de modelos de detección aérea que incluye también checkpoints YOLOv8.

Los checkpoints se entrenaron con la implementación independiente `yolo-drone-v26b` en PyTorch, con un esquema de 300 épocas a 640 px y aumentos de datos de tipo "Obnubilated" (aumentos ambientales y de cámara). El repositorio es una vista previa ("preview") que se mantiene por reproducibilidad: sus pesos han sido superados por WALDO 4.1, que añade los tamaños M y L y se distribuye en formato Ultralytics y ONNX.

Su relevancia es doble: por un lado, ofrece métricas de validación publicadas y verificables (con hashes SHA-256) sobre un split limpio de 710 imágenes; por otro, documenta explícitamente que los pesos de esta vista previa requieren un runtime propio no público, por lo que su uso práctico hoy pasa por WALDO 4.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv26 (detector de objetos de una etapa), cabeza P2 para objetos pequeños, implementación `yolo-drone-v26b` en PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (los pesos liberados son checkpoints PyTorch de inferencia) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), paquetes de solo inferencia |
| Tamaño del repositorio | 0,1 GB |
| Variantes incluidas | N y S |
| Clases | 12 (LightVehicle, Person, Building, UPole, Boat, Bike, Container, Truck, Gastank, Digger, Solarpanels, Bus) |
| Resolución de entrenamiento | 640 px |
| Épocas de entrenamiento | 300 (checkpoint seleccionado por AP-small: época 256 en N, 217 en S) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa basado en la arquitectura YOLOv26, con una cabeza de predicción P2 orientada a la detección de objetos pequeños, un requisito habitual en imágenes aéreas capturadas desde dron. Los checkpoints provienen de la implementación independiente `yolo-drone-v26b` en PyTorch y no emplean pesos preentrenados de terceros ni detectores convertidos, según indica el autor.

El entrenamiento siguió un calendario completo de 300 épocas a 640 px con aumentos de datos "Obnubilated", que combinan transformaciones ambientales y de cámara. El fichero publicado es el mejor checkpoint seleccionado por AP-small en validación, por lo que la época del checkpoint puede ser anterior a la época final de entrenamiento (256 en la variante N y 217 en la S). Las métricas publicadas son resultados de una única semilla sobre el split de validación limpio congelado de WALDO 4.0 (710 imágenes), no estimaciones de incertidumbre multi-semilla. Los paquetes descargables son de solo inferencia: se eliminaron optimizador, scheduler, gradient scaler y estado privado del host, y los tensores del modelo y de EMA son idénticos byte a byte a los artefactos finales de entrenamiento, con el mapeo de hashes documentado en `release-manifest.json`.

## Capacidades

- Detección de objetos en imágenes aéreas de dron sobre 12 clases: LightVehicle, Person, Building, UPole, Boat, Bike, Container, Truck, Gastank, Digger, Solarpanels y Bus.
- Detección de objetos pequeños gracias a la cabeza P2 y a la resolución de entrada de 640 px.
- Robustez frente a variaciones ambientales y de cámara gracias al esquema de aumentos Obnubilated.
- Salida de cajas delimitadoras y clases en el pipeline estándar de `object-detection` de Hugging Face.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión generalista, tool calling, agentes ni multilingüismo: es exclusivamente un detector de objetos.
- No se documentan modos especiales (thinking, audio, vídeo) ni soporte de segmentación o poses.

## Casos de uso

- Vigilancia de infraestructuras críticas con dron: el modelo detecta paneles solares, depósitos de gas, contenedores y edificios en ortofotos o fotogramas de vuelo, lo que permite inventariar activos y detectar cambios entre campañas de captura.
- Monitorización de tráfico y aparcamiento aéreo: las clases LightVehicle, Truck, Bus y Bike permiten contar vehículos y estimar ocupación en imágenes de dron, aprovechando la cabeza P2 para vehículos pequeños en planos cenitales.
- Búsqueda y rescate: la clase Person, junto con la sensibilidad a objetos pequeños, facilita la localización de personas en terreno abierto a partir de imágenes aéreas de 640 px.
- Gestión de obra y movimiento de tierras: la clase Digger y la detección de camiones y contenedores permiten auditar maquinaria y materiales en seguimiento de obra.
- Análisis de litoral y puertos: las clases Boat y Container sirven para inventariar embarcaciones y contenedores en imágenes de puerto o costa.
- Inventario de mobiliario urbano: la clase UPole (postes) y Building permiten censar infraestructura urbana en vuelos de bajo coste.
- Línea base para fine-tuning: al estar bajo licencia MIT y publicarse con métricas y hashes verificables, el checkpoint puede servir como inicialización para dominios aéreos propios, siempre que se disponga de un runtime compatible.

## Benchmarks y rendimiento

Métricas de validación publicadas por el autor sobre el split limpio de WALDO 4.0 (710 imágenes), a 640 px:

| Variante | Checkpoint | Época del mejor checkpoint | mAP50-95 | mAP50 | AP-small | SHA-256 |
|---|---|---:|---:|---:|---:|---|
| N | `waldo40-yolov26n-p2-obnubilated.pt` | 256 | 0,4237 | 0,6318 | 0,3601 | `b4d6f20adbfcd7de57ae77cb3548bcecdc548e4809c478f2dd48dede76b70775` |
| S | `waldo40-yolov26s-p2-obnubilated.pt` | 217 | 0,4596 | 0,6760 | 0,4028 | `4bc826ce71cb63ee941d82749210fc711b8ae3c244dc76429063764893a3c12d` |

Comparación publicada por el autor con otras variantes de la familia WALDO 4.0 (mAP50-95, mismo split limpio de validación a 640 px):

| Tamaño | WALDOv3.0 P2 (val nativa) | WALDO 4.0 YOLOv8 Standard | WALDO 4.0 YOLOv8 Obnubilated | WALDO 4.0 YOLOv26 Obnubilated | Estado |
|---|---:|---:|---:|---:|---|
| N | 0,3865 | 0,4425 | 0,4377 | 0,4237 | Publicado |
| S | No disponible | 0,4978 | 0,5002 | 0,4596 | Publicado |
| M | 0,5161 | 0,5312 | 0,5451 | Ver WALDO 4.1 | — |
| L | 0,5385 | 0,5438 | 0,5529 | Ver WALDO 4.1 | — |

El propio autor advierte de que los valores de WALDOv3.0 son métricas nativas de validación medidas sobre datos distintos y no deben restarse para presentarlas como una mejora controlada. En esta comparación, las variantes YOLOv26 N y S quedan por debajo de las YOLOv8 equivalentes en mAP50-95 (0,4237 frente a 0,4425/0,4377 en N; 0,4596 frente a 0,4978/0,5002 en S).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de detectores YOLO de tamaño N y S con entrada de 640 px, el consumo esperado es bajo, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Encaje en GPU de consumo: no confirmado en la documentación; no se publican requisitos mínimos.
- Opciones de despliegue: los pesos de esta vista previa requieren un runtime propio del autor que no es público. Para ejecutar YOLOv26 hoy, el autor remite a WALDO 4.1, que se distribuye como checkpoint Ultralytics y como ONNX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto / resolución | Rendimiento (mAP50-95) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WALDO40-YOLOv26 N | N | 640 px | 0,4237 | MIT | Pesos PyTorch; requiere runtime propio no público |
| WALDO40-YOLOv26 S | S | 640 px | 0,4596 | MIT | Pesos PyTorch; requiere runtime propio no público |
| WALDO40-YOLOv8 N | N | 640 px | 0,4425 (Standard) / 0,4377 (Obnubilated) | no disponible en la información | Repositorio público WALDO40-YOLOv8 |
| WALDO40-YOLOv8 S | S | 640 px | 0,4978 (Standard) / 0,5002 (Obnubilated) | no disponible en la información | Repositorio público WALDO40-YOLOv8 |
| WALDOv3.0 P2 (N/M/L) | N, M, L | 640 px | 0,3865 / 0,5161 / 0,5385 (val nativa) | no disponible en la información | Repositorio público StephanST/WALDO30; sin checkpoint S |
| WALDO 4.1 YOLOv26 (N, S, M, L) | N, S, M, L | 640 px | no disponible en la información | no disponible en la información | Checkpoints Ultralytics y ONNX |

## Limitaciones y advertencias

- Vista previa superada: el propio autor indica que estos pesos han sido reemplazados por WALDO 4.1 y que el repositorio se conserva solo por reproducibilidad.
- Runtime no público: los pesos de esta vista previa necesitan un runtime propio del autor que no se ha liberado, lo que impide su uso directo en producción con herramientas estándar.
- Métricas de una sola semilla: los resultados publicados no incluyen estimaciones de incertidumbre multi-semilla.
- Selección de checkpoint por AP-small: el fichero publicado corresponde al mejor checkpoint según AP-small, no necesariamente a la última época; su rendimiento en otras métricas puede no ser óptimo.
- Comparaciones no controladas: los valores de WALDOv3.0 provienen de datos de validación distintos y no son directamente comparables; además, el autor retiró cifras previas de WALDOv3.0 sobre el split de WALDO 4.0 pendientes de investigación.
- Dominio restringido: el modelo está entrenado para imágenes aéreas de dron con 12 clases concretas; no se documenta su comportamiento en imágenes terrestres, satelitales de otra resolución u otras clases.
- Sin datos de sesgo, alucinación o idioma: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero no se publica análisis de sesgo por clase, condiciones meteorológicas o geografía.
- Licencia MIT: permite uso comercial, pero al no haber runtime público para esta vista previa, la viabilidad práctica del uso comercial queda condicionada a la disponibilidad de WALDO 4.1 o de un runtime compatible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MirilAI/WALDO40-YOLOv26
- WALDO 4.1 (sucesor recomendado): https://huggingface.co/MirilAI/WALDO41-YOLOv26
- WALDO40 YOLOv8: https://huggingface.co/MirilAI/WALDO40-YOLOv8
- WALDOv3.0: https://huggingface.co/StephanST/WALDO30
