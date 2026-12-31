# erdemkoc1/BlendAI-4B-Shader

## Resumen

BlendAI-4B-Shader es un adaptador LoRA especializado que convierte instrucciones en ingles y turco en scripts Python ejecutables para Blender 5.3.1, orientados a la generacion de shaders PBR procedurales, edicion de materiales in situ y configuraciones de iluminacion LookDev de estudio. Lo desarrolla el usuario erdemkoc1 sobre el modelo base `unsloth/Qwen3.5-4B` (4.000 millones de parametros, familia Qwen3.5), y se distribuye bajo licencia Apache 2.0.

El modelo aborda un problema muy concreto del flujo de trabajo de look development en Blender: la generacion de grafos de nodos complejos mediante la API `bpy`, donde los modelos generalistas suelen fallar por el manejo incorrecto de indices de sockets en `ShaderNodeMix`, la perdida de mallas multiples o la generacion de bucles de repeticion. BlendAI-4B-Shader incorpora reglas de ingenieria especificas de Blender 5.3 (indices numericos RGBA en lugar de nombres de socket) y se acompana de un complemento N-Panel de un solo archivo (`blendai_shader_addon.py`) que expone el modelo dentro del propio Blender.

Su relevancia actual radica en que demuestra que un LoRA de ~4B puede superar el 95% de exito en una tarea tecnica de dominio estrecho (23/24 en Suite A, 6/6 en turco, 8/8 en mallas reales importadas) cuando se entrena con evaluacion ejecutada de forma headless en el propio motor, en lugar de metricas de texto generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5) con adaptador LoRA |
| Parametros totales | ~4.000 millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor recomienda bfloat16 en el ejemplo de inferencia) |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache 2.0 (hereda los terminos de `unsloth/Qwen3.5-4B`) |
| Formato de pesos | Adaptador PEFT/LoRA sobre el modelo base (pesos del base en safetensors); tamano del repo listado: 0.0 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `unsloth/Qwen3.5-4B`, un transformer causal de la familia Qwen3.5. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El entrenamiento se guio por evaluacion ejecutada de forma headless dentro de Blender 5.3.1 sobre escenas reales, verificando la riqueza del grafo de nodos, la higiene de sockets RGBA en `ShaderNodeMix`, la preservacion de multiples mallas y comprobaciones de pixeles Cycles con AgX (`loops = 0`).

La innovacion tecnica mas destacable es el ajuste fino a las peculiaridades de la API de Blender 5.3: el modelo emite indices numericos (`inputs[0]` como Factor, `inputs[6]` como Color A, `inputs[7]` como Color B, `outputs[2]` como Color Result) para `ShaderNodeMix` con `data_type='RGBA'`, evitando que los nombres de socket resuelvan a sockets FLOAT y produzcan salidas en negro o escala de grises. Ademas, los shaders 3D usan coordenadas `Object` para funcionar en mallas sin desplegar, mientras que los shaders 2D de mamposteria y ladrillo usan UV para evitar estiramientos verticales.

## Capacidades

- Generacion de scripts Python `bpy` ejecutables para shaders PBR procedurales en Blender 5.3.1.
- Edicion de materiales in situ sobre mallas existentes.
- Configuracion de iluminacion LookDev de estudio.
- Soporte bilingue ingles y turco en los prompts.
- Manejo correcto de `ShaderNodeMix` con tipos RGBA y FLOAT mediante indices numericos.
- Generacion de shaders que preservan multiples mallas y usan coordenadas `Object` o UV segun el caso.
- Control de bucles de repeticion mediante la configuracion recomendada (`enable_thinking=False`, `max_new_tokens=1536`, `do_sample=False`).
- Integracion con endpoints compatibles con OpenAI (Ollama, vLLM, LM Studio) a traves del complemento de Blender.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Generacion de materiales procedurales en produccion de videojuegos: el modelo produce scripts `bpy` que crean grafos de nodos PBR completos a partir de un prompt en ingles o turco, reduciendo el tiempo de creacion de bibliotecas de materiales reutilizables.
- Edicion de materiales sobre assets importados (GLB): gracias al uso de coordenadas `Object`, los shaders generados funcionan en mallas sin desplegar, lo que permite retexturizar modelos externos sin retopologia previa.
- Configuracion de iluminacion LookDev: el modelo genera setups de luces de estudio para previsualizacion de materiales, util en pipelines de revision de assets.
- Automatizacion de tareas repetitivas de look development: el complemento N-Panel permite generar y aplicar shaders desde el viewport 3D, guardando cada script en el editor de texto de Blender como `BlendAI_LastShader.py`.
- Integracion en pipelines headless de render: los scripts generados se ejecutan en Blender sin interfaz, lo que facilita la generacion por lotes de variantes de material para pruebas de regresion visual.
- Prototipado rapido de shaders para artistas tecnicos: el modelo actua como asistente de codigo `bpy` que traduce descripciones en lenguaje natural a grafos de nodos validos, con un 95,8% de exito en la Suite A de 24 esferas de shader.
- Soporte bilingue para equipos turcos: el checkpoint `v20_shader_lora` obtiene 6/6 en prompts en turco, lo que permite a equipos hispanohablantes o turcos trabajar en su idioma nativo sin traducir las descripciones tecnicas.

