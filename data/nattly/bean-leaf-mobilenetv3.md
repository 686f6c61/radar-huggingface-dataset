# nattly/bean-leaf-mobilenetv3

## Resumen

`nattly/bean-leaf-mobilenetv3` es un clasificador de imagenes basado en MobileNetV3-Small, afinado para distinguir tres estados en fotos de hojas de judia (bean): mancha angular de la hoja (angular leaf spot), roya del judia (bean rust) y hoja sana. Lo publica el usuario nattly como proyecto de fin de estudios (Applied Data Science capstone) y esta pensado como herramienta de cribado para pequenos agricultores y agentes de extension agraria en Uganda.

El modelo parte de pesos MobileNetV3-Small preentrenados en ImageNet, sustituye la cabeza clasificadora por una de tres clases y se afina en dos fases sobre el dataset `AI-Lab-Makerere/beans` (MIT), con 1.034 imagenes de entrenamiento, 133 de validacion y 128 de test. La arquitectura es una CNN compacta y eficiente, orientada a inferencia en CPU y en navegador mediante ONNX Runtime Web, con una latencia declarada de 10 ms por imagen en CPU.

Su relevancia es practica: demuestra un flujo completo de vision por computador en un dominio de bajo recurso (agricultura en paises en desarrollo), con licencia MIT, despliegue web sin servidor y un analisis de errores publicado. No es un modelo de proposito general ni un LLM: es un clasificador de imagenes de tres clases con un alcance deliberadamente acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN con bloques depthwise separable y SE) |
| Parametros totales | no disponible (MobileNetV3-Small tiene del orden de 1,5-2,5 M de parametros, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en PyTorch y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | en (etiqueta de idioma de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX |
| Entrada | RGB, Resize(256) + CenterCrop(224), normalizacion ImageNet |
| Numero de clases | 3 (angular leaf spot, bean rust, healthy) |
| Metrica principal | accuracy y macro F1 |
| Tamano del repo | 0.0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

El modelo es una MobileNetV3-Small, una red convolucional disenada para eficiencia computacional, con bloques depthwise separables, activaciones h-swish y modulos de squeeze-and-excitation. Se parte de pesos preentrenados en ImageNet y se reemplaza la cabeza por una capa lineal de tres salidas. El entrenamiento se hizo en dos fases: primero con las caracteristicas congeladas y solo la cabeza entrenada durante 6 epocas (AdamW, lr 1e-3, cosine decay); despues se descongelaron los ultimos bloques de caracteristicas y se afinaron 5 epocas adicionales (AdamW, lr 2e-4). El checkpoint final se selecciono por macro F1 de validacion (0,963).

Los datos proceden del dataset `AI-Lab-Makerere/beans` (MIT), con imagenes fotografiadas en Uganda y los splits oficiales sin modificar. La aumentacion incluye random resized crop (0,65-1,0), volteos horizontal y vertical, rotacion de ±20 grados y color jitter. La funcion de perdida es cross-entropy ponderada por clase para compensar el desbalance. No se menciona uso de RLHF, DPO ni tecnicas de destilacion; es un afinamiento supervisado clasico de vision.

## Capacidades

- Clasificacion de imagenes de hojas de judia en tres clases: mancha angular, roya y sana.
- Salida de probabilidades por clase (clasificador de 3 vias), apta para umbral de confianza.
- Inferencia en CPU con latencia declarada de 10 ms por imagen.
- Exportacion a ONNX y ejecucion en navegador mediante ONNX Runtime Web, sin enviar la foto a un servidor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision general: solo el dominio de hojas de judia.
- No dispone de modo de razonamiento (thinking mode), audio ni video.

## Casos de uso

- Cribado en campo por pequenos agricultores: una app movil o web que capture una foto de la hoja y devuelva la clase predicha con su probabilidad, para decidir si conviene consultar a un agente de extension. El modelo cabe en movil y funciona sin conexion si se empaqueta en ONNX.
- App web sin servidor: integracion directa en el navegador con ONNX Runtime Web, como en la demo publicada, de modo que la imagen no sale del dispositivo y se evita coste de infraestructura.
- Triaje en cooperativas agricolas: procesamiento por lotes de fotos enviadas por agricultores para priorizar visitas de campo segun la proporcion de hojas enfermas detectadas.
- Herramienta de formacion para agentes de extension: comparar la prediccion del modelo con la evaluacion visual del agente para senalar casos dudosos y reforzar criterios de identificacion.
- Filtro previo en un pipeline de monitorizacion de cultivos: descartar imagenes sanas (recall de 1,00 en la clase healthy) y derivar solo las sospechosas a revision humana o a un modelo mas costoso.
- Prototipo educativo de vision por computador: ejemplo reproducible de afinamiento de una CNN ligera con dataset publico, util en cursos y talleres de aprendizaje automatico aplicado a agricultura.
- Base para ampliar a mas clases: el codigo y el analisis de errores publicados permiten reentrenar con nuevas enfermedades o variedades manteniendo la misma arquitectura.

## Benchmarks y rendimiento

Evaluacion sobre 128 imagenes de test retenidas, procedentes de campos nuevos:

| Metrica | Valor |
|---|---|
| Accuracy | 88,3 % |
| Macro F1 | 0,882 |
| Hojas enfermas predichas como sanas | 1,2 % (1 de 86) |
| Latencia por imagen (CPU) | 10 ms |
| Recall angular leaf spot | 0,91 |
| Recall bean rust | 0,74 |
| Recall healthy | 1,00 |
| Baseline SmallCNN desde cero | 80,5 % accuracy, 0,799 macro F1, 15,1 % de enfermas predichas sanas |

El modelo supera al baseline CNN entrenado desde cero en accuracy (+7,8 puntos), macro F1 (+0,083) y, sobre todo, reduce drasticamente los falsos negativos en hojas enfermas (1,2 % frente a 15,1 %). La clase con peor recall es bean rust (0,74), lo que sugiere confusiones con las otras dos clases.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo es lo bastante pequeno para ejecutarse en CPU (MobileNetV3-Small, del orden de millones de parametros; el tamano exacto no se detalla en la model card).
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo RTX 3060 o superior) aceleraria el procesamiento por lotes, pero no es necesaria.
- Cabe en GPU consumer y en dispositivos moviles; tambien en navegador via ONNX Runtime Web.
- Opciones de despliegue: PyTorch (libreria declarada), ONNX Runtime (incluido ONNX Runtime Web para navegador), y en general cualquier runtime que soporte ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes.
- Latencia y throughput: 10 ms por imagen en CPU segun la model card; el throughput por lotes no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nattly/bean-leaf-mobilenetv3 | MobileNetV3-Small (no detallado) | Imagen 224x224 RGB | 88,3 % accuracy, 0,882 macro F1 en test | MIT | Hugging Face, ONNX, demo web |
| Baseline SmallCNN del mismo proyecto | no disponible | Imagen 224x224 RGB | 80,5 % accuracy, 0,799 macro F1 | no disponible | Solo en el repositorio del proyecto |
| MobileNetV3-Small ImageNet (backbone) | del orden de millones (no confirmado) | Imagen 224x224 RGB | Clasificacion ImageNet; no especifico de hojas de judia | licencia original de torchvision (no confirmada aqui) | Ampliamente disponible |

No se han identificado en la informacion proporcionada otros clasificadores publicos de enfermedades de la judia directamente comparables; los datos de modelos alternativos especificos del dominio no estan disponibles.

## Limitaciones y advertencias

- Entrenado con un unico dataset de Uganda y un numero limitado de campos; otras variedades, regiones, camaras de movil e iluminaciones pueden reducir la precision.
- Solo cubre tres clases; otras enfermedades y plagas (por ejemplo antracnosis o pulgones) quedan fuera de alcance y pueden clasificarse erroneamente como una de las tres.
- El color, el brillo y el encuadre difieren entre clases en el dataset, por lo que parte de la senal aprendida puede estar confundida con condiciones de captura en lugar de sintomas reales.
- Los errores pueden ser confiados (probabilidades del 69-95 % en etiquetas incorrectas), por lo que un umbral de confianza no detecta todos los fallos.
- El recall de bean rust es bajo (0,74): es la clase mas propensa a pasar desapercibida.
- No es un diagnostico veterinario ni fitosanitario oficial; la model card indica explicitamente que no sustituye la evaluacion de un agente de extension.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por decisiones tomadas a partir de las predicciones.
- No procesa texto ni tiene capacidades generativas; cualquier uso fuera de clasificacion de imagenes de hojas de judia no esta soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nattly/bean-leaf-mobilenetv3
- Demo web: https://nattly-bean-leaf-doctor.static.hf.space
- Space en Hugging Face: https://huggingface.co/spaces/nattly/bean-leaf-doctor
- Repositorio de codigo y analisis de errores: https://github.com/nattabijoanitah/bean-leaf-disease-detection
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
