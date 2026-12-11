# flarewick/xlerobot-fold-towel-xvla-skill-1-20261208-10k

## Resumen

XLeRobot fold-towel X-VLA skill 1 es un checkpoint de politica robotica (vision-language-action, VLA) obtenido por ajuste fino del modelo base `lerobot/xvla-base`. Lo publica el usuario `flarewick` en Hugging Face y esta especializado en una unica tarea bimanual: doblar una toalla plana por la mitad una sola vez, siguiendo la instruccion en chino `将平铺的毛巾对折一次` ("doblar la toalla extendida por la mitad una vez"). El checkpoint corresponde al paso 10.000 de un entrenamiento de 20.000 pasos sobre 50 demostraciones bimanuales.

El modelo consume la instruccion de tarea, tres flujos RGB (camara superior, muneca izquierda y muneca derecha) y un estado articular de 12 dimensiones, y predice acciones tambien de 12 dimensiones. Con 879.687.256 parametros (unos 880 millones) y un repositorio de 1,8 GB en formato safetensors, es un modelo de escala media pensado para inferencia en robot real, no para generacion de texto general.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de ajuste fino de X-VLA con LeRobot para una habilidad manipulativa concreta, y como punto de partida para quien quiera replicar el pipeline (dataset, tokenizer BART, processor y pesos en un mismo repositorio). No es un modelo de proposito general ni un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (X-VLA) sobre transformer; detalles internos no disponibles |
| Parametros totales | 879.687.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | instruccion de entrenamiento en chino (`将平铺的毛巾对折一次`); cobertura multilingue no disponible |
| Licencia | no disponible en los metadatos; los pesos upstream de X-VLA y el tokenizer BART se distribuyen bajo Apache 2.0 (ver `LICENSE.upstream.txt`) |
| Formato de pesos | safetensors (libreria `lerobot`) |
| Entradas | instruccion de tarea + RGB superior + RGB muneca izquierda + RGB muneca derecha + estado articular de 12 dimensiones |
| Salidas | accion de 12 dimensiones |
| Pasos de entrenamiento | 10.000 (checkpoint) de una ejecucion de 20.000 pasos |
| Datos de ajuste | 50 demostraciones bimanuales del dataset `sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-1-20261208` |
| Modelo base | `lerobot/xvla-base` |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `lerobot/xvla-base`, un modelo vision-language-action de la familia X-VLA. La politica recibe como entrada una instruccion en lenguaje natural junto con tres vistas RGB (camara superior y las dos muñecas) y un vector de estado articular de 12 dimensiones, y emite un vector de accion de 12 dimensiones. El repositorio incluye pesos, tokenizer y processor para inferencia con LeRobot; el tokenizer procede de BART (`facebook/bart-large`), lo que sugiere el uso de codificacion de texto estilo BART para la instruccion.

El ajuste fino se realizo sobre 50 demostraciones bimanuales de una unica habilidad (doblar una toalla por la mitad). El checkpoint publicado corresponde al paso 10.000 de una ejecucion de 20.000 pasos, es decir, un punto intermedio del entrenamiento. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de lo indicado en la model card.

## Capacidades

