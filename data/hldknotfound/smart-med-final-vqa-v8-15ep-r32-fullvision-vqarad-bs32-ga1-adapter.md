# HLDKNotFound/smart-med-final-vqa-v8-15ep-r32-fullvision-vqarad-bs32-ga1-adapter

## Resumen

SMART-Med final vqa v8 (15ep, r32, fullvision, vqarad, bs32, ga1) es un adaptador LoRA de rango 32 sobre el modelo multimodal `HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-v2`, orientado a respuesta visual a preguntas (VQA) en el dominio medico y afinado sobre la configuracion VQA-RAD del dataset `HLDKNotFound/llada-medv-vqa`. Lo publica el usuario HLDKNotFound en Hugging Face bajo la libreria PEFT, con pesos en formato safetensors y un repositorio de 45,6 GB.

El objetivo declarado es el ajuste supervisado de un modelo de vision-lenguaje de 4.000 millones de parametros (la arquitectura subyacente es Qwen3-VL) sobre radiografias y preguntas clinicas de VQA-RAD, con el tower de vision completamente entrenable en FP32 y el resto de parametros mediante LoRA. Segun la propia model card, el repositorio esta reservado para la ejecucion de entrenamiento y **no se han subido pesos entrenados ni resultados de evaluacion**, por lo que hoy deve considerarse un contenedor de configuracion y checkpoints en progreso mas que un modelo listo para produccion.

