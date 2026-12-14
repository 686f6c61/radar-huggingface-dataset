# GleefulWash/pi05_so101_model_6

## Resumen

model_6 es un modelo de vision-lenguaje-accion (VLA) de tipo pi0.5 ajustado con LeRobot 0.7.0 para el brazo robotico SO-101. Lo desarrolla el usuario GleefulWash como continuacion de su familia de modelos pi05_so101, partiendo de model_5b y entrenando sobre 173 demostraciones del dataset so101_5_objects. El modelo traduce una imagen de camara (muneca y frontal, 640x480), las posiciones articulares actuales y una instruccion en lenguaje natural a una secuencia de 50 posiciones articulares futuras a 30 fps.

Se trata de un fine-tuning con LoRA (r=32) sobre el modelo base pi05_base de Physical Intelligence, que a su vez es un transformer VLA que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones. El interes practico esta en que es un ejemplo reproducible de adaptacion de un VLA generalista a un brazo de bajo coste (SO-101) mediante un dataset pequeno, y en que documenta metricas de evaluacion honestas sobre layouts no vistos.

El modelo es experimental: no hay tasa de exito medida en el brazo real, solo predicciones sobre imagenes grabadas, y esta entrenado para un unico brazo con su calibracion, camaras, mesa y objetos concretos. Es relevante para quien investigue VLA de bajo coste, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi0.5 (transformer con codificador visual, modelo de lenguaje y decodificador de acciones) |
| Parametros totales | no disponible (el recuento sin verificar; no se infiere de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 2 camaras 640x480, 6 posiciones articulares, una frase) |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizar publicados) |
| Idiomas soportados | no disponible (instrucciones en ingles, cinco frases fijas de entrenamiento) |
| Licencia | gemma (terminos de uso de Gemma) |
| Formato de pesos | safetensors (repo de 10.0 GB; raiz con modelo fusionado completo y `adapters/step_*` con LoRA por checkpoint) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de Physical Intelligence, un VLA que procesa observaciones multimodales (imagenes de camara de muneca y frontal a 640x480, seis posiciones articulares en grados con pinza 0-100) junto con una instruccion textual, y genera 50 posiciones articulares futuras a 30 fps. El ajuste se realizo con LeRobot 0.7.0 mediante LoRA de rango 32 y tamano de batch 6, durante 17.317 pasos, sobre 173 demostraciones del dataset so101_5_objects. El punto de partida fue model_5b, y los pesos publicados corresponden al checkpoint 12.990, seleccionado como el mejor de los cuatro ultimos sobre demostraciones excluidas del entrenamiento.

La innovacion principal es metodologica: es el primer modelo de la familia entrenado con layouts grabados usando las cinco frases completas de instruccion (`pick up the tape`, `pick up the blue box`, `pick up the red box`, `pick up the blackk box`, `pick up the juice box`). El repo incluye tanto el modelo fusionado completo en la raiz como los adaptadores LoRA de cada checkpoint en `adapters/step_*`, que requieren los pesos de model_5b junto con la lista de camaras y la normalizacion del `config.json` de este repo. No se detalla la composicion del dataset ni si hubo RLHF o DPO; no disponible.

## Capacidades

- Generacion de acciones roboticas: predice 50 posiciones articulares futuras a 30 fps a partir de observaciones visuales y articulares.
- Seguimiento de instrucciones en lenguaje natural: cinco frases de entrenamiento con nombres de objeto concretos (cinta, caja azul, caja roja, caja negra, caja de zumo).
- Generalizacion parcial a variaciones de frase: evaluado tambien con la formulacion alternativa `grab the ...`, con resultados inferiores pero no nulos.
- Percepcion visual multimodal: usa dos camaras (muneca y frontal) a 640x480.
- Control de brazo SO-101: seis articulaciones con pinza en rango 0-100.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, vision general, audio ni modo de razonamiento extendido; es un modelo especifico de control robotico.

## Casos de uso

- Investigacion en VLA de bajo coste: sirve como referencia reproducible de como ajustar pi0.5 a un brazo SO-101 con 173 demostraciones y LoRA r=32, util para comparar tecnicas de fine-tuning en robotica de escritorio.
- Picking guiado por lenguaje en laboratorio: dado un layout conocido y una de las cinco frases de entrenamiento, el modelo predice una trayectoria hacia el objeto nombrado, con un 63% de acierto desde la imagen inicial en layouts no vistos.
- Base para fine-tuning propio: al estar publicado como modelo fusionado mas adaptadores LoRA, se puede reajustar sobre demostraciones de otro brazo, mesa u objetos antes de desplegarlo.
- Evaluacion de robustez a variaciones de instruccion: permite medir como cambia el comportamiento al reformular la orden (`grab the ...` frente a `pick up the ...`), util para estudiar sensibilidad al lenguaje en VLA.
- Prototipado de pipelines LeRobot: la integracion directa con `PI05Policy.from_pretrained` facilita montar demos de inferencia y comparar checkpoints de la familia (model_5, model_5b, model_6).
- Estudio de generalizacion a layouts: con metricas de distancia a la trayectoria y a la pose de agarre humana, sirve para analizar cuanto generaliza un VLA entrenado con pocos datos a mesas no vistas.
- Docencia y divulgacion: ejemplo documentado de extremo a extremo (dataset, entrenamiento, evaluacion y limitaciones) para explicar el ciclo de vida de un modelo robotico.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre grabaciones: 10 demostraciones de 2 layouts de mesa no vistos en entrenamiento.

