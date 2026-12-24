# Julians30/maize-agriengineering-2026

## Resumen

El repositorio `Julians30/maize-agriengineering-2026` agrupa seis clasificadores de imagen fine-tuneados para el diagnostico de enfermedades y plagas del maiz, cubriendo nueve clases: fall_armyworm, grasshopper, healthy, leaf_beetle, leaf_blight, leaf_spot, lethal_necrosis, rust y streak_virus. El trabajo lo firman Julians30 y los autores del articulo asociado (Villamar-Barros, Coronel-Reyes, Vergara-Lozano y Haro-Sarango), publicado en *AgriEngineering* en 2026, y esta orientado a un benchmark multi-fuente sobre confundimiento clase-fuente y rankings de arquitecturas dependientes de la tarea.

Cada archivo del repositorio corresponde a una arquitectura distinta, entrenada con `timm` y guardada en `float16` safetensors a partir del checkpoint original depositado en Zenodo (con verificacion SHA-256). La entrada esperada son imagenes RGB de 224 × 224 con normalizacion ImageNet (media y desviacion estandar), y el orden de clases es alfabetico. El repositorio pesa 0,3 GB en total, lo que es coherente con modelos de vision compactos.

Es relevante ahora porque ofrece checkpoints reproducibles (semilla seleccionada por macro-F1 de validacion entre 17, 42 y 73, mas metadatos en `models.json`) para una tarea agronomica concreta, pero tambien advierte explicitamente de un problema critico: la transferencia entre dominios externos es limitada y el ranking entre arquitecturas cambia segun el dominio. No es un modelo de texto: no tiene parametros de lenguaje ni ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer y CNN del catalogo `timm`; un checkpoint por arquitectura; se citan ViT-B/16, Swin-T y MobileViT-S |
| Parametros totales | no disponible (no se detalla por arquitectura en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen; entrada fija de 224 × 224 RGB) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float16 safetensors |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | other / upstream-model-terms; los pesos heredan los terminos de la inicializacion preentrenada (torchvision, CVNets para MobileViT-S, Apache-2.0 para ViT-B/16, MIT para Swin-T) |
| Formato de pesos | safetensors en float16; libreria `timm`; repositorio de 0,3 GB |

## Arquitectura y entrenamiento

El paquete contiene seis clasificadores independientes de imagenes de maiz, uno por arquitectura, todos ajustados sobre los nueve estados foliares y de plaga indicados. La resolucion de entrada es 224 × 224 RGB con normalizacion ImageNet y el orden de clases es alfabetico, por lo que la salida es un vector de 9 logits/puntuaciones. Los checkpoints se obtuvieron convirtiendo a float16 safetensors el checkpoint original publicado en Zenodo tras comprobar su SHA-256; en `models.json` se documentan las semillas, el macro-F1 de validacion y el hash de cada checkpoint fuente.

Los detalles de datos de entrenamiento (numero de imagenes, composicion por fuente, aumento de datos, hiperparametros, ciclos y si hubo destilacion o regularizacion especifica) no estan disponibles en la informacion proporcionada; el articulo de referencia es el lugar donde se describen. La innovacion metodologica destacada es la evaluacion multi-fuente: el trabajo estudia el confundimiento entre clase y fuente del dataset y muestra que los rankings entre arquitecturas cambian con el dominio, lo que sirve como recordatorio de que el macro-F1 de validacion de un solo conjunto no basta para elegir arquitectura. El score de seleccion por carpeta es el mejor macro-F1 de validacion entre las semillas 17, 42 y 73.

## Capacidades

- Clasificacion de imagenes RGB de 224 × 224 en nueve clases de maiz: fall_armyworm, grasshopper, healthy, leaf_beetle, leaf_blight, leaf_spot, lethal_necrosis, rust y streak_virus.
- Inferencia con `timm` (`create_model` / carga de safetensors) y con el pipeline `image-classification` de Hugging Face.
- Salida con etiquetas alfabeticas y probabilidades por clase.
- Evaluacion reproducible: semillas documentadas, metadatos de validacion y verificacion de integridad por SHA-256.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes, vision generalista ni capacidades multilingues; no es un modelo conversational ni multimodal.

## Casos de uso

