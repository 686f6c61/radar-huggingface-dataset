# ebsco/TML-d24-varloop-crop-game-lora

## Resumen

TML-d24-varloop-crop-game-lora es un adaptador LoRA para el modelo multimodal thinkingmachines/TML-d24-varloop-research, publicado por el usuario ebsco en Hugging Face. Su proposito es el GUI grounding: dada una captura de pantalla y una instruccion breve, el modelo localiza el elemento de interfaz sobre el que hay que hacer clic. La particularidad es que no escribe razonamiento textual, sino que resuelve la tarea jugando a un "juego de recorte" (crop game): emite un unico token que amplia una de nueve ventanas de la vista, desplaza la vista lateralmente, vuelve a mirar o inicia el clic con las coordenadas (x, y).

El adaptador se creo para la White Circle Halo Competition (pista ft-inkling) y se entreno con la herramienta Halo 1.3.0. El modelo base es un transformer con capas "looped" (reutilizadas en varias pasadas), y el adaptador se aplica sobre las proyecciones de atencion de la torre de texto con rango 64 y alpha 128. El repositorio ocupa unos 0,1 GB y contiene unicamente los pesos del adaptador en safetensors, no el modelo completo.

Es relevante ahora porque aborda el problema de la precision en pantallas de alta resolucion, donde un vistazo unico a la imagen completa pierde detalle en elementos pequenos. La estrategia de zoom iterativo mejora el acierto en ScreenSpot-Pro de un 44,63% (base, un vistazo) a un 60,85% (adaptador con crop game, decodificacion greedy), a costa de un tiempo de inferencia de entre 2 y 3,6 segundos por item.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal con capas looped (modelo base thinkingmachines/TML-d24-varloop-research) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base se carga en el entorno de evaluacion Halo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con capas reutilizadas en bucle (looped layers): una vista que se ha mirado k veces se procesa con k pasadas por esas capas, de modo que el numero de pasadas se ajusta dinamicamente. El adaptador LoRA se aplica solo a las proyecciones de atencion de la torre de texto, con rango 64 y alpha 128. Cada llamada muestra una unica vista de aproximadamente 960 tokens de imagen, y la respuesta se fuerza a comenzar tras la secuencia de mensaje del modelo.

El entrenamiento fue supervisado (SFT de Halo) sobre partidas de un profesor: dos rondas, 69.529 filas en total, unas 14 horas en una sola GPU H200. Los datos son instrucciones escritas por Muse Ember 1.1 y revisadas por Jev 1.14 sobre elementos de ServiceNow/GroundCUA (MIT); el dataset ebsco/groundcua-crop-game incluye un pool de 48.370 objetivos, de los cuales 43.341 contribuyeron al entrenamiento supervisado. Las estadisticas del benchmark influyeron en el diseno de los datos, aunque no se enviaron ejemplos del benchmark a los redactores. El checkpoint publicado corresponde a la ronda 2 (paso 1.719), con SHA-256 del adaptador 0478fa2cc12b9940eb4d22520eba0e9b5189532b2b746f810e114f6f39254c2d.

## Capacidades

- GUI grounding: localiza el elemento a clicar a partir de una captura y una instruccion corta.
- Juego de recorte con tokens discretos: digitos 1 a 9 amplian una de nueve ventanas, letras A a I desplazan la vista lateralmente, el signo = vuelve a mirar y (x, y) ejecuta el clic en pixeles de la vista actual.
- Razonamiento implicito sin texto: no genera bloques de razonamiento; la decision se codifica en la secuencia de movimientos.
- Multiples pasadas adaptativas: una vista mirada k veces se procesa con k pasadas por las capas looped.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- No soporta tool calling, function calling ni comportamiento de agente general; su uso esta restringido al crop game.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz: dado un screenshot de la aplicacion y una instruccion como "pulsa el boton de guardar", el adaptador devuelve las coordenadas del clic, lo que permite generar scripts de test end-to-end sin selectores DOM.
- Grounding en pantallas de alta resolucion: el zoom iterativo sobre ventanas de la vista compensa la perdida de detalle de un vistazo unico, util en monitores 4K o en IDEs con elementos pequenos.
- Asistentes de computer use: como componente de localizacion dentro de un agente mayor que decide la accion; el adaptador solo resuelve el "donde clicar".
- Anotacion de datasets de GUI: generar clics candidatos sobre capturas para revisión humana en la construccion de corpus de grounding.
- Soporte a usuarios en remoto: localizar el control exacto que el usuario debe pulsar a partir de una captura y una descripcion breve.
- Investigacion en grounding visual: servir de base reproducible para comparar estrategias de zoom (regla fija frente a crop game) sobre ScreenSpot-Pro.

