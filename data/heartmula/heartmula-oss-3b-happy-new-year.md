# HeartMuLa/HeartMuLa-oss-3B-happy-new-year

## Resumen

HeartMuLa-oss-3B-happy-new-year es un modelo de lenguaje musical de 3.900 millones de parametros desarrollado por MuLa Labs, publicado bajo licencia Apache 2.0. Su funcion principal es la generacion de canciones completas con voz a partir de letras y etiquetas de estilo, lo que lo situa en la categoria de modelos text-to-audio orientados a musica. Se distribuye en formato safetensors con un repositorio de 15,8 GB y forma parte de una familia mas amplia de modelos abiertos (HeartMuLa, HeartCodec y HeartTranscriptor) descrita en el paper arXiv 2601.10547.

El modelo destaca por su controlabilidad sobre las letras: el autor lo posiciona como el mejor modelo abierto de generacion musical en terminos de control lirico y calidad musical. Admite prompts en varios idiomas (chino, ingles, japones, coreano y espanol, ademas de la etiqueta multilingue) y se puede ejecutar localmente mediante la libreria heartlib, o probar en linea a traves de heartmula.com sin necesidad de GPU.

Esta variante concreta ("happy-new-year") es la recomendada por el autor frente a la version base HeartMuLa-oss-3B. Con 3.469 descargas y 67 likes en el momento de la consulta, resulta relevante para desarrolladores e investigadores que necesitan un generador musical abierto, con licencia permisiva y ejecutable en infraestructura propia, frente a alternativas cerradas tipo API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje musical (music language model); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 3.938.113.536 (aproximadamente 3,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo se distribuye en safetensors (15,8 GB) |
| Idiomas soportados | multilingue; zh, en, ja, ko, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna (tipo de transformer, mecanismo de atencion, tokenizador musical o codec acustico asociado). El modelo se presenta como un "music language model" de 3B parametros que genera audio musical completo con voz a partir de letras y etiquetas de estilo. Para la sintesis de audio se apoya en la familia HeartCodec (versiones HeartCodec-oss y HeartCodec-oss-20260123), y para transcripcion existe HeartTranscriptor-oss, segun los enlaces de la model card.

Tampoco se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La referencia tecnica completa es el paper "HeartMuLa: A Family of Open Sourced Music Foundation Models" (arXiv 2601.10547, cs.SD), que no se ha podido consultar en detalle. Cualquier afirmacion sobre innovaciones concretas (decodificacion especulativa, atencion lineal, etc.) seria especulativa y no se incluye.

## Capacidades

- Generacion de canciones completas con voz a partir de letras y etiquetas de estilo (text-to-audio musical).
- Control de las letras: el autor lo describe como el modelo abierto con mayor controlabilidad lirica y calidad musical de su categoria.
- Generacion multilingue: soporta chino, ingles, japones, coreano y espanol.
- Edicion musical en la plataforma web: cambio de letras de una cancion existente, reescritura de una sola linea y creacion de covers.
- Integracion con la familia HeartMuLa: HeartCodec para sintesis y HeartTranscriptor para transcripcion.
- Ejecucion local mediante la libreria heartlib.
- No se mencionan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking; se trata de un modelo especializado en audio musical, no de un LLM generalista.

## Casos de uso

- Creacion de maquetas musicales: un compositor escribe la letra y define etiquetas de estilo para obtener una version cantada completa de la cancion, lo que acelera la iteracion creativa antes de grabar con musicos reales.
- Produccion de jingles y musica para publicidad: generar piezas cortas con letra en espanol o ingles para campanas, ajustando el estilo mediante tags y regenerando variantes rapidamente.
- Localizacion de canciones: aprovechar el soporte multilingue (zh, en, ja, ko, es) para producir versiones cantadas de un mismo tema en distintos idiomas, manteniendo la estructura lirica.
- Contenido para creadores y plataformas sociales: generar bandas sonoras originales con voz para videos, pódcasts o streams, evitando problemas de derechos de terceros gracias a la licencia Apache 2.0.
- Educacion musical y prototipado: usar el modelo en entornos docentes para ilustrar como letra y estilo condicionan el resultado sonoro, con despliegue local via heartlib y sin dependencia de APIs.
- Investigacion en generacion musical: servir como linea base abierta de 3B parametros para experimentos de controlabilidad lirica, comparacion de codecs (HeartCodec) y evaluacion de calidad musical.
- Edicion y remezcla asistida: en MuLa Studio o mediante heartlib, reescribir una linea concreta de una cancion o generar un cover cambiando el estilo, util para productores que trabajan sobre material existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una afirmacion cualitativa del autor ("el mejor modelo abierto en controlabilidad lirica y calidad musical"), sin cifras verificables de MMLU, HumanEval, GSM8K ni metricas especificas de audio (FAD, CLAP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, un modelo de 3,9 B parametros en safetensors ocupa 15,8 GB en el repositorio; en fp16 el peso ronda los 7,9 GB, por lo que se requiere al menos esa cantidad de VRAM mas el overhead del codec de audio.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 16-24 GB (RTX 4090, A10, L4) deberia ser suficiente en fp16; para mayor throughput, A100 o H100.
- GPU de consumo: previsiblemente cabe en tarjetas con 12-24 GB segun cuantizacion, aunque el autor no publica pesos cuantizados ni guia al respecto.
- Opciones de despliegue: libreria oficial heartlib (https://github.com/HeartMuLa/heartlib) para ejecucion local; servicio gestionado en heartmula.com. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de generacion musical abiertos, por lo que no es posible establecer una comparativa cuantitativa fiable sin inventar cifras. Como referencia interna de la propia familia, el autor recomienda esta variante "happy-new-year" frente a HeartMuLa-oss-3B, y HeartCodec-oss-20260123 frente a HeartCodec-oss.

## Limitaciones y advertencias

- No se documentan en la informacion disponible sesgos conocidos del modelo; al ser multilingue y entrenado con datos musicales, es plausible que herede sesgos de estilo y de representacion de idiomas, pero no hay evidencia publicada en la model card.
- Riesgo de alucinacion en el sentido musical: letras mal pronunciadas, omisiones de versos o desviaciones del estilo solicitado; el autor no publica tasas de error.
- No se especifica la longitud de contexto, por lo que se desconoce el limite practico de letra o duracion de cancion que el modelo puede manejar de una vez.
- Cobertura idiomatica limitada a zh, en, ja, ko y es; otros idiomas no estan garantizados.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones de los modelos auxiliares (HeartCodec, HeartTranscriptor) y de los datasets de entrenamiento, no detalladas aqui.
- Para produccion, la falta de pesos cuantizados oficiales, de benchmarks publicos y de guia de despliegue a gran escala obliga a validar latencia y calidad en el entorno propio antes de integrar.
- El modelo esta especializado en audio musical; no debe emplearse como LLM generalista para texto, codigo o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B-happy-new-year
- Version base: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B
- Repositorio GitHub (heartlib): https://github.com/HeartMuLa/heartlib
- Paper: https://arxiv.org/abs/2601.10547
- Web oficial: https://heartmula.com
- Demo: https://heartmula.github.io/
- HeartCodec-oss-20260123: https://huggingface.co/HeartMuLa/HeartCodec-oss-20260123
- HeartCodec-oss: https://huggingface.co/HeartMuLa/HeartCodec-oss
- HeartTranscriptor-oss: https://huggingface.co/HeartMuLa/HeartTranscriptor-oss
- Contacto: contact@mulalabs.ai
