# JPrice04/Qwen3-VL-4B-Instruct

## Resumen

JPrice04/Qwen3-VL-4B-Instruct es un ajuste fino (fine-tuning) mediante LoRA del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, desarrollado por el usuario JPrice04. El objetivo del ajuste es especializar al modelo en una tarea concreta: distinguir entre imagenes generadas por inteligencia artificial y imagenes reales creadas por humanos. El modelo base pertenece a la familia Qwen3-VL de Alibaba, con arquitectura transformer multimodal y aproximadamente 4.000 millones de parametros.

El problema que aborda es la deteccion de desinformacion visual: en un contexto donde la generacion de imagenes sinteticas es accesible y realista, disponer de un clasificador rapido que identifique contenido fabricado resulta util para verificacion de hechos, moderacion de contenidos y educacion mediatica. El autor justifica el proyecto citando literatura sobre la influencia de las imagenes en la percepcion de veracidad.

El repositorio tiene un tamano de 0,0 GB, cero descargas y un like, lo que sugiere que los pesos del adaptador no estan publicados en el repositorio o que el modelo es de reciente creacion y escasa difusion. La model card indica que el adaptador se distribuye como un archivo comprimido (`save_Qwen3.zip`) que debe subirse manualmente, no como pesos alojados en el Hub. La licencia declarada es "cc", sin especificar variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL) con adaptador LoRA/PEFT |
| Parametros totales | ~4.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el codigo de ejemplo usa `dtype="auto"`) |
| Idiomas soportados | en (segun tags y model card) |
| Licencia | cc (variante no especificada) |
| Formato de pesos | adaptador PEFT (no se especifica safetensors ni GGUF en el repo; se menciona un ZIP) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal que procesa imagenes y texto. Sobre esa base se aplica un ajuste fino con PEFT/LoRA, segun se deduce del codigo de la model card, que carga el modelo base con `Qwen3VLForConditionalGeneration` y superpone el adaptador con `PeftModel.from_pretrained`. El adaptador se distribuye como un archivo ZIP (`save_Qwen3.zip`) y no como pesos alojados en el repositorio.

El entrenamiento se realizo con el dataset de Kaggle `birdy654/cifake-real-and-ai-generated-synthetic-images` (CIFAKE), un conjunto de imagenes reales y sinteticas etiquetadas. La model card no especifica el numero de tokens, la composicion exacta del dataset, hiperparametros de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion tecnica del ajuste mas alla de la especializacion en clasificacion binaria de imagenes.

## Capacidades

- Clasificacion de imagenes como generadas por IA o creadas por humanos, tarea principal del ajuste.
- Generacion de texto y razonamiento multimodal heredados del modelo base Qwen3-VL-4B-Instruct.
- Procesamiento de imagenes junto con instrucciones textuales (prompting visual).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no confirmado para este ajuste.
- Capacidades multilingues: la model card solo declara ingles.
- Capacidades especiales: no se documentan modos de pensamiento, vision adicional ni audio para este ajuste.

## Casos de uso

- Verificacion de hechos visuales: el modelo puede clasificar imagenes recibidas en un flujo de fact-checking para priorizar la revision humana de las que se detecten como sinteticas.
- Moderacion de contenidos en redes sociales: integrado en un pipeline que reciba imagenes subidas por usuarios, el modelo puede marcar contenido potencialmente generado por IA para revision.
- Educacion mediatica: uso en herramientas didacticas que muestren al usuario por que una imagen es probablemente sintetica, aprovechando la capacidad multimodal del modelo base.
- Analisis forense preliminar: como primer filtro en investigaciones periodisticas, clasificando lotes de imagenes antes de un analisis forense mas profundo.
- Deteccion de propaganda: el modelo puede apoyar la revision de imagenes asociadas a campanas de desinformacion, tal como plantea la model card.
- Investigacion academica sobre deteccion de imagenes sinteticas: el adaptador sirve como linea base reproducible sobre el dataset CIFAKE para comparar con otros clasificadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~4.000 millones de parametros en precision de 16 bits se requiere del orden de 8-10 GB, y menos con cuantizacion de 8 o 4 bits (estimacion general, no confirmada por el autor).
- GPU recomendadas: no especificadas en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable en GPUs con 12-16 GB o mas para el modelo base, pero no confirmado para este ajuste.
- Opciones de despliegue: el codigo de ejemplo usa `transformers` con `Qwen3VLForConditionalGeneration`, `AutoProcessor` y `peft`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JPrice04/Qwen3-VL-4B-Instruct | ~4.000 M (base) | no disponible | Deteccion de imagenes IA | cc | Adaptador en ZIP, repo de 0,0 GB |
| Qwen/Qwen3-VL-4B-Instruct | ~4.000 M | no disponible | Multimodal general | no disponible | Modelo base en Hugging Face |
| Clasificadores CIFAKE (CNN) | variable | no aplica | Deteccion de imagenes IA | variable | Repositorios academicos |

La comparativa se limita al modelo base y a clasificadores genericos del dataset CIFAKE; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El adaptador se distribuye como archivo ZIP y no como pesos en el repositorio, lo que complica su uso directo y su reproducibilidad.
- La licencia "cc" no especifica la variante (BY, BY-SA, BY-NC, etc.), lo que genera incertidumbre sobre el uso comercial.
- El modelo esta especializado en el dataset CIFAKE; su generalizacion a generadores de imagen mas recientes o a dominios distintos no esta validada.
- Riesgo de falsos positivos y falsos negativos en la clasificacion, sin metricas publicadas que permitan cuantificarlo.
- Solo se declara soporte de ingles, lo que limita su uso en castellano.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a imagenes adversarias.
- El repositorio tiene cero descargas y un like, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- La fecha de creacion indicada (2026) y el tamano de 0,0 GB sugieren posibles inconsistencias en los metadatos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JPrice04/Qwen3-VL-4B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset CIFAKE en Kaggle: https://www.kaggle.com/datasets/birdy654/cifake-real-and-ai-generated-synthetic-images
- Notebook "AI Images 2.0": https://colab.research.google.com/drive/1ZFbN_o0_rnNZsQR1MOxQGXlFOz_S14Nv?usp=sharing
- Notebook "AI Images -- Trained Model": https://colab.research.google.com/drive/1Zyi2mDtNnh--2Vk-cqGfa7tSWREshKCU?usp=sharing
- Estudio sobre desinformacion con imagenes sinteticas: https://doi.org/10.37016/mr-2020-189
- Estudio sobre influencia de imagenes en la percepcion de verdad: https://doi.org/10.1016/j.copsyc.2023.101778
