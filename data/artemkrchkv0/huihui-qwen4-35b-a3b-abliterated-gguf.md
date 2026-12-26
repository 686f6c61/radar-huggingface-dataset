# artemkrchkv0/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version sin censura (mediante abliteration) del modelo multimodal de arquitectura MoE Qwen/Qwen4-35B-A3B, publicada por el usuario artemkrchkv0 a partir del trabajo original de huihui-ai. La abliteration elimina selectivamente las direcciones de rechazo en las capas 3 a 31 (indexadas desde 0), reduciendo la probabilidad de que el modelo se niegue a responder peticiones. Se distribuye en formato GGUF con multiples esquemas de cuantizacion (UD-IQ1_S hasta BF16, GSQ-RCO, etc.) para ejecucion local con llama.cpp y Ollama.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B base: 35B parametros totales con aproximadamente 3B activos por token, lo que permite una inferencia mucho mas rapida que un modelo denso del mismo tamano. El pipeline declarado es image-text-to-text, por lo que mantiene capacidades de vision ademas de texto, y las etiquetas indican soporte de razonamiento con modo de pensamiento eficiente en tokens y uso agentico.

Su relevancia practica reside en ofrecer una ventana de contexto de hasta 262144 tokens (segun el ejemplo de llama-cli incluido en la model card) con un coste computacional reducido por la naturaleza MoE, completamente local y bajo licencia Apache 2.0 heredada del modelo base, aunque sin las garantias de seguridad del modelo oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), multimodal (image-text-to-text) |
| Parametros totales | 35B (metadatos del Hub: 19.105.054.720 parametros en los pesos; discrepancia con el nombre comercial) |
| Parametros activos | ~3B por token (segun el sufijo A3B del nombre) |
| Longitud de contexto | Hasta 262144 tokens (segun ejemplo de llama-cli en la model card) |
| Tipos de cuantizacion | UD-IQ1_S hasta BF16 (unsloth), GSQ-RCO (ISTA-DASLab), variantes ukisai-Swift |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers segun la libreria declarada) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parametros con aproximadamente 3B activos, orientado a tareas multimodales (image-text-to-text). Esta version concreta aplica abliteration sobre las capas 3 a 31 (0-indexadas): se proyectan fuera las direcciones de activacion asociadas a los rechazos para desinhibir respuestas ante peticiones que el modelo base rechazaria. La model card indica que la implementacion es un proof-of-concept crudo, basado en remove-refusals-with-transformers en lugar de TransformerLens.

Los pesos abliterated provienen de Unsloth, y las cuantizaciones se redistribuyen desde tres fuentes: unsloth/Qwen4-35B-A3B-GGUF (mixed-precision), ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (quantizacion GSQ-RCO) y ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF. Se incluye un script patch-unsloth que permite parchear variantes ya descargadas en lugar de almacenar copias abliterated adicionales de cada cuantizacion, lo que explica en parte el gran tamano del repositorio (880.7 GB). No se detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; tampoco se documenta una modificacion del entrenamiento mas alla de la abliteration post-hoc.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think segun las etiquetas "efficient-thinking" y "token-efficient").
- Soporte multimodal de entrada: imagenes y texto (pipeline image-text-to-text).
- Uso agentico y multi-step reasoning (etiquetas "agentic" y "terminal-bench").
- Capacidades orientadas a tareas de terminal y ejecucion de comandos (terminal-bench).
- Generacion de codigo presunta por la familia Qwen; no se documenta de forma explicita en la model card.
- Capacidades multilingues: no disponibles (la model card no lista idiomas).
- Sin filtros de seguridad efectivos: la abliteration reduce los rechazos, lo que habilita respuestas no censuradas pero tambien contenido sensible.
- Compatible con endpoints y con llama.cpp/Ollama.

## Casos de uso

