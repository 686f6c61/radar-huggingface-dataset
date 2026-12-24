# galatheuslabs/dawg-1.3b-d8

## Resumen

DAWG-1.3B-d8 es un modelo de lenguaje base en ingles desarrollado por Galatheus Labs, distribuido en Hugging Face bajo el identificador `galatheuslabs/dawg-1.3b-d8`. Su peculiaridad principal es que no almacena los pesos de un transformer denso de 1.300 millones de parametros, sino un checkpoint compacto de 73.053.536 parametros (146 MB en FP16) a partir del cual se generan por lotes los pesos de 24 capas transformer con dimensiones equivalentes a un modelo denso de 1.313.626.112 parametros. La nomenclatura `d8` indica que cada grupo de 64 pesos generados parte de ocho valores aprendidos.

El modelo esta orientado a la finalizacion de texto en ingles y a la ejecucion en navegador mediante WebAssembly y WebGPU, con un contexto de inferencia de 256 tokens en el navegador (el contexto de entrenamiento es de 1.024 tokens). Se entreno sobre la muestra FineWeb-Edu 10BT con tokenizacion GPT-2 y se selecciono el checkpoint intermedio en el paso 28.750, tras 1.884.160.000 objetivos de prediccion de siguiente token.

Su relevancia actual reside en la propuesta de compresion de pesos por generacion procedural y recuperacion en el cliente: el mismo modelo denso equivalente ocuparia 2.627.252.224 bytes en FP16, es decir, 17,98 veces mas almacenamiento de pesos. Ademas, el proyecto incluye "Sketchbook", una serie de adaptadores opcionales para tareas de dibujo en canvas dentro del navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con pesos generados por bloques (DAWG); 24 capas, ancho oculto 2.048, 16 cabezas de atencion, ancho feed-forward 8.192 |
| Parametros totales | 73.053.536 parametros almacenados; equivalente denso de misma forma: 1.313.626.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en entrenamiento; 256 tokens en navegador (incluida la instruccion) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | No especificado en la informacion; fichero de pesos FP16 de 146.107.072 bytes; adaptadores auxiliares en formato `.f16` con parches JSON (`patch.json`, `fields.json`) |

## Arquitectura y entrenamiento

DAWG es un transformer de 24 capas con ancho oculto de 2.048, 16 cabezas de atencion y ancho feed-forward de 8.192, lo que corresponderia a un modelo denso de 1.313.626.112 parametros. En lugar de almacenar todos esos pesos, el checkpoint guarda 73.053.536 parametros (18.955.616 en bloques) a partir de los cuales se reconstruyen los pesos por tiles. Cada tile emplea un MLP local y una de ocho matrices decodificadoras compartidas; un generador recurrente actualiza los codigos de tile a traves de las capas. Cada proyeccion incorpora ademas una correccion especifica de capa de rango 16. El embedding de tokens y la salida comparten una factorizacion de rango 1.024, y cada posicion usa 512 valores aprendidos.

El entrenamiento utilizo la muestra FineWeb-Edu 10BT con tokenizacion GPT-2. Se procesaron 64 secuencias de 1.024 objetivos por actualizacion, acumulando 1.884.160.000 objetivos de prediccion de siguiente token hasta el paso 28.750, checkpoint seleccionado por perdida de validacion muestreada. No se menciona el uso de RLHF ni DPO. La validacion sobre 999.424 objetivos retenidos en 976 ventanas no solapadas de 1.024 tokens arrojo 3,5578 nats por token y una perplejidad de 35,08, evaluados en PyTorch con autocast BF16 antes de la conversion al formato de navegador. El modelo anterior DAWG-355M-d4 obtuvo 3,8486 nats por token en el mismo split tras 1.000.013.824 objetivos, aunque las dimensiones, los parametros almacenados y los presupuestos de entrenamiento difieren.

## Capacidades

- Generacion de texto y finalizacion de texto en ingles (modelo base, no instruct).
- Inspeccion de probabilidades de siguiente token en la demo de finalizacion de texto.
- Ejecucion en navegador mediante WebAssembly y WebGPU, con carga de 146,11 MB de pesos base.
- Adaptadores opcionales de "Sketchbook":
  - Dibujo con Logo: instruction-tuning sobre 19.383 peticiones sinteticas; predice procedimiento de dibujo, color de tinta, numero de repeticiones y tamano; el navegador divide una escena en hasta seis partes y soporta colocaciones simples como "above" y "beside".
  - Dibujo punto a punto: entrenado con 1.456 instrucciones con un contorno de Openclipart por cada uno de 16 sujetos; predice comandos de dibujo en una rejilla de 48 x 48.
  - Canvas chat: adaptador entrenado con 3.885 instrucciones sinteticas que sustituye 4.194.304 valores de factores de bajo rango en los ultimos ocho bloques; selecciona accion, objeto, color, fila y columna de un vocabulario fijo y dibuja una de doce ilustraciones.
- Juego de adivinanza por pistas: el modelo base compara la adecuacion de una pista a cada uno de los doce objetos del catalogo.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, matematicas, vision ni audio.

## Casos de uso

