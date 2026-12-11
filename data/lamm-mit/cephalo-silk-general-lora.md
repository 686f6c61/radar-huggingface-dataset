# lamm-mit/cephalo-silk-general-lora

## Resumen

Cephalo-Silk General LoRA es un adaptador PEFT (LoRA) publicado por el grupo lamm-mit del MIT que se monta sobre el modelo multimodal Cephalo-Llama-3.2-11B-Vision-Instruct-128k. Su proposito es el ajuste fino orientado a preguntas y respuestas sobre proteinas (protein QA) a partir de representaciones visuales de estructuras proteicas, es decir, convertir un modelo vision-lenguaje generalista en un asistente especializado en analisis imagen-propiedad de proteinas. El adaptador forma parte del trabajo *Understanding Molecular-Property Prediction from Protein Structural Images with Vision–Language Models* y de su predecesor *Cephalo-Silk: Protein Image-Property Analysis through General-to-Spider Vision–Language Adaptation*.

Tecnicamente es un LoRA de rango 8 con alpha 16, entrenado sobre el checkpoint historico `checkpoint-44252` del modelo base. El repositorio pesa aproximadamente 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo. El modelo base hereda la arquitectura Mllama de Llama 3.2 11B Vision con ventana de contexto extendida a 128k tokens, lo que permite procesar documentos largos o multiples imagenes en una misma conversacion.

