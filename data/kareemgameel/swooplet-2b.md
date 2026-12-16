# kareemgameel/Swooplet-2B

## Resumen

Swooplet-2B es un modelo multimodal de tipo image-text-to-text especializado en computer use y GUI grounding, desarrollado por el usuario kareemgameel a partir del modelo base mPLUG/GUI-Owl-1.5-2B-Instruct. Su funcion es recibir una captura de pantalla junto con una instruccion en lenguaje natural y devolver las coordenadas del punto donde hacer clic, actuando como el componente de percepcion de un agente que controla un ordenador.

El modelo cuenta con 1.720.574.976 parametros (aproximadamente 1,7 mil millones) y se distribuye en formato GGUF cuantizado a 4 bits (Q4_K_M) junto con un proyector visual mmproj en Q8_0, lo que reduce el peso en disco a unos 1,55 GB y permite ejecutarlo en un Apple M1 con 8 GB de RAM usando llama.cpp. La longitud de contexto configurada en los ejemplos de uso es de 2048 tokens.

Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en local para tareas de automatizacion de interfaces graficas, sin depender de APIs en la nube. Es un modelo de primera version y con alcance limitado: solo esta entrenado y validado para clics, no para desplazamiento, escritura o pulsaciones de teclado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal mPLUG/GUI-Owl-1.5-2B-Instruct) |
| Parametros totales | 1.720.574.976 (aprox. 1,7 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (segun configuracion de llama-server en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M para el modelo y Q8_0 para el proyector visual (mmproj) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 1,6 GB |
| Dataset de entrenamiento | ServiceNow/GroundCUA |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Se trata de un modelo multimodal image-text-to-text derivado de mPLUG/GUI-Owl-1.5-2B-Instruct, con un componente visual (proyector mmproj) que se mantiene sin cambios respecto al modelo original y un componente de lenguaje cuantizado a 4 bits. El modelo base tiene aproximadamente 1,7 mil millones de parametros.

El ajuste se realizo sobre el dataset ServiceNow/GroundCUA, orientado a grounding de interfaces graficas. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovacion practica destacable, el modelo se distribuye con un system prompt de entrenamiento que debe usarse literalmente y con un formato de salida basado en tool call (`computer_use` con accion `left_click` y coordenadas), lo que facilita su integracion en pipelines de agentes. Tambien se menciona un modo `fast=True` que preinicia la respuesta para que el modelo solo escriba la posicion, reduciendo la latencia.

## Capacidades

- Generacion de coordenadas de clic a partir de una captura de pantalla y una instruccion en lenguaje natural (GUI grounding).
- Soporte de tool calling mediante el formato `computer_use` con accion `left_click` y coordenadas.
- Capacidad multimodal de entrada image-text-to-text: procesa imagenes PNG codificadas en base64 junto con texto.
- Modo de respuesta rapida (`fast=True`) que reduce el tiempo de generacion al preiniciar la salida.
- Capacidad de reutilizacion de pantalla ya leida: si la captura se envia antes de la instruccion, la respuesta puede darse en menos de medio segundo.
- Soporte multilingue limitado al ingles.
- No soporta de forma fiable desplazamiento (scroll), escritura (typing) ni pulsaciones de teclado (key presses): en las pruebas realizadas responde con un clic a la mayoria de esas ordenes.

## Casos de uso

- Automatizacion de escritorio local: el modelo puede recibir una captura de pantalla y una instruccion como "haz clic en el boton de guardar" y devolver las coordenadas exactas, permitiendo controlar aplicaciones de escritorio sin conexion a la nube gracias a su ejecucion en llama.cpp.
- Agentes de computer use en entornos con privacidad: al ejecutarse completamente offline en un Apple M1 con 8 GB, es adecuado para escenarios donde las capturas de pantalla no pueden salir del dispositivo, como entornos corporativos o sanitarios.
- Asistencia por voz en el escritorio: combinado con un modelo speech-to-text como Whisper tiny, puede convertir ordenes habladas en clics; la model card reporta 4 de 8 comandos correctos en una prueba pequena con la voz integrada de Mac.
- Pruebas automatizadas de interfaces: puede integrarse en pipelines de QA para localizar elementos de la interfaz a partir de descripciones en lenguaje natural, sustituyendo selectores fragiles basados en DOM en aplicaciones nativas.
- Prototipado rapido de agentes GUI: su formato de salida basado en tool call y su system prompt incluido facilitan la integracion en frameworks de agentes para validar ideas de automatizacion antes de invertir en modelos mayores.
- Investigacion en GUI grounding: al ser un modelo pequeno y con licencia MIT, sirve como linea base reproducible para experimentos de grounding de interfaces en entornos con recursos limitados.
- Automatizacion de tareas repetitivas de escritorio en equipos modestos: con un consumo de unos 2,2 GB de memoria grafica y 1,55 GB de disco, puede desplegarse en portatiles con 8 GB de RAM para tareas de clic sobre elementos identificados visualmente.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron con los pesos en precision completa sobre una Colab T4, con capturas de 1 megapixel y el mismo conjunto de clics para ambos modelos:

| Test | Clics | GUI-Owl-1.5-2B original | Swooplet-2B | Corregidos | Rotos |
|---|---|---|---|---|---|
| ScreenSpot-v2, escritorio | 120 | 111 (92,5 %) | 113 (94,2 %) | 3 | 1 |
| GroundCUA, pantallas no vistas | 80 | 49 (61,3 %) | 57 (71,3 %) | 10 | 2 |

Notas de la model card sobre estos datos:

- La mejora en GroundCUA es probablemente real (prueba pareada exacta, p = 0,04), pero con 80 clics su magnitud es incierta.
- La diferencia en ScreenSpot-v2 es demasiado pequena para considerarse una mejora.
- Se planificaron 534 clics; la sesion gratuita de GPU termino tras 200, seleccionados en orden aleatorio.
- Las pantallas no vistas de GroundCUA provienen de las mismas aplicaciones que los datos de entrenamiento, por lo que se espera una mejora menor en otras aplicaciones.
- El archivo cuantizado a 4 bits no ha sido evaluado en estas pruebas y puede ser ligeramente menos preciso que los pesos evaluados.
- Con capturas de 2 megapixeles, el modelo original obtuvo 301 de 334 (90,1 %) en ScreenSpot-v2 escritorio y 123 de 200 (61,5 %) en GroundCUA.

Pruebas de otras acciones con el archivo de 4 bits en un Mac (10 comandos en 3 pantallas):

| Accion | Aciertos |
|---|---|
| Desplazamiento (scroll) | 2 de 12 |
| Escritura (typing) | 1 de 9 |
| Pulsaciones de teclado | 2 de 9 |

La mayoria de los fallos consistio en responder con un clic en lugar de la accion solicitada. El modelo original no se evaluo en esta prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB de memoria grafica (2,3 GB como maximo) con el archivo de 4 bits y capturas de 0,6 megapixeles; la caida de memoria libre medida fue de unos 2,6 GB.
- GPU recomendadas: no se han probado tarjetas NVIDIA; segun el consumo de memoria, una tarjeta con 4 GB deberia ser suficiente. En Mac, un Apple M1 con 8 GB funciona si se cierran otras aplicaciones pesadas; 16 GB es mas comodo.
- Cabe en GPU de consumo: si, en equipos con al menos 4 GB de VRAM o en Apple Silicon con 8 GB o mas.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con los archivos `Swooplet-2B.Q4_K_M.gguf` y `Swooplet-2B.mmproj-Q8_0.gguf`; el ejemplo de la model card usa `-c 2048 -np 1 -ngl 99 -b 512 -ub 256 --cache-ram 0 --image-max-tokens 1100 --port 8091`.
- Latencia y throughput estimados: con el archivo de 4 bits en un Apple M1 (GPU de 8 nucleos, 8 GB) y llama.cpp 0.9.0, los tiempos medianos por clic con 10 capturas son: 6,25 s (pantalla nueva, respuesta completa) y 0,48 s (pantalla ya leida, respuesta corta) a 1,0 megapixel; 3,85 s y 0,44 s a 0,6 megapixel; 2,57 s y 0,42 s a 0,35 megapixel. Con pesos en precision completa en una Colab T4, unos 3 segundos por clic a 1 megapixel.
- Uso de disco: 1,55 GB.
- Uso de GPU: aproximadamente 94 % en rafagas cortas mientras responde.
- Consumo en vatios: no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 escritorio (1 MP) | GroundCUA no visto (1 MP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Swooplet-2B | 1,72 B | 2048 tokens (config. de ejemplo) | 94,2 % (113/120) | 71,3 % (57/80) | MIT | GGUF en Hugging Face |
| GUI-Owl-1.5-2B-Instruct (base) | no disponible | no disponible | 92,5 % (111/120) | 61,3 % (49/80) | no disponible | Hugging Face (modelo base) |
| Otras alternativas de GUI grounding | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa documentada es frente a su modelo base, mPLUG/GUI-Owl-1.5-2B-Instruct, evaluado en las mismas condiciones. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance limitado a clics: el modelo no esta listo para desplazamiento, escritura ni pulsaciones de teclado; en las pruebas acerto 2 de 12 desplazamientos, 1 de 9 escrituras y 2 de 9 pulsaciones. Hasta que exista una version entrenada para estas acciones, la aplicacion debe gestionar esas ordenes por su cuenta.
- Riesgo de alucinacion de accion: la mayoria de los fallos en acciones distintas del clic consistio en devolver un clic en lugar de la accion solicitada.
- Evaluacion incompleta: solo se completaron 200 de los 534 clics planificados por el limite de la sesion gratuita de GPU.
- Generalizacion incierta: las pantallas no vistas de GroundCUA provienen de las mismas aplicaciones que los datos de entrenamiento, por lo que la mejora esperada en otras aplicaciones es menor.
- El archivo cuantizado a 4 bits no ha sido evaluado en los benchmarks publicados y puede ser ligeramente menos preciso.
- Idiomas: solo ingles; no hay soporte documentado para otros idiomas.
- Contexto: la configuracion de ejemplo usa 2048 tokens, lo que limita el tamano de las capturas y el historial de conversacion.
- Dependencia de un system prompt concreto: la model card indica que debe usarse exactamente el `system_prompt.txt` incluido en el repositorio.
- Pruebas de voz muy limitadas: 4 de 8 comandos correctos con Whisper tiny y la voz integrada de Mac, sin pruebas con hablantes reales.
- Licencia MIT: permite uso comercial, pero el modelo base y el dataset de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- Estado de primera version: el propio autor lo declara como version inicial, por lo que no se recomienda su uso en produccion sin validacion adicional.
- No se han medido el consumo en vatios ni el rendimiento en tarjetas NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kareemgameel/Swooplet-2B
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/ServiceNow/GroundCUA
- llama.cpp: https://github.com/ggml-org/llama.cpp
