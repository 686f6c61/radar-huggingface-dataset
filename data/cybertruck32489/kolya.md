# cybertruck32489/kolya

## Resumen

kolya es un modelo de conversion de voz (voice conversion, no un modelo de lenguaje) basado en RVC v2 y entrenado con la herramienta Applio. Lo publica el usuario cybertruck32489 en Hugging Face y reproduce la voz de un hablante concreto de nombre kolya, a partir de una grabacion restaurada de una conversacion telefonica de 276,06 segundos. El modelo no genera texto ni razona: transforma una locucion de entrada (canto o habla) en la voz objetivo manteniendo el contenido y la prosodia.

Tecnicamente es un pipeline generativo de audio formado por un generador y un discriminador (G + D) con vocoder HiFi-GAN a 40 kHz, inicializado desde el checkpoint MUSTAR/SnowieV3.1-40k y ajustado durante 250 epocas (3250 pasos) en una NVIDIA A10 con precision fp16. La extraccion de pitch usa rmvpe y el embedder de contenido es contentvec, con un indice FAISS (kolya.index) para recuperar el timbre.

Su relevancia es acotada pero practica: es un ejemplo completo de un fine-tuning de RVC v2 con perfil de F0 documentado (mediana de 121,4 Hz, voz de baritono), curva de entrenamiento publicada y ajustes de inferencia recomendados, lo que permite reproducir el resultado y evaluar la calidad de la conversion sobre un dataset telefonico de baja calidad. El repositorio ocupa 0,1 GB y solo declara soporte para ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (generador + discriminador, vocoder HiFi-GAN a 40 kHz) con embedder contentvec y estimador de pitch rmvpe |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en fp16 durante el entrenamiento) |
| Idiomas soportados | ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (.pth) e indice FAISS (.index) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de RVC v2 implementada en Applio: un generador y un discriminador (G + D) con vocoder HiFi-GAN a 40 kHz, adaptado desde el pretrain MUSTAR/SnowieV3.1-40k con `weight_norm` legacy. La representacion de contenido se obtiene con contentvec y el contorno de tono con rmvpe (`include_mutes=2`). Se publica tambien un indice FAISS (`kolya.index`) usado en inferencia para mezclar el timbre objetivo con el contenido de la fuente.

El dataset de entrenamiento es una grabacion restaurada de una conversacion telefonica de 276,06 segundos, troceada en 102 fragmentos de 3,0 s con 0,3 s de solapamiento. El preprocesado aplica mono, techo de -1,0 dBFS, filtro paso alto de 48 Hz (`--process-effects`) y normalizacion RMS previa. El ajuste se hizo con `batch_size=8`, 250 epocas, fp16 y una NVIDIA A10. El perfil de F0 del dataset es de baritono: mediana de 121,4 Hz, IQR 106,7-146,0 Hz y rango 10-90% de 98,0-167,6 Hz. La curva de TensorBoard muestra una mel loss que baja de 23,3341 (epoca 1) a 18,476 (epoca 250) y una KL que pasa de 4,6346 a 0,8325.

## Capacidades

