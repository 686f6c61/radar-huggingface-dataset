# 075-pintu/shelfroute-tfidf-router

## Resumen

ShelfRoute local classifier es un modelo de clasificacion de texto desarrollado por el usuario 075-pintu que enruta mensajes de circulacion de bibliotecas publicas en ingles hacia siete flujos de trabajo del personal. Se trata de un clasificador TF-IDF con capa softmax entrenado localmente sobre 84 ejemplos sinteticos, que devuelve como salida una ruta y el siguiente paso asociado en formato JSON.

El modelo no es una red neuronal profunda ni un transformer: es un clasificador lineal sobre caracteristicas TF-IDF implementado en JavaScript (Node.js 20 o superior) con los pesos almacenados en un fichero `model.json`. Su proposito es servir como prototipo local de enrutamiento que recomienda un flujo de trabajo sin modificar registros de la biblioteca ni determinar elegibilidad.

Es relevante como ejemplo de clasificador ligero, auditable y desplegable sin infraestructura de GPU, util para tareas de enrutamiento interno con vocabulario cerrado. El autor advierte explicitamente de que los pesos no provienen de AutoScientist (el entrenamiento no se completo) y de que las ejecuciones de Adaption Adaptive Data quedaron pendientes en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal TF-IDF + softmax (no es un transformer) |
| Parametros totales | No disponible (pesos en `model.json`: vocabulario, IDF, pesos y sesgos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (pesos en JSON, sin cuantizacion) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (`model.json`) con implementacion de inferencia en JavaScript (`router.mjs`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto clasico basado en representacion TF-IDF seguida de una capa softmax. La extraccion de caracteristicas y la inferencia estan implementadas en `router.mjs`, con un punto de entrada de linea de comandos en `predict.mjs`. Los pesos (vocabulario, frecuencias inversas de documento, pesos y sesgos) se serializan en `model.json`.

El entrenamiento se realizo localmente sobre 84 ejemplos sinteticos en ingles, repartidos entre `training.jsonl`, `heldout.jsonl` y `stress.jsonl`. El autor indica que las ejecuciones de Adaption Adaptive Data quedaron pendientes y que el entrenamiento con AutoScientist no se completo, por lo que los pesos y puntuaciones publicados no proceden de AutoScientist. No se documenta uso de RLHF, DPO ni tecnicas de ajuste por preferencias.

## Capacidades

- Clasificacion de mensajes de circulacion de bibliotecas publicas en ingles hacia siete rutas o flujos de trabajo del personal.
- Devolucion de la ruta asignada junto con el siguiente paso asociado en formato JSON.
- Inferencia local en Node.js 20 o superior sin dependencias de GPU.
- Ejecucion mediante linea de comandos (`node predict.mjs "..."`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Enrutamiento de solicitudes de renovacion de prestamos: el clasificador recibe el mensaje del usuario y devuelve la ruta de personal correspondiente junto con el siguiente paso, permitiendo derivar la solicitud a la cola adecuada sin intervencion manual inicial.
- Triaje de mensajes de circulacion en mostrador: integrado en una herramienta interna de biblioteca, clasifica mensajes entrantes en una de las siete categorias de flujo de trabajo para que el personal priorice la atencion.
- Prototipo de automatizacion de bandeja de entrada: al ejecutarse localmente con Node.js, permite validar el enfoque de enrutamiento por palabras clave ponderadas antes de invertir en un modelo mayor.
- Clasificacion previa a revision humana: el modelo sugiere una ruta y un siguiente paso, pero el personal revisa la sugerencia antes de actuar, lo que encaja con la advertencia del autor sobre peticiones simultaneas y politicas locales.
- Banco de pruebas de comparacion con lineas base: el propio autor lo usa frente a una linea base de reglas por palabras clave (52/70 frente a 67/70 en holdout), por lo que sirve como referencia para evaluar clasificadores mas complejos en la misma tarea.
- Despliegue en entornos sin GPU: al ser un fichero JSON con inferencia en JavaScript, puede ejecutarse en cualquier maquina con Node.js 20, incluidos portatiles y servidores de baja capacidad.
- Ejemplo educativo de pipeline TF-IDF + softmax: util para demostrar extraccion de caracteristicas, entrenamiento y evaluacion con conjuntos sinteticos en un contexto reproducible.

## Benchmarks y rendimiento

| Prueba sintetica | Linea base por palabras clave | Clasificador local |
|---|---:|---:|
| Holdout, 70 casos | 52/70 | 67/70 |
| Conjunto de estres, 35 casos | 18/35 | 31/35 |

El autor advierte de que los mensajes de entrenamiento y prueba fueron escritos por la misma persona, que los conjuntos son pequenos y pueden compartir patrones de redaccion, y que los resultados no establecen precision sobre trafico real de usuarios. La linea base por palabras clave es un comparador basado en reglas, no un modelo de lenguaje preentrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: si, siempre que disponga de Node.js 20 o superior.
- Opciones de despliegue: ejecucion directa con `node predict.mjs "..."`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShelfRoute local classifier | No disponible (TF-IDF + softmax) | No disponible | 67/70 holdout, 31/35 estres | Apache-2.0 | Hugging Face, pesos en JSON |
| Linea base por palabras clave (comparador del autor) | Reglas | No aplica | 52/70 holdout, 18/35 estres | No disponible | Incluida como comparador en la evaluacion |
| Modelos de clasificacion de texto preentrenados (p. ej. familia BERT) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos en la informacion proporcionada para comparar con alternativas preentrenadas de clasificacion de texto.

## Limitaciones y advertencias

- Todos los datos son sinteticos y exclusivamente en ingles; no hay evidencia de generalizacion a mensajes reales de usuarios.
- Los conjuntos de entrenamiento y prueba fueron redactados por el mismo autor, por lo que pueden compartir patrones de redaccion y sobreestimar el rendimiento.
- El clasificador puede realizar sugerencias de enrutamiento incorrectas.
- Las peticiones simultaneas y las diferencias de politica local requieren revision humana.
- El modelo recomienda un flujo de trabajo, pero no modifica registros de la biblioteca ni determina elegibilidad.
- Los pesos publicados no provienen de AutoScientist; las ejecuciones de Adaption Adaptive Data quedaron pendientes en el momento de la publicacion.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos en ingles la cobertura linguistica y de vocabulario es limitada.
- Licencia Apache-2.0: permite uso comercial con las condiciones de la licencia, incluida la conservacion del aviso de copyright y la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/075-pintu/shelfroute-tfidf-router
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
