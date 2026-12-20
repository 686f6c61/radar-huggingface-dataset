# cocotofficial/Qwen3.5-4B-CoCoT-SFT-final

## Resumen

Qwen3.5-4B-CoCoT-SFT-final es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario cocotofficial. El modelo recibe imagenes de referencia junto con una pregunta y reconstruye la escena como codigo Three.js (modulo ES r160) que despues puede utilizarse para responder esa pregunta. Este proceso, denominado CoCoT, separa la tarea en un "Coder" que genera la representacion 3D y un "Reader" que responde a partir del codigo generado.

El ajuste se realizo sobre el conjunto de datos cocot-sft-final, compuesto por 2.230 ejemplos de CoCoT v9 con un prompt limpio en el que el Coder recibe unicamente la pregunta final, sin lista de objetos de referencia ni pista de anotacion, y es el propio modelo el que elige y nombra los objetos principales. El modelo base Qwen3.5-4B cuenta con 5.174.964.736 parametros segun los metadatos del Hub, y el repositorio ocupa 10,4 GB en precision BF16.

Es relevante como punto de partida del modelo Qwen3.5-4B-CoCoT-DPO-final y como ejemplo de SFT especializado en razonamiento espacial multimodal con generacion de codigo Three.js. La evaluacion interna sobre HSS-133 (133 preguntas, 399 respuestas) reporta una tasa de acierto del 45,86 ± 3,28 %, inferior a la del modelo DPO derivado (50,38 ± 4,19 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B con torre de vision y proyector |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico model.safetensors en BF16, 724 tensores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de vision y proyector, y se ajusta mediante SFT completo con la torre de vision y el proyector congelados. El entrenamiento se realizo con LLaMA-Factory (receta v9, fichero configs/experiments/sft_v9.yaml), con la perdida aplicada sobre el razonamiento y el codigo (prompt enmascarado), 4 epocas (140 pasos), batch global de 64 (1 por GPU x 2 GPU x 32 de acumulacion), AdamW con lr 1e-5, warmup del 5 %, decaimiento coseno hasta 1e-6 y precision BF16. La perdida final de entrenamiento fue 0,565. El checkpoint publicado corresponde a la epoca 4.

El formato de prompt utiliza un system prompt limpio (system-prompt.txt del dataset cocot-sft-final) en el que el modelo elige y nombra los objetos principales. El turno de usuario incluye la instruccion "Reconstruct the attached reference images in their supplied order." seguida de "Downstream question: <question>" y las imagenes adjuntas, sin lista de objetos ni pista de anotacion. Se recomienda el modo de razonamiento (enable_thinking=True): el modelo razona, declara su propia lista de objetos ("Object references I'll preserve and bind: [...]") y, tras la etiqueta think de cierre, escribe un modulo ES de Three.js r160.

## Capacidades

- Generacion de codigo Three.js r160 (modulo ES) a partir de imagenes de referencia.
- Razonamiento espacial multimodal: reconstruccion de escenas 3D a partir de imagenes y una pregunta asociada.
- Modo de razonamiento explicito (enable_thinking=True) con declaracion de la lista de objetos que se van a preservar y enlazar.
- Flujo Coder/Reader: el modelo genera el codigo y despues puede responder la pregunta a partir de su propio codigo.
- Procesamiento de entrada image-text-to-text (pipeline declarado en el Hub).
- Conversacional (tag "conversational" en el Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Reconstruccion de escenas 3D desde imagenes: dado un conjunto de fotografias de referencia y una pregunta sobre la escena, el modelo genera un modulo Three.js r160 que representa los objetos principales y sus relaciones espaciales, util para prototipado rapido de escenas web.
- Evaluacion de razonamiento espacial multimodal: el modelo sirve como Coder en pipelines de investigacion que evaluan si la representacion 3D generada permite responder preguntas (por ejemplo, el conjunto HSS-133), gracias a su formato de prompt limpio sin pistas de anotacion.
- Generacion de escenas interactivas para web: el codigo Three.js generado puede integrarse directamente en una aplicacion web para visualizar la reconstruccion de la escena a partir de las imagenes de entrada.
- Base para ajuste con DPO: el checkpoint es el punto de partida declarado del modelo Qwen3.5-4B-CoCoT-DPO-final, por lo que se usa en pipelines de alineacion preferencial sobre datos cocot-dpo-4b-final.
- Investigacion en cadenas de razonamiento multimodal: el modelo declara su propia lista de objetos antes de generar codigo, lo que facilita el analisis de la traza de razonamiento en experimentos de interpretabilidad.
- Prototipado de asistentes visuales con salida estructurada: para tareas donde se requiere una representacion programatica (codigo) de la escena en lugar de una respuesta en texto libre, el modelo produce una salida ejecutable y verificable.

## Benchmarks y rendimiento

Evaluacion interna sobre HSS-133 (133 preguntas de 333evaluate-set-mmsi-hss, semillas 42/43/44, 399 respuestas por modelo, juez Claude Opus 5.5 con evaluacion ciega pass/fail y respuestas mezcladas antes de juzgar):

| Modelo | Tasa de acierto HSS-133 | Aciertos | Coder truncado (status length) |
|---|---:|---:|---:|
| SFT-final | 45,86 ± 3,28 | 183/399 | 16,5 % |
| DPO-final | 50,38 ± 4,19 | 201/399 | 2,3 % |

Bootstrap emparejado DPO − SFT: +4,51 puntos, IC 95 % [−1,25, 10,28] (incluye 0). El autor advierte de que estas cifras no son directamente comparables con las cifras originales de v9, que usaron otro juez (claude-opus-5 con rubrica) y el prompt original del Coder (lista de objetos + pista). Como referencia, el 4B de v9 original bajo ese protocolo obtuvo SFT 44,36 ± 2,26 y DPO 49,37 ± 5,12.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 10,4 GB en BF16 (5.174.964.736 parametros), por lo que en BF16 se requiere aproximadamente el doble del tamano del repositorio en memoria de GPU si no se cuantiza.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers (libreria declarada en el Hub). No se mencionan otras opciones de despliegue.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HSS-133 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-SFT-final | 5.174.964.736 | no disponible | 45,86 ± 3,28 % | apache-2.0 | Hugging Face |
| Qwen3.5-4B-CoCoT-DPO-final | no disponible | no disponible | 50,38 ± 4,19 % | no disponible | Hugging Face |
| Qwen3.5-4B-CoCoT-SFT-v9-equal-20261201 | no disponible | no disponible | 44,36 ± 2,26 % (protocolo v9 original) | no disponible | Hugging Face |
| Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60 | no disponible | no disponible | 49,37 ± 5,12 % (protocolo v9 original) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; el modelo genera codigo Three.js a partir de imagenes, por lo que el codigo puede no reflejar fielmente la escena si la reconstruccion falla.
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada; los idiomas soportados no estan declarados y la longitud de contexto no se indica.
- Restricciones de licencia: licencia apache-2.0, permisiva para uso comercial, pero la informacion no detalla condiciones adicionales del autor.
- Truncamiento del Coder: el 16,5 % de las generaciones del Coder se truncaron con estado length en la evaluacion HSS-133, lo que indica que la longitud de salida puede ser insuficiente para reconstrucciones complejas.
- Comparabilidad de las metricas: las cifras de HSS-133 no son directamente comparables con las del protocolo v9 original por diferencias de juez y de prompt.
- Uso en produccion: el modelo es un checkpoint de investigacion (0 descargas y 0 likes en el momento de la ficha) y no se documentan garantias de estabilidad ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-final
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/cocotofficial/cocot-sft-final
- Dataset DPO: https://huggingface.co/datasets/cocotofficial/cocot-dpo-4b-final
- Dataset GSPO: https://huggingface.co/datasets/cocotofficial/cocot-gspo-final
- Modelo DPO derivado: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-final
- Modelo v9 original: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-equal-20261201
- Modelo v9 con DPO y GSPO: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60
- Dataset de evaluacion HSS: https://huggingface.co/datasets/cocotofficial/333evaluate-set-mmsi-hss
- Dataset mmsi-hss-qwen4max-threejs-sft-v9: https://huggingface.co/datasets/cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9
- Dataset cocot-dpo-v9-4b: https://huggingface.co/datasets/cocotofficial/cocot-dpo-v9-4b
- Dataset cocot-gspo-v9: https://huggingface.co/datasets/cocotofficial/cocot-gspo-v9