## Benchmarks y rendimiento

Los resultados proceden de una evaluacion ejecutada de forma headless en Blender 5.3.1 sobre escenas reales. La Suite A consta de 24 esferas de shader, la Suite B de 8 mallas reales o GLB importados y la Suite C de 8 configuraciones LookDev.

| Checkpoint | Arquitectura | Suite A (24 shaders) | Suite B (8 mallas) | Suite C (8 LookDev) | Bucles |
|---|---|---|---|---|---|
| `master_v13_unified` | baseline | 0/24 (0,0%) | — | — | 1 |
| `v20_shader_lora` | especialista en shaders | 23/24 (95,8%) (EN 17/18, TR 6/6) | 8/8 (100%) | — | 0 |
| `v22_clean_pro_lora` | LoRA unico sobre Qwen3.5-4B puro | 15/24 (62,5%) (EN 10/18, TR 5/6) | 6/8 (75,0%) | 7/8 (87,5%) | 0 |
| `v23_debugged_lora` | `v22` + depuracion de API dirigida | 16/24 (66,7%) (EN 13/18, TR 3/6) | 6/8 (75,0%) | 5/8 (62,5%) | 0 |

El autor recomienda `v20_shader_lora` para maxima fiabilidad en shaders PBR procedurales y `v22_clean_pro_lora` cuando se necesita un unico LoRA que cubra edicion in situ (4/4), iluminacion LookDev (3/4) y shaders.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-10 GB para un modelo de 4.000 millones de parametros, mas el overhead del adaptador LoRA.
- GPU recomendadas: A100, H100 o cualquier GPU con al menos 12 GB de VRAM para bfloat16; RTX 4090, RTX 3090 y RTX 4080 son adecuadas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas si se cuantiza el modelo base (aunque el autor no documenta cuantizaciones especificas).
- Opciones de despliegue: Transformers + PEFT (ejemplo oficial), vLLM, Ollama y LM Studio a traves del complemento de Blender; el complemento acepta cualquier endpoint compatible con OpenAI.
- Latencia y throughput estimados: no disponibles.
- Ajustes de inferencia recomendados: `enable_thinking=False`, `max_new_tokens=1536`, `do_sample=False`.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a modelos de la misma categoria (asistentes de codigo `bpy` o LoRA especializados en Blender) en la informacion proporcionada. La unica comparativa disponible es interna, entre los distintos checkpoints del propio proyecto, recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlendAI-4B-Shader (`v20_shader_lora`) | ~4B (base) + LoRA | no disponible | 23/24 Suite A, 8/8 Suite B | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en Blender 5.3.1; los scripts generados pueden no ser compatibles con versiones anteriores o posteriores de Blender.
- El entrenamiento se limita a ingles y turco; el rendimiento en castellano no esta documentado.
- Requiere `enable_thinking=False` en la generacion; de lo contrario pueden aparecer fugas de etiquetas think de Qwen3.5 y bucles de repeticion.
- El modelo base Qwen3.5-4B puede presentar sesgos heredados y riesgo de alucinacion en APIs o nombres de nodos no cubiertos por el entrenamiento.
- La evaluacion se realizo sobre un conjunto reducido (24 shaders, 8 mallas, 8 LookDev); la generalizacion a escenas complejas no esta verificada.
- El tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos del adaptador podrian no estar completamente subidos o que la informacion esta incompleta.
- La licencia Apache 2.0 permite uso comercial, pero hereda los terminos del modelo base `unsloth/Qwen3.5-4B`, que deben revisarse antes de desplegar en produccion.
- El complemento de Blender se distribuye como un archivo Python independiente y no se especifica su mantenimiento ni su cobertura de pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/erdemkoc1/BlendAI-4B-Shader
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
