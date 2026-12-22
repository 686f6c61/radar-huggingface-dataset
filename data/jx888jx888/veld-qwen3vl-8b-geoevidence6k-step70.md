# jx888jx888/VELD-Qwen3VL-8B-GeoEvidence6K-step70

## Resumen

VELD-Qwen3VL-8B-GeoEvidence6K-step70 es un checkpoint intermedio (paso 70 de 210) de un ajuste fino supervisado del modelo Qwen3-VL-8B-Instruct de Alibaba, orientado a teledeteccion (remote sensing) y entrenado sobre el conjunto GeoEvidence-6K. Lo publica el usuario jx888jx888 dentro de la ejecucion `veld_exp1`, realizada con 16 GPU H20 (2x8, world_size=16) y guardada en formato BF16 fusionado (merged FSDP).

El modelo hereda la arquitectura multimodal Qwen3-VL de 8.767 millones de parametros (8,77 B) y una ventana de contexto propia de la familia Qwen3-VL, pero el ajuste se centra en tareas de interpretacion de imagenes de satelite y evidencias geoespaciales. Su interes practico es limitado pero concreto: sirve como referencia reproducible de un pipeline de fine-tuning multimodal para teledeteccion, con enlaces a las ejecuciones de entrenamiento y evaluacion en SwanLab y una puntuacion de evaluacion directa de 70 pasos.

Es un artefacto de investigacion con muy poca traccion (15 descargas, 0 likes) y sin model card extendida; la informacion disponible se limita a los metadatos del Hub y a los datos de la ejecucion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje) |
| Parametros totales | 8.767.123.696 (8,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; compatibles con cuantizacion posterior via llama.cpp/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 750 tensores, BF16 fusionado) |
| Tamano del repositorio | 17,5 GB |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Checkpoint | global_step_70 de 210 (ejecucion `veld_exp1`) |
| Hardware de entrenamiento | 16x H20 (2x8, world_size=16) |
| Dataset de ajuste | GeoEvidence-6K |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal de la familia Qwen3-VL que procesa imagenes y texto en un unico espacio de tokens. Sobre esa base se aplica un ajuste fino supervisado (SFT) con el conjunto GeoEvidence-6K, orientado a teledeteccion y razonamiento sobre evidencias geoespaciales. El entrenamiento se ejecuto en 16 GPU H20 con paralelismo FSDP (world_size=16), con `save_freq=1` y un total de 210 pasos; este repositorio corresponde al paso 70.

Los pesos se publican fusionados en BF16 (`model.safetensors`, 750 tensores, 8.767.123.696 parametros), verificados como finitos frente al checkpoint fijado de Qwen3-VL-8B-Instruct. El codigo de entrenamiento procede del repositorio `veydon/rs-opsd-code`, rama `momo`, commit `09ed9eb30e5fc85d3ab7505f04203f83006bd41b`. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; el nombre "GeoEvidence-6K" sugiere un conjunto de aproximadamente 6.000 muestras, pero no se confirma en la model card.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes (heredadas de Qwen3-VL-8B-Instruct).
- Interpretacion de imagenes de teledeteccion y satelite, orientada por el ajuste con GeoEvidence-6K.
- Razonamiento sobre evidencias geoespaciales (localizacion, comparacion y descripcion de elementos en imagenes aereas).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada (depende de la base Qwen3-VL-8B-Instruct).
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking y otras capacidades especiales: no confirmadas en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes de satelite para deteccion y descripcion de cambios en el terreno: el modelo puede recibir pares de imagenes y generar descripciones textuales de diferencias, aprovechando el ajuste sobre GeoEvidence-6K.
- Anotacion asistida de datasets geoespaciales: generar descripciones y etiquetas preliminares para imagenes aereas que luego revisa un anotador humano, reduciendo el coste de etiquetado.
- Preguntas y respuestas sobre imagenes de teledeteccion: construir un asistente que responda consultas en lenguaje natural sobre una imagen (por ejemplo, presencia de infraestructura, vegetacion o agua) en un pipeline de analisis geoespacial.
- Clasificacion y verificacion de evidencias visuales en tareas de monitorizacion: usar el modelo como componente de un sistema que contrasta una afirmacion textual con la evidencia visual de una imagen de satelite.
- Prototipado de pipelines de vision-lenguaje para teledeteccion: servir de checkpoint de referencia para comparar estrategias de ajuste (SFT frente a RLHF/DPO) en el mismo dataset GeoEvidence-6K.
- Investigacion academica en modelos multimodales para ciencias de la Tierra: reproducir la ejecucion `veld_exp1` y analizar la evolucion del rendimiento entre el paso 70 y el paso 210.
- Generacion de informes descriptivos a partir de imagenes aereas: producir borradores de texto tecnico sobre escenas geograficas que despues se editan en un flujo de trabajo de documentacion.

