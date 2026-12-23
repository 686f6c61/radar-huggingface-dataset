# Machineryhobbyist123/DeepSeek-V4-Pro-Distill-LFM3-1.7B

## Resumen

DeepSeek-V4-Pro-Distill-LFM3-1.7B es un adaptador LoRA publicado por Machineryhobbyist123 sobre el modelo base LiquidAI/LFM3-1.7B (1,73 mil millones de parametros), entrenado con trazas de razonamiento y programacion competitiva generadas por modelos profesores de la familia DeepSeek V4-Pro y V4.1-Flash. El repositorio contiene unicamente los pesos del adaptador (unos 11 MB), no un modelo fusionado, y requiere cargar el checkpoint base de LiquidAI con PEFT.

El proyecto es un ejemplo de destilacion de razonamiento a un modelo pequeno: el adaptador anade 2.706.176 parametros entrenables (aproximadamente el 0,156 % del total) sobre las proyecciones de atencion y MLP, con rango 16 y alpha 32. El entrenamiento se interrumpio en el paso 408 de 573 (en torno al 71 % de una epoca), con una perdida final de 1,20 partiendo de 1,53.

Su relevancia practica es limitada pero instructiva: documenta un caso real de LoRA sobre la arquitectura LFM3 de Liquid AI y advierte de un fallo critico de la cache KV en transformers 5.24 que obliga a usar `use_cache=False`, con una penalizacion estimada de 50 a 100 veces en velocidad de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre LiquidAI/LFM3-1.7B; arquitectura base LFM3 de Liquid AI (no se detalla en la informacion disponible) |
| Parametros totales | 1,73 mil millones en el modelo base; adaptador con 2.706.176 parametros entrenables (~0,156 %) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor sugiere fusionar y convertir a GGUF, pero no se publican cuantizaciones) |
| Idiomas soportados | ingles (segun la model card; el campo de idiomas de la ficha de HF aparece como no disponible) |
| Licencia | bigscience-openrail-m |
| Formato de pesos | adapter_model.safetensors (LoRA); no incluye model.safetensors fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM3-1.7B, la version instruct/chat del checkpoint de Liquid AI, que incluye plantilla de chat y etiquetas think. La configuracion LoRA usa rango 16, alpha 32 y dropout 0,05, con modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizo durante una epoca sobre 4.579 ejemplos, con batch 2 y acumulacion de gradiente 4, tasa de aprendizaje 2e-5 y computo en fp16; el checkpoint publicado corresponde al paso 400 de una ejecucion interrumpida en el paso 408 de 573.

Los datos proceden de una mezcla de 10.000 ejemplos filtrada a 4.579 trazas completas: aproximadamente un 60 % de trjxter/DeepSeek-V4-Pro-Reasoning-8000x (razonamiento general), un 25 % de Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill (programacion competitiva), un 8 % de Banaxi-Tech/Deepseek-V4-Reasoning-Code-2500 (codigo y razonamiento mixtos) y un 4 % de bytkim/deepseek-v4-pro-pi-reasoning-sample-traces (uso de herramientas y agentes). El filtrado descarto ejemplos de mas de 3.500 tokens y trazas con bloques think sin cerrar. La innovacion tecnica destacable es la propia receta de destilacion desde modelos profesores de mayor tamano, aunque el resultado queda condicionado por la interrupcion del entrenamiento.

## Capacidades

- Generacion de texto en ingles con estilo de razonamiento, segun los datos de entrenamiento.
- Resolucion de problemas de programacion competitiva y generacion de codigo, derivada de las trazas de Nemotron Competitive Coding y Deepseek-V4-Reasoning-Code.
- Razonamiento de tipo agentico y uso de herramientas, con un peso reducido (4 %) en el dataset.
- Plantilla de chat del modelo base LFM3, con tokens `<|im_start|>` y `<|im_end|>` y etiquetas think.
- Capacidades multilingues: limitadas al ingles segun la model card; no se documentan otros idiomas.
- No se documentan capacidades de vision, audio ni modo thinking independiente mas alla de las etiquetas del modelo base.

