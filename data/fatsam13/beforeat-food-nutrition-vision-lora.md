# fatsam13/beforeat-food-nutrition-vision-lora

## Resumen
Beforeat Food Nutrition Vision LoRA es un adaptador LoRA (PEFT) desarrollado por el usuario fatsam13 para el modelo base Qwen/Qwen3-VL-4B-Instruct, especializado en reconocimiento de alimentos y bebidas a partir de imagenes y en la estimacion de porciones en gramos. Su funcion es convertir una foto de comida en un objeto JSON estructurado con hasta tres candidatos de plato ordenados por confianza, el metodo de coccion y una lista de ingredientes con nombres normalizados compatibles con USDA FoodData Central y gramos estimados.

La version 8 del adaptador anade reconocimiento consistente en cuatro configuraciones regionales (en, zh-TW, zh-HK y zh-CN) de vino, cerveza, cocteles y bebidas en vaso transparente, contrastando vasos llenos frente a vasos estrictamente vacios, y mejora la calibracion de porciones medidas en laboratorio. La arquitectura subyacente es la de Qwen3-VL-4B-Instruct (modelo multimodal de vision y lenguaje), sobre la que se aplican 504 tensores de las capas de lenguaje con rango 16 y alpha 32, es decir, el adaptador es compatible como sustituto directo de las versiones v6 y v7.

Es relevante porque demuestra un patron de uso muy concreto de los adaptadores LoRA sobre modelos VLM pequenos: especializacion estrecha (comida y nutricion), salida JSON estricta, rechazo explicito de imagenes sin comida, multilingue con pureza de escritura y despliegue tanto en PyTorch como en llama.cpp mediante GGUF. El adaptador no calcula nutrientes directamente, sino que produce la entrada para una capa posterior de consulta a USDA FoodData Central.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (Qwen/Qwen3-VL-4B-Instruct); rango 16, alpha 32, 504 tensores de capas de lenguaje |
| Parametros totales | No disponible para el adaptador de forma desglosada; el adaptador F16 en GGUF ocupa 66.095.328 bytes (63,03 MiB). El modelo base tiene 4B parametros segun su nombre |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador distribuido en F16 GGUF (v1 a v8); el modelo base admite cuantizaciones de llama.cpp, pero no se documentan en la ficha |
| Idiomas soportados | Ingles, chino tradicional de Taiwan (zh-TW), chino tradicional de Hong Kong (zh-HK) y chino simplificado (zh-CN) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT: adapter_model.safetensors + adapter_config.json) y GGUF (adaptador F16 para llama.cpp) |

## Arquitectura y entrenamiento
El repositorio contiene un unico adaptador LoRA entrenado sobre Qwen/Qwen3-VL-4B-Instruct, un modelo de lenguaje y vision de 4.000 millones de parametros. El adaptador afecta a 504 tensores de las capas de lenguaje con rango 16 y alpha 32, y es compatible al 100% con las versiones v6 y v7, sin cambios en los prompts de la aplicacion ni en el decodificador Swift. Los pesos se publican en dos formatos: safetensors para PEFT y un GGUF F16 de 63,03 MiB para llama.cpp. Solo se carga un adaptador en tiempo de ejecucion.

El entrenamiento de la version 8 se centra en dos frentes. Primero, el reconocimiento de bebidas en vaso transparente, con 2.484 filas de cuatro locales procedentes de mlnomad/imnet1k_red_wine, jensenfacts/full_glass_wine y vasos llenos de COCO verificados por un VLM, contrastadas con 232 negativos de vasos de vino estrictamente vacios y 1.200 negativos de menaje y utensilios. Segundo, la calibracion de porciones con datos de Nutrition5k pesados en laboratorio y evaluaciones multivista con indicacion de escala. No se informa del numero total de tokens de entrenamiento ni de si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto multimodal a partir de imagenes (pipeline image-text-to-text).
- Reconocimiento de platos y bebidas con salida de los tres mejores candidatos ordenados por confianza y con confianzas enteras que suman 100.
- Rechazo explicito de imagenes sin comida: devuelve `{"is_food": false, "candidates": [], "cooking_method": "", "ingredients": []}`.
- Estimacion de porciones en gramos por ingrediente, con nombres en ingles normalizados para consulta a USDA FoodData Central.
- Identificacion del metodo de coccion en ingles.
- Salida bilingue: nombres de plato e ingredientes en ingles y en el locale chino objetivo (zh-TW, zh-HK, zh-CN).
- Reconocimiento especifico de bebidas alcoholicas y no alcoholicas en vaso transparente, incluido vino tinto, vino rosado, cerveza, cocteles y zumos, con metodo de coccion `"beverage"` y porcion estandar de 140 a 150 g.
- Funcionamiento con una sola imagen o con dos imagenes (por ejemplo, vista superior y lateral) y con indicaciones de escala en el prompt.
- Capacidades conversacionales y de razonamiento heredadas del modelo base Qwen3-VL-4B-Instruct.
- Soporte de tool calling y de agentes: no documentado especificamente para el adaptador.

