# neidermnff/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-Codigo.Q3_K_L

## Resumen

`neidermnff/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-Codigo.Q3_K_L` es un modelo de lenguaje conversacional publicado en Hugging Face por el usuario neidermnff, distribuido en formato GGUF con cuantizacion Q3_K_L. El nombre compuesto sugiere un merge o derivado que combina referencias a DeepSeek-V4-Pro y Qwen3.5-4B, con modificaciones orientadas a eliminar filtros de seguridad ("uncensored"/"heretic") y un ajuste adicional denominado "Codigo". El repositorio tiene 196 descargas y 0 likes en el momento de la consulta, y ocupa 2,5 GB.

Los metadatos del Hub indican 4.326.350.848 parametros en los pesos completos, lo que situa el modelo en la categoria de ~4B, coherente con la referencia a Qwen3.5-4B del nombre. La licencia declarada es Apache 2.0 y el modelo esta etiquetado como compatible con endpoints y de uso conversacional.

La relevancia de esta ficha es limitada: se trata de una publicacion de la comunidad sin model card tecnica, sin datos de entrenamiento, sin benchmarks y con un nombre que mezcla referencias a modelos de terceros. Debe tratarse como un artefacto de terceros no verificado, no como una release oficial de DeepSeek ni de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere derivado de Qwen3.5-4B; no confirmado) |
| Parametros totales | 4.326.350.848 (~4,3B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_L (GGUF); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo. El identificador del repositorio apunta a una base Qwen3.5-4B (probablemente un transformer decoder-only de ~4B parametros), pero no se confirma en la model card, que se limita a la linea de licencia. Tampoco se documenta si el modelo es un merge de pesos, un fine-tuning, un abliteration o una combinacion de tecnicas.

No se dispone de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, uso de RLHF/DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Los terminos "UNCENSORED" y "heretic" del nombre sugieren tecnicas de abliteration o edicion de pesos para reducir rechazos, pero es una inferencia no verificada. El sufijo "Codigo" sugiere un ajuste orientado a generacion de codigo, igualmente sin documentar.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad declarada con endpoints de inferencia (`endpoints_compatible`).
- Se infiere capacidad de generacion de codigo por el sufijo "Codigo" del nombre, sin evidencia documentada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking, vision o audio: no disponible.
- Comportamiento "uncensored": el nombre indica reduccion de rechazos, pero no hay evaluacion publicada del grado de alineacion o de los riesgos asociados.

## Casos de uso

- Prototipado local en equipos con GPU de consumo: al ser un GGUF Q3_K_L de ~4,3B parametros y 2,5 GB, puede cargarse con llama.cpp u Ollama en tarjetas de 6-8 GB de VRAM para pruebas de generacion de texto.
- Experimentacion con modelos sin filtros en entornos de investigacion controlados: util para estudiar el efecto de tecnicas de abliteration sobre la tasa de rechazo, siempre que se documente el riesgo y no se exponga a usuarios finales.
- Generacion de codigo asistida en local (hipotesis basada en el sufijo "Codigo"): integrable en editores o scripts CLI mediante servidor compatible con la API de OpenAI, aunque la calidad no esta verificada.
- Evaluacion comparativa de cuantizaciones: el archivo Q3_K_L permite medir la perdida de calidad frente a cuantizaciones mayores del mismo modelo base, si el autor publica variantes.
- Base para fine-tuning posterior en dominios especificos: al ser Apache 2.0 y de tamano reducido, es viable reentrenarlo o adaptarlo con LoRA en una sola GPU.
- Chatbot de uso personal o interno sin requisitos regulatorios: por su tamano y formato GGUF, puede desplegarse en estaciones de trabajo sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5-3,5 GB con la cuantizacion Q3_K_L (2,5 GB de pesos mas overhead de contexto KV).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB (holgada), A100/H100 no necesarias.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores GGUF compatibles con la API de OpenAI; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (neidermnff) | ~4,3B | no disponible | Apache 2.0 | GGUF Q3_K_L | Sin model card tecnica ni benchmarks |
| Qwen3.5-4B (base probable) | ~4B | no disponible | no disponible | safetensors/GGUF | Release oficial; datos no verificados en esta ficha |
| DeepSeek-V4-Pro | no disponible | no disponible | no disponible | no disponible | Referencia del nombre; no confirmada como base real |
| Modelos GGUF de ~4B de la comunidad | ~4B | variable | variable | GGUF | Calidad y alineacion muy heterogeneas |

La comparativa es orientativa: no hay datos verificables de rendimiento para este artefacto, y las referencias del nombre a DeepSeek-V4-Pro y Qwen3.5-4B no estan confirmadas por el autor.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre arquitectura, datos de entrenamiento, contexto ni idiomas.
- El nombre "UNCENSORED"/"heretic" indica reduccion deliberada de filtros de seguridad; el modelo puede producir contenido inapropiado, danino o ilegal. No debe desplegarse en aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no existir evaluaciones publicadas.
- La cuantizacion Q3_K_L es agresiva y degrada la calidad respecto a cuantizaciones mayores (Q4_K_M, Q5, Q8).
- Licencia Apache 2.0 declarada, pero el autor no documenta la procedencia de los pesos base ni si respeta las licencias de los modelos referenciados en el nombre; riesgo legal no evaluado.
- Repositorio con muy poca traccion (196 descargas, 0 likes), sin mantenimiento documentado ni issues conocidos.
- No apto para produccion sin evaluacion previa propia (red-teaming, benchmarks internos, revision de licencias).

## Enlaces

- Hugging Face: https://huggingface.co/neidermnff/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-Codigo.Q3_K_L
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
