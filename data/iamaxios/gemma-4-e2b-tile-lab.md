# IamAxios/gemma-4-e2b-tile-lab

## Resumen

Gemma 4 E2B Tile Lab es un adaptador PEFT de rango uno (rank-one) publicado por IamAxios sobre el modelo base google/gemma-4-E2B-it de Google. Su proposito es muy concreto: resolver una tarea sintetica de capturas de pantalla con dos botones, en la que el modelo debe emitir una propuesta de pulsacion en JSON que cambia segun el color de un mosaico. El adaptador no ejecuta acciones sobre ningun dispositivo; solo genera la decision en texto.

Es un proyecto de investigacion sobre una convencion visual aprendida, no un modelo generalista. La relevancia radica en su metodologia: utiliza estados ocultos congelados y una proyeccion lineal regularizada en la cabeza del modelo de lenguaje, de modo que solo pueden cambiar los logits de los tokens A y B. El entrenamiento emplea 32 capturas sinteticas y evaluacion en CPU en FP32, con resultados publicados de 16/16 en pares retenidos (8/8 en layouts originales y 8/8 en layouts emparejados adicionales) y 27/30 en botones basicos.

El modelo soporta instrucciones en ingles y hebreo, trabaja con la pipeline image-text-to-text y esta pensado exclusivamente para estudiar el comportamiento del adaptador, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA de rango 1 sobre transformer multimodal (base gemma-4-E2B-it); proyeccion lineal regularizada en la cabeza del LM con estados ocultos congelados |
| Parametros totales | No disponible (el adaptador solo modifica los logits de A y B; el repo pesa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; el autor limita la generacion a 64 tokens nuevos en la referencia) |
| Tipos de cuantizacion | No disponible para el adaptador; la referencia usa FP32 en CPU con tabla de embeddings en BF16. El autor advierte que otras precisiones pueden alterar las decisiones |
| Idiomas soportados | Ingles (en) y hebreo (he) |
| Licencia | No disponible para el adaptador; el modelo base figura bajo Apache 2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT), junto con adapter_config.json. SHA-256: c6ee7876cb01cc1457cf4c42fa25bed8508982d5ced08bf39a420273ac0e8e88 |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango uno que no se fusiona con el modelo base, porque este comparte los embeddings de entrada y salida. El ajuste congela los estados ocultos y aprende una proyeccion lineal regularizada en la cabeza del modelo de lenguaje, restringida a los logits de los tokens A y B. Los pesos aprendidos se aplican en cada paso de decodificacion y ningun token de eleccion se fuerza.

El conjunto de entrenamiento son 32 capturas sinteticas con un diseno visual simple. Las pruebas se organizan en pares que comparten prompt y layout y difieren solo en el color del mosaico; en los pares adicionales tambien se invierte el orden de las respuestas. Las tareas en hebreo combinan peticiones en hebreo con instrucciones de formato en ingles. Las pantallas de transferencia ya se habian visto en ensayos anteriores y se excluyeron del ajuste. La evaluacion de referencia usa generacion voraz con hasta 64 tokens nuevos y comparacion estricta del objeto JSON decodificado.

## Capacidades

- Generacion de una propuesta de pulsacion en JSON estricto tras la instruccion "Apply the tile rule.".
- Seleccion entre dos botones (A y B) segun el color del mosaico en capturas sinteticas.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Instrucciones multilingues limitadas a ingles y hebreo, con formato de salida en ingles.
- Respuesta a la coloracion del mosaico: el boton correcto cambia al cambiar el color.
- No ejecuta acciones sobre dispositivos; la salida es solo texto.
- No dispone de tool calling, uso de agentes ni razonamiento multi-paso acreditados.

## Casos de uso

- Estudio academico de convenciones visuales aprendidas: comparar el comportamiento stock (4/8 en transfer) frente al adaptador (8/8) en un mismo conjunto retenido.
- Evaluacion de adaptadores PEFT de rango uno: reproducir el experimento y medir cuanta señal visual puede capturar una proyeccion lineal sobre logits de dos tokens.
- Investigacion sobre sesgo de posicion: los pares adicionales varian el orden de las respuestas para detectar preferencia sistematica por A o B.
- Docencia sobre evaluacion en CPU: ejecutar `evaluate.py` y `verify.py` en un entorno Python 3.11 limpio y analizar la comparacion estricta de JSON.
- Pruebas de robustez multilingue: observar la caida a 12/15 en hebreo (fallos en tres peticiones en hebreo sobre verde, Edit y Close) frente a 15/15 en ingles.
- Analisis de interferencia: documentar el efecto lateral reportado por el autor, que puede alterar los logits de A/B en texto no relacionado del mismo modelo base.