## Casos de uso
- Registro dietetico movil: el usuario fotografia un plato y el adaptador devuelve ingredientes con gramos estimados listos para consultar en USDA FoodData Central, lo que permite cerrar el calculo nutricional sin un modelo de vision propio.
- Control de porciones en aplicaciones de salud: la calibracion de Nutrition5k (MAE de plato de 33,77 g en la evaluacion visible mayor o igual a 5 g) permite estimar raciones con precision suficiente para orientar al usuario.
- Carta de restaurante o catering en dos idiomas: con un mismo prompt en ingles y el locale chino objetivo, se obtienen nombres de plato y de ingredientes en ingles y en chino, util para etiquetado y traduccion de menus.
- Deteccion fiable de imagenes sin comida: el rechazo de negativos (100% de rechazo en la prueba v7_nonfood_empty) evita falsos positivos cuando el usuario sube fotos de menaje, platos vacios o envoltorios.
- Analisis de bebidas y consumo de alcohol: la version 8 distingue vasos llenos de vino o cerveza frente a vasos vacios y evita candidatos erroneos como vino blanco en tintos oscuros, lo que resulta util en aplicaciones de seguimiento de bebidas.
- Despliegue en dispositivo o en servidor modesto: el adaptador GGUF F16 de 63,03 MiB puede cargarse sobre Qwen3-VL-4B-Instruct en llama.cpp para integrarse en un backend ya existente sin migrar de motor.
- Evaluacion de pipelines de vision en investigacion: la ficha publica tablas comparativas v6, v7 y v8 con metricas de parseo, precision, MAE y pureza de escritura, utiles como referencia reproducible para comparar tecnicas de LoRA en tareas de estimacion de porciones.
- Clasificacion de platos para inventarios de cocina: los tres candidatos con confianza permiten mantener una lista de platos frecuentes y elegir alternativas cuando la confianza principal es baja.

## Benchmarks y rendimiento
Evaluacion en benchmarks reservados, en PyTorch BF16, segun la model card:

| Benchmark | Metrica | v6 | v7 | v8 (publicada) |
|---|---|---:|---:|---:|
| Food-101 dish (100) | Exacta / cercana | 91,0 / 92,0 | 92,0 / 93,0 | 91,0% / 92,0% |
| Nutrition5k visible >=5 g (100) | Recall / Precision / Emparejado / Plato (MAE) | 74,1 / 77,5 / 23,1 g / 38,9 g | 75,1 / 76,9 / 21,5 g / 41,1 g | 74,7 / 77,8 / 20,62 g / 33,77 g |
| v5 Multivista + escala (60) | Parseo / Precision / Emparejado / Plato (MAE) | 95,0 / 74,6 / 23,4 g / 38,1 g | 98,3 / 74,5 / 21,0 g / 37,1 g | 98,3% / 76,5% / 21,2 g / 35,29 g |
| v6 Top-3 zh-TW (60) | Pureza / Distincion local / Top-3 | 100 / no disponible / 93,3 | 100 / 90,0 / 95,0 | 100% / 93,3% / 95,0% |
| v6 Top-3 zh-CN (60) | Pureza / Distincion local / Top-1 / MAE | 100 / no disponible / 100 / 30,8 g | 100 / 91,7 / 95,0 / 28,2 g | 100% / 96,7% / 96,7% / 26,75 g |
| v7 bebidas llenas (70) | Parseo / is_food / Distincion | no disponible | 100 / 100 / 100 | 100% / 100% / 100% |
| v8 vino y bebidas en vaso (56) | Parseo / is_food / F1 de ingredientes | no disponible en la informacion disponible | no disponible | no disponible en la informacion disponible |

