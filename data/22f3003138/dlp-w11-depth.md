# 22f3003138/dlp-w11-depth

## Resumen

`22f3003138/dlp-w11-depth` es un modelo de estimacion de profundidad monoculo obtenido mediante ajuste fino end-to-end de Depth Anything V2 Base, desarrollado por el usuario 22f3003138 en el contexto de la competicion Kaggle de la semana 11 del programa DLP 26T3. El modelo toma una imagen RGB y predice un mapa de profundidad relativa normalizado en el rango [0, 1], abordando el problema de estimacion de profundidad en condiciones de baja iluminacion.

La arquitectura subyacente es la de Depth Anything V2 en su variante Base, con 97.470.785 parametros y pesos en formato safetensors. El ajuste fino se realizo sobre los datos de baja luminosidad de la competicion, reduciendo el RMSE de validacion de 32,66 (zero-shot) a 12,678 sin test-time augmentation y a 12,448 con flip TTA. El modelo se distribuye con licencia Apache 2.0 y un tamano de repositorio de 0,4 GB.

Su relevancia radica en que demuestra que un ajuste fino relativamente economico (20 epocas, batch 8, 2x T4, fp16) de un modelo fundacional de profundidad puede adaptarse con exito a un dominio especifico de baja iluminacion, con una mejora de mas del 60 % en RMSE respecto al modelo base sin ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 (encoder ViT + decoder de profundidad) |
| Parametros totales | 97.470.785 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada fija de 364x364 px) |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite cuantizacion generica de PyTorch) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `depth-anything/Depth-Anything-V2-Base-hf`, un estimador de profundidad monoculo basado en un encoder de Vision Transformer y un decoder que produce un mapa de profundidad denso. El ajuste fino fue end-to-end, actualizando tanto el encoder como la cabeza de prediccion.

El entrenamiento se realizo durante 20 epocas con batch de 8 en 2x T4 en precision fp16, usando AdamW con learning rate de 1e-5 para el encoder y 1e-4 para la cabeza, weight decay de 0,01, un 5 % de warmup y decaimiento coseno posterior. La funcion de perdida combina tres terminos: MSE invariante a escala y desplazamiento (peso 1), coincidencia de gradientes multi-escala (peso 0,5) y MSE min-max por imagen a 128 px (peso 4), que corresponde a la metrica de evaluacion. Como aumentacion de datos se aplicaron volteo horizontal, recorte con zoom aleatorio y jitter de brillo y gamma. Se uso la semilla 3 y se conservo la mejor epoca en validacion (epoca 20). Los datos de entrenamiento son los del conjunto de baja luminosidad de la competicion Kaggle de la semana 11.

## Capacidades

- Estimacion de profundidad monoculo a partir de una unica imagen RGB.
- Prediccion de profundidad relativa normalizada en [0, 1] mediante min-max por imagen.
- Funcionamiento en condiciones de baja iluminacion, dominio para el que fue ajustado.
- Soporte de test-time augmentation mediante volteo horizontal (flip TTA), que reduce el RMSE de 12,678 a 12,448.
- Entrada redimensionada a 364x364 px con interpolacion bicubica, con normalizacion ImageNet (media [0,485, 0,456, 0,406], desviacion [0,229, 0,224, 0,225]).
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes ni procesamiento de lenguaje.

## Casos de uso

- Reconstruccion 3D en interiores con poca luz: el modelo genera mapas de profundidad utilizables para crear nubes de puntos o mallas en escenas nocturnas o con iluminacion deficiente, donde los estimadores genericos pierden precision.
- Robotica y navegacion autonoma en entornos oscuros: permite obtener informacion de distancia a obstaculos a partir de una camara monocular en condiciones de baja visibilidad, reduciendo la dependencia de sensores LiDAR.
- Realidad aumentada y efectos de profundidad: la prediccion de profundidad relativa permite segmentar primer plano y fondo en fotos o video con poca luz para aplicar desenfoque, reiluminacion o insercion de objetos virtuales.
- Vision por computador en vehiculos: estimacion de distancias a peatones y vehiculos en escenarios nocturnos como componente de sistemas de asistencia a la conduccion.
- Procesamiento de imagenes medicas o de inspeccion industrial con iluminacion controlada y baja: generacion de mapas de profundidad para detectar irregularidades superficiales o medir volumenes.
- Pipeline de etiquetado y aumento de datos: uso del modelo para pre-anotar profundidad en datasets de baja luminosidad y acelerar el entrenamiento de otros modelos o la validacion de anotaciones humanas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RMSE zero-shot (primeras 200 imagenes de validacion) | 32,66 |
| RMSE ajustado, validacion, sin TTA | 12,678 |
| RMSE ajustado, validacion, flip TTA | 12,448 |
| Kaggle public leaderboard | 12,381 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible, al tratarse de un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-1 GB en fp16 para los 97,5 M de parametros, mas el coste de activaciones para entradas de 364x364 px (del orden de 1-2 GB en total).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo se entreno en 2x T4 y funciona sin problemas en T4, L4, A10, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: PyTorch con `transformers` (`AutoModelForDepthEstimation`), exportacion a ONNX o TensorRT para produccion; no se documenta soporte nativo en llama.cpp, Ollama, vLLM ni TGI por ser un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `22f3003138/dlp-w11-depth` | 97,5 M | 364x364 px | RMSE 12,448 (val, flip TTA) | Apache 2.0 | Hugging Face |
| `depth-anything/Depth-Anything-V2-Base-hf` | 97,5 M (aprox.) | 518x518 px (por defecto) | RMSE 32,66 zero-shot en el dominio de baja luz | Apache 2.0 | Hugging Face |
| Depth Anything V2 Small | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Depth Anything V2 Large | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa directa con el modelo base muestra una reduccion del RMSE de 32,66 a 12,448 en el dominio de baja iluminacion, a costa de fijar la entrada en 364x364 px en lugar del procesamiento por defecto del modelo base. No se dispone de datos de benchmarks de las variantes Small y Large en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en el dominio de baja iluminacion de la competicion; su rendimiento en escenas con iluminacion normal puede degradarse respecto al modelo base.
- La entrada debe redimensionarse a 364x364 px con interpolacion bicubica y normalizacion ImageNet; usar el procesador de imagenes por defecto de `transformers` puede producir resultados incorrectos.
- La salida es profundidad relativa normalizada por imagen (min-max), no profundidad metrica absoluta; no debe interpretarse como distancia en metros sin calibracion adicional.
- Riesgo de alucinacion en regiones sin textura, reflectantes o con oclusiones, comun en estimadores monoculares.
- No se han documentado sesgos especificos ni evaluaciones de robustez fuera del conjunto de validacion de la competicion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden estar sujetos a sus propias condiciones; conviene revisar la licencia de Depth Anything V2 y de los datos de la competicion Kaggle.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- No se proporcionan resultados de evaluacion en otros dominios ni pruebas de generalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/22f3003138/dlp-w11-depth
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Base-hf
