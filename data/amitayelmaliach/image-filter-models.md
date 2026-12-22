# Amitayelmaliach/image-filter-models

## Resumen

`Amitayelmaliach/image-filter-models` es un repositorio de modelos ONNX derivados de `Freepik/nsfw_image_detector`, pensado para filtrado de imagenes en local dentro de una aplicacion Android privada. El autor ha reexportado el clasificador original a una resolucion de entrada menor (224x224 en lugar de 448x448) y lo ha cuantizado dinamicamente a int8, reduciendo el coste computacional y el tamano del artefacto para su ejecucion on-device.

El modelo base es un clasificador de imagenes de cuatro clases (`neutral`, `low`, `medium`, `high`) construido sobre la arquitectura `eva02_base_patch14_448` de la libreria `timm`. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT, lo que permite uso comercial con atribucion.

Su relevancia es acotada: no es un modelo de proposito general ni un lanzamiento de investigacion, sino un artefacto de despliegue concreto. Resulta util como referencia para quien necesite un detector NSFW ligero y ejecutable en CPU movil, aunque la propia model card advierte de que la precision difiere de la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EVA-02 ViT base (`eva02_base_patch14_448`, timm), reexportado a 224x224 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | int8 dinamica (ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |
| Entrada | `pixels` float32 [1, 3, 224, 224], RGB, normalizacion CLIP |
| Salida | `logits` [1, 4]: neutral, low, medium, high |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo base `Freepik/nsfw_image_detector` emplea un Vision Transformer de la familia EVA-02 (`eva02_base_patch14_448`) con parches de 14x14 y resolucion nativa de 448x448. Sobre esa representacion se anade una cabeza de clasificacion de cuatro clases que ordena el contenido de la imagen segun su grado de explicitud.

La conversion realizada por el autor reduce la entrada a 224x224, remuestreando los embeddings posicionales absolutos de una rejilla de 32x32 parches a 16x16. Posteriormente se exporta a ONNX (opset 17) y se aplica cuantizacion dinamica int8. La model card no detalla el dataset de entrenamiento original, el numero de tokens o imagenes vistas, ni si hubo fases de ajuste fino adicionales; el autor indica explicitamente que la precision del modelo convertido difiere de la del original.

## Capacidades

- Clasificacion de imagenes en cuatro niveles de explicitud: `neutral`, `low`, `medium` y `high`.
- Inferencia on-device en Android mediante ONNX Runtime, sin envio de imagenes a servidores externos.
- Verificacion de integridad por SHA-256 antes de cargar cada archivo de pesos.
- Entrada de baja resolucion (224x224) que reduce el coste de preprocesado y de computo.
- Cuantizacion int8 que disminuye el tamano del modelo y acelera la inferencia en CPU.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Filtrado de imagenes en una aplicacion Android: el modelo se descarga solo cuando el usuario activa el filtro y se ejecuta en local, de modo que las imagenes no salen del dispositivo.
- Moderacion previa en galerias de usuario: clasificar las imagenes subidas en cuatro niveles permite ocultar o marcar contenido sensible antes de mostrarlo.
- Revision de contenido en aplicaciones de mensajeria: al ser un modelo pequeno y cuantizado, puede ejecutarse en CPU movil sin bloquear la interfaz.
- Cribado en pipelines de subida de imagenes: descartar automaticamente contenido `high` antes de almacenarlo en un backend.
- Prototipado de clasificadores NSFW en entornos con recursos limitados: sirve como punto de partida reproducible en ONNX para integrar en servicios ligeros.
- Verificacion de integridad en despliegues distribuidos: el esquema de comprobacion SHA-256 descrito en la model card es reutilizable para distribuir modelos a clientes.
- Filtrado en dispositivos sin GPU: la cuantizacion int8 y la entrada 224x224 permiten inferencia razonable en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la precision del modelo convertido difiere de la del original, pero no aporta metricas concretas (accuracy, F1, AUC) ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo ONNX int8 de ~0,1 GB, el consumo de memoria es reducido y cabe en CPU.
- GPU recomendadas: no disponible. El despliegue descrito es on-device en Android, sin GPU dedicada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del artefacto, aunque no hay datos publicados de latencia.
- Opciones de despliegue: ONNX Runtime (Android, escritorio y servidor), con soporte de ejecucion en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amitayelmaliach/image-filter-models | no disponible | no aplica | no disponible | MIT | Hugging Face (ONNX) |
| Freepik/nsfw_image_detector | no disponible | no aplica | no disponible | MIT | Hugging Face (modelo base) |
| timm eva02_base_patch14_448 | no disponible | no aplica | no disponible | MIT | Libreria timm |

La comparativa se limita al modelo base y a la arquitectura de origen, ya que no hay datos publicados de rendimiento ni de parametros en la informacion disponible.

## Limitaciones y advertencias

- La precision del modelo convertido difiere de la del original; el autor no cuantifica esa diferencia.
- El remuestreo de los embeddings posicionales de 32x32 a 16x16 parches y la cuantizacion int8 pueden degradar la deteccion en imagenes con detalles finos.
- No hay datos publicados sobre sesgos, falsos positivos o falsos negativos en subconjuntos demograficos.
- La salida es una clasificacion de cuatro clases; no se documenta calibracion de probabilidades ni umbrales recomendados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026; no hay evidencia de uso en produccion por terceros.
- La licencia MIT permite uso comercial, pero la atribucion a Freepik por el modelo y los pesos originales debe mantenerse.
- El modelo esta pensado para una aplicacion Android concreta; su integracion en otros entornos requiere validar el preprocesado (normalizacion CLIP) y el formato de entrada.
- No se especifican los idiomas ni el dominio de las imagenes de entrenamiento, lo que limita la evaluacion de su comportamiento fuera del caso previsto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Amitayelmaliach/image-filter-models
- Modelo base: https://huggingface.co/Freepik/nsfw_image_detector
- Revision del modelo base citada: 15b85477e4fd2000db76ae9aae0f89a72f95e2e3
- Libreria timm (arquitectura eva02_base_patch14_448): https://github.com/huggingface/pytorch-image-models
