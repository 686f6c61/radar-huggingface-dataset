# mojonk/demon-slayer-rvc

## Resumen

`mojonk/demon-slayer-rvc` es un repositorio de modelos de conversión de voz (voice conversion) basados en RVC v2 (Retrieval-based Voice Conversion) a 40 kHz, entrenados sobre voces del doblaje en inglés de la serie Demon Slayer. Lo publica el usuario de Hugging Face `mojonk` (firmado en la model card como AirBudd Dwyer) y reúne cinco voces distintas: Akaza, Muzan, Tanjiro, Gyutaro e Himejima, cada una en un archivo comprimido con su modelo `.pth` y su índice de características `.index`.

No es un modelo de lenguaje: es un conjunto de checkpoints de RVC v2 para transformar una voz de entrada en la voz objetivo manteniendo el contenido prosódico. El repositorio ocupa 1,2 GB y se distribuye bajo licencia `other`, sin que la model card concrete los términos. Su relevancia es acotada: se trata de un artefacto de aficionado, sin benchmarks publicados, con cero descargas y cero likes en el momento de la consulta, y con implicaciones legales claras por el uso de voces de doblaje con derechos de autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion), 40 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de conversion de voz, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (voces del doblaje en ingles; no se declaran idiomas adicionales) |
| Licencia | other (terminos no concretados en la model card) |
| Formato de pesos | `.pth` (checkpoint PyTorch) acompanado de `.index` (indice de caracteristicas), empaquetados en zip por voz |

## Arquitectura y entrenamiento

RVC v2 es una arquitectura de conversion de voz de tipo encoder-decoder con un codificador de contenido (HuBERT/ContentVec en las implementaciones habituales) y un generador neuronal con discriminadores tipo HiFi-GAN; el indice `.index` permite la recuperacion de caracteristicas (retrieval) para mejorar la similitud timbrica. La model card no detalla la arquitectura interna ni los hiperparametros mas alla de la version (RVC v2) y la frecuencia de muestreo (40 kHz).

El entrenamiento se realizo en GPUs alquiladas en RunPod en noviembre de 2026. Cada voz se entreno con un numero distinto de clips y epochs:

| Voz | Dataset | Entrenamiento |
|---|---|---|
| Akaza | 293 clips, 11,1 min | 250 epochs, RTX 4090 |
| Muzan | 482 clips, 18,3 min | 250 epochs, RTX 4090 |
| Tanjiro | 1528 clips, 56,0 min | 114 epochs, RTX 4090 |
| Gyutaro | 266 clips, 10,7 min | 250 epochs, RunPod GPU |
| Himejima | 239 clips, 9,2 min | 250 epochs, RunPod GPU |

Los datos de entrenamiento son extractos de audio del doblaje en ingles de la serie. No se indica si hubo aumento de datos, limpieza de silencios, ni division train/validacion. Los ajustes recomendados por el autor son pitch 0, protect 0.33 y seguimiento de tono RMVPE.

## Capacidades

- Conversion de voz (voice-to-voice) de una grabacion de entrada a la voz objetivo, preservando el contenido linguistico y la prosodia.
- Cinco voces distintas entrenadas de forma independiente (Akaza, Muzan, Tanjiro, Gyutaro e Himejima).
- Frecuencia de muestreo de 40 kHz, adecuada para audio de calidad media-alta.
- Recuperacion de caracteristicas mediante el indice `.index` para mejorar la similitud con la voz original.
- Seguimiento de tono mediante RMVPE (recomendado por el autor).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Doblaje de aficionado: transformar la voz de un actor de doblaje no profesional en una de las voces del repositorio para proyectos de fan-dub, usando pitch 0 y protect 0.33 como ajustes de partida.
- Mods de videojuegos: sustituir lineas de dialogo de personajes en mods de PC mediante conversion por lotes de los clips originales.
- Creacion de contenido en video: aplicar una voz concreta a narraciones o sketches en YouTube o TikTok, siempre que se cuente con derechos sobre la voz de origen.
- Prototipado de personajes: generar pruebas de voz para animacion o machinima antes de contratar a un actor real.
- Investigacion sobre conversion de voz: usar los checkpoints como referencia para comparar tecnicas de pitch tracking (RMVPE frente a otras) o de retrieval con el indice `.index`.
- Educacion y demostraciones: ilustrar en talleres como funciona RVC v2 con modelos ya entrenados, sin necesidad de reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; en RVC v2 la inferencia suele requerir entre 2 y 4 GB de VRAM segun la longitud del audio y el backend.
- GPU recomendadas: el autor cita RTX 4090 para el entrenamiento; para inferencia, cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en la practica.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: el ecosistema RVC (interfaz web de RVC, w-okada voice changer, aplicaciones derivadas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mojonk/demon-slayer-rvc | RVC v2 | 40 kHz | 5 | other | Hugging Face, 0 descargas |
| RVC v2 base (RVC-Project) | RVC v2 | 32-48 kHz | no aplica (framework) | MIT (framework) | GitHub |
| Modelos RVC de voces individuales en HF | RVC v2 | variable | 1 por repo | variable | Hugging Face |

La comparativa con modelos concretos de la misma categoria no esta disponible en la informacion proporcionada; el framework RVC v2 es la referencia tecnica y este repositorio solo aporta checkpoints entrenados.

## Limitaciones y advertencias

- Licencia `other` sin terminos concretados: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el repositorio.
- Las voces provienen del doblaje en ingles de Demon Slayer, material con derechos de autor: su uso publico o comercial puede infringir derechos de imagen y de voz de los actores originales y de la productora.
- Datasets pequenos (entre 9,2 y 56 minutos por voz): la calidad y la generalizacion seran limitadas, con artefactos probables en registros o emociones no representados.
- No se declaran idiomas soportados; las voces estan entrenadas sobre audio en ingles, por lo que la conversion de audio en castellano puede degradar la naturalidad.
- No hay benchmarks, evaluaciones de similitud (MOS, SECS) ni comparativas publicadas.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso ni de validacion por la comunidad.
- Riesgo de alucinacion no aplica (no es un modelo generativo de texto), pero si existe riesgo de artefactos acusticos y de suplantacion de voz.
- Los ajustes recomendados (pitch 0, protect 0.33, RMVPE) son los del autor y pueden no ser optimos para todas las entradas.

## Enlaces

- Hugging Face: https://huggingface.co/mojonk/demon-slayer-rvc
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