- Diagnostico asistido en campo con movil: capturar una foto de hoja de maiz a 224 × 224 y ejecutar el checkpoint MobileViT-S o un modelo compacto equivalente en el dispositivo para obtener una de las nueve etiquetas antes de decidir tratamiento.
- Triaje en estacion agronomica: procesar lotes de imagenes de parcelas y agregar frecuencias por clase para detectar brotes de fall_armyworm o grasshopper frente a manchas foliares.
- Control de calidad en una app de extension agraria: clasificar imagenes remitidas por agricultores y derivar automaticamente los casos de lethal_necrosis o streak_virus a un tecnico, marcando los casos de baja confianza.
- Investigacion comparativa de arquitecturas: usar los seis checkpoints como baseline reproducible para estudiar transferencia entre dominios y efecto del confundimiento clase-fuente, reutilizando las semillas y SHA-256 documentados.
- Validacion de pipelines de vision en produccion: integrar el pipeline `image-classification` en un servicio de inferencia y comprobar el comportamiento frente a un conjunto de imagenes nuevas antes de desplegar.
- Filtro previo en un inventario de imagenes historicas: clasificar archivos sin etiquetar y separar hojas sanas de hojas con sintomas para priorizar revision manual.
- Benchmark de cuantizacion y despliegue: exportar los pesos float16 a formatos GGUF o ONNX para medir latencia en CPU y comparar con el checkpoint de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `models.json` para las semillas y el macro-F1 de validacion de cada checkpoint, y al articulo de *AgriEngineering* (2026, 8(12), 515) para las metricas cruzadas entre dominios, pero esos valores no aparecen en el material facilitado. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada: no disponible numericamente por arquitectura; el repositorio completo de seis checkpoints en float16 ocupa 0,3 GB, de modo que una sola instancia debe caber con holgura en GPUs de consumo (8 GB y superiores) y en la mayoria de CPUs con inferencia por lotes pequenos.
- GPU recomendadas: modelos del catalogo `timm` como ViT-B/16 y Swin-T son adecuados para GPU de consumo tipo RTX 3060/4060 y superiores; A100 o H100 solo si se evalua por lotes grandes en un benchmark. MobileViT-S puede ejecutarse en CPU o en aceleradores de borde.
- Ejecucion en GPU de consumo: si, al tratarse de clasificadores de imagen de 224 × 224 y pesos en float16; conviene confirman el tamano exacto de cada checkpoint.
- Despliegue: carga directa con `timm` y PyTorch, pipeline `image-classification` de Hugging Face, exportacion a ONNX o TorchScript para servicio HTTP, y conversiones a GGUF/llama.cpp para CPU si la arquitectura lo permite. vLLM y TGI no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julians30/maize-agriengineering-2026 | Clasificadores de imagen, seis arquitecturas `timm` | 9 clases de maiz | 224 × 224 RGB | other (terminos upstream) | Hugging Face, 0,3 GB |
| Modelos genericos ImageNet (`timm`, torchvision) | Backbones preentrenados | 1000 clases genericas | 224 × 224 | segun upstream (Apache-2.0, MIT, etc.) | Amplia, pero sin clases de maiz |
| Clasificadores de enfermedades vegetales de terceros | CNN/ViT para enfermedad foliar | varian | variable | varian | no disponible como comparacion verificada |
| Modelos de lenguaje con vision | multimodal texto-imagen | no aplica | texto + imagen | varias | no disponible como comparacion equiparable |

La comparacion cuantitativa con alternativas concretas de la misma tarea no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Transferencia limitada: la propia model card advierte de que los checkpoints se entrenaron con datasets publicos y transfieren mal a algunas fuentes externas.
- Rankings no estables: el orden entre arquitecturas cambia segun el dominio, por lo que elegir arquitectura con un unico conjunto de validacion puede inducir a error.
- Confundimiento clase-fuente: el articulo de referencia documenta este sesgo en el benchmark multi-fuente; la etiqueta puede estar correlacionada con el origen de la imagen.
- Uso en decisiones: la model card pide explicitamente leer el articulo antes de usar los modelos para tomar decisiones; no deberian ser un unico criterio agronomico.
- Licencias: los pesos heredan los terminos de la inicializacion preentrenada (torchvision, CVNets para MobileViT-S, Apache-2.0 para ViT-B/16, MIT para Swin-T); hay que revisar `PRETRAINED_MODEL_NOTICES.md` antes de uso comercial.
- Alcance reducido: solo maiz, solo nueve clases y solo entrada RGB de 224 × 224; no hay deteccion de objetos, segmentacion ni estimacion de severidad.
- Sin datos de robustez: no se informa de rendimiento bajo iluminacion adversa, oclusion o imagenes de camara movil fuera del dominio de entrenamiento.
- Metadatos incompletos: parametros por arquitectura, volumen del dataset, licencia unificada y metricas finales no estan disponibles en el material proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/Julians30/maize-agriengineering-2026
- Demo (Space): https://huggingface.co/spaces/Julians30/diagnostico-maiz-ec
- Checkpoints originales en Zenodo: https://doi.org/10.5281/zenodo.24284811
- Avisos de licencia de modelos preentrenados: https://github.com/Julians30/maize-class-source-domain-shift/blob/main/PRETRAINED_MODEL_NOTICES.md
- Repositorio del proyecto: https://github.com/Julians30/maize-class-source-domain-shift
- Articulo: Villamar-Barros, H.; Coronel-Reyes, J.; Vergara-Lozano, V.; Haro-Sarango, A. Class–Source Confounding and Task-Dependent Architecture Rankings in a Multi-Source Benchmark for Maize Disease and Pest Image Classification. *AgriEngineering* 2026, 8(12), 515. https://doi.org/10.3390/agriengineering8120515
