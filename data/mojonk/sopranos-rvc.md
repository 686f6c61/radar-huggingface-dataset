# mojonk/sopranos-rvc

## Resumen

`mojonk/sopranos-rvc` es un repositorio de modelos de conversion de voz (voice conversion) basados en RVC v2 (Retrieval-based Voice Conversion), entrenados con muestras de audio de personajes de la serie de television *The Sopranos*. El autor, `mojonk`, publica nueve voces distintas empaquetadas en ficheros zip, cada una con su modelo `.pth` y su indice de caracteristicas `.index`, con un total de 1,8 GB en el repositorio.

El modelo no es un modelo de lenguaje ni un generador de texto: es un sistema de sintesis/transformacion de voz que toma un audio de entrada y lo convierte para que suene con la voz de un personaje concreto. RVC v2 emplea una arquitectura de codificador de contenido (basada en HuBERT/ContentVec), un extractor de tono (pitch) y un decodificador neuronal tipo VITS, con un indice de caracteristicas recuperadas para mejorar la similitud timbrica.

Es relevante en el ambito del doblaje, la creacion de contenido y la investigacion en clonacion de voz, aunque su uso plantea cuestiones legales y eticas claras al tratarse de voces de actores reales sin licencia explicita de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion): codificador de contenido, extractor de pitch y decodificador neuronal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en `.pth`, sin cuantizacion documentada) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | `.pth` (PyTorch) e indice `.index` por voz |

## Arquitectura y entrenamiento

Cada voz se ha entrenado de forma independiente con RVC v2 a 40 kHz. El pipeline RVC v2 combina un codificador de contenido que extrae representaciones lingüisticas del audio de entrada, un seguidor de tono (pitch tracking) y un decodificador que reconstruye la onda con el timbre objetivo. El fichero `.index` almacena caracteristicas recuperadas para mejorar la fidelidad al timbre durante la inferencia.

Segun la model card, todos los modelos se entrenaron durante 200 epocas en GPUs alquiladas en RunPod en diciembre de 2026. Los datasets varian entre 390 y 827 clips y entre 11,7 y 23,8 minutos de audio por voz. Las voces de Tony Soprano, Christopher Moltisanti y Paulie Walnuts se entrenaron en A40; el resto (Phil Leotardo, Adriana La Cerva, Carmela Soprano, Dr. Melfi, Anthony Jr. y Meadow Soprano) en RTX 4090. No se documentan detalles sobre el proceso de limpieza del dataset, la funcion de perdida ni si hubo aumentos de datos.

## Capacidades

- Conversion de voz (voice-to-voice): transforma un audio de entrada para que suene con el timbre de uno de los nueve personajes.
- Nueve voces entrenadas: Tony Soprano, Christopher Moltisanti, Paulie Walnuts, Phil Leotardo, Adriana La Cerva, Carmela Soprano, Dr. Melfi, Anthony Jr. y Meadow Soprano.
- Seguimiento de tono configurable mediante RMVPE, con ajustes recomendados por el autor (pitch 0, protect 0.33).
- Indice de caracteristicas (`.index`) para mejorar la similitud de timbre.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- Capacidades multilingues: no disponible (no se documenta el idioma de los datos de entrenamiento; por el origen, presumiblemente ingles).

## Casos de uso

- Doblaje y parodia de contenido audiovisual: convertir la voz de un hablante en la de un personaje para videos de fans o piezas de entretenimiento, usando el modelo `.pth` correspondiente y el indice `.index` en un pipeline RVC.
- Creacion de mods o contenido de audio para videojuegos y proyectos personales: aplicar la voz de Tony Soprano o Paulie Walnuts a lineas de dialogo grabadas por el propio usuario.
- Investigacion comparativa en clonacion de voz: evaluar la calidad de RVC v2 con datasets pequenos (11-24 minutos) y distintos entornos de entrenamiento (A40 frente a RTX 4090).
- Produccion de podcast o audiolibros de fans: transformar la locucion propia a una de las voces disponibles manteniendo el control de tono (pitch 0) y de proteccion de consonantes (protect 0.33).
- Pruebas de deteccion de deepfakes de audio: generar muestras sinteticas etiquetadas para entrenar o validar sistemas de deteccion de voz clonada.
- Experimentos de transferencia de estilo vocal: analizar como RVC v2 generaliza con pocos minutos de audio por hablante y con indices de caracteristicas recuperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los modelos RVC v2 de este tipo suelen ejecutarse en GPUs de consumo con pocos GB de VRAM, pero el autor no publica cifras.
- GPU recomendadas para entrenamiento (segun la model card): NVIDIA A40 y RTX 4090.
- Cabe en GPU de consumo: si, segun los propios datos de entrenamiento (RTX 4090 para seis de las nueve voces); no se confirma compatibilidad con GPUs de gama inferior.
- Opciones de despliegue: no se documentan en el repositorio; los pesos `.pth` son compatibles con el ecosistema RVC (herramientas de inferencia RVC), pero no se listan integraciones concretas como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de voz).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mojonk/sopranos-rvc` | RVC v2 (conversion de voz) | no disponible | no aplica | other | Hugging Face |
| RVC v2 base (proyecto RVC) | RVC v2 (conversion de voz) | no disponible | no aplica | MIT (proyecto base) | GitHub / Hugging Face |
| So-VITS-SVC | SVC (conversion de voz) | no disponible | no aplica | AGPL-3.0 (proyecto base) | GitHub |
| Seed-VC | Conversion de voz zero-shot | no disponible | no aplica | no disponible | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos; el uso comercial no esta autorizado de forma explicita y requiere consultar al autor.
- Voces de actores reales de *The Sopranos*: el uso de estas voces sin consentimiento plantea riesgos legales (derechos de imagen y voz) y eticos (suplantacion, deepfakes).
- Riesgo de alucinacion no aplica en el sentido de texto, pero si existe riesgo de artefactos y perdida de inteligibilidad en la conversion de voz, especialmente con audios de entrada ruidosos o con pitch fuera de rango.
- Tamano de los datasets muy reducido (11,7-23,8 minutos por voz): la calidad puede degradarse en dominios acusticos distintos a los del entrenamiento (otro idioma, otro tipo de microfono, ruido de fondo).
- No se documentan sesgos, idiomas de entrenamiento ni evaluaciones objetivas de calidad (MOS, similitud de hablante).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni soporte documentado.
- No se indica el proceso de limpieza de datos ni si se elimino musica o ruido de los clips originales.

## Enlaces

- Hugging Face: https://huggingface.co/mojonk/sopranos-rvc
- Proyecto RVC (referencia del framework): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