## Benchmarks y rendimiento

La model card incluye una linea de evaluacion directa (`scores.csv`) con el paso 70 y tres valores numericos: 51,25; 60,79; 28,97; y 47,00. No se especifica a que metrica corresponde cada valor ni contra que modelos se compara, por lo que no se puede construir una tabla de benchmarks fiable.

| Metrica | Valor | Notas |
|---|---|---|
| Evaluacion directa (paso 70) | 51,25 / 60,79 / 28,97 / 47,00 | Metricas sin nombre en la informacion disponible; enlace a SwanLab |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,5 GB de pesos mas overhead de activaciones y cache KV; en la practica, 20-24 GB de VRAM para una ventana de contexto moderada.
- Cuantizacion a 8 bits (INT8/FP8): alrededor de 9-10 GB de VRAM; a 4 bits (GGUF Q4): aproximadamente 5-6 GB, lo que permite ejecucion en GPU de consumo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16; RTX 4090 (24 GB) es suficiente en BF16 con contexto moderado; RTX 3090 (24 GB) tambien es viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 Ti.
- Opciones de despliegue: vLLM y TGI para servido en produccion (soporte multimodal de Qwen3-VL), llama.cpp/Ollama para cuantizacion GGUF en local, y transformers como referencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELD-Qwen3VL-8B-GeoEvidence6K-step70 | 8,77 B | no disponible | Teledeteccion / GeoEvidence-6K (SFT) | Apache 2.0 | Hugging Face (15 descargas) |
| Qwen/Qwen3-VL-8B-Instruct | 8,77 B | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face (modelo base) |
| Qwen2.5-VL-7B-Instruct | 7 B aprox. | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| LLaVA-OneVision-7B | 7 B aprox. | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de rendimiento comparativos en la informacion proporcionada. El valor diferencial de VELD frente a Qwen3-VL-8B-Instruct es el ajuste especifico sobre GeoEvidence-6K para teledeteccion.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 70 de 210): no representa el modelo final de la ejecucion `veld_exp1` y su rendimiento puede ser inferior al del paso 210.
- La model card no documenta sesgos conocidos, composicion del dataset ni procedencia de las imagenes de GeoEvidence-6K; el riesgo de sesgo geografico o de dominio es desconocido.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de vision-lenguaje, puede generar descripciones plausibles pero incorrectas sobre imagenes.
- No se confirman capacidades de tool calling, agentes ni multilingues en este checkpoint concreto; deben validarse antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-VL-8B-Instruct y del dataset GeoEvidence-6K, cuya licencia no se detalla.
- El repositorio tiene muy poca traccion (15 descargas, 0 likes) y no hay evaluacion independiente publicada; no se recomienda su uso en produccion sin una evaluacion propia.
- No se dispone de informacion sobre la longitud de contexto efectiva tras el ajuste ni sobre el soporte de resoluciones de imagen altas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jx888jx888/VELD-Qwen3VL-8B-GeoEvidence6K-step70
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Evaluacion SwanLab: https://swanlab.cn/@Veydon/VELD/runs/ysppasu6
- Entrenamiento SwanLab: https://swanlab.cn/@Veydon/VELD/runs/f48bb9e9f53e747f
- Repositorio de codigo: https://github.com/veydon/rs-opsd-code (rama `momo`, commit `09ed9eb30e5fc85d3ab7505f04203f83006bd41b`)
