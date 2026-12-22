# Lucasgitguy-co/Steryo

## Resumen

Steryo es un modelo de audio-to-audio de 833 000 parametros desarrollado por Lucasgitguy-co (Gitguy268) que convierte musica mono en estereo mediante un upmix parametrico. El modelo analiza la pista completa, predice la anchura estereo (width) de cada una de 48 bandas de frecuencia a lo largo del tiempo y sintetiza una senal lateral (side) coherente, garantizando que el promedio de los canales izquierdo y derecho reconstruye exactamente la entrada mono.

El autor publica el modelo a pesar de que no supero la puerta de calidad que fijo antes del entrenamiento: en promedio no mejora a un efecto de ensanchamiento fijo con ajustes bien elegidos (error de anchura de 6,59 dB frente a 6,48 dB del baseline). La relevancia de Steryo es, por tanto, metodologica: documenta un resultado negativo con codigo, lista de datos y metricas reproducibles, lo que resulta util para investigadores que trabajen en separacion/upmix estereo y en la evaluacion de modelos generativos de audio.

Se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y soporte declarado para exportacion a ONNX. El repositorio de Hugging Face ocupa 0,0 GB y registra 27 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de prediccion parametrica de anchura estereo por banda; el modelo final parte de medianas de validacion y usa contexto de archivo completo (la arquitectura exacta de capas no se detalla en la informacion disponible) |
| Parametros totales | 833 000 (833k) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa el archivo completo; los clips de evaluacion son de 30 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien etiquetado como ONNX) |

## Arquitectura y entrenamiento

Steryo es un modelo pequeno de 833k parametros que opera sobre audio. Su funcion es predecir, para cada una de 48 bandas de frecuencia y a lo largo del tiempo, la anchura estereo deseada, y a partir de esa prediccion construir una senal side que, sumada y restada a la senal mid (el mono original), produce los canales izquierdo y derecho. Por construccion, el promedio de L y R devuelve la entrada mono: la verificacion en la puerta de calidad dio un error de 6e-8 frente a un limite de 1e-6.

El desarrollo paso por tres rondas documentadas: la ronda 1 uso una GRU que clasifica anchura y paneo por frame (8,19 dB de error de anchura, frente a 8,14 dB del baseline fijo); la ronda 2 introdujo contexto de archivo completo, prediccion directa de anchura y objetivos de medio segundo (6,38 dB frente a 6,48 dB); y la ronda 3, la publicada, normaliza las entradas, parte de las medianas y elige la mejor de tres configuraciones en validacion (6,59 dB en test, 6,06 dB en validacion frente a 6,55 dB del efecto fijo). No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF/DPO, algo por otra parte poco habitual en un modelo de audio de estas caracteristicas.

El autor senala que el problema es intrinsecamente dificil: la anchura de una mezcla es en gran medida una decision por cancion, y el modelo memoriza las pistas de entrenamiento (el error de entrenamiento sigue bajando mientras el de validacion se estanca). Como referencia, un oraculo que indicase al efecto fijo una correccion de anchura por clip reducia el error de 7,96 a 4,33 dB en 78 clips de test.

## Capacidades

- Conversion mono a estereo (upmix) de musica, prediccion de anchura estereo por banda de frecuencia (48 bandas) y por instante temporal.
- Preservacion exacta del contenido mono: el promedio de los canales L y R reconstruye la entrada (error 6e-8).
- Procesamiento de archivos completos con contexto global, no solo por frame.
- Lectura de WAV, FLAC, OGG y MP3; escritura a 44,1 kHz.
- Salida en WAV de 32 bits float sin clipping; otros formatos pueden saturar en musica alta.
- Entrada estereo: se promedia a mono antes de procesar.
- No dispone de tool calling, agentes, capacidades multilingues ni modos de razonamiento: es un modelo puramente de audio.

## Casos de uso

- Restauracion de archivos mono en catalogos musicales: el modelo permite generar una version estereo de grabaciones antiguas o mono, manteniendo la compatibilidad con la mezcla mono original gracias a la reconstruccion exacta del promedio L+R.
- Preprocesado en pipelines de produccion musical: util como paso previo a efectos que requieren una imagen estereo (reverb, compresion multibanda), aunque el autor advierte que un efecto de ensanchamiento fijo rinde igual o mejor.
- Investigacion en upmix estereo: Steryo sirve como baseline reproducible y como ejemplo documentado de resultado negativo, con codigo, datos y metricas publicadas.
- Generacion de demos y prototipos rapidos: su velocidad (328x tiempo real en CPU M4) permite procesar pistas largas en segundos sin GPU.
- Educacion y analisis de audio: las visualizaciones de anchura por banda a lo largo del tiempo permiten estudiar como varia la imagen estereo de una mezcla.
- Integracion en herramientas de escritorio: el modelo es lo bastante pequeno (833k parametros) para embeberse en aplicaciones locales de edicion de audio sin dependencias de GPU.

## Benchmarks y rendimiento