Nota: la model card menciona ademas resultados de la variante cuantizada Q4 de v7_beverages (100,0% de recall en is_food, 90,0% en Top-1 y 95,0% en Top-3) y de v7_nonfood_empty (100,0% de rechazo). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma especifica en la informacion suministrada. Como referencia estructural, el adaptador anade unicamente 63,03 MiB en F16 sobre el modelo base, de modo que el requisito dominante es la carga de Qwen/Qwen3-VL-4B-Instruct (4.000 millones de parametros) mas el adaptador.
- GPU recomendadas: no se especifican en la ficha. Para un modelo base de 4B en precision completa o BF16 se suele requerir un entorno con al menos 16 GB de memoria de video; no obstante, este dato es una inferencia general y no un requisito declarado por el autor.
- Uso en GPU de consumo: no documentado. El autor no indica que la versao v8 haya sido validada en RTX 4090, RTX 3090 ni tarjetas similares.
- Opciones de despliegue: llama.cpp mediante adaptador GGUF, la version publicada es beforeat-food-nutrition-vision-lora-v8-f16.gguf de 66.095.328 bytes; y PEFT con Transformers mediante adapter_model.safetensors y adapter_config.json. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tipo | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Beforeat Food Nutrition Vision LoRA v8 | Adaptador LoRA sobre Qwen3-VL-4B (base de 4B) | No disponible | Reconocimiento de comida y nutricion, adaptador | No disponible | Safetensors PEFT y GGUF F16 | Hugging Face, 597 descargas y 1 like |
| Beforeat Food Nutrition Vision LoRA v7 | Adaptador LoRA sobre Qwen3-VL-4B | No disponible | Misma tarea, version anterior | No disponible | GGUF F16 y PEFT | Incluido en el repositorio para rollback |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible | VLM generalista | No disponible en la informacion suministrada | Safetensors y GGUF (modelo base) | Hugging Face |
| Cooccurrencia de soluciones de dieto-nutricion automatica | No disponible | No disponible | Sistemas especializados | No disponible | No disponible | No disponible en la informacion suministrada |

## Limitaciones y advertencias
- Licencia: la model card no declara licencia; antes de un uso comercial es necesario confirmar la licencia del adaptador y la del modelo base Qwen/Qwen3-VL-4B-Instruct.
- Sesgos: no se documentan sesgos de genero, origen etnico ni geograficos; la evaluacion multicultura china es de 60 muestras por locale, demasiado reducida para descartar sesgos regionales.
- Alucinacion: la salida esta restringida a JSON con nombres de ingredientes compatibles con USDA, pero los gramos son estimaciones; no se ha verificado la tasa de alucinacion en platos fuera de Food-101 y Nutrition5k.
- Contexto e idiomas: solo se documentan ingles, zh-TW, zh-HK y zh-CN; no hay evidencia de capacidades en castellano ni en otros idiomas. La longitud de contexto del modelo base no figura en la informacion disponible.
- Prompt exacto: el adaptador se entreno con prompts concretos; saltarse el formato o cambiar los identificadores de locale puede degradar la calidad de la salida.
- Una sola imagen: aunque se admite pasar dos imagenes con `--image`, los resultados multivista se documentan sobre un conjunto de 60 muestras.
- Cifras de portada: el recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- Calibracion: el MAE de plato de 33,77 g en Nutrition5k indica que la estimacion de porciones no es apta para aplicaciones medicas o de prescripcion nutricional estricta sin validacion adicional.
- Version: v8 mantiene compatibilidad con v6 y v7, pero el autor indica que solo se carga un adaptador a la vez; no deben esperarse mejoras por acumular adaptadores.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/fatsam13/beforeat-food-nutrition-vision-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de vino: https://huggingface.co/datasets/mlnomad/imnet1k_red_wine
- Dataset de vino: https://huggingface.co/datasets/jensenfacts/full_glass_wine
- Notas de version v8: archivo `RELEASE_NOTES_v8.md` dentro del repositorio del adaptador (https://huggingface.co/fatsam13/beforeat-food-nutrition-vision-lora/blob/main/RELEASE_NOTES_v8.md)
- Pesos PEFT: https://huggingface.co/fatsam13/beforeat-food-nutrition-vision-lora/blob/main/adapter_model.safetensors
- Configuracion PEFT: https://huggingface.co/fatsam13/beforeat-food-nutrition-vision-lora/blob/main/adapter_config.json
- Adaptador GGUF v8: https://huggingface.co/fatsam13/beforeat-food-nutrition-vision-lora/blob/main/beforeat-food-nutrition-vision-lora-v8-f16.gguf
