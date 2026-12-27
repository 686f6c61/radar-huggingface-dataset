# asdfsczxca/SOAR

## Resumen

SOAR (Semi-Supervised Open-Vocabulary Aerial Object Detection via Dual-Aware Enhanced Prior Denoising) es un modelo de deteccion de objetos en imagenes aereas de teledeteccion con capacidad open-vocabulary y zero-shot, presentado como trabajo de la conferencia AAAI 2026. Lo publica el usuario asdfsczxca en Hugging Face y el codigo de referencia se aloja en un repositorio de GitHub.

El modelo emplea un backbone Swin-T (Swin Transformer Tiny) y opera en modo HBB (horizontal bounding boxes). Se distribuye en dos checkpoints principales: uno entrenado sobre DIOR (16 clases base y 4 clases novel) y otro sobre DOTA (11 clases base y 4 clases novel), ambos en formato de pesos PyTorch (`.pth`). El repo pesa 1,6 GB e incluye pesos de inicializacion de las distintas etapas (Stage-1) y el backbone Swin-T preentrenado en ImageNet-1K.

Su relevancia radica en combinar deteccion open-vocabulary (deteccion de clases no vistas durante el entrenamiento via embeddings) con un esquema semi-supervisado para teledeteccion aerea, un dominio donde las anotaciones son costosas y las clases de interes cambian segun la aplicacion (edificios, aviones, barcos, campos, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector basado en Swin-T (Swin Transformer Tiny) con esquema de denoising y embeddings de texto para open-vocabulary; modo HBB |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto; entrada de imagen acotada por Swin-T, sin contexto definido) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

SOAR es un detector de objetos en imagenes aereas con backbone Swin-T. El nombre y los tags indican un mecanismo dual-aware de "enhanced prior denoising" para deteccion semi-supervisada y open-vocabulary, con predicciones guiadas por embeddings de las clases (BD-base como las novel): 16 clases base y 4 novel en DIOR, y 11 base y 4 novel en DOTA. Existen pesos de inicializacion especificos por etapa (Stage-1) para DIOR y DOTA.

El entrenamiento combina una fase semi-supervisada con clasificacion open-vocabulary mediante embeddings (el dataset y embeddings se distribuyen por separado en un repositorio de Hugging Face). El backbone parte de Swin-T preentrenado en ImageNet-1K (`swin_tiny_patch4_window7_224.pth`). No se detalla en la informacion disponible el numero de tokens/instancias de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF o DPO (poco habitual en un detector de objetos).

## Capacidades

- Deteccion de objetos en imagenes aereas/de satelite en modo HBB (cajas horizontales).
- Deteccion zero-shot de clases novel (4 clases no vistas en DIOR y DOTA segun los checkpoints).
- Deteccion open-vocabulary mediante embeddings de texto/clase para extender el conjunto de categorias sin reentrenar.
- Esquema semi-supervisado orientado a reducir la necesidad de anotaciones densas.
- Integracion con frameworks PyTorch de deteccion.

No se han documentado en la informacion disponible capacidades de generacion de texto, tool calling, agentes, vision general (VQA) ni multilingues.

## Casos de uso

- Monitorizacion de infraestructura en imagenes aereas: detectar edificios, puentes o carreteras sobre imagenes de DIOR/DOTA mediante los checkpoints entrenados; el modo zero-shot permite ampliar a categorias novel sin reetiquetar.
- Analisis de trafico aereo o marino: deteccion de aviones y barcos en imagenes satelitales con deteccion en cajas horizontales, util para inventarios y conteos automatizados.
- Inventario agricola y de tierras: deteccion de campos, areas de cultivo o construcciones en zonas rurales usando las clases base de DOTA.
- Anotacion asistida para nuevos datasets: usar el modelo como pre-anotador para generar cajas iniciales que luego se revisan manualmente, aprovechando el esquema semi-supervisado.
- Vigilancia de cambios (change detection asistida): comparar detecciones entre dos fechas sobre la misma zona para identificar nuevas construcciones o modificaciones.
- Busqueda cero-shot de categorias especificas: aplicar el modelo a la deteccion de clases novel definidas por embeddings, reduciendo el coste de reentrenar un detector especializado.
- Investigacion en deteccion semi-supervisada: reproducir y extender el metodo con los checkpoints de Stage-1 y el dataset distribuido aparte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe checkpoints y datasets (DIOR: 16 Base + 4 Novel; DOTA: 11 Base + 4 Novel), sin cifras de mAP, precision o recall.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; el repo completo pesa 1,6 GB y un backbone Swin-T es ligero, por lo que la inferencia cabria en GPUs consumer (p. ej. RTX 3060/4060 en adelante) segun resolucion de imagen, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Opcion en consumer GPU: previsiblemente si (Swin-T es un backbone pequeno), aunque no confirmado por el autor.
- Opciones de despliegue: PyTorch (carga directa de `.pth`); no se documentan conversiones a ONNX, TensorRT ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Open-vocabulary | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOAR | Swin-T | Deteccion aerea HBB semi-supervisada | Si (zero-shot) | no disponible | Hugging Face + GitHub |
| Grounding DINO | Swin-T / Swin-B | Deteccion open-vocabulary general | Si | no disponible en esta ficha | Disponible publicamente |
| YOLO-World | CNN/transformer | Deteccion open-vocabulary | Si | segun version | Disponible publicamente |
| Detector DOTA clasico (p. ej. Faster R-CNN) | ResNet/Swin | Deteccion aerea | No | variable | Multiples repos |

No se dispone de benchmarks de SOAR para comparar rendimiento numerico frente a estas alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar al autor antes de emplearlo en produccion.
- Modelo con 0 descargas y 0 likes y fecha de creacion muy reciente (24-12-2026): escasa validacion comunitaria y riesgo de que los pesos o la documentacion no esten estables.
- Solo cajas horizontales (HBB): no soporta deteccion orientada (OBB), limitacion relevante en imagenes aereas con objetos rotados.
- Entrenamiento limitado a DIOR y DOTA: el rendimiento en otros dominios o resoluciones no esta documentado.
- Riesgo de falsos positivos en clases novel zero-shot y sensibilidad a la calidad de los embeddings/clases.
- Los resultados de benchmarks no estan publicados, por lo que no hay garantia cuantitativa de rendimiento frente a alternativas.
- Dependencia de un repositorio de codigo en GitHub con nombre indicativo de trabajo", sin garantia de mantenimiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/asdfsczxca/SOAR
- Dataset y embeddings: https://huggingface.co/datasets/asdfsczxca/SOAR
- Codigo de referencia (GitHub): https://github.com/Man-PaperRejected/SOAR
