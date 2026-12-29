# Nastraa/qwen2.5-1.5b-slang-baku-gguf

## Resumen

`Nastraa/qwen2.5-1.5b-slang-baku-gguf` es un modelo conversacional derivado de Qwen2.5-1.5B-Instruct, afinado por el usuario Nastraa y distribuido en formato GGUF para su uso con llama.cpp y Ollama. El nombre sugiere un ajuste orientado a jerga de Bakú (Azerbaiyán), aunque la model card no explicita el dataset de entrenamiento ni el alcance del finetuning. El repositorio fue creado el 29 de diciembre de 2026 y ocupa 1,0 GB.

El modelo conserva el tamano nominal de Qwen2.5-1.5B: 1.543.714.304 parametros segun los metadatos del Hub. Se publica unicamente un archivo cuantizado en Q4_K_M, lo que reduce el peso a aproximadamente 1 GB y permite inferencia en CPU o en GPU de consumo con poca memoria. La licencia no aparece declarada en el Hub, lo que constituye un caveat relevante para cualquier uso comercial.

Su relevancia radica en ser un ejemplo de finetuning ligero (etiquetado como realizado con Unsloth) y empaquetado en GGUF para despliegue local inmediato. No obstante, el repositorio no presenta benchmarks, no declara idiomas soportados y registra 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como un artefacto experimental sin validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de la familia Qwen2. La model card indica que el finetuning y la conversion a GGUF se realizaron con Unsloth, una libreria de entrenamiento optimizada en memoria. No se especifica la tecnica de ajuste (LoRA, QLoRA, SFT completo ni preferencias), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo etapas de RLHF o DPO.

Tampoco se documenta ningun cambio arquitectonico respecto al modelo base: no hay indicios de atencion lineal, decodificacion especulativa ni capas hibridas. El unico artefacto cuantizado es `Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`, acompanado de un Modelfile para Ollama y del comando de ejemplo `llama-cli -hf Nastraa/qwen2.5-1.5b-slang-baku-gguf --jinja`. La etiqueta `--jinja` sugiere el uso de la plantilla de chat de llama.cpp con modo Jinja, pero no se detalla la plantilla exacta.

## Capacidades

- Generacion de texto conversacional en modo chat, heredada del ajuste instruct de Qwen2.5.
- Razonamiento y respuesta a instrucciones de caracter general, sujeto al tamano de 1,5B parametros.
- Soporte de plantilla de chat via Jinja en llama.cpp y mediante Modelfile en Ollama.
- Capacidad multilingue: no verificada ni declarada; el nombre del modelo sugiere especializacion en jerga de Bakú, sin confirmacion en la documentacion.
- Uso previsto aparente: registro coloquial o slang, aunque no se describe ningun conjunto de evaluacion.
- No hay indicio de soporte de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Procesamiento de texto coloquial: si el finetuning cumple lo que sugiere su nombre, el modelo podria usarse para normalizar o responder mensajes en jerga azerbaiyana de Bakú; no obstante, esta capacidad no esta validada por el autor.
- Prototipado conversacional local: gracias al GGUF Q4_K_M de aproximadamente 1 GB, permite probar interfaces de chat en portatiles sin GPU dedicada mediante `llama-cli` u Ollama.
- Clasificacion y etiquetado ligero en pipelines de datos: con 1,5B parametros puede ejecutar tareas de extraccion o filtrado a bajo coste en CPU, ideal para experimentos academicos.
- Asistente embebido en aplicaciones de escritorio: la integracion con llama.cpp y Ollama permite desplegar un chat offline dentro de una aplicacion sin dependencias de nube.
- Base para comparativas de finetuning: sirve como referencia metodologica para estudiar el efecto de ajustes con Unsloth sobre modelos de 1,5B y su empaquetado en GGUF.
- Evaluacion de calidad de datos en registros informales: si se verificara el dominio slang, podria emplearse para estudiar sesgos y deriva linguistica en corpora informales de azerbaiyano.
- Inferencia en entornos con recursos muy limitados: al ser denso y pequeno, es adecuado para pruebas en Raspberry Pi o contenedores sin GPU, siempre que el contexto requerido sea corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en Q4_K_M: aproximadamente 1,0-1,3 GB de pesos mas los buffers de contexto y KV cache (variable segun longitud de secuencia, no documentada).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM, como GTX 1650, RTX 3060, RTX 4060 o superiores; tambien tarjetas de datacenter (A10, L4, A100) aunque sobredimensionadas para 1,5B.
- Cabida en GPU de consumo: si, en practicamente cualquier GPU con 2-4 GB de VRAM; tambien viable en CPU con 2-4 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| Nastraa/qwen2.5-1.5b-slang-baku-gguf | 1,54B | no disponible | no disponible | GGUF Q4_K_M en Hub | no disponible |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion oficial del base) | Apache 2.0 (modelo base) | safetensors, GGUF y multiples cuantizaciones | publicado en model card oficial |
| Llama 3.2 1B Instruct | 1,24B | 128K | Llama 3.2 Community License | safetensors, GGUF | publicado |
| Gemma 2 2B IT | 2,6B | 8K | Gemma Terms | safetensors, GGUF | publicado |

La comparativa debe tomarse con cautela: el modelo de Nastraa no publica licencia ni evaluaciones, por lo que solo se puede contrastar el tamano y el formato de publicacion.

## Limitaciones y advertencias

- Ausencia total de benchmarks y evaluaciones: no hay evidencia publicada de mejora frente al modelo base ni de la especializacion sugerida por el nombre.
- Licencia no declarada: no se puede asumir uso comercial; conviene consultar la licencia del modelo base Qwen2.5-1.5B-Instruct (Apache 2.0) y la del autor antes de produccion.
- Idiomas no documentados: el ajuste en jerga azerbaiyana podria degradar capacidades multilingues del base; no verificable.
- Contexto no especificado: la cuantizacion Q4_K_M puede alterar la calidad esperada; sin validez empirica.
- Riesgo de alucinacion propio de un modelo de 1,5B parametros y de un finetuning posiblemente pequeno.
- Sesgos: los finetunings sobre registros informales suelen heredar sesgos del corpus usado, no documentado.
- Repositorio con 0 descargas y 0 likes: ecosistema de uso inexistente, sin incidencias ni validaciones de la comunidad.
- Al ser un unico archivo GGUF, no se ofrecen variantes de cuantizacion para ajustar calidad frente a velocidad.
- No hay informacion sobre plantilla exacta de chat ni longitud de contexto recomendada, lo que puede provocar errores de formateo en aplicaciones de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nastraa/qwen2.5-1.5b-slang-baku-gguf
- Unsloth (repositorio citado en la model card): https://github.com/unslothai/unsloth
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
