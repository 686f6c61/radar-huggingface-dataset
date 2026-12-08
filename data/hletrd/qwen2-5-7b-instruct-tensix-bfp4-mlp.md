# hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada especificamente para su ejecucion en aceleradores Tenstorrent Tensix (NPUs). El trabajo lo firma el usuario hletrd y se apoya en las herramientas de Xylolabs (tensix-bfp-gptq) para producir pesos en formato block floating point (BFP), un formato nativo de los tensores TTNN de Tenstorrent. El modelo base es un transformer decoder-only de 7.615.616.512 parametros con 7.6 mil millones de parametros, entrenado originalmente por el equipo Qwen y publicado bajo licencia Apache 2.0.

El problema que resuelve esta variante es la brecha entre los pesos en bf16 estandar y el hardware Tensix, que opera de forma nativa con block floating point. En lugar de convertir en tiempo de ejecucion, el autor preempaqueta las matrices en bfloat4_b (MLP) y bfloat8_b (atencion), dejando el resto en bf16. El resultado es un artefacto de 6.262 GB empaquetado (frente a los 9.114 GB del formato BFP8) que mantiene una divergencia KL media de 0.0470 respecto a bf16 sobre 16.104 posiciones de texto en ingles y coreano.

Es relevante ahora porque permite desplegar un modelo instructivo de 7B en hardware de inferencia alternativo a GPU, con un formato de pesos que evita la dequantizacion en caliente y reduce el footprint de memoria. La ficha describe el artefacto cuantizado, no el modelo base original, y todas las capacidades funcionales heredan del Qwen2.5-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos preempaquetados en block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto bf16) y BFP8 (atencion y MLP en bfloat8_b, resto bf16) |
| Idiomas soportados | en (segun la model card; el modelo base soporta mas idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, con tensores empaquetados para TTNN (bfloat4_b / bfloat8_b); incluye quant4.json, model.safetensors.index.json, pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion por causalidad, RoPE y las mejoras introducidas en la familia Qwen2.5 (normalizacion RMSNorm, SwiGLU en el MLP, atencion con GQA en el modelo base). Esta variante no reentrena el modelo: parte de los pesos instructivos de Qwen y aplica un proceso de cuantizacion post-entrenamiento orientado a Tensix, descrito en el repositorio tensix-bfp-gptq de Xylolabs.

La innovacion tecnica esta en el empaquetado. Las matrices del MLP se almacenan en bfloat4_b (4 bits por elemento con exponente compartido por bloque) y las de atencion en bfloat8_b, mientras que el resto de tensores permanece en bf16. El repositorio incluye scripts (pack_tensix.py, verify_grid.py) para empaquetar una matriz y verificar el round-trip contra torch, y el ejemplo de carga usa ttnn.as_tensor con layout TILE_LAYOUT y DRAM_MEMORY_CONFIG. El autor reporta una KL media a bf16 de 0.0470 para BFP4 y 0.00158 para BFP8, calculada sobre 16.104 posiciones de WikiText-2 y Wikipedia en coreano. No se detalla el volumen de tokens de calibracion ni la composicion exacta del dataset de cuantizacion en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instructivo Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat (apply_chat_template con add_generation_prompt).
- Generacion de codigo y matematicas, como capacidad del modelo base (no verificada de forma independiente en esta variante cuantizada).
- Soporte de tool calling / function calling, heredado del modelo base.
- Capacidades multilingues del modelo base, aunque la model card declara unicamente en como idioma.
- Ejecucion en aceleradores Tenstorrent Tensix mediante TTNN y tt-forge (torch.compile con backend "tt").
- Carga estandar en transformers con dtype bfloat16 y device_map="auto" para inspeccion o uso en GPU/CPU.
- No se documentan capacidades de vision, audio ni modo thinking en esta variante.

## Casos de uso

- Despliegue en hardware Tenstorrent: el artefacto esta pensado para ejecutarse en NPUs Tensix con tt-metal v0.81.1 y --use_hf_rope; el formato BFP evita la dequantizacion en caliente y aprovecha los tensores nativos del acelerador.
- Inferencia de bajo footprint en memoria: el formato BFP4 ocupa 6.262 GB empaquetado frente a los 9.114 GB de BFP8, lo que permite ajustar el modelo en configuraciones de memoria mas ajustadas del acelerador.
- Servicio de chat y asistencia conversacional: al ser un modelo instructivo con plantilla de chat, sirve para atencion al cliente y asistentes multi-turno con contexto gestionado por el autor del despliegue.
- Generacion de codigo en pipelines: el modelo base soporta tool calling, por lo que puede integrarse en flujos de CI/CD o asistentes de IDE que invoquen funciones externas.
- Evaluacion comparativa de cuantizacion: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y medir la divergencia KL frente a bf16, util para validar la perdida de calidad antes de produccion.
- Prototipado en transformers: la carga estandar con AutoModelForCausalLM permite validar prompts y respuestas en GPU o CPU antes de portar el modelo al acelerador Tensix.
- Investigacion en formatos block floating point: el par BFP4/BFP8 con KL reportada sirve como referencia para estudiar el compromiso entre tamano y fidelidad en cuantizacion de 4 y 8 bits.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento reportado es la divergencia KL media respecto a bf16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) | 6.262 | 0.0470 |
| BFP8 (atencion y MLP bfloat8_b, resto bf16) | 9.114 | 0.00158 |

La KL se calcula sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano empaquetado es de 6.262 GB (BFP4) y 9.114 GB (BFP8), y la carga en transformers con dtype bfloat16 requiere aproximadamente el tamano de los parametros en bf16 (unos 15 GB) mas overhead.
- GPU recomendadas: no especificadas en la informacion; el destino principal es la NPU Tenstorrent Tensix, no una GPU.
- Compatibilidad con GPU de consumo: no confirmada; la carga estandar en transformers es posible, pero el formato BFP esta pensado para TTNN.
- Opciones de despliegue: transformers (AutoModelForCausalLM), TTNN/tt-metal v0.81.1, tt-forge con torch.compile(backend="tt") y pjrt-plugin-tt==1.4.0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tensix-BFP4-MLP (este) | 7.615.616.512 | no disponible | BFP4/BFP8 para Tensix | apache-2.0 | Hugging Face, 190 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | ~7.6B | no disponible en esta ficha | bf16 estandar | apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-Tensix-BFP8 (variante del mismo autor) | 7.615.616.512 | no disponible | BFP8 para Tensix | apache-2.0 | integrada en el mismo repo |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0.0470 frente a bf16, superior a la de BFP8 (0.00158); puede degradar la calidad en tareas sensibles.
- El formato esta disenado para Tenstorrent Tensix; fuera de ese hardware la ventaja de BFP se pierde y la carga en transformers no reproduce el mismo comportamiento de ejecucion.
- La model card declara unicamente el idioma en, aunque el modelo base es multilingue; el soporte real de otros idiomas no esta verificado en esta variante.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct; la cuantizacion puede amplificarlo en dominios de baja frecuencia.
- Sesgos conocidos: no documentados especificamente para esta variante; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a LICENSE y NOTICE para los cambios introducidos; conviene revisar NOTICE antes de redistribuir.
- La longitud de contexto no se especifica en la informacion disponible; debe consultarse en la model card del modelo base.
- Requiere tt-metal v0.81.1 y --use_hf_rope para la ruta tt-transformers; versiones distintas pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Referencia BENCHMARKS.md del autor: incluida en el repositorio del modelo (ruta relativa ./BENCHMARKS.md)