La relevancia actual del adaptador es doble: por un lado demuestra el uso de VLMs para prediccion de propiedades moleculares a partir de renderizados estructurales, una linea de investigacion activa; por otro, su model card advierte explicitamente de que se trata de un release candidate privado con licencia y permisos de redistribucion pendientes, lo que condiciona cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Mllama / Llama 3.2 11B Vision Instruct |
| Parametros totales | no disponible (adaptador LoRA; el base es de 11B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128k tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Llama 3.2 Vision) |
| Idiomas soportados | no disponible (el modelo base soporta principalmente ingles y varios idiomas europeos, pero no se documenta para este adaptador) |
| Licencia | no disponible (pendiente de revision segun la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 aplicado sobre el modelo base Cephalo-Llama-3.2-11B-Vision-Instruct-128k, que a su vez es un ajuste del Mllama de Llama 3.2 11B Vision con contexto extendido a 128k. Mllama combina un encoder visual con un decoder transformer autorregresivo y permite intercalar imagenes y texto en la entrada. El LoRA modifica solo un subconjunto de matrices del decoder, manteniendo congelado el resto del modelo.

El entrenamiento se realizo a partir del checkpoint `checkpoint-44252` del modelo base y se centra en tareas de protein QA sobre imagenes de estructuras proteicas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; solo se indica que el benchmark, las predicciones guardadas y los scripts de evaluacion estan en el repositorio `lamm-mit/cephalo-silk-protein-qa`. El checksum SHA-256 de los pesos del adaptador es `3ea5efd0cc1f846686f49b9e6f0b69ea5a15a2d12912dfe53523415fa51c96bf`, lo que permite verificar la integridad de la descarga.

## Capacidades

- Respuesta a preguntas sobre proteinas a partir de imagenes de estructuras (protein QA multimodal).
- Prediccion de propiedades moleculares derivadas de representaciones visuales de estructuras proteicas.
- Generacion de texto y razonamiento multimodal heredados del modelo base Llama 3.2 11B Vision.
- Procesamiento de entradas imagen-texto intercaladas (pipeline `image-text-to-text`).
- Manejo de contexto largo (hasta 128k tokens) para incluir multiples imagenes o documentos extensos.
- Capacidades multilingues del modelo base (no verificadas especificamente para este adaptador).
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Analisis de estructuras proteicas en investigacion: el adaptador permite formular preguntas en lenguaje natural sobre renderizados de estructuras y obtener respuestas etiquetadas, util para triaje rapido en pipelines de biologia estructural.
- Prediccion de propiedades moleculares a partir de imagenes: investigadores pueden evaluar si un VLM captura senales relevantes de la estructura sin necesidad de parsear ficheros PDB, usando el adaptador como sonda.
- Benchmarking de VLMs en dominios cientificos: el repositorio de evaluacion permite comparar el adaptador con el modelo base y con otras variantes, midiendo precision en etiquetas cortas.
- Docencia y divulgacion: el modelo puede responder preguntas guiadas sobre estructuras proteicas mostradas como imagen, con la cautela de que las respuestas no sustituyen mediciones experimentales.
- Prototipado de asistentes cientificos multimodales: sirve como base para experimentar con LoRAs especializados sobre Llama 3.2 Vision en entornos de investigacion.
- Verificacion de integridad de adaptadores: el checksum publicado permite auditar la cadena de custodia de los pesos en entornos de investigacion reproducible.
- No se recomienda su uso en produccion comercial mientras la licencia siga pendiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el benchmark de protein QA y los scripts de evaluacion existen en el repositorio del proyecto, pero no se incluyen cifras en la informacion proporcionada. La propia model card advierte que la precision estricta de etiquetas cortas incluye el cumplimiento de formato y no mide comprension mecanistica.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un modelo de 11B, los requisitos son los del modelo base. En precision completa (bf16) se necesitan aproximadamente 22-24 GB de VRAM solo para los pesos, mas overhead de activaciones y del encoder visual.
- En cuantizacion de 8 bits, el modelo base ronda los 12-14 GB de VRAM; en 4 bits, alrededor de 7-9 GB, aunque la cuantizacion del encoder visual y del adaptador debe validarse.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia comoda en bf16. En consumer, una RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto moderado, y tarjetas de 12-16 GB en cuantizacion 8 o 4 bits.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `peft.PeftModel.from_pretrained` sobre el modelo base y su processor. Para servirlo se puede usar vLLM (con soporte de adaptadores LoRA), TGI o transformers; llama.cpp y Ollama requeririan fusionar el adaptador con el base y convertirlo a GGUF, lo que no esta documentado.
- Latencia y throughput: no disponibles. La model card indica que la validacion de carga e inferencia no esta completada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cephalo-Silk General LoRA (este) | LoRA sobre 11B | 128k | Protein QA multimodal | Pendiente | Publico en HF, release candidate |
| Cephalo-Llama-3.2-11B-Vision-Instruct-128k (base) | 11B | 128k | VLM generalista cientifico | No disponible | Publico en HF |
| Llama 3.2 11B Vision Instruct (upstream) | 11B | 128k | VLM generalista | Llama 3.2 Community License | Publico en HF/Meta |
| Adaptador original de Wei Lu (`wlululu/cephalo-silk-general-lora`) | LoRA | 128k | Protein QA multimodal | No disponible | Publico en HF |

La comparativa se limita a la familia Cephalo y Llama 3.2 Vision porque no se dispone de datos de rendimiento para situar el adaptador frente a otros modelos especializados en protein QA.

## Limitaciones y advertencias

- Estado de release candidate: la model card indica que la validacion de carga e inferencia no esta completa y que los permisos de redistribucion y licencia estan pendientes de revision.
- Licencia no confirmada: no se debe usar en produccion comercial ni redistribuir hasta que el autor confirme los terminos.
- Las imagenes estructurales son renderizados, no mediciones experimentales de propiedades fisicoquimicas derivadas de la secuencia; las predicciones no deben tratarse como evidencia experimental.
- La metrica de precision de etiquetas cortas incluye cumplimiento de formato, por lo que puede sobreestimar la calidad real de las respuestas.
- Riesgo de alucinacion inherente a los VLM: el modelo puede generar respuestas plausibles pero incorrectas sobre proteinas poco representadas en el entrenamiento.
- Idiomas soportados no documentados para el adaptador; el modelo base esta optimizado principalmente para ingles.
- El adaptador depende de un modelo base concreto (`lamm-mit/Cephalo-Llama-3.2-11B-Vision-Instruct-128k`); usar otro checkpoint puede degradar el rendimiento.
- El repositorio del benchmark aparece como privado en la model card original, lo que limita la reproducibilidad externa hasta su publicacion.
- No hay datos publicos de sesgos, toxicidad ni evaluaciones de seguridad para este adaptador.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/lamm-mit/cephalo-silk-general-lora
- Modelo base: https://huggingface.co/lamm-mit/Cephalo-Llama-3.2-11B-Vision-Instruct-128k
- Adaptador original de Wei Lu: https://huggingface.co/wlululu/cephalo-silk-general-lora/tree/b613f47db19b8a8051ee53419f864d7ab456d94a
- Repositorio de benchmark (publico segun la version actual de la model card): https://github.com/lamm-mit/cephalo-silk-protein-qa
- Repositorio de benchmark referenciado en la version original (privado hasta aprobacion): https://github.com/wlululu/cephalo-silk-protein-qa
