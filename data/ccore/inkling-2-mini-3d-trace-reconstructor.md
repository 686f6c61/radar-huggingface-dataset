# ccore/Inkling-2-Mini-3D-Trace-Reconstructor

## Resumen

Inkling-2-Mini-3D-Trace-Reconstructor es un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario ccore, orientado a una tarea muy concreta: reconstruir trazas de razonamiento en ingles a partir de escenas Three.js ya terminadas. El modelo recibe como entrada el prompt original de una escena 3D y el HTML final que la implementa, y genera en su canal de razonamiento una explicacion paso a paso de como se construyo dicha escena, desde la geometria y el layout hasta el comportamiento interactivo.

El objetivo es convertir escenas Three.js sin traza (o con trazas incompletas o editadas) en datos de entrenamiento consistentes para modelos generadores de codigo 3D. Cada muestra resultante empareja el prompt de la escena, la traza reconstruida y el HTML original como respuesta objetivo, lo que permite entrenar codificadores de escenas con razonamiento explicito.

El modelo se construye mediante un LoRA de rango 16 fusionado sobre el modelo base, con 26.388.641.280 parametros totales (unos 26,4 mil millones) y distribucion en safetensors y GGUF (Q8_0, Q4_K_M y F16). La licencia es Apache 2.0 y el unico idioma declarado es el ingles. Es relevante ahora porque aborda un cuello de botella habitual en la generacion de datos sinteticos 3D: la falta de trazas de razonamiento fiables y homogeneas para escenas ya construidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini; adaptacion mediante LoRA de rango 16 fusionado) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); safetensors en precision original |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y aplica un ajuste fino mediante LoRA de rango 16 que posteriormente se fusiona en los pesos del modelo base. La arquitectura subyacente es la del modelo base (no se detalla en la informacion disponible mas alla de su naturaleza transformer y su pipeline de image-text-to-text/text-generation). El entrenamiento se realizo sobre el dataset ccore/ThreeJS-3D-Scenes (version v1), compuesto por escenas Three.js con sus prompts y HTML finales, y se evaluo sobre una version no vista, ccore/ThreeJS-3D-Scenes-v2.

La innovacion principal no esta en la arquitectura sino en el formato de tarea: el modelo aprende a producir una traza de razonamiento en el canal de "thinking" a partir de la peticion original y el HTML completado, manteniendo el HTML original como respuesta final. El ajuste se realizo con la capa gratuita de Tinker de Thinking Machines Lab. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconstruccion de trazas de razonamiento en ingles para escenas Three.js a partir de prompt y HTML final.
- Generacion de texto y razonamiento estructurado en el canal de pensamiento (thinking channel).
- Procesamiento conjunto de prompt e implementacion HTML completa en un unico mensaje de usuario.
- Generacion de datos de entrenamiento para modelos codificadores de escenas 3D (prompt + traza + HTML original).
- Capacidad de trabajar con escenas construidas a mano, generadas por modelo o revisadas en multiples iteraciones.
- Soporte de plantilla de chat propia de Inkling (chat template) con mensaje de sistema especializado.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Generacion de datos de entrenamiento para codificadores 3D: dado un prompt y su HTML Three.js terminado, el modelo produce la traza de razonamiento que se empareja con el HTML original como respuesta, creando muestras listas para fine-tuning de modelos generadores de escenas.
- Recuperacion de trazas perdidas: para escenas de un dataset que carecen de traza, el modelo reconstruye una explicacion coherente a partir del codigo final, evitando descartar muestras validas.
- Normalizacion de trazas heterogeneas: unifica en un unico formato las trazas escritas por distintas personas o modelos, facilitando la comparabilidad y el entrenamiento consistente.
- Auditoria de trazas editadas: permite comprobar si una traza existente sigue describiendo el HTML final, detectando desviaciones introducidas por ediciones manuales.
- Evaluacion de modelos generadores mediante trazas guiadas: la traza reconstruida se puede pasar a otro modelo (por ejemplo, MiniMax M3.1 Flash) junto al prompt para regenerar la escena y comparar si los detalles del HTML original se preservan.
- Construccion de pipelines de datos sinteticos 3D: integrado en un flujo que recorre escenas, genera trazas y produce pares de entrenamiento de forma automatizada para datasets de geometria, layout e interaccion.
- Documentacion tecnica de escenas: la traza sirve como descripcion estructurada de como se implemento una escena, util para revision y mantenimiento del codigo Three.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card presenta evaluaciones cualitativas comparando renders originales y reconstruidos (Old San Juan, motor de vapor, asentamiento ribereno, microchip y motor Napier Sabre), pero sin metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 26,4 mil millones de parametros, la inferencia en F16 requiere aproximadamente 53 GB de VRAM solo para pesos, y en Q4_K_M aproximadamente 14-16 GB, aunque estas cifras son estimaciones tecnicas no confirmadas por el autor.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabria esperar A100/H100 para precision completa y GPUs consumer de gama alta para cuantizaciones GGUF.
- Cabe en consumer GPU: posiblemente en cuantizacion Q4_K_M en GPUs con 16 GB o mas, aunque no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama mediante los GGUF publicados; no se confirman vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (reconstruccion de trazas para escenas Three.js) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en reconstruir trazas de escenas Three.js; no es un modelo de proposito general.
- Solo soporta ingles segun la model card.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al ser un ajuste fino sobre un modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: la traza reconstruida puede describir detalles no presentes en el HTML original; el autor senala que las geometrias y la interfaz de las reconstrucciones difieren del original en varios casos.
- La evaluacion es cualitativa (comparacion visual de renders) y no cuantitativa, lo que limita la confianza en la fidelidad de las trazas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que conviene verificar.
- El repo ocupa 98,8 GB, lo que implica requisitos de almacenamiento considerables.
- No se especifican la longitud de contexto ni el numero de tokens de entrenamiento, lo que dificulta estimar el rendimiento en escenas HTML muy largas.
- El modelo requiere seguir estrictamente la plantilla de chat y el mensaje de sistema indicados; usarlo fuera de ese formato puede degradar la calidad de la traza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccore/Inkling-2-Mini-3D-Trace-Reconstructor
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Dataset de evaluacion: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2
- Adaptador LoRA original: adapter/README.md (dentro del repo)
- Tinker (Thinking Machines Lab): https://tinker.thinkingmachines.ai/
