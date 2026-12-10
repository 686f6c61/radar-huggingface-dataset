# LzByte/cohere-transcribe-2.0-ca

## Resumen
Cohere transcribe 2.0 ca es un ajuste fino del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, desarrollado por el usuario independiente LzByte. Su objetivo es anadir catalan a un modelo base que no lo soportaba (con tasas de error superiores al 70 % en habla catalana) y, sobre todo, resolver el cambio de idioma dentro de una misma grabacion entre catalan y castellano. La model card reporta un WER medio del 12,9 % en tres conjuntos mixtos, frente al 24,4 % de Whisper large-v3.

El modelo mantiene la arquitectura, el tamano y el coste de inferencia del modelo base: 2.147 millones de parametros, un encoder FastConformer de 48 capas y un decoder de 8 capas. La adaptacion se hizo con un adaptador LoRA de rango 32 y alpha 64 sobre las proyecciones de atencion y feed-forward, que posteriormente se fusiono en los pesos con escala 0,9. El resultado es un checkpoint unico cargable con el mismo codigo que el modelo original.

Es relevante para entornos de transcripcion reales en Cataluna y la Comunidad Valenciana, donde las conversaciones alternan idiomas de forma natural. La licencia Apache 2.0 y el entrenamiento exclusivo con datos licenciados para uso comercial lo hacen apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: FastConformer (48 capas) + decoder transformer (8 capas) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 34 segundos |
| Tipos de cuantizacion | safetensors en fp32/bf16; GGUF disponible en el repo |
| Idiomas soportados | catalan (central, valenciano, balear, noroccidental y septentrional) y castellano, con deteccion automatica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo parte de CohereLabs/cohere-transcribe-2.0, un sistema ASR encoder-decoder con encoder FastConformer de 48 capas y decoder de 8 capas. Sobre esa base se anadieron adaptadores LoRA de rango 32 y alpha 64 en las proyecciones de atencion y feed-forward de las 48 capas del encoder y las 8 del decoder; los modulos convolucionales del encoder no se adaptaron. Se entrenaron 70 millones de parametros (3,3 % del total) mas los embeddings de dos tokens de prompt: el token de idioma catalan (que ya existia en el vocabulario base aunque el idioma no estuviera soportado) y el token de control de puntuacion. El resto de pesos permanecio congelado.

Para la publicacion, el adaptador se fusiono en los pesos base con la formula W' = W + 0,9 · (alpha/r) · B·A. La escala 0,9 se eligio sobre datos de validacion porque mantiene la precision en catalan y mejora la del castellano. El entrenamiento incluyo degradaciones simuladas de telefonia, videollamada y reverberacion de sala, y se trabajo con segmentos de hasta 34 segundos. La model card indica que solo se usaron datos con licencia para uso comercial.

## Capacidades
- Transcripcion de voz a texto en catalan y castellano, con deteccion automatica del idioma por segmento.
- Manejo de code-switching: una grabacion puede cambiar de idioma en cualquier punto y cada parte se transcribe en el idioma hablado.
- Salida con puntuacion, mayusculas y numeros escritos como digitos.
- Marcas de tiempo a nivel de palabra, utiles para asignar el texto a hablantes mediante diarizacion.
- Robustez ante audio degradado: telefonia, videollamada y reverberacion de sala.
- Cobertura de acentos catalanes: central, valenciano, balear, noroccidental y septentrional.
- No se documenta soporte de tool calling, agentes ni otras modalidades.

## Casos de uso
- Subtitulado de television y medios audiovisuales: la combinacion de marcas de tiempo por palabra y cambio de idioma automatico permite generar subtitulos sincronizados en programas donde se intercala castellano dentro de frases en catalan, con un WER del 19,2 % en el conjunto de television reportado.
- Transcripcion de plenos y actas parlamentarias: el modelo obtiene un 15,4 % de WER en discurso parlamentario catalan, frente al 30,5 % de Whisper large-v3, y gestiona las palabras y frases en castellano insertadas en intervenciones catalanas.
- Atencion al cliente telefonica: el entrenamiento con degradacion de telefonia y su ventana de 34 segundos por segmento permiten transcribir llamadas de soporte en ambos idiomas sin configurar el idioma por llamada.
- Actas de reuniones y videollamadas: la robustez ante reverberacion y la deteccion automatica de idioma encajan con reuniones donde los participantes alternan catalan y castellano.
- Generacion de subtitulos para plataformas de contenido: el formato GGUF del repositorio facilita el despliegue en entornos con llama.cpp u otras herramientas compatibles, y las marcas de tiempo permiten alinear el texto con el video.
- Analisis de encuestas y entrevistas: la transcripcion de habla espontanea (8,6 % de WER en catalan espontaneo) sirve para procesar entrevistas abiertas y clasificar respuestas por tematica.
- Sistemas de accesibilidad: transcripcion en tiempo real de clases o charlas con salida puntuada y con mayusculas, lista para lectores de pantalla o resumenes posteriores.

