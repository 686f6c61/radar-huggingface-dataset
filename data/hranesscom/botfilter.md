# hranesscom/botfilter

## Resumen

Botfilter es un clasificador binario de texto disenado para detectar contenido generado por IA en ingles. Lo desarrolla el proyecto independiente hranesscom (botfilter.io) como motor de una extension de navegador que marca, colapsa u oculta publicaciones y correos sospechosos de ser generados por modelos de lenguaje. Se construye mediante fine-tuning de `nreimers/MiniLM-L6-H384-uncased`, un transformer encoder compacto de 22,7 millones de parametros, y se distribuye en formato ONNX con cuantizacion int8 de solo 23,6 MB, lo que permite ejecutarlo integramente en el navegador del usuario sin enviar texto a ningun servidor.

El modelo no genera texto: asigna a una entrada una probabilidad calibrada de haber sido escrita por IA. Para ello normaliza el texto (comillas y guiones simples, mapeo de caracteres homoglifos a latin), lo tokeniza con WordPiece en hasta dos ventanas de 256 tokens (inicio y final del texto) y promedia el margen de logits entre ventanas. Un fichero de calibracion convierte ese margen en probabilidad y fija umbrales para tres sensibilidades (Fewer, Balanced, More) segun la longitud del texto.

Es relevante por su enfoque de privacidad (inferencia local), su tamano minimo y su evaluacion contra modelos de API recientes, pero conviene senalar que el proyecto fue retirado oficialmente el 7 de noviembre de 2026: no habra nuevas versiones ni soporte, y los ficheros se conservan solo como referencia historica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L6, 6 capas, hidden 384), clasificador de dos clases |
| Parametros totales | 22,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta dos ventanas de 256 tokens (inicio y final del texto); textos de menos de 25 palabras no se puntuan |
| Tipos de cuantizacion | Weight-only int8 (23,6 MB); no se documentan otras variantes |
| Idiomas soportados | Ingles (en); texto no ingles fuera de alcance |
| Licencia | MIT |
| Formato de pesos | ONNX, con vocabulario WordPiece, `calibration.json` y lockfile de checksums SHA-256 |

## Arquitectura y entrenamiento

El modelo parte de MiniLM-L6-H384-uncased, un encoder transformer de 6 capas y dimension oculta 384, y se ajusta como clasificador de dos clases (humano frente a IA). El preprocesado aplica el llamado normalizador 2 (comillas y guiones planos, caracteres homoglifos mapeados a latin) y segmenta el texto en hasta dos ventanas de 256 tokens tomadas del principio y del final. La puntuacion final es la media del margen de logits entre ventanas, que despues se transforma en probabilidad mediante una temperatura calibrada.

En la version v5 (minilm-l6-v5-20260928), el texto humano procede de noticias de Common Pile con licencia CC BY 4.0 por documento, Foodista (CC BY 3.0), debates del Parlamento britanico (Hansard, Open Parliament Licence), mensajes de HH-RLHF (MIT), Reddit de 2006-2016 via webis/tldr-17 (CC BY 4.0), correo de Enron (registro publico FERC), discusiones de GitHub de Common Pile y paginas de FineWeb (ODC-BY 1.0), seleccionadas en niveles de confianza anteriores a ChatGPT. El texto de IA son 26.227 generaciones de ocho modelos abiertos (Qwen3, Phi-4, Mistral 7B y Small 24B, OLMo 2, SmolLM3) y siete modelos de API (GPT-6 Sol, GPT-5.5, GPT-5.6 Terra, Claude Sonnet 5, Claude Opus 5.5, Claude Haiku 4.5, Mistral Medium 3.5), en los mismos registros que el texto humano, incluidas publicaciones estilo LinkedIn y X. La version v4 usaba 6.443 generaciones de los mismos modelos.

## Capacidades

- Clasificacion binaria de texto en ingles como probablemente escrito por IA o por humano, con salida de probabilidad calibrada.
- Deteccion sobre publicaciones, comentarios, correos y parrafos de sitios web (X, Reddit, LinkedIn, Gmail, YouTube, Hacker News y cualquier otra web a nivel de parrafo).
- Tres niveles de sensibilidad configurables (Fewer, Balanced, More) con umbrales distintos para textos de 25-80 palabras y textos mas largos.
- Inferencia local en navegador gracias al formato ONNX int8 de 23,6 MB, sin envio de texto ni puntuaciones a servidores.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un clasificador puro, no un modelo generativo.
- Capacidad multilingue: no disponible; el modelo esta limitado al ingles.

## Casos de uso

