# GleefulWash/pi05_so101_model_5b

## Resumen

`GleefulWash/pi05_so101_model_5b` es un modelo vision-language-action (VLA) de tipo pi0.5, ajustado con LeRobot 0.7.0 para controlar un brazo robotico SO-101. Lo desarrolla el usuario de Hugging Face GleefulWash y deriva del modelo base `GleefulWash/pi05_so101_model_5`, que a su vez procede de `SiddharthMaramreddy/pi05_so101_box_tray` y, en ultima instancia, de `lerobot/pi05_base` (pi0.5 de Physical Intelligence).

El modelo resuelve una tarea concreta de manipulacion robotica: a partir de dos camaras (muneca y frontal, 640x480), las posiciones de seis articulaciones en grados (pinza 0-100) y una instruccion en lenguaje natural, predice 50 posiciones futuras de las articulaciones a 30 fps. Se entreno durante 24.000 pasos (batch 6, LoRA r=32) sobre 142 demostraciones del dataset `GleefulWash/so101_5_objects`.

Es relevante como ejemplo reproducible de fine-tuning de un VLA sobre hardware de bajo coste (SO-101), pero sus propios resultados muestran una adherencia limitada a la instruccion: la frase correcta produce la prediccion mas cercana al objeto adecuado solo el 38 % de las veces (azar: 20 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi0.5 (LeRobot `PI05Policy`); detalles internos no disponibles |
| Parametros totales | No disponible (el sufijo "5b" del nombre no esta verificado; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada: 2 imagenes 640x480, 6 posiciones articulares y una frase) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; repo de 9,8 GB) |
| Idiomas soportados | No disponible (instrucciones de entrenamiento en ingles: cinco frases fijas) |
| Licencia | Gemma (terminos de uso de Gemma) |
| Formato de pesos | safetensors (modelo fusionado en la raiz; adaptadores LoRA en `adapters/step_*`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de Physical Intelligence, un VLA que combina percepcion visual y comprension de lenguaje para emitir acciones motoras, implementada en la libreria LeRobot (`lerobot.policies.pi05.modeling_pi05.PI05Policy`). La entrada son dos camaras (muneca y frontal) a 640x480, seis posiciones articulares en grados con pinza en rango 0-100 y una frase; la salida son 50 posiciones articulares futuras a 30 fps. La informacion disponible no detalla la arquitectura interna (backbone, capas, mecanismo de atencion).

El entrenamiento se realizo con LeRobot 0.7.0 durante 24.000 pasos, batch de 6 y LoRA con rango 32, sobre 142 demostraciones de `GleefulWash/so101_5_objects`, partiendo de `GleefulWash/pi05_so101_model_5`. Se entreno con cinco frases exactas: `pick up the tape`, `pick up the blue box`, `pick up the red box`, `pick up the blackk box` (con la errata tal cual) y `pick up the juice box`. El repo publica el modelo fusionado en la raiz y los LoRA de cada checkpoint en `adapters/step_*`, que requieren los pesos de `model_5` junto con la lista de camaras y la normalizacion del `config.json` de este repo. No se menciona RLHF, DPO ni datos adicionales.

## Capacidades

- Generacion de acciones motoras para un brazo SO-101: 50 posiciones articulares futuras a 30 fps.
- Condicionamiento por lenguaje natural sobre cinco instrucciones de agarre entrenadas.
- Percepcion visual con dos camaras (muneca y frontal) a 640x480.
- Entrada de estado propioceptivo: 6 posiciones articulares en grados (pinza 0-100).
- Ejecucion via LeRobot (`PI05Policy.from_pretrained`).
- No disponible: tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, modo thinking, vision generativa, audio.

## Casos de uso

- Manipulacion de objetos en laboratorio: el modelo predice trayectorias de agarre de 50 pasos a 30 fps a partir de camaras y estado articular, adecuado para prototipos de pick-and-place con un SO-101 en banco de pruebas.
- Investigacion en VLA de bajo coste: sirve como punto de partida reproducible (LoRA r=32, 142 demos, 24.000 pasos) para estudiar el efecto de la condicion por lenguaje en politicas de imitacion.
- Base para fine-tuning especifico: al estar entrenado con una sola calibracion, camaras, mesa y objetos, es util como inicializacion para reentrenar con demos propias del mismo brazo.
- Evaluacion de seguimiento de instrucciones: con cinco frases fijas y una metrica publicada (38 % frente a 20 % de azar), permite medir mejoras en adherencia al lenguaje al comparar checkpoints (`model_5`, `model_5b`, `model_6`).
- Recoleccion de datos guiada: puede asistir en la generacion de trayectorias de referencia para ampliar datasets de demostraciones antes de entrenar un modelo mayor.
- Docencia y demostraciones de robotica: su integracion directa con LeRobot y el panel/guia del repositorio del autor facilitan montar una demo de VLA en un brazo SO-101.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Error medio de agarre predicho (78 demos nuevas, layouts no vistos) | 3,3 grados por articulacion | No disponible |
| Frase correcta produce la prediccion mas cercana al objeto | 38 % | Azar: 20 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 9,8 GB en safetensors; el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre "5b".
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.7.0 con `PI05Policy.from_pretrained("GleefulWash/pi05_so101_model_5b")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (la salida se define a 30 fps, 50 posiciones futuras por prediccion).

## Comparativa con modelos similares

| Modelo | Tipo | Origen | Licencia | Notas |
|---|---|---|---|---|
| `GleefulWash/pi05_so101_model_5b` | VLA pi0.5 para SO-101 | Fine-tune de `model_5` | Gemma | 24.000 pasos, LoRA r=32, 142 demos; 38 % de acierto de instruccion |
| `GleefulWash/pi05_so101_model_6` | VLA pi0.5 para SO-101 | Continuacion de `model_5b` | Gemma | Segun el autor, sigue la frase aproximadamente el doble de veces |
| `GleefulWash/pi05_so101_model_5` | VLA pi0.5 para SO-101 | Modelo base de `model_5b` | Gemma | Requerido para cargar los adaptadores LoRA de `model_5b` |
| `SiddharthMaramreddy/pi05_so101_box_tray` | VLA pi0.5 para SO-101 | Fine-tune de `lerobot/pi05_base` | No disponible | Ancestro del linaje de `model_5b` |
| `lerobot/pi05_base` | VLA pi0.5 base | Physical Intelligence / LeRobot | No disponible | Modelo fundacional del linaje |

No se dispone de datos comparativos de parametros, contexto ni benchmarks para el resto de modelos de la tabla.

## Limitaciones y advertencias

- Adherencia limitada a la instruccion: solo el 38 % de las veces la frase correcta genera la prediccion mas cercana al objeto (azar: 20 %); el autor atribuye esto a que la mayoria de layouts de entrenamiento se grabaron con una sola frase.
- Sobreajuste al entorno: entrenado con un unico brazo, su calibracion, posiciones de camara, mesa y objetos; se espera tener que hacer fine-tuning con demos propias antes de usarlo en otro sitio.
- Vocabulario cerrado: solo cinco frases exactas, incluida la errata `pick up the blackk box`; no hay evidencia de generalizacion a otras instrucciones o idiomas.
- Error de agarre de 3,3 grados por articulacion de media en layouts no vistos.
- Riesgo de seguridad en hardware real: el autor recomienda limitar la velocidad y mantener la mano cerca del boton de parada.
- Licencia Gemma: aplicar los terminos de uso de Gemma; revisar restricciones para uso comercial.
- Los adaptadores LoRA en `adapters/step_*` requieren los pesos de `GleefulWash/pi05_so101_model_5` y el `config.json` de este repo (lista de camaras y normalizacion); no son autocontenidos.
- El recuento de parametros del repo no esta verificado; no inferir tamano de pesos ni VRAM del sufijo "5b".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GleefulWash/pi05_so101_model_5b
- Modelo base: https://huggingface.co/GleefulWash/pi05_so101_model_5
- Modelo siguiente: https://huggingface.co/GleefulWash/pi05_so101_model_6
- Modelo `black_box_v1`: https://huggingface.co/GleefulWash/pi05_so101_black_box_v1
- Modelo ancestro: https://huggingface.co/SiddharthMaramreddy/pi05_so101_box_tray
- Modelo fundacional: https://huggingface.co/lerobot/pi05_base
- Dataset principal: https://huggingface.co/datasets/GleefulWash/so101_5_objects
- Dataset `so101_black_box`: https://huggingface.co/datasets/GleefulWash/so101_black_box
- Codigo, panel y guia: https://github.com/Tushaarkolipakula/LeRobot
