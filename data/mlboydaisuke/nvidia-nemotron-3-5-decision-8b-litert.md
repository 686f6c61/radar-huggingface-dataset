# mlboydaisuke/NVIDIA-Nemotron-3.5-Decision-8B-LiteRT

## Resumen

NVIDIA Nemotron 3.5 Decision 8B en formato LiteRT es una conversion no oficial, realizada por el usuario mlboydaisuke, del modelo original `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. El modelo se ha convertido a un unico archivo TFLite con pesos de 8 bits, pensado para ejecutarse en la GPU de un Mac con Apple Silicon mediante `ai-edge-litert`. No es un modelo generativo: es un modelo de decision que recibe una peticion JSON con un estado ("evidence") y una o varias preguntas tipadas, y devuelve respuestas estructuradas (opcion elegida, probabilidad de si/no o puntuacion en una escala).

La relevancia de esta ficha radica en que muestra un caso poco frecuente de despliegue: un modelo de 8.000 millones de parametros convertido a LiteRT para inferencia local en hardware de consumo (Apple M4 Max), con cuantizacion int8 por fila y una proyeccion de vocabulario recortada a las 256 filas que leen las decisiones. El modelo no puede generar texto libre; su unica funcion es clasificar y puntuar opciones a partir de un contexto de hasta 8.192 tokens.

La conversion es experimental y el propio autor advierte de que solo se ha probado en un Apple M4 Max de 128 GB con macOS 27.0 y `ai-edge-litert` 2.5.0. No hay garantia de funcionamiento en telefonos, otros Macs u otras GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base NVIDIA Nemotron 3.5 Decision 8B; detalles no disponibles) |
| Parametros totales | 8.000 millones (segun nombre del modelo y tamano del archivo: 8.004.911.104 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens por pregunta (el original soporta 131.072) |
| Tipos de cuantizacion | int8 con una escala por fila en las matrices de pesos |
| Idiomas soportados | ingles y multilingue (la model card indica en, multilingual) |
| Licencia | openmdw-1.1 |
| Formato de pesos | TFLite / LiteRT (`nemotron-3.5-decision-8b_int8.tflite`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base mas alla de que es un transformer de 8.000 millones de parametros. La model card de la conversion no describe el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO. Lo que si se documenta es el proceso de conversion: los pesos se han cuantizado a enteros de 8 bits con una escala por fila, y la proyeccion del vocabulario se ha recortado para conservar unicamente las 256 filas que leen las decisiones, lo que impide la generacion de texto libre.

Una innovacion tecnica destacable es que el modelo se ejecuta mediante firmas precompiladas (`decide_1024`, `decide_8192`) que se seleccionan segun la longitud de la pregunta: una pregunta de 846 tokens se ejecuta en `decide_1024`. Cada pregunta supone un unico forward pass en el layout por defecto del modelo original; no se incluye el layout que comparte un estado entre preguntas. La inferencia debe mantenerse en float32 en la GPU, ya que con la precision por defecto las probabilidades pueden desviarse hasta 0,26 respecto al modelo original.

## Capacidades

- Clasificacion de texto en forma de preguntas tipadas: `choice` (entre 2 y 256 opciones nombradas), `noul` (si/no, con probabilidad de "si") y `score` (entre 2 y 256 niveles, con puntuacion esperada contada desde 0).
- Devuelve probabilidades por opcion, confianza y leyenda de niveles, en formato JSON estructurado.
- Procesamiento de contexto largo: hasta 8.192 tokens por pregunta, incluyendo estado y prompt.
- Soporte multilingue: la model card menciona lecturas de prueba en ingles, japones, aleman y espanol.
- No soporta generacion de texto libre (la proyeccion de vocabulario esta recortada).
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidad de decision multi-pregunta dentro de una misma peticion JSON.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y varias preguntas tipadas (equipo responsable, urgencia, severidad). En el ejemplo de la model card, un ticket con "The service is down" se clasifica como `operations` con confianza 0,998 y urgencia `noul` de 0,986.
- Enrutamiento de correos o formularios: con preguntas `choice` de hasta 256 opciones se puede asignar un mensaje a un departamento, categoria o prioridad con probabilidades por opcion.
- Moderacion de contenido con umbrales: usando preguntas `noul` se obtiene la probabilidad de que un texto cumpla una condicion (por ejemplo, "es spam"), lo que permite fijar umbrales de actuacion.
- Puntuacion de calidad o riesgo: con preguntas `score` de varios niveles se obtiene una puntuacion esperada continua (por ejemplo, severidad de impacto de 0 a 2), util para ordenar colas de revision.
- Clasificacion local en Mac sin conexion: al ejecutarse con LiteRT en la GPU de un Apple M4 Max, permite procesar documentos sensibles sin enviar datos a la nube.
- Analisis de documentos largos: con hasta 8.192 tokens por pregunta se pueden clasificar contratos, informes o hilos de conversacion completos en una sola pasada.
- Extraccion de decisiones estructuradas en pipelines: la salida JSON con probabilidades y leyendas se integra directamente en sistemas de automatizacion que necesiten decisiones auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye datos de velocidad y de fidelidad respecto al modelo original:

| Metrica | Valor |
|---|---|
| Pregunta de 846 tokens (`decide_1024`) | 1,31 s por pregunta (mediana de 10 ejecuciones, Apple M4 Max, float32) |
| Pregunta de 8.190 tokens (`decide_8192`) | 13,97 s y 13,95 s por pregunta (dos mediciones) |
| Memoria pico del proceso | 13,0 GiB (lecturas de hasta 8.190 tokens) |

Fidelidad respecto al original en float32 con PyTorch:

| Lecturas | Misma opcion top | Diferencia maxima | Diferencia media |
|---|---|---|---|
| 25 cortas (132-181 tokens) | 25/25 | 0,0076 | 0,0006 |
| 32 largas (664-5.956 tokens) | 32/32 | 0,0424 | 0,0020 |
| 12 amplias (152-8.190 tokens) | 12/12 | 0,0333 | 0,0032 |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo del modelo ocupa 8,0 GB; la memoria pico del proceso medida fue de 13,0 GiB en un Apple M4 Max de 128 GB.
- GPU recomendadas: Apple M4 Max (unico dispositivo probado). No se han probado telefonos, otros Macs ni otras GPU.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada suficiente (se probo en M4 Max de 128 GB). No hay datos para tarjetas NVIDIA consumer.
- Opciones de despliegue: `ai-edge-litert` 2.5.0 con GPU mediante Metal, `numpy`, `tokenizers==0.23.3` y `huggingface_hub`. El script `decide.py` incluido en el repositorio ejecuta las peticiones.
- Latencia y throughput: 1,31 s por pregunta de 846 tokens y aproximadamente 14 s por pregunta de 8.190 tokens en el M4 Max, en float32.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Decision 8B LiteRT (esta ficha) | 8.000 M | 8.192 tokens por pregunta | TFLite/LiteRT int8 | openmdw-1.1 | Hugging Face (conversion no oficial) |
| NVIDIA Nemotron 3.5 Decision 8B BF16 (original) | 8.000 M | 131.072 tokens | BF16 (PyTorch) | openmdw-1.1 | Hugging Face (oficial NVIDIA) |

No se conocen otras alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Conversion no oficial: no la ha realizado NVIDIA; el autor solo la ha probado en un Apple M4 Max con macOS 27.0, Python 3.12 y `ai-edge-litert` 2.5.0.
- Contexto reducido: una pregunta puede tener como maximo 8.192 tokens (frente a 131.072 del original); `decide.py` rechaza preguntas mas largas con un error.
- Sin generacion de texto: la proyeccion de vocabulario esta recortada a 256 filas, por lo que el archivo no puede generar texto.
- No incluye el layout del original que comparte un estado entre preguntas; cada pregunta es un forward pass independiente.
- Precision obligatoria: debe mantenerse float32 en la GPU; con la precision por defecto las probabilidades pueden desviarse hasta 0,26 respecto al original.
- Textos con una palabra repetida muchas veces pueden alejarse mas: un caso de 2.048 tokens dio P(yes) 0,972 con esta conversion frente a 0,755 con el original.
- La confianza devuelta no es una probabilidad calibrada de acierto.
- Incompatibilidad con `tokenizers` 1.0.0: debe usarse la version 0.23.3.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica directamente al no generar texto, pero las probabilidades pueden no estar calibradas.
- Restricciones de licencia: openmdw-1.1; deben revisarse los textos de `LICENSE`, `NOTICE` y `licenses/` del repositorio para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Decision-8B-LiteRT
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Licencia: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Decision-8B-LiteRT/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Decision-8B-LiteRT/blob/main/NOTICE
- Directorio de licencias: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Decision-8B-LiteRT/tree/main/licenses
