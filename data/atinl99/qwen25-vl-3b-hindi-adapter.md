# Atinl99/qwen25-vl-3b-hindi-adapter

## Resumen

`Atinl99/qwen25-vl-3b-hindi-adapter` es un adaptador LoRA/QLoRA en formato PEFT que se carga sobre el checkpoint base `Qwen/Qwen2.5-VL-3B-Instruct`. Lo publica el usuario Atinl99 como pieza del denominado REX Tri-Model, un conjunto de tres modelos pequenos (Coder, Reasoner+Vision y Output) coordinados por un router determinista. El adaptador cubre el rol de "reasoner" y anade directivas de idioma para hindi en escritura devanagari y hinglish en escritura romanizada.

El adaptador se entreno con QLoRA (pesos base en 4 bits NF4, computo en fp16) sobre proyecciones de atencion y MLP. El propio autor advierte de que el conjunto de entrenamiento es un smoke test de 11 filas con 120 pasos, no un benchmark de calidad en hindi o hinglish. Ademas, la torre de vision no se ajusto: el adaptador es solo de texto y cualquier capacidad de imagen u OCR procede del checkpoint base.

Su relevancia es limitada pero ilustrativa: muestra el patron de adaptar un modelo vision-lenguaje pequeno (3B) con PEFT para un idioma de bajos recursos como el hindi, con un coste de almacenamiento de 0,2 GB y sin duplicar los pesos base. Es util como referencia de pipeline, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer vision-lenguaje Qwen2.5-VL-3B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-VL-3B-Instruct tiene 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento QLoRA con pesos base en 4 bits NF4 y computo fp16; el adaptador se distribuye en safetensors |
| Idiomas soportados | Hindi (devanagari), hinglish (romanizado) y ingles; otros idiomas fuera de alcance segun el autor |
| Licencia | qwen-research (etiqueta `license: other`, `license_name: qwen-research`), heredada del modelo base |
| Formato de pesos | PEFT/LoRA: `adapter_config.json` + `adapter_model.safetensors` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-VL-3B-Instruct`, un modelo vision-lenguaje de 3B parametros. El entrenamiento emplea QLoRA: los pesos base se congelan en cuantizacion 4-bit NF4 con computo en fp16, y se insertan adaptadores LoRA en las capas de proyeccion de atencion y MLP. Durante el entrenamiento se enmascaran los tokens del prompt de plantilla de chat (`labels=-100`), de modo que solo se supervisa la respuesta del asistente. Los datos de entrenamiento siguen el mismo prompt de sistema y el formato de directiva por idioma que usa el router en tiempo de ejecucion.

La configuracion registrada en la model card es la siguiente: `train_rows=11`, `eval_rows=1`, `train_examples=11`, `eval_examples=1`, 120 pasos, `epoch=60.0`, `train_loss=0.0548`, `train_runtime=588,34` s, `train_samples_per_second=1.632` y `eval_loss=6.3604`. La arquitectura declarada es `vision`, pero el autor indica explicitamente que en la version v1 el adaptador se ajusto solo con datos de instrucciones de texto y la torre de vision no se entreno. No se documenta el numero total de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de instrucciones en hindi, hinglish e ingles, condicionada al prompt de sistema y a la directiva de idioma del router.
- Hereda del modelo base las capacidades de vision (descripcion de imagenes, OCR, lectura de graficos), aunque el autor advierte de que no se ajustaron y deben validarse por separado.
- Capacidad de codigo y matematicas solo en la medida en que la aporta el checkpoint base; no se entreno especificamente para ello.
- No se documenta soporte de tool calling ni function calling en el adaptador.
- No se documenta modo de razonamiento explicito (etiquetas think) ni soporte de audio.
- Multilinguismo restringido por el propio autor a hindi, hinglish e ingles.

## Casos de uso

- Prototipado de asistentes en hindi y hinglish: el adaptador aplica una directiva de idioma consistente, de modo que un chatbot de demostracion puede mantener el registro en devanagari o en romanizacion segun la configuracion del router.
- Validacion de pipelines de PEFT/QLoRA: con 0,2 GB de adaptador y carga sobre el checkpoint base, sirve para verificar el flujo completo (descarga, carga con `PeftModel`, fusion con `merge_and_unload`) antes de invertir en entrenamientos mayores.
- Clasificacion o resumen de texto breve en hindi para pruebas internas: con 3B parametros y cuantizacion 4-bit, el coste de inferencia es bajo y permite experimentar en una sola GPU consumer.
- Base para iteracion con datos propios: el formato de adapter LoRA permite entrenar nuevos adaptadores por rol (Coder, Reasoner, Output) sin duplicar los pesos base, util en equipos que quieran montar un sistema multi-modelo con router.
- Investigacion sobre adaptacion linguistica de modelos vision-lenguaje: reproduce un entrenamiento supervisado con mascara de prompt y directivas por idioma, como linea base para comparar tecnicas de LoRA frente a fine-tuning completo.
- Evaluacion de riesgos y sesgos en modelos pequenos multilingues: el tamano reducido y la licencia de investigacion permiten analizar alucinaciones o cobertura linguistica en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento (`train_loss=0.0548`, `eval_loss=6.3604`) y advierte de que el conjunto de evaluacion es una unica fila, por lo que dichas cifras no constituyen una medida de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B ocupa aproximadamente 6-7 GB en fp16; con cuantizacion 4-bit bajaría a unos 2-3 GB, mas el overhead del adaptador (0,2 GB) y del procesador de imagenes del modelo base.
- GPU recomendadas: cualquier GPU con 8 GB o mas, como RTX 3070, RTX 4060 Ti o superiores; para procesar imagenes con el modelo base completo conviene 12-16 GB (RTX 4080, RTX 4090, A10G). Para servidores, A100 o H100 no son necesarias dado el tamano.
- Cabe en consumer GPU: si, en GPUs de 8 GB en adelante con el adaptador en fp16 sobre el base cuantizado; en 16 GB con el base en fp16.
- Opciones de despliegue: carga directa con Transformers y PEFT (ejemplo de la model card con `PeftModel.from_pretrained` y `merge_and_unload`); tambien es posible fusionar el adaptador y exportar el modelo resultante a formatos compatibles con vLLM o llama.cpp, aunque no se documenta un flujo oficial para este adaptador.
- Latencia y throughput: no disponible. El autor solo reporta `train_samples_per_second=1.632` durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atinl99/qwen25-vl-3b-hindi-adapter | Adaptador sobre 3B (base Qwen2.5-VL-3B-Instruct) | No disponible | qwen-research | PEFT/LoRA, 0 descargas, 0 likes |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | No disponible en la informacion proporcionada | qwen-research | Hugging Face, modelo base oficial |
| Qwen/Qwen2.5-3B-Instruct | 3B (solo texto) | No disponible en la informacion proporcionada | qwen-research | Hugging Face, modelo base oficial |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados comparativos de rendimiento entre estos modelos.

## Limitaciones y advertencias

- El entrenamiento es un smoke test de 11 filas y 120 pasos con datos sinteticos; no demuestra calidad en hindi ni en hinglish.
- El adaptador es solo de texto en v1: la torre de vision no se ajusto y el comportamiento en imagenes, OCR o graficos debe validarse por separado.
- El ambito linguistico se limita a hindi, hinglish e ingles; otros idiomas quedan fuera de alcance.
- No incorpora moderacion, busqueda web ni ejecucion de herramientas; el autor recomienda anadir salvaguardas y validar codigo y hechos antes de usar las salidas.
- Riesgo de alucinacion elevado por tamano reducido (3B) y ausencia de evaluacion held-out.
- La licencia qwen-research del modelo base restringe el uso comercial y la redistribucion de derivados; debe revisarse antes de cualquier despliegue productivo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes, y no hay documentacion de evaluacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atinl99/qwen25-vl-3b-hindi-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
