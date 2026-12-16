# KaliNangia/farmland-blip-lora

## Resumen

Farmland Stress VLM es un conjunto de adaptadores LoRA (PEFT) entrenados sobre el modelo base Salesforce BLIP (`Salesforce/blip-vqa-base`) para tareas de respuesta visual a preguntas (VQA) sobre imagenes aereas de terrenos agricolas. Lo desarrolla el usuario KaliNangia y se publica en Hugging Face bajo licencia Apache 2.0, con un tamano de repositorio de aproximadamente 0,1 GB, lo que refleja que solo se distribuyen los pesos de los adaptadores y no el modelo completo.

El modelo aborda la deteccion y descripcion de estres en cultivos a partir de imagenes de teledeteccion, usando el dataset Agriculture-Vision de shi-labs. La relevancia actual radica en su enfoque de ajuste eficiente en parametros: en lugar de reentrenar un VLM completo, se aplican adaptadores LoRA de bajo rango sobre los modulos de atencion, reduciendo drasticamente los requisitos de computo y almacenamiento.

Es un proyecto experimental con cero descargas y cero likes en el momento de la consulta, y los resultados reportados en la model card muestran una puntuacion descriptiva del 2,19 % en todos los experimentos, lo que sugiere que el ajuste no ha convergido a un rendimiento utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BLIP (vision-language transformer) con adaptadores LoRA sobre modulos de atencion |
| Parametros totales | No disponible (solo se distribuyen adaptadores LoRA; el modelo base es `Salesforce/blip-vqa-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `Salesforce/blip-vqa-base`, un modelo vision-language basado en transformer con un codificador visual y un decodificador de texto para VQA. Sobre el se aplican adaptadores LoRA (Low-Rank Adaptation) mediante la libreria PEFT, dirigidos a los modulos `query`, `key` y `value` de la atencion. El entrenamiento se realiza sobre el dataset `shi-labs/Agriculture-Vision`, compuesto por imagenes aereas de campos agricolas con anotaciones de estres en cultivos.

La model card documenta un estudio de ablacion con 14 configuraciones que varian el rango LoRA (r = 8 y 16), el parametro alpha (8, 16 y 32), la tasa de aprendizaje (1e-5, 5e-5 y 1e-4), el dropout (0,0, 0,05 y 0,1) y los modulos objetivo (query, query+value, query+key+value). Las perdidas de entrenamiento oscilan entre 6,95 y 9,20, y las de validacion entre 6,35 y 8,96. No se menciona el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes aereas de terrenos agricolas.
- Deteccion y descripcion de estres en cultivos a partir de teledeteccion.
- Generacion de texto descriptivo condicionado a la imagen de entrada.
- Ajuste eficiente en parametros mediante adaptadores LoRA acoplables al modelo base BLIP.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Soporte multilingue no disponible.

## Casos de uso

- Monitorizacion agricola por satelite: el modelo puede recibir imagenes aereas de parcelas y generar descripciones sobre posibles zonas de estres, integrándose en pipelines de teledeteccion para priorizar inspecciones de campo.
- Analisis de salud de cultivos en cuadernos de campo digitales: se usaria como componente VQA para responder preguntas concretas sobre el estado de una parcela a partir de una imagen capturada por dron.
- Investigacion academica en vision-language aplicada a agricultura: sirve como punto de partida reproducible para experimentar con adaptadores LoRA sobre BLIP en datasets de teledeteccion.
- Prototipado rapido de asistentes agricolas: al requerir solo los adaptadores (0,1 GB), permite desplegar variantes del modelo base en entornos con recursos limitados para pruebas de concepto.
- Etiquetado asistido de datasets agricolas: el modelo puede generar descripciones preliminares de imagenes que luego se revisan manualmente para acelerar la anotacion.
- Evaluacion comparativa de configuraciones LoRA: el estudio de ablacion documentado permite reutilizar las hiperparametros como referencia en otros proyectos de ajuste eficiente de VLMs.

## Benchmarks y rendimiento

La model card reporta una puntuacion descriptiva del 2,19 % en todas las configuraciones del estudio de ablacion, junto con las perdidas de entrenamiento y validacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Experimento | r | alpha | LR | Dropout | Modulos | Train loss | Val loss | Descriptive score |
|---|---|---|---|---|---|---|---|---|
| exp1_r8 | 8 | 16 | 1e-4 | 0,05 | query+value | 7,4483 | 6,8288 | 2,19 % |
| exp1_r16 | 16 | 16 | 1e-4 | 0,05 | query+value | 7,4476 | 6,8467 | 2,19 % |
| exp2_alpha32 | 8 | 32 | 1e-4 | 0,05 | query+value | 6,9523 | 6,3497 | 2,19 % |
| exp5_target_qkv | 8 | 16 | 1e-4 | 0,05 | query+key+value | 7,4060 | 6,7154 | 2,19 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar `Salesforce/blip-vqa-base` con adaptadores LoRA de 0,1 GB, el requisito vendra determinado por el modelo base (tipicamente en el rango de 2-4 GB en precision fp16, estimacion no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano del modelo base BLIP, es probable que quepa en GPUs de consumo, pero no se aporta dato verificado.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KaliNangia/farmland-blip-lora | No disponible (adaptadores LoRA sobre BLIP VQA base) | No disponible | Descriptive score 2,19 % | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La puntuacion descriptiva del 2,19 % en todas las configuraciones indica que el ajuste no ha convergido a un rendimiento utilizable en produccion.
- Las perdidas de entrenamiento y validacion son elevadas (superiores a 6 en todos los casos), lo que sugiere un aprendizaje limitado.
- No se documentan sesgos conocidos, pero al entrenarse sobre un dataset especifico de imagenes aereas agricolas, el modelo puede generalizar mal fuera de ese dominio.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos VQA de este tipo pueden generar descripciones plausibles pero incorrectas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base BLIP tiene sus propias condiciones que deben verificarse antes de produccion.
- No se especifican idiomas soportados ni limitaciones de contexto.
- El proyecto tiene cero descargas y cero likes, sin evidencia de validacion por la comunidad.
- No se aportan datos de cuantizacion ni de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/KaliNangia/farmland-blip-lora
- Modelo base: https://huggingface.co/Salesforce/blip-vqa-base
- Dataset: https://huggingface.co/datasets/shi-labs/Agriculture-Vision
