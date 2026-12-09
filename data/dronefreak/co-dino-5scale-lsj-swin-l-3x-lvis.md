# dronefreak/co-dino-5scale-lsj-swin-l-3x-lvis

## Resumen

Co-DINO (Swin-L, 5 escalas, LSJ, 3x) es un detector de objetos basado en la familia DETR, concretamente en la arquitectura Co-DETR (Collaborative Hybrid Assignments Training), publicada en ICCV 2023 por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). El modelo combina un backbone Swin Transformer Large con un decodificador DINO y un esquema de entrenamiento que añade cabezas auxiliares de asignación uno-a-muchos (ATSS y RoI) para mejorar la discriminación de las características del codificador. Este checkpoint concreto está entrenado sobre LVIS v1, un dataset de 1.203 categorías de objetos con distribución de cola larga.

El repositorio es un espejo no oficial publicado por el usuario dronefreak, que aloja los mismos pesos que los autores originales distribuyeron vía Google Drive, con el objetivo de ofrecer descargas reproducibles, checksums explícitos y versionado en el Hub. No se trata de un modelo de lenguaje: es un detector de objetos puro, con 246,6 millones de parámetros totales en safetensors y un tamaño de repositorio de 3,9 GB.

Su relevancia radica en que los checkpoints Co-DETR no basados en ViT (ResNet-50 y Swin) no estaban publicados en Hugging Face por los autores, lo que dificultaba su integración en pipelines automatizados. Este espejo cubre ese hueco para el caso Swin-L en LVIS, un escenario de detección de vocabulario amplio y clases raras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-DETR (Co-DINO) con backbone Swin Transformer Large, decodificador DETR con asignación húngara y cabezas auxiliares ATSS y RoI (solo entrenamiento) |
| Parametros totales | 246.623.666 (safetensors); 221,5 M reportados en inferencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es un detector de objetos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | unknown (estado no determinado; los autores no han fijado licencia explícita) |
| Formato de pesos | safetensors y .pth (checkpoint PyTorch); configuración .py de MMDetection |
| Framework | MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11 |
| Tarea | object-detection |
| Dataset de entrenamiento | LVIS v1 (1.203 categorías) |
| Resolución / esquema | LSJ (Large Scale Jittering), 5 escalas de feature map |
| Épocas de entrenamiento | 36 (3x) |
| Tamaño del repositorio | 3,9 GB |
| Descargas en el Hub | 32 |

## Arquitectura y entrenamiento

Co-DETR no introduce una arquitectura nueva, sino un esquema de entrenamiento sobre DETR. El modelo usa un backbone Swin Transformer Large que extrae un mapa de características multiescala (5 niveles), sobre el que opera un codificador deformable y un decodificador DINO con matching húngaro uno-a-uno. Durante el entrenamiento se añaden cabezas auxiliares con asignación uno-a-muchos: una cabeza ATSS y una cabeza RoI estilo Faster R-CNN. Las propuestas positivas generadas por estas cabezas se realimentan al decodificador como queries adicionales, lo que hace más discriminativas las características del codificador y acelera la convergencia.

En inferencia, la configuración fija `eval_module='detr'`, de modo que las cabezas auxiliares se descartan y solo se ejecuta la cabeza de queries Co-DINO. El entrenamiento emplea el schedule 3x (36 épocas) con Large Scale Jittering (LSJ) y aumentación multiescala, sobre el dataset LVIS v1, caracterizado por una distribución de cola larga con muchas clases con pocas instancias. No se dispone de información sobre el número exacto de tokens de imagen procesados ni sobre el volumen total de muestras vistas durante el entrenamiento.

## Capacidades