Evaluacion sobre 184 clips estereo de test de 30 segundos, de artistas no presentes en entrenamiento. Menor es mejor.

| Metodo | Error de anchura | Error de paneo |
|---|---|---|
| Mono sin cambios | 28,93 dB | 0,113 |
| Anchura fija | 6,48 dB | 0,111 |
| Anchura y paneo fijos | 6,48 dB | 0,097 |
| Steryo | 6,59 dB | 0,096 |

Puerta de calidad fijada antes del entrenamiento:

| Comprobacion | Resultado | Limite | Estado |
|---|---|---|---|
| Error de anchura frente a anchura fija | 1,8% peor | 20% mejor | falla |
| Error de paneo frente a anchura fija | 0,096 frente a 0,111 | menor | pasa |
| Promedio de L y R frente a la entrada | 6e-8 | 1e-6 | pasa |
| Velocidad en CPU M4 | 328x tiempo real | 50x | pasa |

El autor califica el aprobado de paneo como debil: el baseline de la puerta no aplica paneo alguno, y una cantidad constante de paneo obtiene practicamente la misma puntuacion que Steryo. La diferencia de anchura frente al efecto fijo esta dentro del ruido: el intervalo de confianza al 95% sobre clips va de 0,23 dB mejor a 0,56 dB peor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 833k parametros el modelo cabe holgadamente en cualquier GPU consumer (del orden de unos pocos MB en float32).
- GPU recomendadas: no se requieren; el autor reporta 328x tiempo real en una CPU Apple M4.
- Cabe en cualquier GPU consumer y tambien en CPU; no necesita aceleracion dedicada.
- Opciones de despliegue: script de Python del repositorio (steryo.py), biblioteca PyTorch con funciones load_model y upmix, y exportacion a ONNX segun las etiquetas del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: 328x tiempo real en CPU M4, frente a un objetivo de 50x.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de upmix mono a estereo. El unico punto de comparacion documentado es un efecto de ensanchamiento fijo (baseline no neuronal) con ajustes elegidos por mediana en validacion:

| Metodo | Error de anchura | Error de paneo | Licencia |
|---|---|---|---|
| Anchura fija (baseline) | 6,48 dB | 0,111 | No aplica |
| Anchura y paneo fijos (baseline) | 6,48 dB | 0,097 | No aplica |
| Steryo | 6,59 dB | 0,096 | Apache 2.0 |

## Limitaciones y advertencias

- No supera su propia puerta de calidad: en error de anchura es un 1,8% peor que un efecto de ensanchamiento fijo, y la diferencia esta dentro del ruido estadistico.
- El aprobado en paneo es debil: un paneo constante obtiene practicamente la misma puntuacion.
- Memoriza las canciones de entrenamiento: el error de entrenamiento baja mientras el de validacion se estanca.
- La anchura de una mezcla es una decision por cancion; la senal mono aporta poca informacion sobre ella, lo que limita el techo de rendimiento.
- Riesgo de clipping en musica alta si la salida no es WAV de 32 bits float.
- Las entradas estereo se promedian a mono, perdiendo la imagen estereo original.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el modelo se publica tal cual, con resultado negativo documentado.
- No hay datos de sesgos, idiomas ni cuantizaciones porque no aplican o no se han publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Steryo
- Codigo en GitHub: https://github.com/Gitguy268/steryo
- Paper referenciado en las etiquetas (arXiv:2306.14647): https://arxiv.org/abs/2306.14647
- Demos de audio (clips mono, Steryo y original): https://huggingface.co/Lucasgitguy-co/Steryo/resolve/main/demos/138846_mono.flac , https://huggingface.co/Lucasgitguy-co/Steryo/resolve/main/demos/138846_steryo.flac , https://huggingface.co/Lucasgitguy-co/Steryo/resolve/main/demos/138846_original.flac , https://huggingface.co/Lucasgitguy-co/Steryo/resolve/main/demos/133875_mono.flac , https://huggingface.co/Lucasgitguy-co/Steryo/resolve/main/demos/133875_steryo.flac , https://huggingface.co/Lucasgitguy-co/Steryo/resolve/main/demos/133875_original.flac , https://huggingface.co/Lucasgitguy-co/Steryo/resolve/main/demos/124164_mono.flac , https://huggingface.co/Lucasgitguy-co/Steryo/resolve/main/demos/124164_steryo.flac , https://huggingface.co/Lucasgitguy-co/Steryo/resolve/main/demos/124164_original.flac
- Pistas de origen (Free Music Archive, CC BY 4.0): http://freemusicarchive.org/music/P_C_III/AWARM_Signal_Long_1_hour_long/AWARM_Signal_Long , http://freemusicarchive.org/music/Mercury_and_the_Architects/Poets__The_Beast_EP/05_Mercury__The_Architects_The_Architect , http://freemusicarchive.org/music/Graham_Bole/First_New_Day/Graham_Bole_-_04_-_Lucid_Streaming
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
