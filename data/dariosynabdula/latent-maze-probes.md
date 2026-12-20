# DarioSynAbdula/latent-maze-probes

## Resumen

`DarioSynAbdula/latent-maze-probes` es un repositorio de sondas lineales (linear probes) entrenadas sobre los estados ocultos de ocho variantes de Qwen2.5 Instruct (0.5B y 1.5B, base y ajustadas por instrucciones) mientras resuelven laberintos en rejilla. Forma parte de la tesis de ingenieria *Analiza wewnętrznych reprezentacji modeli w zadaniach nawigacji przestrzennej*, defendida en la Warsaw University of Technology, y su objetivo es estudiar que informacion interna codifican estos modelos pequenos durante tareas de navegacion espacial.

El repositorio no contiene pesos de un modelo generativo, sino un conjunto de clasificadores lineales (un `.pt` por capa, posicion de respuesta y objetivo) acompanados de un `manifest.json` que describe cada configuracion experimental: modelo, tarea, formato de laberinto, prompts y puntuaciones de las sondas. El tamano del repo (0,7 GB) corresponde a esos ficheros de sondas y metadatos, no a parametros de red.

Su relevancia es metodologica: ofrece una infraestructura reproducible para interpretabilidad mecanicista en modelos de 0,5B y 1,5B, y alimenta la aplicacion Latent Maze. Al estar publicada bajo Apache 2.0, puede reutilizarse y auditarse libremente en investigacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales sobre estados ocultos de Qwen2.5 0.5B / 1.5B Instruct (transformer decoder-only) |
| Parametros totales | No aplica (artefactos de probing; los modelos base tienen 0,5B y 1,5B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo Qwen2.5 subyacente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los prompts del manifest estan en el repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` por capa y posicion (`probes/<run>/<position>/layer_<k>.pt`) mas `manifest.json` |

## Arquitectura y entrenamiento

Cada sonda es un clasificador lineal entrenado sobre los hidden states extraidos de Qwen2.5 0.5B o 1.5B Instruct en distintas condiciones: modelo base frente a tres variantes de fine-tuning (one-shot, QA y stepwise), y para cada tarea y formato de laberinto. Existe una sonda por objetivo (target), posicion de respuesta y capa, lo que permite analizar como evoluciona la representacion de la informacion espacial a lo largo de la profundidad de la red.

El repositorio incluye el `manifest.json` con todas las configuraciones (modelo, tarea, formato de laberinto), sus prompts, las rutas a los ficheros de sondas y las puntuaciones obtenidas. Los modelos evaluados se publican por separado en ocho repositorios (`qwen2.5-0.5b-maze-*` y `qwen2.5-1.5b-maze-*`, en variantes base, one-shot, qa y stepwise). No se detalla en la informacion disponible el numero de tokens de entrenamiento de las sondas, el dataset de laberintos ni los hiperparametros de ajuste.

## Capacidades

- No es un modelo generativo: no produce texto, codigo ni respuestas.
- Extraccion de informacion latente sobre posicion, objetivos y estado del laberinto a partir de hidden states de Qwen2.5.
- Analisis capa a capa de la representacion interna (una sonda por capa).
- Evaluacion comparativa entre modelos base y fine-tuned (one-shot, QA, stepwise).
- Integracion con la aplicacion Latent Maze para visualizar las predicciones de las sondas.
- Reproducibilidad experimental mediante `manifest.json` con prompts y puntuaciones.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar las sondas para medir en que capas y posiciones Qwen2.5 codifica la ubicacion del agente o la meta en un laberinto, comparando modelos de 0,5B y 1,5B.
- Estudio del efecto del fine-tuning: contrastar las puntuaciones de las sondas entre el modelo base y las variantes one-shot, QA y stepwise para determinar si el ajuste por instrucciones reorganiza la representacion espacial.
- Reproduccion de resultados de tesis: cargar `manifest.json` y los `.pt` para replicar las puntuaciones publicadas en el trabajo de la Warsaw University of Technology.
- Desarrollo de la aplicacion Latent Maze: alimentar la visualizacion interactiva con las sondas por capa y posicion para inspeccionar la "trayectoria" interna del modelo.
- Benchmark de metodos de probing: emplear este conjunto como referencia para comparar nuevas tecnicas de sondas lineales o no lineales sobre las mismas tareas de navegacion.
- Docencia en interpretabilidad: material listo para usar en cursos o talleres sobre analisis de representaciones internas en LLM pequenos, con modelos de 0,5B ejecutables en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `manifest.json` del repositorio contiene puntuaciones de las sondas por configuracion, pero no se han incluido en la informacion proporcionada.

## Requisitos de hardware

- El repositorio en si (0,7 GB de sondas y metadatos) cabe en cualquier disco y se carga en CPU para inspeccion.
- Para extraer hidden states de Qwen2.5 0.5B: inferencia viable en GPU consumer (RTX 3060, RTX 4090) o incluso CPU; VRAM estimada por debajo de 4 GB en fp16.
- Para Qwen2.5 1.5B: VRAM estimada de 3-5 GB en fp16, comoda en RTX 3060/4060 y superiores.
- Despliegue de los modelos base: transformers, vLLM, llama.cpp u Ollama para Qwen2.5; las sondas se ejecutan con PyTorch estandar.
- Latencia y throughput de las sondas: no disponibles; dependen del coste de extraer hidden states, no de la sonda en si.

## Comparativa con modelos similares

| Repositorio | Contenido | Modelos base | Licencia |
|---|---|---|---|
| `DarioSynAbdula/latent-maze-probes` | Sondas lineales por capa/posicion/objetivo | Qwen2.5 0.5B / 1.5B Instruct | Apache 2.0 |
| `DarioSynAbdula/qwen2.5-0.5b-maze-*` | Pesos fine-tuned para laberintos | Qwen2.5 0.5B | No disponible |
| `DarioSynAbdula/qwen2.5-1.5b-maze-*` | Pesos fine-tuned para laberintos | Qwen2.5 1.5B | No disponible |

No se dispone de informacion sobre otros repositorios comparables de sondas de interpretabilidad para tareas de navegacion espacial.

## Limitaciones y advertencias

- No es un modelo utilizable para generacion: solo contiene clasificadores lineales y metadatos.
- Las sondas estan entrenadas exclusivamente sobre Qwen2.5 0.5B y 1.5B en tareas de laberinto; no se garantiza su validez en otros modelos, tareas o dominios.
- Los resultados dependen del formato de laberinto y de la posicion de respuesta evaluados; extrapolar a otros prompts requiere reentrenar.
- No hay informacion sobre sesgos, alucinacion ni cobertura multilingue porque no es un modelo generativo.
- Licencia Apache 2.0 permite uso comercial, pero las sondas derivan de Qwen2.5, cuyas condiciones de uso deben respetarse al distribuir los modelos base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa ni mantenimiento conocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DarioSynAbdula/latent-maze-probes
- Modelos evaluados (0.5B): https://huggingface.co/DarioSynAbdula/qwen2.5-0.5b-maze-base, https://huggingface.co/DarioSynAbdula/qwen2.5-0.5b-maze-one-shot, https://huggingface.co/DarioSynAbdula/qwen2.5-0.5b-maze-qa, https://huggingface.co/DarioSynAbdula/qwen2.5-0.5b-maze-stepwise
- Modelos evaluados (1.5B): https://huggingface.co/DarioSynAbdula/qwen2.5-1.5b-maze-base, https://huggingface.co/DarioSynAbdula/qwen2.5-1.5b-maze-one-shot, https://huggingface.co/DarioSynAbdula/qwen2.5-1.5b-maze-qa, https://huggingface.co/DarioSynAbdula/qwen2.5-1.5b-maze-stepwise