- Conversion de voz many-to-one: transforma canto o habla de una fuente en la voz kolya manteniendo el contenido linguistico y la prosodia.
- Control de pitch por semitonos: desplazamiento 0 para voz masculina y centro tonal de ~121,4 Hz, -5 para hooks melódicos altos y -12 para una octava completa.
- Control fino del timbre mediante el indice FAISS: index rate recomendado de 0,35 a 0,45 (0,40 como valor por defecto).
- Proteccion de consonantes sordas configurable (`Protect voiceless consonants: 0.40`).
- Mezcla de envolvente de volumen (RMS mix 0.25) para preservar la dinamica del vocal original.
- Soporte de audio a 40 kHz (salida HiFi-GAN) y entrada telefonica de baja calidad.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Doblaje y localizacion de contenido en ruso: se puede aplicar el modelo sobre una locucion limpia para sustituir la voz del actor por la voz kolya, ajustando el pitch a 0 si el hablante es masculino y manteniendo index rate 0,40 para un timbre natural.
- Produccion musical y covers: con pitch shift de -5 o -12 semitonos se pueden reinterpretar lineas vocales agudas dentro del rango de baritono del modelo (~121,4 Hz) sin romper los graves.
- Restauracion de audios telefonicos: el modelo fue entrenado sobre una grabacion de conversacion telefonica, por lo que es adecuado para convertir voces con ancho de banda limitado y recuperar un timbre mas limpio a 40 kHz.
- Creacion de contenido para redes sociales: generacion rapida de clips de voz consistente para un personaje o narrador, usando los renders de muestra como referencia de ajustes (pitch 0, index 0,40).
- Prototipado de personajes en videojuegos o mods: asignar una voz fija a un NPC a partir de lineas grabadas por un actor y convertir todas las variaciones al timbre kolya.
- Investigacion en conversion de voz: como caso reproducible de fine-tuning RVC v2 con curva de entrenamiento, perfil de F0 y ajustes de inferencia documentados, util para comparar tecnicas de preprocesado o de seleccion de indice.
- Evaluacion de pipelines Applio: el repositorio incluye checkpoints exportados y muestras MP3 que sirven de linea base para medir el impacto de parametros como index rate o pitch shift.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la curva de entrenamiento (mel loss, gen total, KL y discriminador adversarial por epoca) y una tabla de renders de prueba sobre la acapela de MORGENSHTERN y Slava Marlow "ДОМОФОН ЧИЧА" con distintos pitch e index rate, sin metricas objetivas de calidad (MOS, FAD, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,1 GB, por lo que los pesos caben holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A10; para inferencia basta una GPU con unos pocos GB de VRAM.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4070 o superiores, aunque no se publican cifras exactas.
- Opciones de despliegue: Applio (entorno de referencia), y en general los runners de RVC v2 que aceptan checkpoints .pth e indices FAISS .index. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible. Los renders de muestra duran 95 s y se generaron en la misma maquina de entrenamiento (A10), pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kolya (cybertruck32489) | RVC v2, 40 kHz, ruso | 0,1 GB | Audio 40 kHz, F0 mediana 121,4 Hz | no disponible | Hugging Face |
| MUSTAR/SnowieV3.1-40k | RVC v2, 40 kHz (pretrain usado) | no disponible | Audio 40 kHz | no disponible | Hugging Face |
| Otros checkpoints RVC v2 de Applio | RVC v2, 40 kHz | variable | Audio 40 kHz | variable | Hugging Face / Applio |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal de kolya frente al pretrain es el ajuste sobre una unica voz de baritono ruso con dataset telefonico, mientras que SnowieV3.1-40k actua como base generica.

## Limitaciones y advertencias

- Es un modelo de conversion de voz, no un LLM: no genera texto, no razona y no soporta tool calling ni agentes.
- Dataset de entrenamiento muy pequeno (276,06 s, 102 fragmentos de 3 s), lo que limita la cobertura de registros, emociones y acentos.
- Origen telefonico del audio: aunque el preprocesado aplica HPF y normalizacion, el material de partida tiene ancho de banda reducido y puede arrastrar artefactos.
- Perfil de F0 restringido a baritono (~121,4 Hz): las voces muy agudas o femeninas requieren pitch shift negativo (-5 o -12) y pueden perder naturalidad.
- Index rate demasiado alto (0,55) "refuerza el acento del modelo" segun la propia model card, por lo que valores altos pueden introducir coloracion no deseada.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion de los pesos.
- Riesgo de uso indebido: al tratarse de una voz de una persona concreta, su uso para suplantacion o deepfakes sin consentimiento plantea problemas legales y eticos.
- Solo declarado para ruso; el comportamiento con otros idiomas no esta documentado.
- No se publican metricas objetivas de calidad (MOS, FAD) ni tiempos de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cybertruck32489/kolya
- Pretrain utilizado: https://huggingface.co/MUSTAR/SnowieV3.1-40k
- Applio (framework de entrenamiento e inferencia RVC): no se proporciona enlace en la informacion disponible
- Repositorio RVC original: no se proporciona enlace en la informacion disponible
- Paper de RVC: no se proporciona enlace en la informacion disponible
