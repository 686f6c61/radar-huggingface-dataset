# MadeAgents/ColorGUI-27B

## Resumen

ColorGUI-27B es un modelo publicado por MadeAgents en Hugging Face bajo licencia Apache 2.0. Segun los metadatos del Hub, emplea la arquitectura identificada como `qwen3_5` y cuenta con 27.356.728.560 parametros, lo que lo situa en la franja de los 27B. El repositorio ocupa 54,7 GB en formato safetensors, coherente con pesos en precision bf16/fp16 para ese numero de parametros. La nomenclatura "GUI" en el nombre sugiere un enfoque hacia tareas de interaccion con interfaces graficas o agentes de escritorio, aunque la model card publicada no aporta detalles adicionales al respecto.

La informacion disponible es muy limitada: la model card solo contiene la declaracion de licencia, sin descripcion del entrenamiento, datos, capacidades ni benchmarks. El pipeline no esta declarado en el Hub, los idiomas no estan especificados y el modelo no registra descargas ni likes en el momento de la consulta. Por tanto, esta ficha se construye a partir de los metadatos tecnicos del repositorio y de las convenciones de la familia arquitectonica inferida (`qwen3_5`), marcando explicitamente como "no disponible" todo aquello que el autor no ha documentado.

Su relevancia actual es limitada pero potencial: un modelo de 27B con licencia permisiva y arquitectura moderna puede resultar atractivo para despliegues self-hosted si se confirman sus capacidades, pero la ausencia de documentacion y de evaluaciones publicas obliga a tratarlo como un artefacto experimental que requiere validacion propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tag del Hub; detalles no disponibles) |
| Parametros totales | 27.356.728.560 (aprox. 27,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54,7 GB) |

## Arquitectura y entrenamiento

El unico dato arquitectonico disponible es el tag `qwen3_5` en el Hub, que apunta a la familia Qwen 3.5 de Alibaba. No obstante, el autor no publica configuracion de capas, dimensiones ocultas, numero de cabezas de atencion ni si se trata de un transformer denso o de una variante con mezcla de expertos. Tampoco se especifica la longitud de contexto nativa ni si se ha aplicado extension de contexto mediante RoPE scaling u otras tecnicas.

No hay informacion sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo, matematicas o datos multilingues), ni sobre las etapas de alineacion (SFT, RLHF, DPO). Dado el nombre "ColorGUI", es plausible que el ajuste se haya orientado a tareas de agentes sobre interfaces graficas, pero el autor no lo confirma ni describe el dataset utilizado. Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, modo thinking) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto: capacidad esperable por la arquitectura base, no verificada por el autor.
- Razonamiento y matematicas: no documentado.
- Generacion de codigo: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: inferido del nombre "GUI", sin confirmacion en la model card.
- Capacidades multilingues: no documentadas (idiomas no listados en el Hub).
- Capacidades especiales (vision, audio, modo thinking): no documentadas.

## Casos de uso

- Evaluacion de agentes de interfaz grafica: el nombre del modelo sugiere uso en pipelines de automatizacion de UI; se podria integrar en frameworks de agentes que interpretan capturas o arboles de accesibilidad y emiten acciones, aunque requiere validacion empirica previa.
- Despliegue self-hosted con licencia permisiva: al ser Apache 2.0, puede incorporarse a infraestructura propia sin restricciones de uso comercial, condicionado a que el rendimiento real se valide en la tarea objetivo.
- Base para fine-tuning especifico: sus 27B parametros permiten ajuste con LoRA en una o varias GPU de 80 GB, sirviendo como punto de partida para dominios verticales.
- Experimentacion academica: util como objeto de estudio de la familia Qwen 3.5 en entornos controlados, comparando su comportamiento con los modelos oficiales de la misma familia.
- Generacion de texto general en prototipos: para pruebas internas donde la licencia importa mas que la documentacion del modelo.
- Investigacion de robustez y sesgos: al no haber evaluaciones publicadas, puede emplearse como caso de estudio para auditar modelos sin model card completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 55 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere 60-70 GB o mas segun contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 28-30 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 14-16 GB de pesos, aunque no se han publicado versiones GGUF oficiales.
- GPU recomendadas para precision completa: A100 80 GB, H100 80 GB o multiples GPU consumer con tensor parallelism.
- GPU consumer: en 4 bits podria caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto moderado; en bf16 no cabe en una sola GPU consumer.
- Opciones de despliegue: vLLM, TGI o SGLang para safetensors; llama.cpp u Ollama solo si se generan cuantizaciones GGUF propias, ya que el autor no las publica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion | Disponibilidad |
|---|---|---|---|---|---|
| ColorGUI-27B | 27,4B | no disponible | Apache 2.0 | Minima (solo licencia) | Hugging Face, sin descargas registradas |
| Qwen oficial (familia Qwen 3.5) | variable | no disponible en esta ficha | variable segun variante | Model cards completas | Hugging Face |
| Gemma 3 27B | 27B | 128K (segun documentacion publica de Google) | Gemma license | Completa | Hugging Face |
| Mistral Small 3 | 24B | 32K (segun documentacion publica de Mistral) | Apache 2.0 | Completa | Hugging Face |

La comparativa se limita a tamano y licencia: ColorGUI-27B carece de datos publicados de contexto, benchmarks o idiomas, por lo que no es posible una comparacion de rendimiento rigurosa con las alternativas citadas.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre entrenamiento, datos, sesgos ni evaluaciones; el riesgo de comportamiento impredecible es alto.
- Riesgo de alucinacion: desconocido y no evaluado por el autor.
- Sesgos conocidos: no documentados; al no conocer el corpus, no se pueden anticipar sesgos linguisticos o culturales.
- Limitaciones de contexto e idioma: no disponibles; no se debe asumir soporte multilingue ni una ventana de contexto concreta.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo.
- Sin versiones cuantizadas oficiales: el despliegue en hardware consumer exige generar cuantizaciones propias y validarlas.
- Cero traccion en el Hub (0 descargas, 0 likes): no hay evidencia de uso comunitario ni de que el modelo funcione segun lo esperado.
- Fecha de creacion futura en los metadatos (2026-12-14): conviene verificar la integridad y procedencia del repositorio antes de confiar en el.
- No recomendado para produccion sin una evaluacion interna exhaustiva de calidad, seguridad y sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/MadeAgents/ColorGUI-27B
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