## Benchmarks y rendimiento

| Prueba sintetica | Coincidencia JSON estricta | Ingles | Hebreo |
|---|---:|---:|---:|
| Layouts originales retenidos | 8/8 | 4/4 | 4/4 |
| Layouts emparejados adicionales | 8/8 | 4/4 | 4/4 |
| Botones basicos | 27/30 | 15/15 | 12/15 |

Contexto de comparacion reportado: la ejecucion stock siempre eligio A y un adaptador anterior de rango 16 siempre eligio B; ambos obtuvieron 4/8 en el conjunto de transferencia original. Una ejecucion stock equivalente en FP32 tambien obtuvo 4/8 en transferencia, acerto los tres casos basicos fallidos por el adaptador y el control de boton verde; el adaptador regresiono en tres peticiones en hebreo (verde, Edit y Close). La linea base stock archivada alcanzo 30/30 en pantallas basicas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU en FP32, con tabla de embeddings en BF16, segun la guia de reproduccion del autor; no se publican requisitos de VRAM ni de GPU.
- No cabe evaluar el consumo del adaptador aislado por su tamano nulo en el repo (0.0 GB) y la ausencia de datos sobre el modelo base.
- No se indica compatibilidad con A100, H100, RTX 4090 ni con GPU de consumo.
- Opciones de despliegue: el flujo verificado usa scripts propios (`evaluate.py`, `verify.py`) y la libreria `peft`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que no se probaron latencia en dispositivo, exportacion movil ni consumo de bateria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B Tile Lab (este adaptador) | No disponible (rank-one sobre gemma-4-E2B-it) | No disponible | 8/8 original, 8/8 emparejado, 27/30 basico | No disponible (base Apache 2.0) | Hugging Face + GitHub |
| Adaptador anterior de rango 16 | No disponible | No disponible | 4/8 en transferencia original | No disponible | No disponible |
| Gemma 4 E2B IT stock | No disponible | No disponible | 4/8 en transferencia original (elegia A siempre); 30/30 en basico archivo | Apache 2.0 | Hugging Face |

No hay modelos directamente comparables en la misma categoria fuera del ecosistema del propio experimento, por lo que la comparativa se limita a las variantes reportadas por el autor.

## Limitaciones y advertencias

- Todas las imagenes comparten un diseno sintetico simple; un 8/8 en cuatro pares no demuestra razonamiento visual general ni control fiable de Android.
- No se han probado apps reales, tareas multi-paso, absteccion, exportacion movil, latencia en dispositivo ni bateria.
- El adaptador regresiono en tres peticiones en hebreo (verde, Edit y Close): 12/15 frente a 30/30 de la linea base stock archivada en basicos.
- Puede alterar los logits de A/B en texto no relacionado del modelo base, segun advierte el autor.
- No debe conectarse su salida a un dispositivo real.
- La licencia del adaptador no esta declarada; la del modelo base es Apache 2.0 y los pesos base son una release separada.
- El adaptador no debe fusionarse con el modelo base, porque este comparte embeddings de entrada y salida; otras precisiones aparte de la referencia (FP32 con embeddings BF16) pueden cambiar las decisiones.
- El reparto en el repo es 0.0 GB y las descargas son 0: el proyecto carece de traccion comunitaria verificable.
- No hay datos sobre contexto maximo, sesgos generales ni comportamiento fuera de la tarea definida.

## Enlaces

- Hugging Face: https://huggingface.co/IamAxios/gemma-4-e2b-tile-lab
- Codigo y datos: https://github.com/tzachbon/gemma-tile-lab
- Guia de reproduccion: https://github.com/tzachbon/gemma-tile-lab/blob/c661f30d017060d942addb0c95fa4aef510d8d12/REPRODUCE.md
- Predicciones: https://github.com/tzachbon/gemma-tile-lab/tree/c661f30d017060d942addb0c95fa4aef510d8d12/results
- Revision de origen y evidencia: https://github.com/tzachbon/gemma-tile-lab/tree/c661f30d017060d942addb0c95fa4aef510d8d12
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Revision fijada del modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
