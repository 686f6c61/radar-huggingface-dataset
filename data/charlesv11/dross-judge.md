# charlesv11/dross-judge

## Resumen
Dross judge es un sistema de clasificacion de texto disenado para detectar "slop" en publicaciones de X: engagement farming, hype vacio, spam y consejos copiados y pegados. Lo desarrolla charlesv11 y se publica como adaptadores LoRA con cabezas de puntuacion sobre dos modelos base de gran tamano, `google/gemma-4-31B` y `Qwen/Qwen3.8-27B`. Forma parte de Dross, una extension de navegador para X, y actua como segunda opinion sobre las publicaciones en las que el modelo pequeno que corre en el dispositivo no tiene confianza.

El sistema combina dos lectores: Gemma analiza el texto junto con contexto (publicacion citada, numero de imagenes y hasta cinco publicaciones anteriores del mismo autor), mientras que Qwen evalua solo el texto. La puntuacion final es la media de los logits estandarizados de ambos modelos. No es un detector de IA, sino un evaluador de como se lee una publicacion. El repositorio ocupa 1,7 GB y no incluye los modelos base, que el usuario debe descargar por separado.

Su relevancia actual radica en que ofrece una alternativa de inferencia autoalojada para filtrar ruido en redes sociales con metricas publicadas sobre un conjunto de 4.226 publicaciones inglesas de 2026, con 650 de ellas etiquetadas como slop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rango 32) y cabezas de puntuacion sobre modelos base transformer; ensemble de dos clasificadores |
| Parametros totales | No disponible (los adaptadores LoRA son ligeros; los modelos base son Gemma-4-31B y Qwen3.8-27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (adaptadores y modelos base); ficheros Python bajo MIT, copyright 2026 Conifer |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento
El sistema se compone de dos adaptadores LoRA de rango 32, cada uno con una cabeza de puntuacion, montados sobre dos modelos base distintos. Gemma procesa la publicacion con su contexto (texto citado, recuento de imagenes de 1 a 4 y hasta cinco publicaciones previas del autor, ordenadas de mas reciente a mas antigua), mientras que Qwen lee unicamente el texto. La salida es la media de los logits estandarizados de ambos modelos, aplicando los centros y escalas publicados: `((gemma + 0.6875) / 1.8736 + (qwen + 0.8438) / 1.9926) / 2`.

El entrenamiento se hizo con puntuaciones de 0 a 3 asignadas por los modelos Opus y Neon a publicaciones en ingles de X, siguiendo una guia escrita. Cada modelo aprendio la media de ambas puntuaciones en tres pasadas con tasa de aprendizaje 0,0001. Qwen se entreno con aproximadamente 19.000 publicaciones y Gemma con las mismas mas unas 6.000 adicionales juzgadas con su contexto. En el texto de entrenamiento de Gemma se incluian el nombre de la cuenta y el destinatario de la respuesta, aunque Dross no envia esos datos y los resultados publicados se obtuvieron sin ellos. Para Gemma se variaron emoji y formato, de modo que apenas afectan a las puntuaciones. Las publicaciones provienen de colecciones publicas de Hugging Face, algunas sin licencia declarada, y ni los posts ni los veredictos se han publicado por pertenecer a sus autores.

## Capacidades
- Clasificacion binaria/continua de publicaciones como slop o no slop, devolviendo una puntuacion numerica por publicacion.
- Deteccion de engagement farming, hype vacio, spam y consejos copiados.
- Analisis de contexto: publicacion citada, numero de imagenes y hasta cinco publicaciones anteriores del mismo autor.
- Procesamiento de publicaciones cortas (la mitad del conjunto de evaluacion tiene menos de 208 caracteres).
- Ensemble de dos modelos con calibracion mediante centros y escalas por modelo.
- Umbrales de corte recomendados: 0,34 para retirar y -0,12 para marcar.
- No soporta otros idiomas, otras plataformas ni capacidades de generacion, tool calling o agentes.

## Casos de uso
- Filtrado de tu propio timeline: integrar el sistema en la extension Dross para clasificar publicaciones y ocultar o plegar las que superan el umbral de 0,34, con el modelo pequeno del dispositivo y esta segunda opinion solo cuando hay duda.
- Moderacion asistida con revision humana: ordenar el feed por puntuacion de slop y revisar manualmente las marcadas como sospechosas, sin automatizar sanciones.
- Investigacion sobre calidad de contenido en redes: usar el sistema para etiquetar muestras de publicaciones en ingles de X y estudiar tendencias de spam o engagement farming.
- Curaduria de comunidades: priorizar publicaciones con puntuacion baja para destacar contenido que aporta algo, segun el criterio de la guia de evaluacion.
- Monitorizacion de cuentas concretas: aprovechando el contexto de publicaciones anteriores del autor, detectar patrones repetitivos de spam a lo largo del tiempo.
- Evaluacion comparativa de filtracion: replicar los umbrales publicados (0,34 y -0,12) para medir la tasa de publicaciones marcadas en un conjunto propio de posts de X en ingles.
- Anotacion de datasets: generar etiquetas preliminares sobre publicaciones en ingles de X para entrenar o ajustar modelos mucho mas ligeros que corran en el navegador.

## Benchmarks y rendimiento
Resultados publicados sobre 4.226 publicaciones publicas en ingles de 2026 (650 de ellas slop), ponderados a una mezcla con 4,3 % de slop:

| Metrica | Slop marcado | Slop retirado | Publicaciones buenas marcadas | Publicaciones buenas retiradas |
|---|---|---|---|---|
| Dross en el dispositivo | 83% | 57% | 6,4% | 2,1% |
| Con segunda opinion en 1 de cada 5 | 85% | 75% | 1,9% | 0,8% |
| Estos dos modelos en cada publicacion | 89% (85-92) | 79% (73-84) | 2,1% | 0,8% |

Umbrales publicados:

| Corte | Publicaciones buenas por encima (estimacion) | Slop por encima (estimacion) |
|---|---|---|
| 0,34 | 1% | 82% |
| -0,12 | 3% | 92% |
| -0,36 | 5% | 95% |

Los veredictos de referencia fueron asignados por modelos (Opus, Neon y, en tres de los cuatro conjuntos, Astra) siguiendo una guia escrita, no por evaluadores humanos.

## Requisitos de hardware
- VRAM estimada: alrededor de 120 GB de memoria grafica, por ejemplo una H200 o dos tarjetas de 80 GB (con la segunda colocada con `device=1`).
- No cabe en GPUs de consumo convencionales: los dos modelos base de 31B y 27B requieren hardware de centro de datos.
- Opciones de despliegue: Python con `torch==2.16.0`, `transformers==5.27.1`, `peft==0.22.0` y `flash-linear-attention==0.6.2`; el repositorio incluye `model.py` y `prompts.py` con el cargador `Ensemble` y `TorchScorer`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han proporcionado alternativas comparables en la informacion disponible. En la propia practica del proyecto, el punto de comparacion es el modelo pequeno que corre en el dispositivo dentro de Dross, que obtiene un 83% de slop marcado y un 57% de slop retirado frente al 89% y 79% de este ensemble, a costa de necesitar 120 GB de VRAM frente a la inferencia local en el navegador.

## Limitaciones y advertencias
- El criterio de evaluacion procede de modelos (Opus y Neon), que ademas formaron parte de los evaluadores; ningun humano ha revisado los veredictos, por lo que el sistema comparte sus gustos y sesgos.
- Solo se entreno con publicaciones en ingles de X; no hay datos sobre su comportamiento en otros idiomas o plataformas.
- Las publicaciones mas recientes que las de julio de 2026 pueden degradar su rendimiento si no se reentrena con ejemplos nuevos.
- No se ha medido si trata de forma injusta dialectos o ingles de segunda lengua.
- Las publicaciones anteriores del autor influyen en la puntuacion, de modo que en parte juzga la cuenta y no solo la publicacion.
- No es un detector de IA: juzga como se lee una publicacion, no quien la escribio.
- Uso recomendado: plegar, ordenar o etiquetar publicaciones para alguien que pueda revisar el motivo y deshacerlo. No debe usarse para sancionar cuentas, decidir que pueden leer otros ni como evidencia sobre una persona.
- Los datos de entrenamiento provienen de colecciones publicas de Hugging Face, algunas sin licencia declarada; ni las publicaciones ni los veredictos se han liberado.
- Licencia Apache 2.0 para adaptadores y modelos base; MIT para los ficheros Python.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/charlesv11/dross-judge
- Modelo base Gemma: https://huggingface.co/google/gemma-4-31B (revision 5bbc2fb1c1b2c611d06e3d9f23c170ba21659d89)
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B (revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0)
- Repositorio git no disponible; paper no disponible; demo publica no disponible.
