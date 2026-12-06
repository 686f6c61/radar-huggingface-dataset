# 0xzknw/LFM3-VL-2B-EXL3-4.49bpw

## Resumen

LFM3-VL-2B-EXL3-4.49bpw es una cuantizacion EXL3 del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario 0xzknw. El modelo base pertenece a la familia LFM3 (Liquid Foundation Models) de Liquid AI, orientada a tareas de imagen-texto-a-texto con un tamano nominal de 2B parametros. Esta version concreta emplea una receta mixta de 4, 5 y 6 bits que promedia 4,489 bits por proyeccion cuantizada, empaquetada en formato EXL3 para su uso con ExLlamaV3 y con MLXL3 en Apple Silicon.

El interes de esta ficha es doble: por un lado, documenta una cuantizacion de un modelo vision-lenguaje de la familia LFM3; por otro, es un ejemplo de cuantizacion mixta con criterios de fidelidad explicitos y un gate de calidad que, segun el propio autor, no se supero. El checkpoint tiene 985.035.776 parametros almacenados en safetensors y un repo de 2,0 GB.

Es relevante ahora porque el ecosistema de cuantizaciones EXL3 para modelos multimodales esta en expansion, y este checkpoint permite ejecutar un modelo VL de ~1B parametros efectivos en hardware de consumo y en Macs con Apple Silicon, a costa de una perdida medible de fidelidad respecto al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-VL de Liquid AI; se infiere transformer multimodal, sin confirmar en la informacion) |
| Parametros totales | 985.035.776 (safetensors del checkpoint cuantizado); el nombre del repo indica 2B nominales para el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixta 4/5/6 bits, 4,4892703863 bits por proyeccion cuantizada |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (checkpoint EXL3, no BF16), custom_code |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM3-VL-2B. El pipeline declarado es image-text-to-text y el tag lfm3_vl sugiere un modelo vision-lenguaje de la familia LFM3 de Liquid AI. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion: se aplico una receta mixta de 4, 5 y 6 bits sobre las proyecciones del modelo, con un promedio de 4,4892703863 bits por proyeccion cuantizada. El autor reporta una KL multimodal de 0,104194 medida sobre una imagen sintetica reservada y 24 posiciones de texto, ligeramente por encima del objetivo inicial de 0,10; el gate de calidad original queda por tanto fallido segun el propio autor. La paridad de caracteristicas con ExLlama nativo no alcanzo el umbral mas estricto de 0,01. El checkpoint se genero con las herramientas de conversion de ExLlamaV3 y requiere un runtime que soporte LFM3-VL y EXL3 MCG.

## Capacidades

- Generacion de texto e imagen-texto-a-texto (pipeline image-text-to-text).
- Conversacion multi-turno (tag conversational).
- Procesamiento de imagenes junto con texto de entrada.
- Capacidades de codigo, matematicas y razonamiento: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la model card; el ecosistema MLXL3 menciona un modo agente en la aplicacion, no una capacidad verificada del modelo.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Descripcion de imagenes en local: el modelo puede recibir una imagen y generar una descripcion textual en un equipo de consumo, gracias a su tamano reducido y a la cuantizacion de ~4,5 bpw.
- Asistente visual conversacional en Mac: con MLXL3 se puede desplegar un chat multimodal con servidor compatible con OpenAI sobre Apple Silicon, adecuado para prototipos y demos internas.
- Extraccion de informacion de documentos escaneados: al ser image-text-to-text, puede emplearse para transcribir o resumir contenido visual en pipelines ligeros.
- Clasificacion y etiquetado asistido de imagenes: util para preetiquetar datasets pequenos antes de una revision humana, aceptando el riesgo de error de la cuantizacion.
- Pruebas de integracion de modelos VL en entornos sin GPU dedicada: sirve para validar pipelines de inferencia multimodal en hardware modesto antes de pasar a un modelo mayor.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye informes de validacion y manifiesto de origen, lo que lo hace util como caso de estudio de cuantizacion mixta EXL3.
- Educacion e investigacion: permite experimentar con un modelo VL cuantizado y con el formato EXL3 sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la KL multimodal de 0,104194 sobre una imagen sintetica y 24 posiciones de texto, que el autor situa por encima del objetivo de 0,10. No hay cifras de MMLU, HumanEval, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 2,0 GB, por lo que el checkpoint en si cabe en GPUs con 4 GB o mas, aunque el runtime y el contexto anaden overhead.
- GPU recomendadas: no disponibles en la informacion; el autor orienta el uso a Apple Silicon mediante MLXL3 y a ExLlamaV3 en GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint (2,0 GB), aunque no hay confirmacion oficial de requisitos minimos.
- Opciones de despliegue: MLXL3 (Apple Silicon, Rust/MLX/Metal, con servidor compatible con OpenAI) y ExLlamaV3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-EXL3-4.49bpw (este) | 985.035.776 en checkpoint; 2B nominales | no disponible | EXL3 safetensors | LFM Open License v1.0 | Hugging Face, 96 descargas |
| LiquidAI/LFM3-VL-2B (base) | 2B nominales | no disponible | BF16 | LFM Open License v1.0 | Hugging Face |
| Otras cuantizaciones EXL3 de modelos VL de ~2B | no disponible | no disponible | EXL3 | variable | no disponible |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El gate de calidad original no se supero: la KL multimodal de 0,104194 queda por encima del objetivo de 0,10, y la paridad con ExLlama nativo no alcanzo el umbral de 0,01.
- La cuantizacion es mixta 4/5/6 bits, no estrictamente 4 bits; el bitrate efectivo es de 4,4892703863 bits por proyeccion cuantizada.
- El checkpoint es EXL3, no BF16: requiere un runtime compatible con LFM3-VL y EXL3 MCG (MLXL3 o ExLlamaV3); no funciona con cargadores estandar de transformers sin soporte especifico.
- Riesgo de alucinacion: no cuantificado en la informacion; previsible en modelos de este tamano, agravado por la perdida de fidelidad de la cuantizacion.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se puede garantizar un comportamiento correcto en castellano.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos antes de uso comercial; se aplican el aviso de modificacion (NOTICE) y las condiciones del modelo base.
- La model card archivada describe un repositorio multi-variante ya retirado, por lo que algunos enlaces relativos pueden no resolver.
- Las afirmaciones de benchmarks del modelo base no validan esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/0xzknw/LFM3-VL-2B-EXL3-4.49bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Liquid AI: https://huggingface.co/LiquidAI
- MLXL3 (repositorio): https://github.com/0xZKnw/mlxl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil del autor: https://huggingface.co/0xzknw
