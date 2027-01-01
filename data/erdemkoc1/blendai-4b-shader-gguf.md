# erdemkoc1/BlendAI-4B-Shader-GGUF

## Resumen
BlendAI-4B-Shader-GGUF es la version cuantizada en formato GGUF de BlendAI-4B-Shader (v20), un modelo de 4.205 millones de parametros derivado de la familia Qwen3.5 y especializado en la generacion de shaders procedurales PBR para Blender 5.3.1. Lo publica el usuario erdemkoc1 y esta pensado para inferencia local mediante llama.cpp u Ollama, con cuantizaciones calibradas con `imatrix` sobre texto de shaders de Blender.

El modelo resuelve un problema muy concreto: traducir instrucciones en lenguaje natural (en ingles o turco) a material procedural, scripts `bpy` y nodos de shader, integrandose con un add-on de Blender. Su relevancia actual radica en que ofrece una alternativa de 4B parametros ejecutable en GPU de consumo con cuantizaciones de entre 1,70 GB y 4,48 GB, sin depender de servicios en la nube.

La ficha cubre las especificaciones de la version GGUF; parte de los datos (contexto, arquitectura detallada, parametros activos) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.5, modelo de 4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q2_K, IQ2_XS (las K y IQ calibradas con imatrix) |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 (hereda terminos de BlendAI-4B-Shader y unsloth/Qwen3.5-4B) |
| Formato de pesos | GGUF (transformers como libreria de referencia) |

## Arquitectura y entrenamiento
El modelo base es una transformacion de una arquitectura de tipo transformer de la familia Qwen3.5 (4B parametros), especializada mediante afinado (con LoRA mencionado en la model card) sobre datos de shaders procedurales PBR y scripting `bpy` para Blender 5.3. El repositorio GGUF incluye una calibracion `imatrix.dat` de 6,28 MB generada con texto de shaders de Blender, que se aplica a las variantes Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q2_K e IQ2_XS para reducir perdida de calidad en el rango de bits bajo.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas especificas de la arquitectura base mas alla del `imatrix`.

## Capacidades
- Generacion de texto tecnico en ingles y turco centrado en shaders procedurales PBR.
- Generacion de scripts `bpy` y nodos/materiales para Blender 5.3.1.
- Integracion mediante add-on de Blender (`blendai_shader_addon.py`) para flujos de modelado y texturizacion.
- Generacion de materiales procedurales sobre mallas reales o ficheros GLB (segun la evaluacion del autor).
- Inferencia local con llama.cpp / Ollama (incluye `Modelfile`).
- Modo conversacional; la model card recomienda `enable_thinking=False`, `temperature=0.0` y `max_new_tokens=1536`.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso
- Generacion automatica de shaders para assets en Blender: pedir al modelo un material PBR por descripcion (p. ej. metal oxidado) y obtener el script/nodos listos para aplicar via add-on.
- Pipeline de texturizacion procedural en produccion: intregrar el GGUF en Ollama y consumirlo desde una pasada headless de Blender 5.3 para aplicar materiales a lotes de mallas GLB.
- Prototipado rapido de materiales en estudios pequenos: usar la cuantizacion Q4_K_M (2,74 GB) en una estacion local sin GPU de datacenter.
- Generacion bilingue (EN/TR) de documentacion y comentarios de shaders para equipos que trabajan en turco.
- Asistencia a artistas tecnicos: explicar o reescribir codigos `bpy` de nodos de shader mediante consultas en lenguaje natural.
- Formacion y demostraciones offline: ejecutar el modelo en equipos modestos con variantes IQ2/IQ4 para talleres de introduccion a materiales procedurales.
- Q&A tecnico sobre parametros PBR y convenciones de Blender 5.3 con respuestas reproducibles (temperature=0).

## Benchmarks y rendimiento
Segun la model card, el autor reporta sobre el modelo base en precision fp16 y en Blender 5.3.1 headless:

| Test | Resultado |
|---|---|
| Shaders procedurales | 23/24 (95,8%) |
| Bloque EN · TR | EN 17/18 · TR 6/6 |
| Mallas reales / GLB | 8/8 (100%) |
| Bucles infinitos | 0 |

La propia model card advierte de que estas cifras corresponden a los pesos fp16 y no se han medido de forma separada en los ficheros GGUF cuantizados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: orientativamente el tamano del fichero mas margen de contexto; Q8_0 ~4,5 GB, Q6_K ~3,5 GB, Q5_K_M ~3,1 GB, Q4_K_M ~2,7 GB, IQ4_XS ~2,6 GB, Q2_K ~2,0 GB, IQ2_XS ~1,7 GB.
- GPUs recomendadas: varian segun cuantizacion; para Q8_0 se perfila tarjeta de >=8 GB (RTX 3070/4060 y superiores); cuantizaciones Q4_K_M o menores caben en GPUs de 4-6 GB.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) en cualquier cuantizacion del repositorio; en GPUs de 4 GB conviene IQ4_XS o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama (con el `Modelfile` incluido), integracion via el add-on de Blender 5.3 descargado desde GitHub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlendAI-4B-Shader-GGUF (este) | 4,2B | no disponible | Shaders procedurales Blender | Apache-2.0 | Hugging Face (GGUF) |
| BlendAI-4B-Shader (fp16) | 4,2B | no disponible | Shaders procedurales Blender | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | Uso general | Apache-2.0 | Hugging Face |
| Llama u otros 4B generalistas | ~4B | no disponible | Uso general | variable | Hugging Face |

La comparativa se limita a la familia base; no se han documentado en la informacion proporcionada otros modelos especificos de shaders para Blender.

## Limitaciones y advertencias
- Solo enrutado para ingles y turco; el rendimiento en castellano no esta documentado.
- Los benchmarks reportados (95,8% en shaders, 100% en GLB) corresponden a fp16; las cuantizaciones GGUF no fueron evaluadas por el autor y pueden degradar la calidad.
- Especializacion muy estrecha (Blender 5.3.1, PBR, `bpy`); fuera de ese dominio el modelo puede ser menos fiable y no tiene benchmarks generales.
- Riesgo de alucinacion en APIs de Blender o en nombres de nodos si el modelo no fue entrenado con la version exacta (5.3.1); conviene fijar `temperature=0`.
- `enable_thinking=False` esta sugerido por el autor; no se documenta un modo razonamiento activo.
- Aunque la licencia es Apache-2.0, hereda terminos de `erdemkoc1/BlendAI-4B-Shader` y `unsloth/Qwen3.5-4B`; verificar compatibilidad antes de uso comercial regulado.
- El autor advierte que las cuantizaciones bajas (Q2_K, IQ2_XS) estan pensadas para VRAM escasa y pueden perder fidelidad en scripts complejos.
- No se documenta contexto maximo, por lo que el uso con entradas largas debe validarse empiricamente.

## Enlaces
- Hugging Face: https://huggingface.co/erdemkoc1/BlendAI-4B-Shader-GGUF
- Modelo base: https://huggingface.co/erdemkoc1/BlendAI-4B-Shader
- GitHub y add-on de Blender: https://github.com/erdemkoc1/BlendAI-4B-Shader
- Modelfile de Ollama: https://huggingface.co/erdemkoc1/BlendAI-4B-Shader-GGUF/blob/main/Modelfile
- Add-on Blender: https://huggingface.co/erdemkoc1/BlendAI-4B-Shader-GGUF/blob/main/blendai_shader_addon.py
- `imatrix.dat`: https://huggingface.co/erdemkoc1/BlendAI-4B-Shader-GGUF/blob/main/imatrix.dat