| Metrica | model_5b | model_6 |
|---|---|---|
| Acierto de ir al objeto nombrado desde la imagen inicial (250 predicciones, azar 20%) | 31% | 63% |
| Mismo test con otras palabras (`grab the ...`, 100 predicciones) | 43% | 59% |
| Distancia a la trayectoria humana (grados por articulacion) | 3,64 | 3,01 |
| Distancia a la pose de agarre humana (grados por articulacion) | 2,80 | 2,36 |

Acierto por objeto en model_6: cinta 84%, caja de zumo 78%, caja roja 56%, caja negra 50%, caja azul 48%. Son predicciones sobre imagenes grabadas; no hay tasa de exito medida en el brazo real y solo se evaluaron dos layouts.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 10,0 GB en safetensors; el recuento de parametros no esta verificado y no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real del modelo pi0.5 base y de la cuantizacion, dato no publicado.
- Opciones de despliegue: LeRobot 0.7.0 mediante `PI05Policy.from_pretrained` (libreria `lerobot`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible. La salida es de 50 posiciones articulares a 30 fps, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GleefulWash/pi05_so101_model_6 | VLA pi0.5 fine-tuned (LoRA r=32) | no disponible | no disponible | 63% acierto objeto (layouts no vistos) | gemma | Hugging Face, 0 descargas |
| GleefulWash/pi05_so101_model_5b | VLA pi0.5 fine-tuned (modelo base de este) | no disponible | no disponible | 31% acierto objeto | gemma | Hugging Face |
| SiddharthMaramreddy/pi05_so101_box_tray | VLA pi0.5 fine-tuned (origen de la familia) | no disponible | no disponible | no disponible | gemma | Hugging Face |
| lerobot/pi05_base | VLA pi0.5 base de Physical Intelligence | no disponible | no disponible | no disponible | gemma | Hugging Face |

## Limitaciones y advertencias

- Sin tasa de exito medida en el brazo real: todas las metricas son predicciones sobre imagenes grabadas, no ejecuciones fisicas.
- Evaluacion muy limitada: solo 10 demostraciones y 2 layouts no vistos; el propio autor lo califica de test pequeno.
- Sobreajuste al entorno: entrenado con un unico brazo, su calibracion, posiciones de camara, mesa y objetos concretos; se espera que requiera fine-tuning en cualquier otro montaje.
- Vocabulario de instrucciones cerrado: solo cinco frases de entrenamiento; el rendimiento cae con reformulaciones (59% frente a 63%).
- Idiomas: no disponible; las instrucciones estan en ingles y no se documenta soporte multilingue.
- Riesgo de alucinacion de acciones: como cualquier VLA, puede predecir trayectorias plausibles pero incorrectas, especialmente ante objetos o layouts fuera de distribucion.
- Sesgos: no documentados; el dataset es pequeno y especifico, por lo que puede heredar sesgos de las demostraciones humanas.
- Restricciones de licencia: se aplican los terminos de uso de Gemma; conviene revisarlos antes de cualquier uso comercial.
- Seguridad fisica: el autor recomienda limitar la velocidad y mantener una mano cerca del boton de parada al ejecutarlo en un brazo real.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un modelo validado para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GleefulWash/pi05_so101_model_6
- Modelo base (model_5b): https://huggingface.co/GleefulWash/pi05_so101_model_5b
- Modelo anterior (model_5): https://huggingface.co/GleefulWash/pi05_so101_model_5
- Modelo black_box_v1: https://huggingface.co/GleefulWash/pi05_so101_black_box_v1
- Dataset so101_5_objects: https://huggingface.co/datasets/GleefulWash/so101_5_objects
- Dataset so101_black_box: https://huggingface.co/datasets/GleefulWash/so101_black_box
- Codigo, panel y guia: https://github.com/Tushaarkolipakula/LeRobot
- Modelo de origen de la familia: https://huggingface.co/SiddharthMaramreddy/pi05_so101_box_tray
- Modelo pi0.5 base de Physical Intelligence: https://huggingface.co/lerobot/pi05_base