Su relevancia es acotada pero clara: documenta una receta reproducible de fine-tuning multimodal medico sobre hardware Blackwell (RTX PRO 6000) con presupuesto de imagen de 512 x 512 y secuencia maxima de 1.024 tokens, y advierte de un detalle tecnico importante: el adaptador PEFT por si solo no carga el tower de vision entrenado, que se distribuye aparte como `vision_tower.pt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL, base de 4B); adaptador LoRA r=32 sobre tower de vision completo entrenable |
| Parametros totales | 4.000 millones (modelo base); no disponible el numero exacto de parametros del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (secuencia maxima configurada en el entrenamiento); el nombre del modelo base sugiere hasta 64K, no confirmado para esta ejecucion |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) y `vision_tower.pt` (tower de vision); repo de 45,6 GB |
| Dataset de afinado | HLDKNotFound/llada-medv-vqa, configuracion VQA-RAD, revision `770e12afac3b47b2318b8c96e9272a28d8b67771` |
| Libreria | PEFT |
| Presupuesto de imagen | hasta 512 x 512 |

## Arquitectura y entrenamiento

El modelo sigue el esquema de un VLM Qwen3-VL de 4B con dos componentes diferenciados en el ajuste: un tower de vision completamente entrenable en FP32 con learning rate `5e-7`, y el resto de parametros ajustados mediante LoRA de rango 32 con learning rate `5e-5`. El entrenamiento planificado usa el split de entrenamiento completo durante 15 epocas, batch size 32 por dispositivo, acumulacion de gradientes 1 (batch efectivo 32) sobre una sola GPU, schedule coseno con 5% de warmup y autocast BF16.

La configuracion apunta a NVIDIA RTX PRO 6000 Blackwell en Molab, aunque la model card indica explicitamente que no se ha verificado el ajuste en memoria ni el throughput. No se documentan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. El script publica checkpoints completos en `checkpoint/` y los mejores pesos seleccionados en `adapter/`, incluyendo tanto el adaptador LoRA como `vision_tower.pt`. La seleccion de la mejor epoca se hace por exact match normalizado agregado sobre el split de test del benchmark, lo que el autor aclara que es una puntuacion de seleccion y no una estimacion independiente en held-out.

## Capacidades

- Respuesta visual a preguntas (VQA) en dominio medico sobre imagenes de imagenologia, con preguntas de tipo cerrado (si/no) y abierto segun el formato VQA-RAD.
- Procesamiento de imagen con presupuesto de hasta 512 x 512 pixeles.
- Generacion de texto condicionada a imagen y pregunta, con secuencia de hasta 1.024 tokens.
- Ajuste fino adicional del tower de vision (capacidad del pipeline de entrenamiento, no del artefacto publicado).
- No se documentan capacidades de tool calling, function calling, modo thinking, audio, razonamiento multi-paso ni uso como agente.
- No se documenta soporte multilingue; los idiomas figuran como no disponibles.

## Casos de uso

- Evaluacion academica de VQA-RAD: uso directo del adaptador junto con `vision_tower.pt` para reproducir o comparar el exact match normalizado sobre el split de test, replicando la metricas del script de entrenamiento.
- Investigacion de fine-tuning multimodal medico: la receta (LoRA r=32 + tower completo en FP32, LR diferenciados 5e-7 y 5e-5, 15 epocas, batch 32) sirve como linea base reproducible para experimentos en radiologia y otras modalidades.
- Prototipado de sistemas de triaje radiológico: integrando el checkpoint en un pipeline interno para priorizar hallazgos en radiografias antes de revision humana, siempre con supervision de un especialista.
- Asistentes de formacion medica: demostraciones interactivas donde el modelo responde preguntas sobre radiografias de referencia en un contexto controlado y con fines docentes.
- Validacion de pipelines de carga PEFT con imagen: util como caso de prueba para verificar que un entorno de despliegue carga correctamente adaptador LoRA y tower de vision separado.
- Generacion de datasets sinteticos de preguntas y respuestas sobre imagenes medicas: usar el adaptador para proponer respuestas candidatas en un proceso de anotacion asistida, con revision posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no hay pesos entrenados ni resultados de evaluacion subidos, y describe unicamente la metrica de seleccion (exact match normalizado agregado sobre el split de test de VQA-RAD) sin reportar valor concreto.

## Requisitos de hardware

- Modelo base de 4.000 millones de parametros; el adaptador LoRA r=32 anade una fraccion pequena de parametros, pero el tower de vision completo en FP32 y el propio repo de 45,6 GB implican requisitos de almacenamiento elevados.
- El entrenamiento se planifico para una NVIDIA RTX PRO 6000 Blackwell en Molab; ajuste en memoria y throughput no verificados.
- VRAM de inferencia estimada: no disponible en la informacion proporcionada. Como referencia general para un VLM de 4B en BF16 se situa en torno a 8-10 GB, pero no hay cifra confirmada por el autor.
- GPU recomendadas: no disponibles. Por tamano, seria viable en GPUs consumer con 16-24 GB (RTX 4090, RTX 5080/5090) y en A100/H100, siempre que se confirme experimentalmente el pipeline.
- Opciones de despliegue: la libreria PEFT permite cargar el adaptador sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga requiere incluir `vision_tower.pt`, no solo el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMART-Med VQA-RAD (este) | 4B (base) + LoRA r=32 | 1.024 tokens | VLM medico, VQA-RAD | no disponible | Adaptador PEFT; sin pesos entrenados publicados |
| HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-v2 | 4B | 64K segun nombre, no confirmado | VLM medico | no disponible | Modelo base referenciado; disponibilidad no verificada |
| Qwen3-VL 4B (oficial) | 4B | no disponible | VLM generalista | no disponible | Referencia arquitectonica, no comparada numericamente |
| LLaVA-Med | no disponible | no disponible | VLM medico general | no disponible | Referencia de la linea LLaVA-Med citada en el nombre del modelo base |

Las comparaciones son estructurales: no existen datos de rendimiento publicados de este adaptador, por lo que no es posible establecer un ranking frente a los modelos citados.

## Limitaciones y advertencias

- No hay pesos entrenados ni resultados de evaluacion subidos: la model card indica explicitamente que el repositorio esta reservado para la ejecucion de entrenamiento.
- Cargar el adaptador PEFT por si solo no incorpora el tower de vision entrenado; es obligatorio cargar tambien `vision_tower.pt`.
- El score de seleccion de la mejor epoca se calcula sobre el split de test de VQA-RAD y no constituye una estimacion independiente en held-out; riesgo de fuga de seleccion.
- Licencia no disponible: no se puede asumir uso comercial sin confirmacion del autor.
- Idiomas no disponibles y contexto de entrenamiento limitado a 1.024 tokens, lo que restringe dialogos largos o historiales clinicos extensos.
- Uso clinico: el modelo procede de un dataset de VQA acotado (VQA-RAD) y no esta validado para diagnostico; cualquier salida debe ser revisada por personal sanitario cualificado.
- Riesgo de alucinacion en respuestas medicas no cuantificado, al no existir benchmarks publicados.
- Sesgos conocidos: no documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HLDKNotFound/smart-med-final-vqa-v8-15ep-r32-fullvision-vqarad-bs32-ga1-adapter
- Modelo base: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-v2
- Dataset de afinado: https://huggingface.co/datasets/HLDKNotFound/llada-medv-vqa
- Script de entrenamiento citado: `Khanh/final/finetune_molab/finetune_eval_vqarad_molab.py` (no disponible como URL publica en la informacion proporcionada)
- Revision de datos fijada: `770e12afac3b47b2318b8c96e9272a28d8b67771` (no disponible como URL directa)
