# fatsam13/beforeat-food-nutrition-vision-lora

## Resumen

Beforeat Food Nutrition Vision LoRA es un adaptador LoRA para el modelo multimodal Qwen/Qwen3-VL-4B-Instruct, desarrollado por el usuario fatsam13. Su proposito es especializar un VLM generico en reconocimiento de alimentos y estimacion de ingredientes visibles con porciones en gramos, devolviendo respuestas JSON estructuradas listas para un pipeline de nutricion.

La version 6 anade dos capacidades orientadas a produccion: rechazo nativo de imagenes sin comida (utensilios, vajilla, mesas vacias) y prediccion calibrada de los tres mejores platos candidatos con porcentajes de confianza que suman 100. El adaptador no calcula totales nutricionales directamente: expone ingredientes en ingles con gramos para que una capa separada consulte USDA FoodData Central.

Es relevante porque demuestra un patron practico de especializacion de VLMs pequenos (base de 4B) mediante LoRA de rango 16, con distribucion en PEFT y GGUF para llama.cpp, y con prompts versionados y compatibilidad hacia atras entre releases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-VL-4B-Instruct (transformer multimodal vision-language) |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-VL-4B-Instruct (4B segun denominacion, cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF F16 (adaptador); cuantizacion Q4 mencionada en resultados de evaluacion; no se detallan otros formatos |
| Idiomas soportados | Ingles y chino (traditional Chinese zh-TW/zh-HK y simplified Chinese zh-CN) segun los tags y prompts entrenados |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT: adapter_model.safetensors + adapter_config.json) y GGUF (llama.cpp) |
| Rango LoRA / alpha | r=16, alpha=32, 504 tensores de capas de lenguaje |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Tamano del repositorio | 0.9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre 504 tensores de las capas de lenguaje de Qwen3-VL-4B-Instruct. La version 6 mantiene compatibilidad total con v4 y v5 (mismos tensores y configuracion), de modo que puede sustituirse sin cambios en integraciones existentes. Se distribuye en dos formatos: pesos PEFT en safetensors y un adaptador GGUF F16 de 66.095.328 bytes (63,03 MiB) para llama.cpp.

El entrenamiento de v6 incorpora 2.400 negativos duros no alimentarios verificados por VLM (cubiertos, utensilios y cuencos vacios de kitchen-utensils-10class, mesas y vajilla de COCO sin comida, y escenas generales no alimentarias en ingles, zh-TW, zh-HK y zh-CN), ademas de 1.200 registros Top-3 obtenidos mediante beam search y vecinos de confusion visual empirica sobre 1.979 platos. La model card cita "v4 RL" en la tabla de evaluacion, lo que sugiere una etapa de refuerzo en versiones previas, aunque no se detallan el algoritmo ni los hiperparametros. No se indica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Reconocimiento de platos con salida JSON estructurada (nombre en ingles y, opcionalmente, nombre local en chino).
- Prediccion Top-3 de platos candidatos con confianza entera en porcentaje que suma 100, ordenada de forma descendente.
- Rechazo de imagenes sin comida: devuelve `is_food: false` con listas vacias cuando solo hay vajilla, utensilios o escenas no alimentarias.
- Estimacion de ingredientes visibles con nombre USDA en ingles y porciones en gramos, restringida a elementos comestibles.
- Identificacion del metodo de coccion en ingles.
- Soporte bilingue: ingles y chino tradicional (Taiwan y Hong Kong) y simplificado, con especificadores de locale exactos en el prompt.
- Entrada multimodal de imagen y texto; admite multiples imagenes (por ejemplo, vista superior y lateral) y sugerencias de escala ("Scale hint") en el prompt.
- Compatibilidad con prompts legacy de v2 a v5 (dish, dish_local, cooking_method, ingredients).
- No realiza calculo nutricional directo; el resultado se disena como entrada para una consulta USDA FoodData Central y una capa de reglas.

## Casos de uso

- Registro dietetico en aplicaciones moviles: el usuario fotografia un plato y el adaptador devuelve ingredientes con gramos y metodo de coccion; la app consulta USDA FoodData Central para obtener calorias y macronutrientes sin necesidad de un modelo grande en el dispositivo.
- Filtrado previo en pipelines de vision: antes de invocar el reconocimiento de platos, el rechazo de no-comida (99,06% en BF16 y 100% en Q4 segun la model card) evita procesar fotos de vajilla, mesas vacias o escenas irrelevantes.
- Asistente conversacional de cocina en chino: con los prompts bilingues, el modelo devuelve `dish_local` e `name_local` en zh-TW, zh-HK o zh-CN, adecuado para usuarios de Taiwan, Hong Kong o China continental.
- Etiquetado de menus y catalogos: la salida Top-3 con confianza permite revision humana priorizada, marcando como inciertos los platos con confianza baja o repartida.
- Integracion en apps nativas con llama.cpp: el adaptador GGUF F16 (63 MiB) se carga sobre el modelo base cuantizado en entornos locales, util para demos o despliegues sin GPU de datacenter.
- Analisis de bandejas de comedor o restauracion colectiva: con sugerencias de escala y varias vistas, se estiman porciones visibles para control de raciones, siempre con validacion humana por la variabilidad de la estimacion en gramos.
- Investigacion en reconocimiento de alimentos: sirve como base para comparar estrategias de ajuste fino (LoRA frente a ajuste completo) sobre benchmarks como Food-101, MM-Food y Nutrition5k.

