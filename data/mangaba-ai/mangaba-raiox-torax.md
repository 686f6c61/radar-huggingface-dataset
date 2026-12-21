# mangaba-ai/Mangaba-RaioX-Torax

## Resumen

Mangaba-RaioX-Torax es un modelo de clasificacion de imagenes medicas desarrollado por Mangaba AI (Brasil) que distingue radiografias de torax pediatricas entre "normal" y "pneumonia". Se construye sobre el modelo base multimodal biomedico microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224, del que hereda el codificador visual ViT-B/16 y el codificador de texto PubMedBERT, y aplica un ajuste fino parcial (los 4 ultimos bloques del ViT, la norma final y la proyeccion) junto con una cabeza de clasificacion de 2 clases inicializada a partir de los vectores de texto.

El modelo tiene 86.192.898 parametros en total (aproximadamente 86 M, correspondientes al backbone ViT-B/16 mas la cabeza), un tamano de repositorio de 0,3 GB y se distribuye en formato safetensors bajo licencia MIT. Su relevancia radica en que demuestra un ajuste fino ligero y reproducible (cinco epocas, unos 30 minutos en un Mac M5) sobre un backbone biomedico preentrenado, alcanzando un AUC de 0,982 en el conjunto de test oficial de la base de datos Kermany et al., con una sensibilidad del 99,0% para pneumonia a un umbral de 0,5.