- Manipulacion robotica bimanual: predice acciones de 12 dimensiones a partir de estado articular y tres vistas RGB.
- Seguimiento de instrucciones en lenguaje natural: la tarea se especifica con una frase (en los datos de entrenamiento, en chino).
- Fusion vision-lenguaje-accion: combina imagenes de camara superior y de ambas muñecas con la instruccion para generar la accion.
- Especializacion en una unica habilidad: doblar una toalla plana por la mitad una vez.
- Integracion con LeRobot: el repositorio incluye tokenizer y processor listos para inferencia con la libreria `lerobot`.
- No se documentan capacidades de tool calling, agentes multi-paso, generacion de texto general, codigo, matematicas, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en VLA: servir como referencia reproducible de ajuste fino de X-VLA sobre una habilidad concreta, comparando el checkpoint de 10.000 pasos con el de 20.000 para estudiar la evolucion del aprendizaje.
- Evaluacion de politicas bimanuales: usar el modelo como baseline en experimentos de doblado de toallas con dos brazos, midiendo tasa de exito y precision de agarre.
- Prototipado en robot real con LeRobot: desplegar la politica en un XLeRobot equipado con camara superior y camaras en munecas para validar el pipeline completo de inferencia.
- Generacion de datos sinteticos o aumento de dataset: ejecutar la politica para producir trayectorias adicionales que amplien el dataset de 50 demostraciones.
- Docencia y divulgacion: ejemplo didactico de como se estructura un repositorio LeRobot (pesos, tokenizer, processor y configuracion) para una tarea manipulativa.
- Estudio de robustez ante instrucciones: evaluar como responde la politica a variaciones de la frase de instruccion (por ejemplo, en castellano) para medir la sensibilidad al texto de entrada.
- Base para ajuste fino posterior: punto de partida para entrenar variantes de la misma habilidad con mas demostraciones o con variaciones de la toalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 879,7 M de parametros, los pesos en fp32 ocupan aproximadamente 3,5 GB y en fp16/bf16 unos 1,8 GB; a ello hay que sumar el coste de los tres flujos RGB y del encoder de texto, no cuantificado en la informacion disponible.
- GPU recomendadas: no disponibles de forma explicita; por tamano, una GPU consumer con 8-12 GB de VRAM (por ejemplo, RTX 3060, RTX 4070, RTX 4090) deberia ser suficiente en fp16, aunque no se confirma en la model card.
- Cabe en GPU consumer: probable por el tamano del modelo, sin confirmacion oficial.
- Opciones de despliegue: inferencia con LeRobot (libreria indicada en el repositorio); soporte de vLLM, llama.cpp, Ollama o TGI no disponible (son motores orientados a LLM, no a politicas VLA).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flarewick/xlerobot-fold-towel-xvla-skill-1-20261208-10k | 879,7 M | no disponible | doblado de toalla bimanual | no disponible (upstream Apache 2.0) | Hugging Face, 0 descargas |
| lerobot/xvla-base | no disponible | no disponible | VLA generalista (base) | Apache 2.0 | Hugging Face |
| Otros checkpoints de la misma ejecucion (paso 20.000) | no disponible | no disponible | misma habilidad | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo altamente especializado: solo se ha entrenado para doblar una toalla plana por la mitad una vez; no generaliza a otras tareas sin nuevo ajuste fino.
- Instruccion de entrenamiento en chino: el comportamiento ante instrucciones en otros idiomas no esta documentado.
- Dataset pequeno: 50 demostraciones bimanuales, lo que limita la diversidad de condiciones (iluminacion, tipo de toalla, posicion inicial).
- Checkpoint intermedio: corresponde al paso 10.000 de 20.000, por lo que puede estar por debajo del rendimiento del checkpoint final.
- Licencia no declarada en los metadatos: aunque los pesos upstream y el tokenizer son Apache 2.0, la licencia del checkpoint ajustado no se especifica; conviene revisar `LICENSE.upstream.txt` antes de un uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de exito ni de robustez.
- Riesgo de alucinacion en el sentido de acciones incorrectas o inseguras en robot real: requiere supervision y limites de seguridad en el entorno fisico.
- Sin datos sobre sesgos, contexto maximo ni cuantizaciones soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flarewick/xlerobot-fold-towel-xvla-skill-1-20261208-10k
- Modelo base X-VLA: https://huggingface.co/lerobot/xvla-base
- Tokenizer BART: https://huggingface.co/facebook/bart-large
- Dataset de entrenamiento: https://huggingface.co/datasets/sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-1-20261208
- Licencia upstream (referenciada en el repositorio): `LICENSE.upstream.txt` dentro del repositorio del modelo