## Benchmarks y rendimiento
Tasa de error de palabra (%), menor es mejor. Puntuacion y mayusculas ignoradas y numeros normalizados a digitos.

| Conjunto de prueba | Cohere base | Whisper large-v3 | AINA Whisper | Este modelo |
|---|---|---|---|---|
| Catalan, habla leida (3 conjuntos, 2.634 grabaciones) | 72,8 | 9,2 | 8,2 | 4,4 |
| Catalan, habla espontanea de video online (518 grabaciones) | 75,6 | 14,4 | 5,9 | 8,6 |
| Catalan, discurso parlamentario (2 conjuntos, 2.792 grabaciones) | 72,5 | 30,5 | 27,7 | 15,4 |
| Catalan y castellano en la misma grabacion (3 conjuntos, 1.419 grabaciones) | 49,5 | 24,4 | 22,7 | 12,9 |
| Castellano (3 conjuntos, 1.758 grabaciones) | 3,9 | 5,7 | 5,9 | 4,4 |

Desglose de los conjuntos mixtos: grabaciones ensambladas con segmentos en catalan y castellano, 4,1 % (Whisper large-v3 25,4 %, AINA Whisper 21,1 %); discurso parlamentario con palabras y frases en castellano dentro de frases catalanas, 15,3 % (27,3 %, 22,2 %); television con castellano intercalado, 19,2 % (20,4 %, 24,7 %).

En habla espontanea, la referencia incluye muletillas y repeticiones que el modelo omite por diseno; excluyendolas, este modelo obtiene 7,1 % y AINA Whisper 4,9 %. En marcas de tiempo por palabra, el 100 % de las palabras cae en el segmento correcto, con un error mediano de inicio y fin de 0,01 a 0,04 segundos.

## Requisitos de hardware
- VRAM estimada: unos 5 GB de memoria de GPU para inferencia con marcas de tiempo, segun la model card.
- GPU recomendadas: una RTX 5080 transcribe una grabacion de 21,5 minutos en 16 segundos con marcas de tiempo. Cualquier GPU con 6 GB o mas de VRAM deberia ser suficiente; no se detallan resultados en A100 ni H100.
- Cabe en GPU de consumo: si, con al menos 6 GB de VRAM en el formato safetensors; el repositorio incluye GGUF para entornos con menos memoria.
- Opciones de despliegue: transformers con el codigo del modelo base (transcribe.py), llama.cpp u otros motores compatibles con GGUF, y endpoints compatibles segun las etiquetas del repositorio.
- Latencia y throughput: 16 segundos para 21,5 minutos de audio en una RTX 5080; no se publican mas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER catalan leido | WER mixto ca/es | Licencia |
|---|---|---|---|---|---|
| Este modelo | 2,15 mil millones | ca, es | 4,4 % | 12,9 % | Apache 2.0 |
| Whisper large-v3 | 1,55 mil millones | multilingue (ca incluido) | 9,2 % | 24,4 % | MIT |
| AINA Whisper (projecte-aina) | 1,55 mil millones | ca | 8,2 % | 22,7 % | no disponible en la informacion |
| Cohere transcribe 2.0 base | 2,15 mil millones | sin catalan | 72,8 % | 49,5 % | Apache 2.0 |

El modelo supera a Whisper large-v3 y a su ajuste catalan de AINA en habla leida, parlamentaria y mixta, y queda por detras de AINA en habla espontanea de video (8,6 % frente a 5,9 %). En castellano puro, el modelo base de Cohere sigue siendo el mejor (3,9 % frente a 4,4 %).

## Limitaciones y advertencias
- En grabaciones integramente en castellano, el adaptador no se puede desactivar; para obtener el rendimiento del modelo base hay que ejecutar el script con la opcion de idioma castellano, que carga el modelo base.
- En habla espontanea con muletillas, el modelo omite repeticiones y fillers por diseno, lo que penaliza el WER frente a referencias verbatim.
- Ventana de audio limitada a segmentos de hasta 34 segundos; no se documenta manejo de contextos mas largos.
- Solo cubre catalan y castellano; no se documenta soporte de otros idiomas.
- Es un ajuste fino independiente, no una publicacion de Cohere; no hay garantias de soporte ni mantenimiento.
- No se detallan sesgos especificos ni tasas de alucinacion en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los conjuntos de evaluacion no comerciales citados, que solo se usaron para medir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LzByte/cohere-transcribe-2.0-ca
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- AINA Whisper large-v3 ca: https://huggingface.co/projecte-aina/whisper-large-v3-ca-3catparla
