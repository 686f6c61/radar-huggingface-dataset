# mesa-wm/mesa-dream-walk-v1.0

## Resumen

MESA Dream Walk v1.0 es un modelo generativo de mundo (world model) desarrollado por el usuario mesa-wm que resuelve un problema muy concreto de navegacion visual: dado un unico fotograma en primera persona de una escena y un comando de movimiento (avanzar, desplazarse lateralmente o girar), genera la vista que se veria tras ese desplazamiento. No recibe mapas, mallas 3D ni mapas de profundidad: predice la nueva imagen a partir de geometria de reproyeccion de camara y de un modulo de pintado generativo.

El modelo funciona en dos etapas. Una primera red (`dream.onnx`, 3,1 M de parametros) reproyecta la imagen fuente bajo nueve hipotesis de profundidad y elige una por pixel, indicando ademas que pixeles son realmente copiables de la fuente. Una segunda red (`paint.onnx`, 20,9 M de parametros) rellena con flow matching en un espacio latente de 16x16x16 lo que nunca fue visible. El sistema se completa con un gestor de memoria (`walker.py`) que almacena y mezcla las vistas generadas segun su posicion, de modo que volver a mirar a un lugar ya visitado devuelve la misma escena.

Su relevancia reside en el enfoque de bajo coste: todos los pesos suman unos 28,3 M de parametros en formato ONNX (el repositorio ocupa 0,1 GB) y el autor reporta unos 0,4 s por vista pintada y 0,05 s por fotograma interpolado sobre una CPU Apple M4, sin GPU. Es un caso de estudio de world models encadenables orientados a simulacion interactiva, no a fotorealismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos redes ONNX: reproyeccion geometrica con seleccion de profundidad por pixel (`dream.onnx`) + flow matching en latente 16x16x16 (`paint.onnx`), con encoder/decoder de imagen a latente |
| Parametros totales | Aproximadamente 28,3 M (3,1 M de `dream.onnx` + 20,9 M de `paint.onnx` + 4,3 M de `encode.onnx` y `decode.onnx`) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; la memoria temporal la gestiona `walker.py`, que almacena vistas por posicion y las mezcla. No se especifica un numero maximo de pasos |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en ONNX, que soporta ejecucion en CPU via onnxruntime |
| Idiomas soportados | Ingles y japones (etiquetas de la model card); el contenido visual generado usa rotulos y nombres de tienda ficticios |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`dream.onnx`, `paint.onnx`, `encode.onnx`, `decode.onnx`) |

## Arquitectura y entrenamiento

El modelo separa explicitamente lo que se puede mover de lo que hay que inventar. La primera red (`dream.onnx`) toma la imagen fuente, la reproyecta bajo nueve hipotesis de profundidad mediante geometria de camara convencional y selecciona una por pixel; ademas emite una mascara de los pixeles que pueden copiarse fielmente de la fuente. La segunda red (`paint.onnx`) aplica flow matching en un espacio latente de 16x16x16 con 24 pasos de muestreo para sintetizar las zonas no visibles, respetando las partes conocidas de la etapa anterior. Los modulos `encode.onnx` y `decode.onnx` (4,3 M de parametros en conjunto) convierten entre imagen y latente.

La entrada es una imagen RGB de 128x128 en rango 0-1 con forma `(n, 3, 128, 128)`, con un campo de vision de 60 grados y altura de ojo de 1,7 m. El movimiento se especifica como tupla `(forward, right, turn)` en celdas (1 celda aproxima 9,7 m) y radianes, con giro positivo en sentido horario. El entrenamiento uso 540.000 fotogramas de 128x128 en primera persona procedentes de 9 ejecuciones de simulacion de `mesa-clouds-renderer`, registrados mientras 100 residentes simulados recorrían la ciudad. Ocho ejecuciones se destinaron a entrenamiento y una (semilla 99, 60.000 fotogramas) se reservo como conjunto de evaluacion. El autor indica que el entrenamiento se hizo en un Mac M4 con 16 GB: 1 hora para la etapa 1 y unas 6 horas para la etapa 2. No se usan fotografias de lugares o personas reales; los edificios, coches, personas y rotulos son generados por codigo y las texturas de hierba y suelo desnudo se generaron con Google Gemini.

## Capacidades

- Sintesis de vistas novedosas (novel view synthesis) a partir de un unico fotograma en primera persona.
- Prediccion de imagen condicionada al movimiento: avance, desplazamiento lateral y giro, con distancias en celdas y angulos en radianes.
- Reproyeccion geometrica con estimacion implicita de profundidad por pixel mediante seleccion entre nueve hipotesis.
- Relleno generativo de regiones nunca observadas mediante flow matching en latente.
- Memoria de escena: `walker.py` almacena las vistas pintadas por posicion y las reincorpora al volver a un lugar ya visitado.
- Interpolacion de fotogramas intermedios (el autor reporta unos 0,05 s por fotograma).
- Ejecucion en CPU mediante onnxruntime, sin requisito de GPU.
- Capacidades multilingues limitadas a la documentacion (ingles y japones); no es un modelo de texto.

## Casos de uso