## Benchmarks y rendimiento

Resultados sobre los 1.581 items de likaixin/ScreenSpot-Pro (commit 210e78d3), una GPU H200, sin razonamiento escrito:

| Modelo y metodo | Acierto |
|---|---|
| Modelo base, un vistazo a pantalla completa | 44,63% |
| Modelo base, dos zooms por su propio clic (sin entrenamiento), greedy | 52,81% |
| Este adaptador, crop game, greedy | 60,85% |
| Este adaptador, greedy, una pasada por vista (zoom permitido) | 58,76% |
| Este adaptador, misma regla de zoom fija que el base, greedy | 61,92% |
| Este adaptador, crop game, muestreo a temperatura 1 | 50,71% |

Las filas primera y ultima promedian tres semillas muestreadas. El adaptador tardo de media 3,60 segundos con zooms fijos y 2,03 segundos con el crop game; desactivar el token = en un control separado redujo el tiempo a 1,43 segundos con 33 aciertos menos. En el subconjunto de 1.418 items sin redaccion similar al entrenamiento, el adaptador alcanzo 59,66% frente a 52,68% del base con zoom. La model card del checkpoint base reporta un 72% en la tarea original con tres pasadas, bajo condiciones distintas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; el adaptador pesa unos 0,1 GB y se suma al modelo base.
- GPU recomendadas: la evaluacion se realizo en una NVIDIA H200; el entorno Halo 1.3.0 se distribuye como imagen Hopper.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: codigo de evaluacion del proyecto Halo (competition/eval/screenspot_pro.py); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,03 s por item con crop game y 3,60 s con zooms fijos en H200; 1,43 s al desactivar el token =.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-crop-game-lora (este) | no disponible (LoRA) | no disponible | 60,85% (crop game, greedy) | apache-2.0 | Hugging Face |
| thinkingmachines/TML-d24-varloop-research (base) | no disponible | no disponible | 44,63% (un vistazo); 52,81% (zoom propio) | no disponible | Hugging Face |
| Otros modelos de GUI grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido al crop game: con razonamiento activado no abrio bloque de pensamiento en 40 de 40 items del benchmark y acerto 14; en 16 prompts ordinarios respondio correctamente 14, sin razonamiento en 15, y una respuesta fue un movimiento del juego. Para otros usos debe cargarse el modelo base sin el adaptador.
- Medido unicamente en ScreenSpot-Pro y en un split de desarrollo de aplicaciones de GroundCUA.
- En 397 de 619 fallos el recorte final no contenia la caja objetivo completa.
- Una sola ejecucion de entrenamiento, sin repeticion con otra semilla.
- Decodificacion greedy obligatoria: el muestreo a temperatura 1 rinde peor (50,71%) que el base con zoom muestreado (51,72%).
- Riesgo de alucinacion de coordenadas en elementos fuera de la vista o de tamano muy pequeno.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la utilidad practica del adaptador fuera del crop game es nula segun el propio autor.
- Las estadisticas del benchmark influyeron en el diseno de los datos de entrenamiento, aunque no se usaron ejemplos del benchmark; parte de la mejora puede reflejar solapamiento de redaccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebsco/TML-d24-varloop-crop-game-lora
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Dataset de entrenamiento: https://huggingface.co/datasets/ebsco/groundcua-crop-game
- Dataset GroundCUA: https://huggingface.co/datasets/ServiceNow/GroundCUA
- Writeup del proyecto: https://huggingface.co/spaces/ebsco/crop-game
- Repositorio Halo: https://github.com/whitecircle/halo
- Repositorio Halo (rama work): https://github.com/ebsc0/halo
- Benchmark ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
