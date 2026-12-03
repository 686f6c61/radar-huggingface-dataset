# Boazcohen/genuinote

## Resumen

Genuinote es un clasificador de audio disenado para detectar si una cancion ha sido generada por un servicio de musica con IA (Suno, Udio y similares) a partir unicamente de la senal de audio. Lo desarrolla Boaz Cohen y se distribuye como un modelo ONNX de 1,9 millones de parametros (11,7 MB en fp32), pensado para ejecutarse en CPU sobre bibliotecas musicales personales mediante el paquete `pip install genuinote`.

El modelo resuelve un problema acotado pero creciente: la proliferacion de musica sintetica en plataformas y bibliotecas privadas, donde resulta util disponer de una senal automatica de sospecha. A diferencia de los detectores basados en metadatos o marcas de agua, Genuinote trabaja solo con la forma de onda, lo que le permite operar sobre ficheros ya descargados y reencodeados.

Tecnicamente es una CNN pequena que opera sobre un espectrograma de potencia logaritmica (STFT de 1024 puntos, hop 512) embebido como convolucion fija dentro del grafo ONNX. Consume clips de 10 segundos de audio mono a 32 kHz y emite un logit por clip; la decision a nivel de cancion se toma promediando cuatro clips distribuidos entre el 10 % y el 90 % de la duracion. Su relevancia actual radica en que ofrece deteccion de musica sintetica con un coste computacional minimo y robustez razonable frente a recompresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sobre espectrograma de potencia logaritmica (STFT 1024 puntos, hop 512, integrada como convolucion fija) |
| Parametros totales | 1,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 s de audio mono a 32 kHz (320 000 muestras) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp32) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache-2.0 (pesos); codigo MIT; datasets con sus propias licencias |
| Formato de pesos | ONNX (`model.onnx`, fp32) |

## Arquitectura y entrenamiento

El modelo es una red convolucional compacta que recibe directamente la forma de onda y aplica internamente una STFT de 1024 puntos con hop 512, calculada como convolucion fija dentro del grafo. Sobre el espectrograma de potencia logaritmica se aplica normalizacion por clip antes de las capas convolucionales. La salida es un unico logit por clip de 10 segundos, donde valores por encima de 0 apuntan a audio generado por IA. La agregacion a nivel de cancion promedia los logits de cuatro clips repartidos entre el 10 % y el 90 % del tema y los compara con dos umbrales definidos en `config.json`: `likely` (calibrado para que aproximadamente el 0,5 % de canciones humanas de validacion lo supere) y `possible` (aproximadamente el 2 %).

El entrenamiento consistio en 12 epocas sobre 80 000 clips (dos clips aleatorios de 10 segundos por cancion) en una unica GPU Colab L4. Cada clip de entrenamiento paso por una recompresion aleatoria a MP3, AAC u Opus en ambas clases, y se aplico una inclinacion espectral aleatoria, de modo que el formato de fichero y la ecualizacion de masterizacion no puedan determinar la respuesta. El muestreo equilibro las clases y las fuentes dentro de cada clase. Las fuentes de datos fueron Suno v3 (6 000 canciones), Suno v4.5-v5.5 (7 000), Udio (6 000), MTG-Jamendo (12 000, humano) y FMA medium (14 000, humano). ACE-Step 1.5 se mantuvo fuera del entrenamiento como generador no visto para medir generalizacion.

## Capacidades

- Clasificacion binaria de audio musical: estima si un clip de 10 segundos es probablemente generado por IA.
- Deteccion especifica de musica de Suno (v3 y v4.5-v5.5) y Udio.
- Generalizacion parcial a generadores no vistos en entrenamiento (ACE-Step 1.5).
- Veredicto a nivel de cancion mediante agregacion de cuatro clips con umbrales calibrados.
- Robustez frente a recompresion a Opus 96k, MP3 128k, AAC 128k y limitacion de banda a 22 kHz.
- Ejecucion en CPU y en navegador via ONNX Runtime (STFT incluida en el grafo).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingues; es exclusivamente un clasificador de audio.

## Casos de uso

- Escaneo de bibliotecas musicales personales: el paquete `genuinote` recorre una coleccion local y marca temas sospechosos de ser sinteticos, con un coste de aproximadamente 0,1 s de modelo por cancion en CPU de sobremesa.
- Moderacion de plataformas de musica: integrado como filtro previo en pipelines de subida para senalar contenido potencialmente generado por IA antes de revision humana, dado su bajo coste y su naturaleza de senal (no prueba).
- Verificacion en sellos discograficos y distribuidoras: deteccion de tracks sospechosos en catalogos recibidos de terceros, usando el umbral `likely` para minimizar falsos positivos sobre musica humana.
- Investigacion sobre musica sintetica: herramienta para etiquetar corpus mixtos y estudiar la prevalencia de contenido generado por IA en colecciones de Creative Commons o datasets academicos.
- Filtrado de datasets de entrenamiento musical: separacion preliminar de temas humanos y sinteticos antes de construir corpus para otros modelos de audio.
- Demos y aplicaciones web: al ejecutarse en ONNX Runtime dentro del navegador, permite construir interfaces de comprobacion sin backend ni GPU.
- Analisis forense de audio en contextos de derechos: apoyo a la revision de reclamaciones de autoria, siempre como indicio y nunca como prueba concluyente.