- Prototipado de entornos navegables sin motor 3D: encadenar comandos `(forward, right, turn)` sobre un fotograma inicial permite recorrer un pueblo generado bajo demanda, util para previsualizar recorridos antes de construir geometria real.
- Investigacion en world models para simulacion: el modelo sirve como banco de pruebas de bajo coste (28,3 M de parametros, ejecucion en CPU) para estudiar coherencia espacial, deriva visual y degradacion al encadenar pasos.
- Generacion de Animacion o GIF de recorrido: el propio `example.py` produce `walk.gif` a partir de una imagen inicial, aplicable a demos interactivas o material editorial sin pipeline de render.
- Simulacion de vistas para entrenamiento de agentes: encadenando movimientos se pueden generar observaciones sinteticas de un entorno para probar politicas de navegacion visual en condiciones controladas.
- Pruebas de regresion de pipelines ONNX: al ser un pipeline de cuatro grafos ONNX pequeños con entradas y salidas bien definidas, es util como caso de prueba de despliegue con onnxruntime (CPU, ARM, edge).
- Educacion tecnica: ilustra de forma separable las dos fases clasicas de la sintesis de vistas novedosas (warping geometrico y hallucination generativa), lo que resulta didactico para explicar flow matching y reproyeccion.
- Demostraciones de memoria de escena: verificar que volver sobre los pasos devuelve la imagen original gracias al almacen de `walker.py`, util para ensenar gestion de estado en sistemas generativos.

## Benchmarks y rendimiento

El autor publica resultados sobre el pueblo reservado (semilla 99). La primera tabla mide la diferencia absoluta media de color frente a la vista real, solo con la etapa 1 (menor es mejor):

| Movimiento | Modelo | Imagen fuente sin cambios |
|---|---|---|
| Avance 2-6 m | 0,035 | 0,083 |
| Avance 6-14 m | 0,052 | 0,105 |
| Retroceso 2-6 m | 0,050 | 0,085 |
| Giro 10-30 grados en el sitio | 0,038 | 0,106 |
| Giro 30-60 grados en el sitio | 0,071 | 0,132 |

Para la escenografia nunca visible no existe una respuesta unica, por lo que el autor compara distribuciones de caracteristicas con una distancia de Frechet sobre una red de vision propia, con 1.536 pares y giros de 20-60 grados. El autor advierte explicitamente de que no es comparable con cifras FID de otros articulos:

| Imagenes | Distancia |
|---|---|
| Vistas reales de otros lugares (referencia) | 0,046 |
| Solo etapa 1 (lo no visto queda con niebla) | 0,543 |
| Etapas 1 + 2 | 0,109 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje. No hay comparativa con otros world models en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible en la documentacion; el paquete de pesos suma unos 0,1 GB en ONNX, por lo que el modelo cabe holgadamente en cualquier GPU consumer y en memoria de CPU.
- GPU recomendadas: no disponible; el autor no reporta pruebas en GPU. El caso de referencia es CPU Apple M4 (ARM), donde una vista pintada tarda unos 0,4 s y un fotograma intermedio unos 0,05 s.
- Cabe en GPU consumer: no disponible como dato medido, pero es compatible con cualquier GPU que ejecute onnxruntime (por ejemplo, RTX 3060 o superiores) dado el tamano reducido de los grafos.
- Opciones de despliegue: onnxruntime con dependencias `numpy`, `pillow` y `onnxruntime`; el script `example.py` ejecuta el recorrido y exporta `walk.gif`. No hay soporte documentado para vLLM, llama.cpp ni TGI, al no ser un modelo de texto.
- Latencia y throughput: 0,4 s por vista pintada y 0,05 s por fotograma interpolado en Apple M4 (16 GB), segun el autor.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. La busqueda web solo devuelve resultados sobre la marca Mesa (equipamiento industrial, restauracion, hotel, geologia), sin relacion con este modelo. Los unicos elementos relacionados son los enlaces al repositorio `mesa-clouds-renderer` y al blog del autor, que no incluyen comparativas con otros world models.

| Modelo | Parametros | Contexto/condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| MESA Dream Walk v1.0 | ~28,3 M (ONNX) | Imagen 128x128 + comando de movimiento | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La escenografia pintada es inventada: se parece al pueblo pero no coincide con el mapa real y cambia en cada ejecucion, por lo que no sirve para reconstruccion fiel.
- Edificios grandes cercanos aparecen emborronados; las ventanas y los rotulos pierden su forma.
- Los coches y las personas no se mueven.
- Caminar hacia delante durante mucho tiempo estira lo que era visible y la imagen se vuelve borrosa.
- El modelo solo conoce el pueblo MESA; no funciona con fotografias reales.
- La comparativa de Frechet publicada usa una red de vision propia y el autor advierte de que no es comparable con FID de otros articulos.
- Riesgo de deriva acumulada al encadenar muchos movimientos: no hay metrica publicada sobre numero maximo de pasos estables.
- Plazos y sesgos etnicos o de genero no evaluados: al ser un entorno simulado con residentes generados por codigo, los sesgos visuales dependen del generador de contenido sintetico.
- Licencia Apache 2.0: no impone restricciones al uso comercial, pero obliga a conservar el aviso de licencia y a declarar los cambios.
- Advertencia practica: el repositorio tiene tamano 0,1 GB, pero no se documenta si incluye los cuatro grafos ONNX completos; conviene verificarlo antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mesa-wm/mesa-dream-walk-v1.0
- Repositorio GitHub del entorno de simulacion: https://github.com/oggata/mesa-clouds-renderer
- Emision en directo del pueblo simulado: https://www.youtube.com/live/MXz9-ZCeH6w
- Blog del autor (japones): https://zenn.dev/oggata/books/fccaa80b4c38bb