- Investigacion sobre seguridad de modelos: evaluar como la abliteration afecta a las tasas de rechazo y a la calidad general, ejecutando el modelo localmente con llama.cpp para comparar contra el Qwen4-35B-A3B oficial.
- Generacion de codigo en entornos controlados: la arquitectura MoE de 3B activos permite inferencia rapida en GPU de consumo, util para autocompletado o scripts en pipelines internos sin acceso a la nube.
- Agentes de terminal automatizados: las etiquetas "agentic" y "terminal-bench" sugieren uso para tareas de linea de comandos y automatizacion multi-paso, con contexto extendido hasta 262144 tokens para mantener historial de sesiones largas.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, puede emplearse en tareas de extraccion de informacion de capturas, diagramas o documentos escaneados, siempre en entornos de pruebas.
- Redaccion sin restricciones de contenido para estudios de moderacion: generar corpus adversarios o de riesgo para entrenar clasificadores de contenido, aprovechando que el modelo produce respuestas que otros modelos rechazan.
- Despliegue local con Ollama: mediante `ollama run huihui_ai/Qwen4-abliterated` para prototipos en estaciones de trabajo, con cuantizaciones IQ1_S que reducen el uso de VRAM y RAM.
- Evaluacion de cuantizaciones GSQ-RCO: comparar la calidad de las variantes ISTA-DASLab y ukisai-Swift frente a las de Unsloth en tareas de razonamiento y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: variable segun cuantizacion. UD-IQ1_S ocupa del orden de 8-12 GB (estimacion por 1 bit por parametro sobre 35B, sin dato oficial); BF16 requiere aproximadamente 70 GB para los pesos.
- GPU recomendadas para cuantizaciones altas (BF16, Q8): A100/H100 de 80 GB. Para cuantizaciones medias (Q4-Q6): RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: si, con cuantizaciones IQ1_S, IQ2 o Q4 en GPUs de 16-24 GB, al ser MoE con ~3B activos el throughput es alto aunque los pesos completos deban residir en memoria.
- Opciones de despliegue: llama.cpp (recomienda la ultima version), Ollama (`huihui_ai/Qwen4-abliterated`), y la libreria transformers para variantes no GGUF.
- Latencia y throughput estimados: no disponibles. El ejemplo de llama-cli usa `-c 262144`, lo que implica contexto configurable muy largo pero mayor presion de memoria KV cache.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B (19.1B segun metadatos) | ~3B | 262144 | Apache 2.0 | Sin censura, multimodal, GGUF |
| Qwen/Qwen4-35B-A3B | 35B | ~3B | no disponible | Apache 2.0 | Modelo oficial con filtros de seguridad |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | ~3B | no disponible | Apache 2.0 | Cuantizaciones mixed-precision oficiales sin abliteration |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | ~3B | no disponible | no disponible | Cuantizacion GSQ-RCO con pesos abliterated de Unsloth |

## Limitaciones y advertencias

- La abliteration solo afecta a las capas 3-31 (0-indexadas) y es un proof-of-concept crudo; la eliminacion de rechazos no es completa ni uniforme.
- Riesgo elevado de contenido sensible, controvertido o inapropiado: la model card avisa explicitamente de que el filtrado de seguridad esta reducido.
- No apto para audiencias generales ni entornos publicos, menores o aplicaciones con requisitos de seguridad.
- El autor recomienda uso en investigacion o entornos controlados y evitar produccion o aplicaciones comerciales de cara al publico.
- No se garantiza la calidad de las cuantizaciones extremas como IQ1_S: puede haber degradacion significativa del razonamiento y de las capacidades multimodales.
- Discrepancia entre el nombre comercial (35B) y los parametros totales reportados por metadatos del Hub (19.1B): conviene verificar la arquitectura real del modelo base.
- No hay informacion sobre idiomas soportados ni evaluaciones de sesgo; el modelo puede heredar los sesgos del base y amplificarlos al carecer de salvaguardas.
- La licencia Apache 2.0 cubre los pesos derivados, pero el uso de contenido generado nocivo puede conllevar responsabilidad legal o etica para el usuario.
- El repositorio combina varias fuentes de cuantizacion (unsloth, ISTA-DASLab, ukisai-Swift) con diferentes procedencias de pesos; hay que verificar cada subdirectorio antes de usar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/artemkrchkv0/Huihui-Qwen4-35B-A3B-abliterated-GGUF)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repo original huihui-ai del mismo modelo](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF)
- [README-patch-unsloth.md](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF/tree/main/patch-unsloth)
- [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- [ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF)
- [Documentacion Unsloth del modelo](https://unsloth.ai/docs/models/Qwen4-35B-A3B)
- [Modelo en Ollama](https://ollama.com/huihui_ai/Qwen4-abliterated)
- [remove-refusals-with-transformers (metodo de abliteration)](https://github.com/Sumandora/remove-refusals-with-transformers)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Repositorio de Ollama](https://github.com/ollama/ollama/releases)