## Benchmarks y rendimiento

Resultados sobre canciones de test retenidas, divididas por creador o artista para evitar solapamiento entre entrenamiento y test:

| Fuente | Canciones | Marcadas *likely AI* | *Likely* o *possibly* AI |
|---|---|---|---|
| Suno v3 | 539 | 100 % | 100 % |
| Suno v4.5-v5.5 (2026) | 633 | 99,4 % | 99,7 % |
| Udio | 613 | 99,8 % | 100 % |
| ACE-Step 1.5 (no visto en entrenamiento) | 800 | 78,5 % | 95,8 % |
| Humano: Jamendo (CC) | 962 | 0,0 % | 0,0 % |
| Humano: Free Music Archive | 1 399 | 0,5 % | 2,5 % |
| Humano: clips comerciales (GTZAN, 10 generos) | 999 | 1,2 % | 8,2 % |

Robustez frente a recompresion (porcentaje marcado como *likely AI*, 150 canciones de test por fuente):

| Reencodeado como | Suno v3 | Suno v4.5-v5.5 | Udio | ACE-Step | Humano (Jamendo + FMA) |
|---|---|---|---|---|---|
| sin cambios | 100 % | 99,3 % | 100 % | 77,3 % | 0,0 % |
| Opus 96k | 100 % | 99,3 % | 100 % | 81,3 % | 0,0 % |
| MP3 128k | 100 % | 99,3 % | 100 % | 78,0 % | 0,0 % |
| AAC 128k | 100 % | 99,3 % | 100 % | 76,0 % | 0,0 % |
| 22 kHz (sin agudos) | 100 % | 99,3 % | 100 % | 57,3 % | 0,0 % |
| MP3 64k | 95,3 % | 85,3 % | 92,7 % | 22,0 % | 0,0 % |

En los clips comerciales, clasica (3 % *likely AI*, 22 % *likely* o *possibly*) y reggae (5 % / 27 %) fueron los generos peor juzgados; los otros ocho generos se mantuvieron en 0-1 % *likely AI*. GTZAN se uso solo para esta comprobacion, nunca para entrenamiento.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo es de 11,7 MB en fp32 y esta pensado para CPU.
- GPU recomendadas: no necesarias; el entrenamiento se realizo en una unica Colab L4, pero la inferencia no requiere acelerador.
- Cabe en cualquier GPU de consumo e incluso en navegador via ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/WASM), paquete `genuinote` para escaneo de bibliotecas, integracion en pipelines propios cargando `model.onnx`.
- Latencia y throughput: aproximadamente 0,1 s de tiempo de modelo por cancion en CPU de sobremesa (cuatro clips de 10 s por tema).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de deteccion de musica generada por IA con especificaciones publicadas (parametros, contexto, licencia) que permitan una comparacion rigurosa. La comparativa cuantitativa con alternativas se indica como no disponible.

## Limitaciones y advertencias

- Es una estimacion estadistica, no una prueba: no debe usarse para acusar a un artista.
- Entrenado sobre Suno v3-v5.5 y Udio; generadores o versiones nuevas pueden escapar a la deteccion.
- La musica humana de entrenamiento es de Creative Commons (Jamendo, Free Music Archive); el pop comercial masterizado, la clasica y grabaciones antiguas estan infrarrepresentados y son los mas propensos a falsos positivos. La grabacion de dominio publico de la US Marine Band usada en el autotest puntua 46, justo por debajo del umbral `possible` (50).
- No cubre canciones parcialmente generadas por IA (voces sinteticas sobre base humana o al reves).
- En MP3 de 64 kbps la sensibilidad cae de forma notable (Suno v4.5-v5.5 al 85,3 %, ACE-Step al 22 %).
- Licencia de pesos Apache-2.0 y codigo MIT; los datasets de entrenamiento conservan sus propias licencias, lo que puede afectar a la redistribucion de datos derivados.
- Sin soporte de GPU nativo ni cuantizaciones publicadas; el rendimiento depende de ONNX Runtime.
- No disponible informacion sobre sesgos por genero musical mas alla de los datos de GTZAN, ni sobre comportamiento con audio no musical.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Boazcohen/genuinote
- Repositorio y paquete: https://github.com/BoazCohenJ/Genuinote
- Codigo de entrenamiento y notebook Colab: https://github.com/BoazCohenJ/Genuinote/tree/main/train
- Demo en navegador: https://boazcohenj.github.io/Genuinote/demo/
- Dataset Suno v3: https://huggingface.co/datasets/humair025/suno-audio
- Dataset Suno varios: https://huggingface.co/datasets/webshart/suno-various-94k
- Dataset Udio: https://huggingface.co/datasets/blanchon/udio_dataset
- MTG-Jamendo: https://github.com/MTG/mtg-jamendo-dataset
- FMA: https://github.com/mdeff/fma
