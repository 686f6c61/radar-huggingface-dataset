# jromanghf/femtochess-voice-commands

## Resumen

Femtochess voice commands es un conjunto de seis redes neuronales de reconocimiento de palabras clave (keyword spotting) para el proyecto FemtoChess, un ordenador de ajedrez basado en un microcontrolador ESP32-P4 pensado para tableros electronicos. Cada red corresponde a un idioma (ingles, frances, aleman, neerlandes, espanol e italiano) y permite que el dispositivo interprete ordenes habladas como "caballo f3", "torre toma d5", "pista" o "retroceder" sin conexion a internet.

El modelo lo desarrolla jromanghf y esta disenado para ejecutarse integramente en el propio dispositivo. No es un reconocedor de voz general: la red identifica aproximadamente 70 palabras clave (piezas, letras de columna, alfabeto radiofonico, digitos y ordenes) y el firmware compara esa secuencia con las jugadas legales y ordenes posibles en cada momento para elegir la opcion mas probable o pedir aclaracion. Con unos 410 KB de peso y productos cuantizados a enteros de 8 bits, es un ejemplo de inferencia de voz embebida de muy bajo consumo.

Es relevante ahora porque demuestra un flujo completo de entrenamiento sintetico y despliegue en microcontrolador para interaccion por voz con vocabulario cerrado, con redes de apenas 423 KB por idioma y metricas publicadas para voces sinteticas no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional causal entrenada con CTC |
| Parametros totales | No disponible (peso de aproximadamente 410 KB por idioma) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio a 16 kHz con 40 bandas cada 10 ms) |
| Tipos de cuantizacion | Productos en enteros de 8 bits |
| Idiomas soportados | Ingles, frances, aleman, neerlandes, espanol e italiano |
| Licencia | CC BY 4.0 |
| Formato de pesos | Binario propietario `.bin` (un archivo por idioma, 422-423 KB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional causal entrenada con CTC (Connectionist Temporal Classification). La entrada es audio muestreado a 16 kHz representado como 40 bandas de frecuencia cada 10 ms, y la salida es la palabra clave detectada, emitida aproximadamente cada 30 ms. El vocabulario objetivo ronda las 70 palabras por idioma: nombres de piezas, letras de columna, palabras del alfabeto radiofonico (Alpha, Bravo y similares), digitos, ordenes de juego (como pista o retroceder) y la palabra de activacion "Femto". El archivo de pesos de cada idioma ocupa entre 422.123 y 423.354 bytes segun la lengua.

El entrenamiento se apoya en tres fuentes: voces sinteticas generadas especificamente con frases de ajedrez y palabras clave (la mayor parte del material, no publicado), palabras reales del Multilingual Spoken Words Corpus de MLCommons (CC BY 4.0, revision `0bc9df68e92fd6bb54176bf7eb29e2b9e97cb218`) y habla ordinaria de FLEURS de Google (CC BY 4.0, revision `70bb2e84b976b7e960aa89f1c648e09c59f894dd`) para que la red aprenda a descartar conversacion que no va dirigida al tablero. No se utilizaron grabaciones de voluntarios del proyecto FemtoChess. Las redes se generaron los dias 27 y 28 de diciembre de 2026 mediante la herramienta `tools/voice-commands` del repositorio de FemtoChess.

## Capacidades

- Deteccion de palabras clave de ajedrez en seis idiomas: piezas, columnas, digitos, alfabeto radiofonico y ordenes de juego.
- Reconocimiento offline integrado en el dispositivo ESP32-P4, sin dependencia de servicios en la nube.
- Discriminacion de habla no dirigida al tablero (modelos de rechazo entrenados con FLEURS).
- Integracion con logica de dominio: el firmware compara las palabras detectadas con las jugadas legales del momento y resuelve ambiguedades pidiendo confirmacion entre dos opciones.
- Salida de tokens aproximadamente cada 30 ms, adecuada para interaccion en tiempo real con hardware limitado.
- No es un sistema de transcripcion libre ni un asistente conversacional: el vocabulario y la gramatica estan cerrados al dominio del ajedrez.

## Casos de uso

- Control de tablero de ajedrez electronico por voz: el integrador carga la red del idioma del jugador en el ESP32-P4 y el firmware mapea las palabras detectadas ("caballo f3") a jugadas legales del estado actual de la partida.
- Jugadas con notacion radiofonica: para entornos ruidosos o letras ambiguas se puede indicar la casilla con el alfabeto radiofonico (Alpha, Bravo...), con precision publicada superior al 97,7% en todas las lenguas sobre voz sintetica.
- Ordenes de asistencia durante la partida: "pista" y "retroceder" se reconocen como categorias de orden independientes (entre 56 y 64 aciertos de 57 a 66 pruebas por idioma en la evaluacion del autor).
- Rechazo de conversacion ajena al tablero: la red fue entrenada con habla ordinaria de FLEURS para disparar un porcentaje bajo de falsos positivos (0,7% a 1,7% de conversacion interpretada como orden en las pruebas publicadas).
- Productos de ajedrez educativos multilingues: un mismo firmware puede embarcar los seis ficheros `.bin` (unos 2,5 MB en total) y seleccionar el idioma activo por configuracion.
- Prototipos de interface por voz con vocabulario cerrado: el formato `.bin` y el lector del repositorio `crates/voice-commands` sirven de referencia para disenar reconocedores de palabras clave embebidos en otros dominios (domotica, juguetes, mandos).
- Ajuste de umbrales de confirmacion: el esquema de "preguntar entre dos opciones" permite al integrador elegir entre autonomia total o confirmacion cuando la confianza del reconocimiento es baja.

## Benchmarks y rendimiento

El autor publica una evaluacion con las herramientas del propio dispositivo sobre cuatro voces sinteticas por idioma que quedaron fuera del entrenamiento. "Preguntado" indica que el sistema pidio aclarar cual de dos jugadas se queria.

| Idioma | Movimientos con letras: correcto a la primera | Preguntado | Incorrecto | Con palabras radiofonicas: correcto a la primera | Ordenes | Habla tomada como orden |
|---|---|---|---|---|---|---|
| Frances | 96,4% | 2,7% | 0,3% | 97,7% | 59 de 62 | 0,7% |
| Ingles | 97,5% | 2,5% | 0 | 99,4% | 56 de 57 | 1,0% |
| Aleman | 96,2% | 3,5% | 0,3% | 98,2% | 62 de 62 | 1,0% |
| Neerlandes | 95,8% | 3,6% | 0,6% | 99,7% | 64 de 66 | 1,3% |
| Espanol | 93,1% | 4,8% | 1,5% | 99,4% | 61 de 61 | 1,3% |
| Italiano | 95,4% | 4,3% | 0 | 98,0% | 63 de 63 | 1,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER en corpus publicos) en la informacion disponible.

