# nattly/bean-leaf-mobilenetv3

## Resumen

Bean Leaf Doctor es un clasificador de imagenes de hojas de judia (bean) construido mediante fine-tuning de MobileNetV3-Small. Distingue tres clases: mancha angular de la hoja (angular leaf spot), roya de la judia (bean rust) y hoja sana. Lo desarrolla nattly como proyecto capstone de Applied Data Science y se publica bajo licencia MIT en Hugging Face, con pesos en formato PyTorch y exportacion a ONNX.

El modelo parte de pesos preentrenados en ImageNet y se ajusta sobre el dataset publico de Makerere AI Lab (Uganda), que contiene 1.034 imagenes de entrenamiento, 133 de validacion y 128 de test. La relevancia practica esta en su tamano reducido y su latencia: con MobileNetV3-Small se obtienen unos 10 ms por imagen en CPU, lo que permite desplegarlo en dispositivos de gama baja o en el campo sin GPU.

No es un modelo de lenguaje ni de proposito general: es un clasificador de vision de tres clases, pensado como herramienta de cribado para pequenos agricultores y agentes de extension agraria. Su utilidad esta acotada al dominio y a las condiciones de captura del dataset original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN, backbone preentrenado en ImageNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos PyTorch y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX |
| Entrada | RGB, Resize(256) + CenterCrop(224), normalizacion ImageNet |
| Clases | 3: angular leaf spot, bean rust, healthy |
| Metricas declaradas | accuracy, F1 |
| Dataset | AI-Lab-Makerere/beans (MIT) |

## Arquitectura y entrenamiento

Se trata de una red convolucional MobileNetV3-Small con la cabeza de clasificacion sustituida por una capa de 3 salidas. El entrenamiento se hizo en dos etapas: primero con el backbone congelado durante 6 epocas (AdamW, lr 1e-3, decaimiento coseno) y despues descongelando los ultimos bloques de features durante 5 epocas (AdamW, lr 2e-4). Se uso entropia cruzada ponderada por clase y el checkpoint se selecciono por macro F1 de validacion (0,963).

La aumentacion de datos incluyo recorte redimensionado aleatorio (0,65-1,0), volteos horizontal y vertical, rotacion de ±20 grados y color jitter. El dataset de Makerere AI Lab contiene 1.034 imagenes de entrenamiento, 133 de validacion y 128 de test, fotografadas en Uganda, con los splits oficiales tal y como se publicaron. No se documenta el numero total de tokens ni el uso de RLHF/DPO, ya que no aplica a un clasificador de imagenes.

## Capacidades

- Clasificacion de imagenes de hojas de judia en tres categorias: mancha angular, roya y sana.
- Salida de probabilidades por clase (softmax de 3 vias), apta para umbrales de confianza.
- Inferencia en CPU con latencia aproximada de 10 ms por imagen.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades de generacion de texto, codigo, matematicas, vision general, audio ni modo thinking.
- Multilingue: no; las etiquetas estan en ingles.

## Casos de uso

- Cribado en campo por pequenos agricultores: una app movil que capture una foto de la hoja y devuelva la clase predicha con su probabilidad, usando el modelo ONNX en el dispositivo sin conexion y con latencia de decenas de milisegundos.
- Apoyo a agentes de extension agraria: herramienta de pre-diagnostico que priorice que parcelas requieren visita presencial, gracias a la alta recall en hojas sanas (1,00) y en mancha angular (0,91).
- Integracion en pipelines de teledeteccion o estaciones de campo: clasificacion por lotes de imagenes capturadas por camaras fijas, aprovechando el bajo coste computacional de MobileNetV3-Small.
- Prototipado rapido de sistemas de vision para agricultura: el modelo sirve como linea base reproducible (accuracy 88,3%, macro F1 0,882) frente a la que comparar clasificadores propios.
- Educacion y demostraciones de fine-tuning: ejemplo completo de transfer learning en dos etapas con seleccion de checkpoint por macro F1, util en cursos de vision por computador.
- Despliegue en dispositivos de borde (Raspberry Pi, moviles de gama baja): el formato ONNX y el tamano reducido de MobileNetV3-Small permiten inferencia local sin GPU.

## Benchmarks y rendimiento

Evaluacion sobre 128 imagenes de test de campos nuevos, segun la model card:

| Metrica | Bean Leaf Doctor | Baseline SmallCNN (desde cero) |
|---|---|---|
| Accuracy | 88,3% | 80,5% |
| Macro F1 | 0,882 | 0,799 |
| Hojas enfermas predichas como sanas | 1,2% (1 de 86) | 15,1% |
| Latencia por imagen (CPU) | 10 ms | no disponible |

Recall por clase: mancha angular 0,91; roya 0,74; sana 1,00. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; MobileNetV3-Small es lo bastante pequeno para ejecutarse en CPU, por lo que la VRAM no es un requisito practico.
- GPU recomendadas: no necesarias; cualquier GPU consumer (por ejemplo RTX 4090) aceleraria la inferencia pero no es requisito.
- Cabe en GPU consumer: si, y tambien en CPU y en dispositivos de borde.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, y cualquier runtime compatible con ONNX (por ejemplo, en movil o en Raspberry Pi). No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia: aproximadamente 10 ms por imagen en CPU, segun la model card. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bean Leaf Doctor (MobileNetV3-Small) | no disponible | imagen 224x224 | accuracy 88,3%, macro F1 0,882 | MIT | Hugging Face |
| Baseline SmallCNN (desde cero, mismo dataset) | no disponible | imagen 224x224 | accuracy 80,5%, macro F1 0,799 | no disponible | referenciado en la model card |
| Otros clasificadores de enfermedades de plantas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas publicas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con un unico dataset de Uganda y un numero limitado de campos; otras variedades, regiones, camaras de movil y condiciones de iluminacion pueden reducir la precision.
- Solo cubre tres clases; otras enfermedades y plagas (por ejemplo, antracnosis o pulgones) quedan fuera de alcance y pueden clasificarse erroneamente como una de las tres.
- El color, el brillo y el encuadre difieren entre clases en el dataset, por lo que parte de la senal aprendida puede estar confundida con las condiciones de captura y no con los sintomas.
- Los errores pueden ser confiados (probabilidades del 69-95% en etiquetas incorrectas), de modo que un umbral de confianza por si solo no detecta todos los fallos.
- Recall de roya relativamente bajo (0,74) frente a las otras clases.
- No es un diagnostico: la model card lo describe como ayuda de cribado y no sustituye la evaluacion de un agente de extension.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Idioma: etiquetas y documentacion solo en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nattly/bean-leaf-mobilenetv3
- Demo (Space): https://huggingface.co/spaces/nattly/bean-leaf-doctor
- Codigo, figuras y analisis de errores: https://github.com/nattabijoanitah/bean-leaf-disease-detection
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
