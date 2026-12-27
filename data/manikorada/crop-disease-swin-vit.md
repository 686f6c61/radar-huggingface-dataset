# Manikorada/crop-disease-swin-vit

## Resumen
`crop-disease-swin-vit` es un clasificador de imagenes de enfermedades foliares en cultivos, publicado por el usuario Manikorada como proyecto de fin de grado (B.Tech). Combina dos backbones congelados de `timm` — ViT-Base/16 y Swin-Tiny — y una cabeza lineal `1536 -> 30` que fusiona por concatenacion las caracteristicas de ambos, generando predicciones sobre 30 clases de maiz, arroz y tomate.

El modelo no entrena los backbones: solo se ajusta la cabeza lineal durante 5 epocas con AdamW sobre GPU de Colab, lo que lo convierte en un ejemplo de clasificacion por transferencia con extractores preentrenados en ImageNet. La entrada es una imagen RGB de 224x224 normalizada con media y desviacion estandar de ImageNet.

Su relevancia es acotada: es un artefacto formativo de uso demostrativo bajo licencia MIT, con cero descargas y cero likes en el momento de la consulta, y no apto para asesoramiento agronomico real. Se distribuye en formato `state_dict` de PyTorch (453 MB, 323 tensores) y el repositorio etiqueta tambien ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida ViT-Base/16 + Swin-Tiny (dos backbones `timm` congelados, concatenacion de features de 768+768) + capa lineal 1536->30 |
| Parametros totales | No disponible explicitamente; el repo reporta 323 tensores y 453 MB en `model.pth` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 224x224 RGB) |
| Tipos de cuantizacion | No disponible (se menciona tag ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (tarea de vision; clases en ingles en `classes.json`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`model.pth`), tag ONNX en el repo |

## Arquitectura y entrenamiento
El modelo define una clase `HybridSwinViT` que instancia dos backbones de `timm` sin cabecera (`num_classes=0`): `vit_base_patch16_224` y `swin_tiny_patch4_window7_224`. Cada uno produce un vector de 768 dimensiones para la imagen de entrada; ambos se concatenan a 1536 y se pasan por una unica capa `nn.Linear(1536, 30)`. No hay atencion cruzada ni mecanismo de fusion mas alla de la concatenacion.

El entrenamiento congela ambos backbones y solo optimiza la cabeza lineal con AdamW durante 5 epocas en GPU de Colab. No se especifica el numero de imagenes, el particionado, la composicion exacta del dataset ni si hubo data augmentation adicional aparte del `Resize((224,224))` con media y desviacion estandar de ImageNet. Tampoco se reporta uso de RLHF, DPO ni tecnicas especulativas; no consta ningun tipo de innovacion tecnica adicional.

## Capacidades
- Clasificacion de imagenes de hojas de maiz, arroz y tomate en 30 clases mutuamente excluyentes.
- Prediccion de etiqueta unica por imagen (no multilabel, no deteccion, no segmentacion).
- Inferencia sobre imagenes RGB de 224x224 con normalizacion ImageNet.
- Importable como `state_dict` de PyTorch; dispondria tambien de exportacion ONNX segun los tags del repositorio.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso.
- No tiene capacidades generativas, multimodales fuera de vision ni multilingues.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso
- Demostracion academica de fusion de backbones: util como ejemplo reproducible de concatenacion de ViT y Swin con cabecera lineal para practicas de transfer learning.
- Clasificacion rapida de imagenes de hojas en un cuaderno Colab: el modelo se carga desde `model.pth` junto a `classes.json` y produce una etiqueta en una sola pasada.
- Prototipo de aplicacion web o movil de bajo coste: el `state_dict` de 453 MB puede servirse via ONNX Runtime en un endpoint para experimentar con un clasificador de 30 clases.
- Pruebas de pipeline de vision con `timm`: sirve para validar un flujo de carga, preprocesado 224x224 y mapeo de indices a nombres de clase mediante `classes.json`.
- Benchmark interno de comparacion de tacticas de transfer learning: base para contrastar una cabeza lineal sobre dos backbones congelados frente a alternativas con fine-tuning completo.
- Material docente para asignaturas de vision por computador: ilustra el coste de solo entrenar la cabecera (5 epocas) frente al coste de entrenar los backbones completos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el `state_dict` ocupa 453 MB y el repo 0,8 GB. La inferencia con ViT-Base/16 y Swin-Tiny en precision FP32 requiere aproximadamente 1,5-2 GB de VRAM, cifra estimada y no confirmada por el autor.
- GPU recomendadas: cualquier GPU moderna con 4 GB o mas de VRAM es suficiente; se entrenó en GPU de Colab, sin modelo especificado.
- Cabe en GPU de consumo: si, en GTX 1060 6 GB, RTX 2060, RTX 3050, RTX 3060 y superiores.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `HybridSwinViT`), ONNX Runtime (segun tags), `timm` para reconstruir los backbones. Compatible con vLLM, llama.cpp, Ollama y TGI solo como no aplicable (no es un LLM).
- Latencia y throughput: no disponibles. La inferencia ejecuta dos backbones por imagen, por lo que es mas lenta que un unico backbone y no se optimiza mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Manikorada/crop-disease-swin-vit | No disponible (~2x ViT-Base/16 + Swin-Tiny) | 224x224 RGB | No aplica | Sin benchmarks publicados | MIT | Hugging Face (0 descargas) |
| timm `vit_base_patch16_224` | ~86 M | 224x224 RGB | No aplica | ImageNet top-1 ~84% (referencia publica timm) | Apache-2.0 en timm | Amplia distribucion |
| timm `swin_tiny_patch4_window7_224` | ~28 M | 224x224 RGB | No aplica | ImageNet top-1 ~81% (referencia publica timm) | Apache-2.0 en timm | Amplia distribucion |

El modelo aqui descrito no reporta metricas propias en su model card, por lo que la comparacion se limita a parametros y origen. No constan modelos comparables especificos de clasificacion de enfermedades de cultivos con 30 clases en la informacion disponible.

## Limitaciones y advertencias
- Alcance muy restringido: solo 30 clases en maiz, arroz y tomate. Otras especies o tipos de dano pueden recibir una prediccion con alta confianza incorrecta.
- Solo se entreno la cabeza lineal con 5 epocas; la calidad real depende completamente del preentrenamiento ImageNet de los backbones y del conjunto de datos usado, que no se documenta.
- No se reportan metricas de validacion ni matriz de confusion; el autor no garantiza precision ni recall.
- Sesgos desconocidos: el conjunto de entrenamiento no se describe, por lo que pueden existir sesgos de iluminacion, fondo, camara o variedad de cultivo.
- Riesgo de alucinacion conceptual: el modelo siempre devuelve una de las 30 clases, incluso ante imagenes no relacionadas con plantas.
- Licencia MIT: permite uso comercial y modificaciones, pero no hay garantias ni soporte.
- El autor indica explicitamente que es una demo de aprendizaje y no un sistema de asesoramiento agronomico.
- No apto para produccion: sin datos de robustez, calibracion, ni pruebas en dominios de campo.

## Enlaces
- Hugging Face: https://huggingface.co/Manikorada/crop-disease-swin-vit
- Repositorio de entrenamiento: https://github.com/mani-korada/A-Hybrid-Swin-Transformer-ViT-Model-for-Multi-Crop-Disease-Detection
