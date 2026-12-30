# gmjelle/voltorb-flip-reader

## Resumen

Voltorb Flip reader es un paquete de dos redes neuronales convolucionales de tamano reducido desarrolladas por gmjelle para alimentar un solucionador web del minijuego Voltorb Flip de Pokemon. El conjunto resuelve dos tareas de vision por computador en navegador: localizar las esquinas del tablero en una fotografia o captura de pantalla y reconocer los digitos de las pistas que aparecen en cada fila y columna.

La primera red, un detector de esquinas de tablero, maneja aproximadamente 61 000 pesos y recibe una imagen RGB de 128x128 con letterbox para producir cuatro mapas de calor de 32x32 mediante soft-argmax. La segunda, un lector de digitos con unos 49 000 pesos y arquitectura conv 16 a conv 32 a conv 64 a 64 a 10, clasifica ventanas de 24x20 en escala de grises entre los digitos 0 y 9. Ambos modelos se distribuyen en JSON con pesos int8 y escalas por tensor, lo que permite ejecutarlos integramente en el navegador sin servidor de inferencia.

Su relevancia es practica y muy acotada: demuestra como un pipeline de vision de menos de 110 000 parametros en total, cuantizado a int8 y con licencia Apache 2.0, puede automatizar la lectura de un tablero de juego a partir de una simple captura. No es un modelo de proposito general ni un lector OCR: esta especializado en la interfaz concreta de Voltorb Flip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos CNN pequenas (detector de esquinas y clasificador de digitos) |
| Parametros totales | ~110 000 (detector ~61 000; lector ~49 000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, entrada fija 128x128 RGB y 24x20 en escala de grises) |
| Tipos de cuantizacion | int8 con escalas por tensor y por canal |
| Idiomas soportados | no disponible (no aplica; salida numerica 0-9) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON con escalas y bloques int8 codificados en base64 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El sistema se compone de dos redes independientes seguidas en un pipeline. El detector de esquinas recibe la foto del tablero en letterbox a 128x128 RGB y, tras una segunda pasada sobre un recorte cercano a la primera prediccion, devuelve cuatro mapas de calor de 32x32 que se interpretan mediante soft-argmax para obtener las coordenadas de las esquinas. El lector de digitos procesa ventanas de 24x20 en escala de grises con una pila convolucional de 16, 32 y 64 canales seguida de una capa densa de 64 y una cabeza de 10 clases que reparte probabilidad entre los digitos 0 a 9.

Los pesos se almacenan como `{nombre: [escala, base64 int8]}`, donde el peso efectivo es int8 multiplicado por la escala. El lector de digitos usa una escala por tensor; el detector de esquinas usa listas de escalas, una por canal de salida. Los nombres y formas de tensor siguen los modulos PyTorch de `boardnet.py` (encargado de cargar) y `cnn.py`; el codigo de entrenamiento esta en `corner.py` y `cnn.py`.

El entrenamiento utiliza el dataset `gmjelle/voltorb-flip`, con subidas de usuarios que incluyen esquinas de tablero y pistas. El detector de esquinas tambien se beneficio de una red mayor de unas 435 000 ponderaciones que no se ha publicado. Ambas redes se reentrenan a medida que llegan nuevas subidas, y solo se publica una nueva version cuando supera a la version en produccion en tableros etiquetados manualmente. No se informa del numero de tokens, del regimen de optimizacion ni de si hubo tecnicas como RLHF o DPO; por la naturaleza del problema (vision y clasificacion supervisada) no son aplicables en sentido estricto.

## Capacidades

- Deteccion de las cuatro esquinas de un tablero de Voltorb Flip a partir de una foto o captura de pantalla.
- Clasificacion de digitos 0 a 9 en las pistas de filas y columnas del tablero.
- Ejecucion integra en el navegador con pesos int8, sin backend de inferencia.
- Entrada de imagen RGB con preprocesado de letterbox a 128x128 para el detector y ventana gris 24x20 para el lector.
- Salida de cuatro heatmaps con soft-argmax para las esquinas y distribucion de probabilidad de 10 clases para los digitos.
- Reentrenamiento continuo y versionado condicionado a mejora frente a la version en produccion.
- No se describe soporte de tool calling, agentes, razonamiento multietapa ni capacidades multilingues.

