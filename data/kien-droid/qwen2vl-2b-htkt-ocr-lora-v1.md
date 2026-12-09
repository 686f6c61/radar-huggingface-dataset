# kien-droid/qwen2vl-2b-htkt-ocr-lora-v1

## Resumen

El modelo `kien-droid/qwen2vl-2b-htkt-ocr-lora-v1` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario kien-droid, entrenado sobre el modelo base `unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit`. Se trata, por tanto, de un fine-tuning ligero (SFT) orientado a tareas de OCR (reconocimiento óptico de caracteres) sobre la arquitectura multimodal Qwen2-VL en su variante de 2.000 millones de parámetros. El adaptador se distribuye en formato PEFT/safetensors y ocupa aproximadamente 0,2 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo.

El modelo base Qwen2-VL-2B-Instruct es un transformer multimodal desarrollado por el equipo Qwen de Alibaba, capaz de procesar imágenes y texto, y diseñado para tareas de comprensión visual, incluyendo lectura de documentos. Este adaptador concreto busca especializar esa capacidad hacia la extracción de texto en imágenes, presumiblemente en el contexto del proyecto "htkt" (cuyo significado no se especifica en la información disponible).

La relevancia del modelo es limitada y muy específica: al tratarse de un adaptador LoRA con cero descargas y cero "likes" en el momento de la consulta, y con una model card prácticamente vacía (plantilla sin rellenar), debe considerarse un artefacto experimental o de nicho. Su interés principal radica en servir como ejemplo de fine-tuning de OCR sobre Qwen2-VL con Unsloth, más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen2-VL (adaptador de bajo rango) |
| Parametros totales | Modelo base: 2B (aproximado, segun nombre del modelo); adaptador LoRA: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2-VL-2B-Instruct soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | Modelo base en bnb-4bit (4 bits, segun el nombre del modelo base); cuantizaciones adicionales del adaptador: no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,2 GB |
| Libreria | peft (framework PEFT 0.22.0) |
| Modelo base | unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la del modelo base Qwen2-VL-2B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, y que en este caso se ha cargado en cuantizacion de 4 bits mediante bitsandbytes (bnb-4bit) a traves de Unsloth. El adaptador LoRA introduce matrices de bajo rango en determinadas capas del modelo base para ajustar su comportamiento sin modificar los pesos originales.

En cuanto al entrenamiento, la informacion disponible es minima: la model card solo indica que se trata de un SFT (supervised fine-tuning) realizado con las librerias transformers, trl y unsloth. No se especifican el dataset de entrenamiento, el numero de tokens, la composicion de los datos, hiperparametros, ni si hubo etapas de RLHF o DPO. El nombre del repositorio sugiere una especializacion en OCR ("ocr") y una posible vinculacion con un proyecto denominado "htkt", pero no hay documentacion que lo confirme. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto condicionada por imagen: al heredar la arquitectura de Qwen2-VL, el adaptador puede procesar entradas multimodales (imagen + texto) y generar texto, presumiblemente orientado a la transcripcion de contenido textual presente en imagenes.
- OCR especializado (presunto): el nombre del repositorio indica un fine-tuning para reconocimiento optico de caracteres, aunque no se documenta el alcance exacto (idiomas, tipos de documento, formato de salida).
- Conversacion multi-turno: el modelo base es de tipo "Instruct" y "conversational", por lo que se espera soporte de dialogos, si bien el adaptador no documenta este extremo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): vision heredada del modelo base; el resto no disponible.

## Casos de uso

- Digitalizacion de documentos escaneados: el adaptador podria emplearse para extraer texto de facturas, recibos o formularios en imagen, aprovechando la especializacion OCR del fine-tuning y la capacidad visual del modelo base Qwen2-VL-2B.
- Procesamiento de capturas de pantalla: en pipelines de automatizacion, podria transcribir texto de capturas de interfaz para tareas de testing o accesibilidad, aunque requeriria validacion previa por la falta de documentacion.
- Extraccion de texto en aplicaciones moviles o edge: con 2B parametros y cuantizacion de 4 bits, el modelo base es relativamente ligero y podria desplegarse en entornos con recursos limitados, con el adaptador aplicado encima.
- Preprocesado en pipelines de RAG sobre documentos: convertir imagenes de paginas en texto para alimentar un indice vectorial, combinando el OCR con el modelo de lenguaje subyacente.
- Investigacion sobre fine-tuning eficiente: servir como referencia metodologica para reproducir un SFT de OCR con Unsloth y PEFT sobre Qwen2-VL, dado que el adaptador es pequeno (0,2 GB) y el flujo esta documentado en las etiquetas (unsloth, trl, peft).
- Prototipado rapido de lectura de tickets o etiquetas: en entornos de desarrollo, aplicar el adaptador sobre el modelo base para evaluar la calidad de transcripcion antes de invertir en un modelo mayor o en un servicio comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada ni metricas de OCR (precision, recall, CER, WER) ni resultados en conjuntos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en cuantizacion de 4 bits (bnb-4bit) requiere del orden de 2 a 4 GB de VRAM, a lo que se suma el pequeno adaptador LoRA (0,2 GB). La cifra exacta depende del backend y de la longitud de contexto.
- GPU recomendadas: tarjetas consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) deberian ser suficientes para el modelo base cuantizado; en entornos profesionales, A100 o H100 ofrecen margen amplio para lotes mayores.
- Cabe en GPU consumer: si, previsiblemente en modelos con 8 GB o mas de VRAM, dado el tamano de 2B en 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI para servir el modelo base (la compatibilidad con adaptadores LoRA depende de la version); llama.cpp/Ollama solo si existe una conversion GGUF del modelo base, no documentada aqui.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kien-droid/qwen2vl-2b-htkt-ocr-lora-v1 | 2B (base) + LoRA | no disponible | Adaptador LoRA sobre Qwen2-VL | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2-VL-2B-Instruct | 2B | no disponible en esta ficha | Modelo multimodal completo | no disponible en esta ficha | Hugging Face (oficial) |
| Otros adaptadores OCR sobre Qwen2-VL | 2B (base) | no disponible | LoRA | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. La comparacion con alternativas como PaddleOCR o Tesseract no es directa, ya que estos son sistemas OCR dedicados y no modelos de lenguaje multimodales con adaptador.

## Limitaciones y advertencias

- Model card practicamente vacia: la mayoria de secciones contienen la plantilla sin rellenar ("More Information Needed"), lo que impide conocer el dataset, los hiperparametros y el alcance real del fine-tuning.
- Licencia no especificada: no se indica la licencia del adaptador, lo que impide determinar si su uso comercial es posible; ademas, la licencia del modelo base Qwen2-VL debe respetarse por separado.
- Sin validacion publica: cero descargas y cero "likes" en el momento de la consulta, sin benchmarks ni evaluacion documentada; el rendimiento real en OCR es desconocido.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir texto plausible pero incorrecto al transcribir imagenes, especialmente en documentos con baja calidad, tablas o caligrafia.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos de idioma, tipografia o dominio.
- Idiomas no confirmados: se desconoce si el adaptador cubre espanol, ingles u otros idiomas; el nombre "htkt" sugiere un contexto especifico no aclarado.
- Dependencia del modelo base: requiere cargar `unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit` con la version de PEFT indicada (0.22.0), lo que puede generar problemas de compatibilidad con otras versiones.
- No apto para produccion sin evaluacion previa: dado el estado experimental del artefacto, cualquier despliegue deberia ir precedido de una validacion exhaustiva sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kien-droid/qwen2vl-2b-htkt-ocr-lora-v1
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Paper de referencia citado en las etiquetas (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
