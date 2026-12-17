# ai-journey-india/fasal-doctor-efficientnet-b0

## Resumen

Fasal Doctor EfficientNet-B0 es un clasificador de imágenes de enfermedades de plantas desarrollado por Raj y Bhavesh Patil bajo el proyecto ai-journey-india. Toma una fotografía RGB de una sola hoja de maíz, pimiento, patata o tomate y devuelve una de 19 clases de enfermedad o estado sano. Está construido sobre EfficientNet-B0 preentrenado en ImageNet (vía timm) y ajustado con el dataset PlantVillage, con 4.031.887 parámetros y un tamaño de 16,3 MB en safetensors.

El modelo destaca no por su rendimiento bruto, sino por su honestidad metodológica: el autor publica una brecha enorme entre precisión de laboratorio (98,63 %) y precisión en campo real con PlantDoc (28,8 %), documentando sesgos como el uso del fondo negro de las fotos de roya del maíz. Es un caso de estudio de transfer learning y Grad-CAM más que una herramienta lista para producción agrícola.

Su relevancia actual reside en el ecosistema de modelos pequeños desplegables en CPU (26 ms p95) y en navegador vía ONNX de 8,2 MB, con licencia CC BY-SA 3.0 heredada de PlantVillage.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (torchvision) con una capa lineal nueva de 19 salidas |
| Parametros totales | 4.031.887 (4,07 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | ONNX con pesos en 16 bits; safetensors en precisión completa |
| Idiomas soportados | en, hi (etiquetas de salida en inglés e hindi) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | safetensors (16,3 MB), ONNX (8,2 MB), PyTorch |

## Arquitectura y entrenamiento

EfficientNet-B0 es una red convolucional con escalado compuesto (profundidad, anchura y resolución) y bloques MBConv con atención squeeze-and-excitation. El modelo parte de los pesos `EfficientNet_B0_Weights.IMAGENET1K_V1` de torchvision (originalmente de timm, Apache-2.0) y sustituye la cabeza clasificadora por una capa lineal de 19 clases. La entrada es una imagen RGB de 224 x 224 con valores en [0, 1]; la normalización la aplica el propio modelo.

El ajuste se realizó en una única GPU RTX 3050 Ti de portátil (4 GB) en fp16, con batch de 32, AdamW y un ciclo de learning rate, durante aproximadamente 3 minutos. Primero se entrenó solo la capa nueva durante 2 épocas (pico de 2e-3) y después los tres últimos bloques durante 5 épocas (4e-4). Se aplicaron aumentos de datos (volteos, rotaciones hasta 30 grados, zoom, brillo, contraste y saturación) y ponderación de clases raras en la pérdida. El conjunto de entrenamiento tiene 17.576 imágenes, con 4.104 de validación y 4.235 de test, garantizando que una misma hoja no aparece en dos particiones; se descartaron 724 fotos demasiado parecidas a alguna de test.

## Capacidades

- Clasificación de imágenes de hojas en 19 clases: maíz (mancha gris, roya común, tizón norteño, sano), pimiento (mancha bacteriana, sano), patata (tizón temprano, tizón tardío, sano) y tomate (mancha bacteriana, tizón temprano, tizón tardío, moho de la hoja, septoria, ácaros, mancha diana, virus del rizado amarillo, virus del mosaico, sano).
- Salida de 19 puntuaciones por imagen, con nombres de clase almacenados en los metadatos de `model.safetensors`.
- Generación de mapas de calor Grad-CAM por clase en la variante ONNX.
- Ejecución en navegador mediante ONNX con pesos en 16 bits.
- Inferencia en CPU con latencia p95 de 26 ms.
- Etiquetas de salida en inglés e hindi (las traducciones al hindi no han sido revisadas por un experto).
- No soporta tool calling, agentes, razonamiento multi-paso ni otras modalidades.

## Casos de uso

- Docencia y aprendizaje de transfer learning: el modelo sirve para ilustrar cómo ajustar una EfficientNet preentrenada con pocas épocas y una GPU de consumo, y cómo medir la brecha entre laboratorio y campo.
- Demostración de interpretabilidad con Grad-CAM: la variante ONNX devuelve mapas de calor por clase, útil para enseñar qué regiones de la imagen activan cada predicción y para evidenciar el sesgo de fondo.
- Prototipado de aplicaciones agrícolas en navegador: con 8,2 MB en ONNX y pesos de 16 bits, se puede integrar en una web o PWA para clasificar fotos de hojas sin backend.
- Filtrado preliminar en pipelines de visión: como primer clasificador rápido (26 ms en CPU) para etiquetar grandes lotes de fotos de hojas antes de un modelo mayor o de revisión humana.
- Evaluación de robustez y sesgos: el par de métricas laboratorio/campo y los experimentos de enmascarado de fondo lo convierten en un banco de pruebas para estudiar atajos de aprendizaje.
- Educación sobre gestión de licencias de datos: sirve como ejemplo práctico de cómo la licencia CC BY-SA del dataset PlantVillage se propaga a los pesos derivados.
- No se recomienda para decidir tratamientos fitosanitarios, cantidad de producto ni retirada de plantas, ni para decisiones sobre agricultores (seguros, préstamos).

## Benchmarks y rendimiento

| Modelo | Precisión lab | Macro-F1 lab | Precisión campo | Macro-F1 campo | Latencia CPU p95 |
|---|---|---|---|---|---|
| EfficientNet-B0 (este) | 98,63 % | 0,984 | 28,8 % | 0,253 | 26 ms |
| CNN desde cero | 96,15 % | 0,951 | 17,5 % | 0,145 | 17 ms |
| MobileNetV3 congelada | 92,59 % | 0,912 | 25,7 % | 0,220 | 23 ms |

Laboratorio: 4.235 fotos de PlantVillage, 19 clases. Campo: 1.380 fotos de PlantDoc, las 15 clases comunes a ambos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16; el modelo pesa 16,3 MB en safetensors y 8,2 MB en ONNX.
- GPU recomendadas: cualquier GPU con al menos 2 GB; el propio autor lo entrenó en una RTX 3050 Ti de portátil (4 GB). Para inferencia son suficientes A100, H100, RTX 4090, RTX 3060 o incluso iGPU.
- Cabe en cualquier GPU de consumo y en CPU; la latencia p95 en CPU es de 26 ms.
- Opciones de despliegue: PyTorch (torchvision/timm), ONNX Runtime (incluido navegador), y el repositorio del autor con `src.predictor.Predictor`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Throughput: no disponible; solo se publica la latencia p95 de 26 ms en CPU para EfficientNet-B0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión campo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet-B0 (este) | 4,07 M | 224 x 224 RGB | 28,8 % | CC BY-SA 3.0 | Hugging Face, ONNX |
| CNN desde cero (mismo autor) | no disponible | 224 x 224 RGB | 17,5 % | CC BY-SA 3.0 | Hugging Face |
| MobileNetV3 congelada (mismo autor) | no disponible | 224 x 224 RGB | 25,7 % | CC BY-SA 3.0 | no disponible como repo propio |
| EfficientNet-B0 base timm | ~5,3 M | 224 x 224 RGB | no aplica (ImageNet) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Brecha laboratorio-campo: entrenado con hojas aisladas sobre fondo plano; hojas solapadas, suelo, manos y luz cambiante son dominio nuevo.
- Uso del fondo como atajo: en las fotos de roya del maíz de PlantVillage el fondo es negro; con la hoja repintada el modelo sigue diciendo "roya" en el 99 % de los casos, y sin el fondo negro acierta el 65 %. En campo acierta menos del 10 %.
- En campo sobrepredice enfermedad: etiqueta como "tizón tardío" la mitad de las hojas sanas de tomate.
- Sobreconfianza: cuando la confianza es al menos del 95 %, solo acierta el 44 % en campo.
- Cobertura limitada: solo 4 cultivos y 19 condiciones; ante una hoja de mango o una imagen sin hoja sigue eligiendo una de las 19 clases.
- Cuatro clases nunca se probaron en campo: maíz sano, patata sana, ácaros y mancha diana.
- Etiquetas de PlantDoc imperfectas: fotos duplicadas con etiquetas discrepantes.
- Traducciones al hindi no verificadas por un experto.
- Licencia CC BY-SA 3.0: obliga a compartir trabajos derivados bajo los mismos términos y a citar PlantVillage; ImageNet tiene sus propios términos que conviene revisar para uso comercial.
- No apto para decisiones de tratamiento, dosis, retirada de plantas, seguros o préstamos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/fasal-doctor-efficientnet-b0
- Demo: https://huggingface.co/spaces/ai-journey-india/fasal-doctor
- Repositorio del autor: https://github.com/bhaveshvinodpatil20/ai-journey
- Modelo base timm: https://huggingface.co/timm/efficientnet_b0.ra_in1k
- Dataset PlantVillage: https://huggingface.co/datasets/mohanty/PlantVillage
- Paper PlantVillage: https://doi.org/10.3389/fpls.2016.01419
- Dataset PlantDoc: https://github.com/pratikkayal/PlantDoc-Dataset
- Paper PlantDoc: https://doi.org/10.1145/3371158.3371196
- CNN desde cero del mismo autor: https://huggingface.co/ai-journey-india/fasal-doctor-scratch-cnn