## Requisitos de hardware

- Inferencia en microcontrolador ESP32-P4, con alrededor de 423 KB de peso por idioma y operaciones en enteros de 8 bits.
- No requiere GPU; el objetivo de despliegue es ejecucion integrada en el dispositivo.
- No se dispone de estimaciones de VRAM para ejecucion en GPU ni de recomendaciones de tarjetas graficas.
- No se indican opciones de despliegue en servidores (vLLM, llama.cpp, Ollama o TGI); el formato `.bin` se lee con el componente `crates/voice-commands` del repositorio de FemtoChess.
- Latencia y throughput: no disponibles como cifras; el modelo emite una deteccion aproximadamente cada 30 ms segun la arquitectura descrita, y el proceso de entrenamiento se realizo con la herramienta `tools/voice-commands` del proyecto.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Femtochess voice commands | Keyword spotting convolucional CTC | Aproximadamente 423 KB por idioma | 6 | CC BY 4.0 | Hugging Face y GitHub del proyecto |
| MLCommons Multilingual Spoken Words Corpus | Corpus de palabras aisladas (fuente de entrenamiento) | Dataset | Mas de 50 | CC BY 4.0 | Hugging Face Datasets |
| FLEURS | Corpus de habla multilingue (fuente de entrenamiento) | Dataset | 102 | CC BY 4.0 | Hugging Face Datasets |

No se dispone de comparativas con otros modelos de keyword spotting embebidos en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas se obtuvieron con voces sinteticas no vistas en entrenamiento; en jugadores reales el reconocimiento es previsiblemente inferior. El autor informa de una unica prueba con una persona real en frances: 19 de 21 movimientos correctos a la primera, pero solo 9 de 14 ordenes.
- No se ha evaluado con jugadores reales en los otros cinco idiomas, ni con ninos, acentos marcados o salas ruidosas.
- El modelo no es un reconocedor de voz general: solo reconoce el vocabulario cerrado de ajedrez y ordenes descrito, y depende de la logica de dominio del firmware para desambiguar.
- Riesgo de falsos positivos al interpretar conversacion ordinaria como orden (entre 0,7% y 1,7% en las pruebas publicadas).
- Los datos de entrenamiento sintetico no se publican, lo que limita la reproducibilidad completa del entrenamiento.
- La licencia CC BY 4.0 permite uso comercial con atribucion; cualquier redistribucion o adaptacion debe mantener los creditos y el aviso de licencia.
- No se publican tamanos de parametros exactos ni detalles de capas de la red, por lo que el ajuste fino o la auditoria arquitectonica requieren inspeccionar el codigo de generacion del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jromanghf/femtochess-voice-commands
- Repositorio FemtoChess: https://github.com/jromang/femtochess
- Herramientas de generacion de voz: https://github.com/jromang/femtochess/tree/main/tools/voice-commands
- Dataset MLCommons Multilingual Spoken Words Corpus: https://huggingface.co/datasets/MLCommons/ml_spoken_words
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