## Casos de uso

- Lectura de tableros desde movil: el usuario fotografia la pantalla del juego, la red de esquinas localiza la cuadricula y el lector extrae las pistas para alimentar el solucionador sin introducir datos a mano.
- Capturas de emulador o navegador: el pipeline procesa directamente la captura y devuelve la matriz de pistas, integrandose en una extension o pagina web de analisis.
- Asistente de partida en tiempo real: con latencia minima por inferencia (dos CNN de menos de 100 000 parametros), el modelo permite recalcular recomendaciones tras cada jugada.
- Herramienta educativa de vision clasica: sirve como ejemplo compacto de deteccion de puntos clave con soft-argmax y clasificacion de digitos en un caso real.
- Generacion de datos etiquetados: al procesar subidas de usuarios, la salida del modelo puede asistir en la etiquetacion de nuevas esquinas y digitos para futuros reentrenamientos.
- Distribucion sin infraestructura: al ejecutarse en navegador con pesos JSON int8, no requiere servidor ni costes de API para aplicaciones de bajo trafico.
- Analisis de rendimiento de partidas: se pueden registrar matrices de pistas a lo largo de una sesion para estudiar estrategias de resolucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la informacion disponible. La model card indica unicamente que cada version se publica si lee mas tableros etiquetados manualmente de forma correcta que la version en produccion, y remite a la seccion "Model updates" del blog para el detalle por version.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos int8 en conjunto (~110 000 parametros); la memoria dominante es la de activaciones y buffers de imagen, no los pesos.
- GPU recomendada: no es necesaria; el modelo esta pensado para CPU y para motores de inferencia en navegador (WebAssembly, WebGPU o WebGL).
- Cabe en cualquier GPU de consumo y tambien en moviles y navegadores de escritorio sin aceleracion dedicada.
- Opciones de despliegue: ejecucion en navegador (el caso de uso previsto); al no usar safetensors ni GGUF, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI salvo reconversion manual.
- Latencia y throughput: no se han publicado mediciones; con este tamano de red y entradas de 128x128 y 24x20, cabe esperar inferencias del orden de milisegundos en CPU moderna, pero es una estimacion no verificada en la informacion disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion; el modelo esta especializado en una tarea de vision muy concreta (lectura de tableros de Voltorb Flip) y no tiene equivalentes publicados conocidos en la documentacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo funciona con la interfaz de Voltorb Flip; cualquier otro tipo de pantalla o documento no es soportado.
- Rendimiento dependiente de la calidad de la captura: el detector asume letterbox a 128x128 y el lector ventanas de 24x20 en escala de grises; angulos fuertes, reflejos o baja resolucion pueden degradar la precision.
- Pesos cuantizados a int8 con escalas por tensor o por canal: introduce perdida de precision frente a pesos en coma flotante, aunque no se cuantifica el impacto.
- Dataset de entrenamiento pequeno y alimentado por subidas de usuarios: puede presentar sesgo hacia los estilos de captura mas frecuentes en `gmjelle/voltorb-flip`.
- Sin datos de idiomas, sesgos ni evaluacion formal de robustez publicada.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y sin restricciones de copyleft, pero el modelo se distribuye sin garantias.
- El detector de esquinas se apoya parcialmente en una red mayor no publicada (435 000 pesos), cuyo comportamiento no puede auditarse ni reproducirse.
- La precision de reconocimiento de digitos no viene acompanada de metricas publicadas; para uso critico convendria validar en el conjunto de capturas real del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/gmjelle/voltorb-flip-reader
- Dataset: https://huggingface.co/datasets/gmjelle/voltorb-flip
- Blog y solucionador (seccion "Model updates"): https://vandevliet.me/voltorb-flip-solver/