- Moderacion de comunidades en linea: integrado en un cliente o extension, puntua publicaciones y comentarios de Reddit, X o Hacker News para marcar contenido sospechoso de ser generado por IA antes de que sature el foro.
- Filtrado de correo no deseado generado por IA: el modelo procesa correos de trabajo y personales en ingles y los clasifica con una tasa de falsos positivos medida del 1,6% en correo laboral humano, lo que permite una bandeja con etiquetado automatico.
- Extension de navegador con inferencia local: al ejecutarse como ONNX int8 en el dispositivo, permite marcar parrafos en cualquier web sin comprometer la privacidad del usuario ni requerir cuenta.
- Curaduria de boletines y agregadores: un pipeline puede puntuar articulos y resumenes en ingles y descartar o marcar los que superen el umbral Balanced antes de publicacion.
- Investigacion sobre deteccion de texto generado: sirve como linea base ligera (22,7 M de parametros) para comparar con detectores mayores en experimentos academicos con corpus en ingles.
- Control de calidad en plataformas de contenido: verificar que resenas, descripciones de producto o comentarios enviados por usuarios no son texto sintetico masivo, usando los umbrales More o Fewer segun la tolerancia al falso positivo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un split de test sellado, configuracion Balanced, medidos una sola vez tras fijar los umbrales (version v5):

| Texto | Marcado como probablemente IA |
|---|---:|
| Noticias, blogs, texto parlamentario y chat humanos | 0,3-0,5% |
| Publicaciones humanas de Reddit | 0,5% |
| Correo laboral humano | 1,6% |
| Discusiones de GitHub y paginas web humanas | 1,2-1,8% |
| Texto de los ocho modelos abiertos de entrenamiento | 97% |
| Texto de Granite 3.3 (no visto en entrenamiento) | 99% |
| Texto de Gemini 3.8 Flash (no visto en entrenamiento) | 94% |
| Texto de Claude Sonnet 5, Opus 5.5 y Haiku 4.5 | 96% |
| Texto de GPT-6 Sol, GPT-5.5 y GPT-5.6 Terra | 96% |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en int8 (pesos de 23,6 MB mas activaciones de dos ventanas de 256 tokens); puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna basta. En servidor, una GPU consumer (RTX 4090, RTX 3060) o profesional (A100, H100) queda sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer, e incluso en el navegador del cliente mediante ONNX Runtime Web o WebAssembly.
- Opciones de despliegue: ONNX Runtime (web, Node.js o Python) es la via documentada; el autor indica que los ficheros no proporcionan un pipeline de Transformers. No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama, y por su naturaleza de clasificador no encaja en esos servidores de generacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| Botfilter (MiniLM-L6 v5) | 22,7 M | 2 x 256 tokens | Deteccion de texto IA en ingles | MIT | Retirado (nov. 2026) |
| Detectores comerciales tipo Pangram | no disponible | no disponible | Deteccion de texto IA | Propietaria | Activo (servicio) |
| Clasificadores basados en RoBERTa-large para deteccion de IA | no disponible | 512 tokens tipicamente | Deteccion de texto IA | Variable | no disponible |

No se dispone de datos publicados de benchmarks comparativos directos con alternativas en la informacion proporcionada; la comparacion con Pangram es cualitativa y la ofrece el propio autor (alternativa gratuita y privada).

## Limitaciones y advertencias

- Proyecto retirado el 7 de noviembre de 2026: sin mantenimiento, sin nuevas versiones y sin soporte; los ficheros se conservan como referencia historica.
- Las puntuaciones pueden ser erroneas y no deben usarse como prueba de autoria.
- Publicaciones de IA de menos de 80 palabras son mas dificiles de detectar: solo el 91-96% se marcan en Balanced.
- No se pudieron medir las tasas de falsos positivos en publicaciones humanas de X y LinkedIn por falta de derechos adecuados sobre esos datos.
- El texto editado conjuntamente por persona y modelo suele pasar desapercibido.
- El texto no ingles queda fuera de alcance; el modelo solo cubre ingles.
- Textos de menos de 25 palabras no se puntuan.
- Los enlaces de evidencia del repositorio de origen requieren acceso y no estan disponibles para lectores anonimos.
- Licencia MIT permite uso comercial, pero al ser un proyecto retirado no hay garantias de soporte ni actualizaciones frente a nuevos generadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hranesscom/botfilter
- Sitio del proyecto: https://botfilter.io
- Repositorio e implementacion de inferencia: https://github.com/hraness/botfilter/tree/78d39e6debbff69b66661a760c0cca0f1b64a629/extension/src
- Resultados de evaluacion sellada (v5): https://github.com/hraness/botfilter/blob/78d39e6debbff69b66661a760c0cca0f1b64a629/model/results/minilm-l6-v5-holdout.json
- Receta de entrenamiento (v5): https://github.com/hraness/botfilter/blob/78d39e6debbff69b66661a760c0cca0f1b64a629/model/results/minilm-l6-v5-recipe.json
- Revision de derechos de las fuentes (v5): https://github.com/hraness/botfilter/blob/78d39e6debbff69b66661a760c0cca0f1b64a629/kb/notes/model-rights-v5-2026-09-28.md
- Modelo base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