## Benchmarks y rendimiento

Resultados publicados en la model card (13 benchmarks retenidos, PyTorch BF16):

| Benchmark | Metrica | v3 | v4 RL | v5 | v6 |
|---|---|---:|---:|---:|---:|
| Food-101 dish (100) | Strict / Near acc | 90,0 / 90,0 | 89,0 / 90,0 | 90,0 / 90,0 | 91,0% / 92,0% |
| MM-Food dish (100) | Strict / Near acc | 97,0 / 98,0 | 94,0 / 94,0 | 94,0 / 94,0 | 94,0% / 94,0% |
| Nutrition5k visible >=5g (100) | Recall / Precision | no disponible | 70,5 / 74,8 | 74,1 / 78,8 | 74,1 / no disponible en el extracto |

La model card afirma ademas 99,06% de rechazo de no-comida en BF16 (100% en cuantizacion Q4), 100,0% de recall de `is_food` en comida real y 100,0% de pureza de solo comestibles en `ingredients`. La tabla completa de los 13 benchmarks no esta disponible en el extracto proporcionado.

## Requisitos de hardware

- El adaptador pesa 0,9 GB en el repositorio; el GGUF F16 ocupa 63,03 MiB. El requisito dominante es el modelo base Qwen3-VL-4B-Instruct, no el adaptador.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 4B en BF16 requiere del orden de 8-10 GB solo para pesos, mas el codificador visual y la cache KV; en cuantizacion de 4 bits el requisito baja a unos 3-4 GB, pero estas cifras son estimaciones generales, no datos publicados del autor.
- GPU recomendadas: no disponibles. Por tamano, el modelo base 4B cabe en GPUs de consumo como RTX 4090 o RTX 3090 en BF16, y en GPUs de 8 GB en cuantizacion; en datacenter, A100 o H100 son sobredimensionadas salvo para lotes grandes.
- Despliegue: llama.cpp (adaptador GGUF F16 sobre el base cuantizado), PEFT con transformers y vLLM o TGI para el modelo base si se soporta el formato; no se documentan recetas concretas de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos de reconocimiento de alimentos en la informacion disponible. Como referencia estructural, el modelo base Qwen3-VL-4B-Instruct es un VLM generico de 4B que no ofrece salida JSON de ingredientes ni rechazo de no-comida especifico; este LoRA anade esas capacidades con un coste de 63 MiB en GGUF F16. No hay datos de licencia ni de rendimiento de alternativas comparables en el material proporcionado.

## Limitaciones y advertencias

- La licencia del adaptador no esta disponible; antes de uso comercial hay que verificar la licencia del modelo base Qwen3-VL-4B-Instruct y la del propio repositorio.
- Las porciones en gramos son estimaciones visuales: el recall/precision en Nutrition5k (74,1 / 78,8 en v5) indica un margen de error relevante, por lo que no deben usarse sin validacion en contextos clinicos.
- El adaptador no calcula nutrientes; cualquier cifra calorica o de macronutrientes depende de la capa externa (USDA FoodData Central y reglas), que puede introducir sus propios errores.
- El soporte multilingue se limita a ingles y chino (tradicional y simplificado); no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La salida depende de prompts muy especificos y versionados; cambios en el prompt pueden degradar el formato JSON o el rechazo de no-comida.
- El rechazo de no-comida se evalua en conjuntos propios; el rendimiento en escenas no vistas (comida parcialmente tapada, envases, iluminacion adversa) no esta documentado.
- Los benchmarks se reportan sobre conjuntos de 100 muestras, lo que implica intervalos de confianza amplios; las diferencias de 1-2 puntos entre versiones pueden no ser significativas.
- La model card no detalla sesgos demograficos ni geograficos; el entrenamiento se centra en platos de Food-101, MM-Food y Nutrition5k, con posible sesgo hacia cocina occidental y asiatica.
- Riesgo de alucinacion en ingredientes no visibles u ocultos bajo salsas o coberturas; el modelo solo estima lo visible.
- El repositorio conserva multiples versiones GGUF (v1 a v6); cargar mas de un adaptador a la vez no esta soportado y las integraciones deben fijar la version v6.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fatsam13/beforeat-food-nutrition-vision-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