- Finalizacion de texto interactiva en navegador: cargar los 146,11 MB de pesos base en WebAssembly/WebGPU permite autocompletar frases y examinar probabilidades de siguiente token sin servidor, adecuado para demos educativas y prototipos de bajo coste.
- Investigacion sobre compresion de pesos: el checkpoint permite estudiar la generacion procedural de pesos (tiles con MLP local, matrices decodificadoras compartidas y correcciones de rango 16) frente a un denso equivalente con 17,98 veces mas almacenamiento.
- Experimentos de inferencia en cliente con presupuesto de red limitado: el tamano de descarga (146 MB frente a 2,63 GB del denso equivalente) hace viable distribuir el modelo a navegadores o dispositivos con ancho de banda reducido.
- Generacion de dibujos Logo a partir de descripciones: con el adaptador "Draw with Logo", el modelo mapea peticiones como "a blue horse beside a pink house" a procedimientos de dibujo de una biblioteca de 1.136 procedimientos convertidos desde SVG CC0, util para juguetes educativos de programacion.
- Interfaces conversacionales sobre canvas: el adaptador de canvas chat soporta ordenes como "Draw a sun" seguidas de "Make it red", con reglas locales que validan la edicion, adecuado para demos de interaccion multimodal ligera en el navegador.
- Juegos de adivinanza por pistas: el modelo base puntua como encaja una pista con cada uno de los doce objetos del catalogo, aprovechable en aplicaciones ludicas de adivinacion.
- Evaluacion comparativa de arquitecturas de pesos generados: los datos de perplejidad (35,08 frente a la del DAWG-355M-d4) permiten analizar el efecto del presupuesto de entrenamiento y la forma del modelo en tareas de modelado de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son de perdida de validacion:

| Metrica | DAWG-1.3B-d8 | DAWG-355M-d4 (referencia) |
|---|---|---|
| Nats por token (validacion) | 3,5578 | 3,8486 |
| Perplejidad | 35,08 | No disponible |
| Objetivos de entrenamiento | 1.884.160.000 | 1.000.013.824 |
| Ventanas de evaluacion | 976 de 1.024 tokens | Mismo split |
| Objetivos retenidos | 999.424 | Mismo split |

Nota del autor: las dimensiones, los parametros almacenados y los presupuestos de entrenamiento difieren, por lo que la comparacion no aísla el efecto del ancho de codigo ni de la arquitectura.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El fichero de pesos FP16 ocupa 146.107.072 bytes; el equivalente denso de misma forma ocuparia 2.627.252.224 bytes en FP16.
- GPU recomendadas: no se especifican. El diseno apunta a ejecucion en navegador con WebGPU, por lo que se asume compatibilidad con GPU de cliente con soporte WebGPU.
- Cabe en GPU consumer: no confirmado en la informacion; el objetivo declarado es la ejecucion en navegador, no en servidor.
- Opciones de despliegue: ejecucion en navegador via WebAssembly y WebGPU (proyecto DAWG y Sketchbook); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros almacenados | Equivalente denso | Contexto | Perplejidad en el mismo split | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DAWG-1.3B-d8 | 73.053.536 | 1.313.626.112 | 1.024 (entrenamiento) / 256 (navegador) | 35,08 | No disponible | Hugging Face, demo web |
| DAWG-355M-d4 | No disponible | No disponible | No disponible | No disponible (3,8486 nats/token) | No disponible | Hugging Face |
| Otros modelos de ~1,3B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria (pesos generados proceduralmente para navegador).

## Limitaciones y advertencias

- Es un modelo base de finalizacion de texto, no un modelo instruido fuera de los adaptadores Sketchbook: puede repetirse, dar respuestas incorrectas o producir texto sesgado u ofensivo.
- Contexto de navegador limitado a 256 tokens incluyendo la instruccion, y contexto de entrenamiento de 1.024 tokens.
- Solo soporta ingles.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- En "Draw with Logo", el modelo puede omitir un nombre o un atributo y no representa de forma fiable interacciones complejas; un sujeto desconocido puede producir una suposicion no relacionada de la biblioteca.
- En el dibujo punto a punto, tiende a reproducir contornos familiares aunque se le pida algo nuevo.
- En canvas chat, el modelo puede malinterpretar una peticion y esta limitado a las tareas y controles locales del canvas; en el juego de adivinanza adivina incluso cuando el sujeto esta fuera del catalogo.
- Los pesos originales permanecen sin cambios; cada modo de Sketchbook carga un adaptador de dibujo opcional independiente.
- El ratio de 17,98 veces menos almacenamiento describe solo el almacenamiento de parametros y no predice la calidad relativa ni la velocidad en tiempo de ejecucion.
- La evaluacion de validacion incluye el split usado para la seleccion del checkpoint, lo que puede introducir un sesgo optimista en la perplejidad reportada.

## Enlaces

- Hugging Face: https://huggingface.co/galatheuslabs/dawg-1.3b-d8
- Modelo anterior DAWG-355M-d4: https://huggingface.co/galatheuslabs/dawg-355m-d4
- Demo Sketchbook: https://galatheus-labs.github.io/dawg/paper/demo/
- Tutorial interactivo: https://galatheus-labs.github.io/dawg/paper/tutorial.html
- Codigo fuente DAWG: https://github.com/galatheus-labs/dawg
- Demo de finalizacion de texto: https://galatheus-labs.github.io/dawg/paper/demo/complete.html
- Demo de dibujo punto a punto: https://galatheus-labs.github.io/dawg/paper/demo/freehand.html
- Canvas chat: https://galatheus-labs.github.io/dawg/paper/demo/chat.html
- Creditos de dibujos: https://galatheus-labs.github.io/dawg/paper/demo/logo/credits.json
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9
- Pinhead: https://github.com/waysidemapping/pinhead
- Openclipart: https://openclipart.org/share