## Casos de uso

- Destilacion de razonamiento en modelos pequenos: sirve como referencia reproducible para investigar como transferir trazas de razonamiento de modelos profesores grandes a un modelo de 1,7B mediante LoRA.
- Generacion de codigo asistida en local: el adaptador puede cargarse sobre LFM3-1.7B en una GPU de consumo para completar funciones o resolver problemas algoritmicos, siempre con `use_cache=False`.
- Investigacion sobre fallos de cache KV: el repositorio documenta un caso concreto de incompatibilidad entre el codigo personalizado de LFM3 y transformers 5.24, util para diagnosticar problemas similares.
- Base para fusion y cuantizacion: el autor pide explicitamente que alguien convierta el modelo fusionado a GGUF, por lo que el adaptador sirve de punto de partida para generar artefactos ligeros.
- Experimentos de evaluacion de LoRA: con 2,7 millones de parametros entrenables y una perdida final de 1,20, es un caso de estudio de bajo coste para comparar configuraciones de rango y alpha.
- Prototipado de agentes con tool calling: el 4 % de trazas agenticas permite probar flujos multi-paso basicos, aunque el peso de estos datos es bajo y la fiabilidad no esta garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo fusionado en fp16 ocupa aproximadamente 3,4 GB (dato del autor); el adaptador solo pesa unos 11 MB y se suma al base.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; el autor menciona T4 como referencia de coste de atencion durante el entrenamiento.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores con 6 GB o mas; en CPU se sugiere bfloat16 o float32.
- Opciones de despliegue: transformers con PEFT y `trust_remote_code=True`; no hay GGUF publicado, por lo que llama.cpp, Ollama o vLLM requeririan primero fusionar y convertir.
- Latencia y throughput: con `use_cache=False` el autor estima una penalizacion de 50 a 100 veces respecto a la generacion con cache, por lo que el rendimiento practico es muy bajo hasta que exista una version GGUF o se corrija la cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Distill-LFM3-1.7B | 1,73B base + 2,7M LoRA | no disponible | bigscience-openrail-m | Adaptador LoRA en HF |
| LiquidAI/LFM3-1.7B | 1,73B | no disponible | no disponible en la informacion | Modelo base en HF |
| Alternativas de 1,7B destiladas | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de la misma categoria; la unica comparacion posible es con el modelo base, del que este adaptador hereda arquitectura y licencia.

## Limitaciones y advertencias

- Requiere `use_cache=False` de forma obligatoria: con la cache activada en transformers 5.24 la generacion produce repeticiones y texto incoherente, tanto en el base como en el adaptador.
- La inferencia sin cache es entre 50 y 100 veces mas lenta, lo que limita su uso en produccion.
- El entrenamiento se interrumpio en el 71 % de la epoca, por lo que el adaptador no esta completamente convergido.
- No hay modelo fusionado ni GGUF en el repositorio; el despliegue exige fusionar localmente y copiar los ficheros de codigo personalizado de LFM3.
- El nombre del repositorio puede inducir a error: DeepSeek-V4-Pro se refiere a los modelos profesores que generaron los datos, no al modelo subyacente.
- Idioma limitado al ingles segun la model card.
- Riesgo de alucinacion y sesgos no evaluado: no se publican benchmarks ni analisis de sesgos.
- Licencia bigscience-openrail-m: conviene revisar sus condiciones antes de un uso comercial.
- El repositorio tiene 65 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Machineryhobbyist123/DeepSeek-V4-Pro-Distill-LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset trjxter/DeepSeek-V4-Pro-Reasoning-8000x: https://huggingface.co/datasets/trjxter/DeepSeek-V4-Pro-Reasoning-8000x
- Dataset Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Dataset Banaxi-Tech/Deepseek-V4-Reasoning-Code-2500: https://huggingface.co/datasets/Banaxi-Tech/Deepseek-V4-Reasoning-Code-2500
- Dataset bytkim/deepseek-v4-pro-pi-reasoning-sample-traces: https://huggingface.co/datasets/bytkim/deepseek-v4-pro-pi-reasoning-sample-traces
