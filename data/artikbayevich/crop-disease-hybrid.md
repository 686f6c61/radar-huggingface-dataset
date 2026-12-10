# Artikbayevich/crop-disease-hybrid

## Resumen

El modelo crop-disease-hybrid es un clasificador de imagenes para diagnostico de enfermedades de cultivos desarrollado por Akbarali Orazimbetov y Mirzaakbar Hudayberdiev, del Departamento de Software de Tecnologias de la Informacion de la Universidad de Tecnologias de la Informacion de Taskent. Resuelve un problema clasico en vision por computador aplicada a la agricultura: los modelos entrenados en el dataset de laboratorio PlantVillage pierden gran parte de su precision cuando se enfrentan a fotografias reales de campo, con fondos desordenados, iluminacion variable y oclusiones. El modelo aborda esta brecha entre laboratorio y campo mediante un esquema hibrido de dos ramas y un ajuste fino con imagenes de campo reales.

Tecnicamente, combina dos clasificadores de vision (ConvNeXt-T sobre la imagen completa y EfficientNetV2-S sobre la hoja segmentada con U²-Net) y promedia sus salidas softmax para predecir entre 38 clases de cultivo/enfermedad (14 cultivos del conjunto de etiquetas PlantVillage). El repositorio ocupa 0,2 GB y los pesos se distribuyen en formato safetensors compatibles con `timm`.