- Detección de objetos en imágenes con 1.203 categorías de LVIS v1, incluyendo clases raras y de cola larga.
- Localización con cajas delimitadoras y etiquetas de clase; salida en formato COCO JSON mediante `--save-json`.
- Procesamiento de imágenes individuales, carpetas de imágenes, vídeo y webcam a través de `tools/inference.py`.
- Detección multiescala gracias a los 5 niveles de feature map del backbone Swin-L.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo.
- No dispone de capacidades multilingües más allá de las etiquetas de clase en inglés.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Análisis de tráfico y dashcams: el modelo está validado en clips de salpicadero (según el banner de demostración del repositorio) y puede detectar vehículos, peatones y señalización en secuencias de vídeo, aprovechando la robustez de Swin-L ante variaciones de escala y oclusión.
- Inventario y catalogación de imágenes: con 1.203 categorías de LVIS, es adecuado para etiquetar automáticamente grandes volúmenes de imágenes en dominios con vocabulario amplio (retail, logística, archivo fotográfico).
- Detección en imágenes aéreas o de satélite: el esquema multiescala y LSJ favorece la detección de objetos de tamaños muy dispares, útil en teledetección con clases poco frecuentes.
- Preetiquetado para anotación humana: el modelo puede generar cajas candidatas que los anotadores revisan, reduciendo el coste de construir datasets propios con categorías LVIS o adaptadas.
- Investigación en detección de cola larga: sirve como baseline reproducible para comparar técnicas de asignación uno-a-muchos frente a uno-a-uno en datasets con desbalanceo extremo de clases.
- Sistemas de vigilancia y control de calidad industrial: detección de objetos concretos en flujos de cámara, con la salvedad de que requiere el stack OpenMMLab 1.x y no está optimizado para despliegue de baja latencia en edge.
- Reproducibilidad de experimentos: al ofrecer checksum y configuración versionada, es útil para replicar resultados de Co-DETR en LVIS sin depender de descargas manuales desde Google Drive.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente, `verified: false`):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| LVIS v1 | val | box AP | 56,9 |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, AP por rangos de frecuencia de clase, AP50, AP75 ni comparaciones con otros detectores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 221,5 M de parámetros en inferencia y backbone Swin-L, se requiere previsiblemente una GPU con al menos 8-12 GB para imágenes a resolución estándar, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la documentación; por el tamaño del modelo, una GPU de gama alta (A100, H100) o una RTX 4090 resultan adecuadas para lotes grandes.
- ¿Cabe en GPU de consumo? Probable en tarjetas con suficiente VRAM (RTX 3090/4090 o superiores), pero sin cifra confirmada.
- Opciones de despliegue: exclusivamente el stack Co-DETR + MMDetection 2.25.3 + MMCV-full 1.5.0 + PyTorch 1.11, mediante el script `tools/inference.py` del fork `dronefreak/Co-DETR`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Dataset | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-DINO Swin-L 3x LVIS (este) | 246,6 M (221,5 M en inferencia) | LVIS v1 | Imagen multiescala, 5 niveles | unknown | Hugging Face (espejo no oficial) |
| Co-DETR ViT-L (oficial) | no disponible | COCO / LVIS | Imagen | no disponible | Hugging Face (publicado por los autores) |
| Co-DETR ResNet-50 | no disponible | COCO / LVIS | Imagen | no disponible | Google Drive (autores) |
| DINO Swin-L | no disponible | COCO | Imagen | no disponible | Repositorios oficiales |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia no determinada (`unknown`): no hay autorización explícita para uso comercial; conviene contactar con los autores originales antes de desplegarlo en producción.
- Es un espejo no oficial: los pesos pertenecen a SenseTime X-Lab; el mantenedor del repositorio se compromete a retirarlo a petición de los autores.
- No es un modelo de `transformers`: requiere el código del proyecto Co-DETR y el stack OpenMMLab 1.x, lo que complica su integración en pipelines modernos.
- Riesgo de falsos positivos y negativos en clases raras de LVIS, dado el desbalanceo extremo del dataset; el AP agregado de 56,9 no refleja el rendimiento por clase.
- Dependencia del idioma inglés en las etiquetas de clase; no cubre categorías fuera de las 1.203 de LVIS.
- Sin datos publicados sobre sesgos demográficos o de dominio; el rendimiento puede degradarse en dominios alejados de las imágenes de entrenamiento.
- No apto para tareas generativas, razonamiento o agentes; su uso está acotado a detección de objetos.
- El resultado de benchmark está marcado como no verificado y procede del propio autor del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-dino-5scale-lsj-swin-l-3x-lvis
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper Swin Transformer: https://arxiv.org/abs/1908.03195
- Repositorio oficial Co-DETR: https://github.com/Sense-X/Co-DETR
- Fork mantenido con entorno y script de inferencia: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Dataset LVIS: https://www.lvisdataset.org/