No es un dispositivo medico: el propio autor lo posiciona como herramienta de investigacion y triaje asistido, siempre con revision de un medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (codificador visual de BiomedCLIP) + cabeza lineal de 2 clases |
| Parametros totales | 86.192.898 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagen, sin contexto textual de entrada) |
| Tipos de cuantizacion | no disponible (solo se documenta safetensors en fp32/fp16 segun el backbone; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | pt, en (etiquetas de clase y documentacion; el modelo no genera texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) + config.json |

## Arquitectura y entrenamiento

El modelo parte de BiomedCLIP (ViT-B/16 como codificador visual y PubMedBERT como codificador de texto), un modelo multimodal contrastivo preentrenado en pares imagen-texto biomedicos. Sobre ese backbone se ajustan los 4 ultimos bloques del codificador de imagen, la norma final y la proyeccion, con una tasa de aprendizaje de 1e-5; la cabeza de clasificacion de 2 clases se inicializa a partir de los vectores de texto del propio BiomedCLIP y se entrena con una tasa de 1e-3. El entrenamiento usa perdida ponderada por clases, recorte y rotacion ligeros, cinco epocas y lotes de 32, con un 10% de las imagenes de entrenamiento separadas para validacion.

Los datos provienen del conjunto Kermany et al., "Labeled Optical Coherence Tomography (OCT) and Chest X-Ray Images for Classification" (CC BY 4.0), con 5.216 radiografias de entrenamiento. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste supervisado de clasificacion. La innovacion tecnica destacable es el ajuste parcial muy ligero del backbone (solo los ultimos bloques y la proyeccion) combinado con la inicializacion de la cabeza desde los embeddings de texto, lo que permite obtener un clasificador especifico de dominio con un coste computacional minimo.

## Capacidades

- Clasificacion binaria de radiografias de torax pediatricas en "normal" o "pneumonia".
- Salida de probabilidad calibrada por clase (softmax sobre 2 logits), con umbral configurable en config.json (por defecto 0,5).
- Extraccion de embeddings visuales normalizados mediante el codificador ViT-B/16 ajustado.
- Inferencia sobre imagenes RGB redimensionadas a 224x224 (preprocesado estandar de open_clip).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling ni capacidades de agente.
- No soporta vision generalista ni otras modalidades (audio, video, texto libre).
- Documentacion y etiquetas en portugues de Brasil e ingles.

## Casos de uso

- Triaje asistido en investigacion pediatrica: el modelo puede priorizar radiografias con alta probabilidad de pneumonia (sensibilidad del 99,0% a umbral 0,5) para que el radiologo las revise primero, reduciendo el tiempo hasta el diagnostico en entornos con alta carga asistencial.
- Validacion de pipelines de clasificacion medica: sirve como referencia reproducible para comparar clasificadores propios sobre el mismo conjunto de test (624 radiografias, 390 con pneumonia) y medir AUC, sensibilidad y especificidad.
- Prototipado de sistemas de ayuda al diagnostico en paises lusofonos: al estar documentado en portugues y bajo licencia MIT, facilita la integracion en proyectos de IA soberana on-premises promovidos por Mangaba AI en Brasil.
- Educacion e investigacion en imagenes medicas: el codigo de uso (open_clip + safetensors) permite a estudiantes e investigadores inspeccionar embeddings y ajustar el umbral segun el equilibrio sensibilidad/especificidad deseado.
- Ajuste de umbral por servicio clinico: el modelo expone el umbral en config.json y permite recalibrarlo con radiografias del propio hospital para adaptar el punto de operacion a la prevalencia local.
- Benchmark de tecnicas de ajuste parcial en backbones biomedicos: dado que solo se ajustan 4 bloques del ViT y la cabeza, es un caso de estudio util para medir cuanto rendimiento se obtiene con un coste de entrenamiento de unos 30 minutos en hardware consumer (Mac M5).
- Filtrado previo en conjuntos de datos de investigacion: puede usarse para etiquetar automaticamente grandes volumenes de radiografias pediatricas antes de una revision manual, aprovechando su alta sensibilidad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test oficial de la base Kermany et al. (624 radiografias, 390 con pneumonia), sin imagenes de test en entrenamiento; intervalos de confianza del 95% por remuestreo:

| Modelo | Acerto | AUC | Sensibilidad | Especificidad |
|---|---|---|---|---|
| BiomedCLIP sin entrenamiento (texto) | 84,1% | 0,922 | 81,5% | 88,5% |
| Mangaba-RaioX-Torax (umbral 0,5) | 89,9% (87,5-92,3) | 0,982 (0,974-0,989) | 99,0% | 74,8% |

El umbral de 0,5 prioriza no dejar pasar casos de pneumonia, a costa de una especificidad del 74,8%. El autor indica que para otro equilibrio debe ajustarse el umbral con radiografias del propio servicio.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,3 GB en safetensors; en fp32 el modelo ronda los 0,35 GB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre, incluyendo GPUs integradas y Apple Silicon.
- GPU recomendadas: no requiere GPU de datacenter; funciona en CPU, en GPUs consumer (RTX 3060, RTX 4090, etc.) y en Apple Silicon (el entrenamiento se realizo en un Mac M5 en unos 30 minutos).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: el codigo de referencia usa open_clip_torch, torch, safetensors y huggingface_hub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano del modelo (ViT-B/16, 86 M de parametros) se espera inferencia de milisegundos por imagen en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-RaioX-Torax | 86,2 M | Imagen 224x224 | AUC 0,982; exactitud 89,9% en test Kermany | MIT | Hugging Face (mangaba-ai) |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | no disponible en la informacion (backbone ViT-B/16 + PubMedBERT) | Imagen 224x224 + texto | AUC 0,922; exactitud 84,1% en el mismo test (sin ajuste) | MIT | Hugging Face (microsoft) |
| Clasificadores CNN entrenados desde cero sobre Kermany et al. | no disponible | Imagen variable | no disponible en la informacion proporcionada | variable | multiple en Hugging Face |

La comparativa directa disponible es frente al propio backbone BiomedCLIP sin ajuste, donde Mangaba-RaioX-Torax mejora la exactitud en 5,8 puntos y el AUC en 0,060. No se han publicado comparaciones con otros clasificadores de pneumonia en la informacion disponible.

## Limitaciones y advertencias

- No es un dispositivo medico: uso previsto exclusivamente para investigacion y triaje asistido, siempre con revision de un medico.
- Sesgo de dominio: las imagenes son pediatricas y provienen de un unico hospital (Guangzhou, China); en adultos o con otros equipos el rendimiento debe medirse de nuevo.
- Solo dos clases: no distingue pneumonia bacteriana de viral ni detecta otras patologias.
- Especificidad limitada al umbral 0,5 (74,8%), lo que implica falsos positivos frecuentes; el umbral debe recalibrarse por servicio.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en imagenes fuera de distribucion.
- Licencia MIT para el modelo, pero el backbone base pertenece a Microsoft y sigue su licencia (MIT); la titularidad del ajuste esta registrada a nombre del fundador de Mangaba AI hasta la constitucion del CNPJ.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita su despliegue en entornos sin PyTorch/open_clip.
- El modelo no procesa texto de entrada ni genera explicaciones; solo devuelve una probabilidad binaria.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-RaioX-Torax
- Modelo base: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Coleccion de modelos de tarea de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
- Relatorio del autor: https://www.mangaba.ia.br/artigos/raio-x-torax-biomedclip-ajustado
- Sitio de Mangaba AI: https://mangaba.ia.br
- Dataset: hf-vision/chest-xray-pneumonia (referenciado en los tags del Hub)