Su relevancia actual radica en que documenta de forma honesta y cuantificada el impacto real del ajuste con datos de campo: la mejora principal proviene de las imagenes de campo, no de la arquitectura hibrida, y el autor lo reconoce explicitamente en la model card. Es un caso util de evaluacion rigurosa con intervalos de confianza y tests de McNemar en un dominio donde abundan las metricas infladas por datasets de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido de dos ramas: ConvNeXt-T (imagen completa) + EfficientNetV2-S (hoja segmentada con U²-Net); media de softmax |
| Parametros totales | no disponible (ConvNeXt-T ~28M y EfficientNetV2-S ~21M, segun arquitecturas timm de referencia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 tras redimensionar lado corto a 256 y recorte central) |
| Tipos de cuantizacion | no disponible (pesos en precision original safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`branch_a_convnext_tiny.safetensors`, `branch_b_efficientnetv2_s.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El modelo es un ensemble de dos clasificadores de vision independientes. La rama A aplica ConvNeXt-Tiny sobre la fotografia completa, mientras que la rama B aplica EfficientNetV2-S sobre la hoja recortada por un modelo de segmentacion U²-Net. La prediccion final es la media aritmetica de las dos distribuciones softmax sobre 38 clases. Ambas ramas son modelos `timm` estandar con una cabeza de 38 clases, por lo que pueden cargarse de forma independiente sin el codigo del repositorio. El preprocesado es el habitual de ImageNet: redimensionar el lado corto a 256, recorte central a 224 y normalizacion con media y desviacion tipica de ImageNet.

El entrenamiento se realizo en dos fases: primero sobre el dataset de laboratorio PlantVillage y despues un ajuste fino con aproximadamente 2.000 fotografias de campo del split de entrenamiento de PlantDoc (unas 70 por clase). Antes del entrenamiento se eliminaron duplicados cercanos de las imagenes de test mediante un hash perceptual, una precaucion metodologica relevante para evitar fuga de datos. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no se trata de un modelo generativo. La innovacion principal es el esquema de dos ramas con segmentacion previa y el protocolo de adaptacion de dominio con datos de campo.

## Capacidades

- Clasificacion de imagenes de hojas de cultivo en 38 clases de cultivo/enfermedad (14 cultivos del conjunto de etiquetas PlantVillage).
- Identificacion del cultivo correcto en el 89,4% de los casos del conjunto de test de PlantDoc.
- Funcionamiento sobre fotografias reales de campo, no solo sobre imagenes de laboratorio, gracias al ajuste fino con PlantDoc.
- Segmentacion de hoja con U²-Net como paso previo para la rama B, lo que aisla la hoja del fondo.
- Generacion de mapas de activacion Grad-CAM (segun las etiquetas del repositorio) para interpretabilidad.
- Abstenccion por umbral de confianza: si se descartan las respuestas con confianza inferior a 0,5, el modelo responde al 79,7% de las fotos con un 80,9% de acierto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un clasificador de imagenes.

## Casos de uso

- Triaje en aplicaciones moviles de agricultura: el modelo clasifica una foto de hoja tomada con el movil y devuelve la enfermedad candidata con una puntuacion de confianza; el umbral de 0,5 permite derivar los casos dudosos a un agronomo, respondiendo con un 80,9% de acierto al 79,7% de las fotos.
- Precribado en inspecciones de campo: un tecnico fotografia hojas sospechosas y el modelo propone una clase para priorizar las muestras que requieren analisis de laboratorio, reduciendo el coste de diagnostico.
- Monitorizacion de cultivos con drones o camaras fijas: procesando fotogramas a unos 75 ms por imagen en una RTX 3050, el modelo puede integrarse en pipelines de captura periodica para detectar brotes tempranos.
- Investigacion agronomica y anotacion asistida: como clasificador previo para etiquetar grandes volumenes de imagenes de campo y acelerar la revision manual por parte de expertos.
- Educacion y divulgacion agricola: aplicacion de demostracion que muestra al agricultor la enfermedad probable y un mapa Grad-CAM que resalta la zona de la hoja que ha influido en la decision.
- Evaluacion de modelos de vision en dominio agricola: sirve como referencia metodologica (con intervalos de confianza y test de McNemar) para comparar tecnicas de adaptacion de dominio en vision aplicada.
- Integracion en sistemas de gestion de explotaciones: API de clasificacion que registra el historial de diagnosticos por parcela y alimenta alertas tempranas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test de PlantDoc (236 imagenes de campo, 27 de las 38 clases) y el split de test de PlantVillage (8.146 imagenes):

| Modelo | Precision PlantDoc | IC 95% | Macro-F1 | Precision PlantVillage |
|---|---|---|---|---|
| Hibrido (este modelo) | 76,27% | 70,8-81,4 | 0,750 | 99,87% |
| ConvNeXt-T, imagen completa | 75,00% | no disponible | no disponible | no disponible |
| EfficientNetV2-S, imagen completa | 69,07% | no disponible | no disponible | no disponible |
| ResNet-50, imagen completa | 68,22% | no disponible | no disponible | no disponible |
| ConvNeXt-T + U²-Net | 66,53% | no disponible | no disponible | no disponible |
| EfficientNetV2-S + U²-Net | 65,68% | no disponible | no disponible | no disponible |
| Mejor modelo entrenado solo con PlantVillage | 44,49% | no disponible | no disponible | no disponible |

El hibrido supera de forma estadisticamente significativa a EfficientNetV2-S (McNemar p = 0,003) y a ResNet-50 (p = 0,005), pero no a ConvNeXt-T por si solo (p = 0,55). El autor senala que la mayor parte de la mejora frente al entrenamiento solo con laboratorio proviene de las imagenes de campo, no de la arquitectura. Otras metricas: cultivo identificado correctamente en el 89,4% de los casos y 55% de los errores confunden dos enfermedades del mismo cultivo. Latencia en RTX 3050: unos 75 ms por foto (40 ms U²-Net, 7,6 ms rama A, 27 ms rama B).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de las arquitecturas (ConvNeXt-T y EfficientNetV2-S) la inferencia en FP32 requiere del orden de 1-2 GB de VRAM, y menos de 1 GB en FP16 (estimacion a partir de las arquitecturas, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor reporta latencias medidas en una RTX 3050 (75 ms por foto, incluida la segmentacion U²-Net).
- Cabe en GPU de consumo: si, en tarjetas de gama media como RTX 3050 y superiores; tambien es viable en CPU, aunque con mayor latencia (no medida).
- Opciones de despliegue: PyTorch con `timm` y `safetensors`; el repositorio incluye `hybrid_predict.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: unos 75 ms por imagen en RTX 3050; el throughput estimado seria de aproximadamente 13 imagenes por segundo en esa GPU (calculo derivado de la latencia reportada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precision PlantDoc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hibrido (este modelo) | no disponible (ConvNeXt-T + EfficientNetV2-S) | imagen 224x224 | 76,27% | MIT | Hugging Face + GitHub |
| ConvNeXt-T, imagen completa | ~28M | imagen 224x224 | 75,00% | segun timm | via timm |
| EfficientNetV2-S, imagen completa | ~21M | imagen 224x224 | 69,07% | segun timm | via timm |
| ResNet-50, imagen completa | ~25M | imagen 224x224 | 68,22% | segun torchvision | via torchvision |

La comparativa se limita a las variantes evaluadas por el propio autor en la model card; no se dispone de datos de otros clasificadores de enfermedades de cultivos publicados con el mismo protocolo de evaluacion en PlantDoc.

## Limitaciones y advertencias

- El conjunto de test de campo es pequeno (236 fotos) y cubre 27 de las 38 clases; varias clases tienen recall bajo: mancha gris de la hoja del maiz (0,25), tizon temprano de la patata (0,38) y mancha bacteriana del tomate (0,44).
- Las fotos de PlantDoc provienen de internet, por lo que no constituyen una muestra representativa de ninguna region ni temporada concreta; el rendimiento puede degradarse en condiciones distintas.
- La salida es una sugerencia, no un diagnostico; las decisiones de tratamiento deben validarse con un agronomo.
- El rendimiento en PlantVillage (99,87%) no es indicativo del rendimiento real en campo (76,27%); usar la metrica de laboratorio para evaluar el modelo seria enganoso.
- No se documentan sesgos demograficos ni linguisticos por tratarse de un clasificador de imagenes, pero si existe riesgo de confusion entre enfermedades del mismo cultivo (55% de los errores).
- La licencia del modelo es MIT, pero el autor advierte de que deben revisarse las licencias de PlantVillage y PlantDoc antes de reutilizar los pesos comercialmente.
- No se dispone de informacion sobre cuantizacion, por lo que el despliegue en entornos con restricciones de memoria requiere validacion propia.
- El modelo no es generativo: no soporta conversacion, tool calling ni agentes, y no debe presentarse como un asistente agricola completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Artikbayevich/crop-disease-hybrid
- Repositorio de codigo y scripts: https://github.com/Artikbayevich/crop-disease-hybrid
- Dataset PlantVillage: https://github.com/spMohanty/PlantVillage-Dataset
- Dataset PlantDoc: https://github.com/pratikkayal/PlantDoc-Dataset
