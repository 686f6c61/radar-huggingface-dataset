# forkjoin-ai/minicpm-o-5_5-knot

## Resumen

MiniCPM-o 5.5 (KNOT, Q4_K_M) es una conversion de formato del modelo openbmb/MiniCPM-o-5_5 realizada por forkjoin-ai, que empaqueta el backbone de texto del modelo omni original en el contenedor KNOT para su uso con el runtime de inferencia distribuida Aether/Gnosis. No es un fine-tune, sino un cambio de contenedor del GGUF upstream Q4_K_M mediante gguf-to-knot.py. El modelo resultante conserva 35B parametros totales con 3B activos (arquitectura MoE 35B-A3B) y una ventana de contexto declarada de 262.144 tokens.

La arquitectura subyacente, etiquetada como qwen35moe, combina capas Gated DeltaNet con atencion completa en un transformer de tipo mixture-of-experts de 40 capas. El artefacto ocupa aproximadamente 21,16 GB en cuantizacion Q4_K_M y esta pensado para despliegue en el borde (edge) y para servir el modelo en una o varias maquinas mediante sharding por capas de los pesos KNOT.

Su relevancia radica en ofrecer una via de despliegue del backbone de texto de MiniCPM-o 5.5 en el ecosistema Aether con verificacion de admision reproducible (monster-guard qspec verify) y pesos con digest SHA-256 publicado, aunque con limitaciones importantes: no incluye los componentes de vision, audio ni sintesis de voz del modelo omni original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35moe: transformer MoE hibrido Gated DeltaNet + atencion completa |
| Parametros totales | 35B (35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens declarados (el limite real de servicio depende de la configuracion) |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | KNOT (contenedor propietario del runtime Aether/Gnosis; no es GGUF) |
| Capas | 40 |
| Tensores | 733 |
| Tamano del artefacto | ~21,16 GB (21.155.413.365 bytes) |
| Modelo base | openbmb/MiniCPM-o-5_5 |
| Libreria | distributed-inference |

## Arquitectura y entrenamiento

El modelo es una conversion de formato, no un reentrenamiento. El backbone de texto proviene de openbmb/MiniCPM-o-5_5, un modelo omni de la familia MiniCPM de OpenBMB. La arquitectura declarada es qwen35moe, un transformer mixture-of-experts con 40 capas que combina capas de Gated DeltaNet (mecanismo de atencion lineal/estado recurrente) con capas de atencion completa, con 35.000 millones de parametros totales y 3.000 millones activos por token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo upstream.

La conversion a KNOT se realizo con gguf-to-knot.py a partir del GGUF Q4_K_M de openbmb/MiniCPM-o-5_5-gguf. Se convirtieron 733 de 733 tensores sin ninguno omitido. Las capas de prediccion multi-token (MTP) no estaban presentes en el GGUF de origen y por tanto no aparecen en este artefacto. La verificacion de admision (qspec) comprueba el prompt "The capital of France is" esperando el token " Paris": paso con logit +17,473097 para el token Paris (11751) y rechazo del control negativo London (6924). El runtime Aether soporta inferencia local y distribuida con pesos KNOT particionados por capas, aunque esta release se verifico en una unica maquina.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y respuesta a prompts con modo de pensamiento (thinking) activable o desactivable; la model card indica que respondio correctamente con thinking on y off.
- Backbone de texto de un modelo omni, pero sin los encoders de vision, audio, sintesis de voz ni el bucle full-duplex, que no estan incluidos en este archivo.
- Contexto declarado de 262.144 tokens, apto para tareas de contexto largo (sujeto al limite real de servicio).
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.
- No se documentan capacidades multilingues mas alla de en y zh.

## Casos de uso

- Despliegue de inferencia distribuida en el borde: el runtime Aether permite servir el modelo con pesos KNOT particionados por capas entre varias maquinas, util para entornos donde un unico nodo no puede alojar el modelo completo.
- Generacion de texto en contexto largo: con 262.144 tokens declarados, adecuado para resumen y analisis de documentos extensos en ingles o chino, siempre que la configuracion de servicio soporte esa ventana.
- Pruebas de integracion y verificacion reproducible: el qspec y el receipt con digests SHA-256 permiten validar que la conversion y la carga del modelo son correctas antes de ponerlo en produccion.
- Evaluacion de motores de inferencia: util como caso de prueba para medir throughput y latencia de runtimes alternativos (Aether/Gnosis) frente a llama.cpp o vLLM sobre el mismo modelo base.
- Prototipado de asistentes de texto en chino e ingles: el modelo base MiniCPM-o 5.5 es multilingue en esos dos idiomas, aunque esta conversion solo aporta el backbone de texto.
- Investigacion sobre arquitecturas MoE hibridas (Gated DeltaNet + atencion completa): el artefacto permite estudiar el comportamiento de un MoE 35B-A3B cuantizado a Q4_K_M en tareas de generacion.
- Servicio local en estaciones de trabajo con GPU consumer: la model card reporta una ejecucion local en una RTX 5090, lo que lo hace viable para pruebas en hardware de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento reportado en la model card es una medicion local en una RTX 5090: ejecuciones en caliente de 128 tokens con thinking desactivado dieron una mediana de 1,77 tokens/s incluyendo prefill.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21,16 GB de pesos en Q4_K_M, mas overhead de contexto KV; el consumo real depende de la longitud de contexto configurada.
- GPU recomendadas: la model card solo reporta una ejecucion verificada en una RTX 5090. No se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU consumer de gama alta con al menos ~24 GB de VRAM (por ejemplo RTX 4090 o RTX 5090), sujeto al overhead de contexto.
- Opciones de despliegue: runtime Aether/Gnosis (open-source/gnosis/distributed-inference) con Qwen35MoePipeline servido por fat-station. El archivo .knot no es un GGUF y no se puede cargar directamente en llama.cpp, Ollama o vLLM sin conversion previa. El tokenizer se toma del GGUF upstream mediante TOKENIZER_GGUF_PATH, que no esta incluido en este repo.
- Latencia y throughput: mediana de 1,77 tokens/s en RTX 5090 con 128 tokens en caliente y thinking desactivado, incluyendo prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forkjoin-ai/minicpm-o-5_5-knot | 35B-A3B (MoE) | 262.144 tokens declarados | KNOT (Q4_K_M) | Apache 2.0 | Hugging Face, runtime Aether/Gnosis |
| openbmb/MiniCPM-o-5_5 | 35B-A3B (MoE) | 262.144 tokens declarados | safetensors / GGUF | Apache 2.0 | Hugging Face, modelo omni completo |
| openbmb/MiniCPM-o-5_5-gguf | 35B-A3B (MoE) | 262.144 tokens declarados | GGUF (Q4_K_M) | Apache 2.0 | Hugging Face, compatible con llama.cpp |

La diferencia principal frente al modelo base y su GGUF es el contenedor: KNOT solo es utilizable con el runtime Aether/Gnosis y excluye los componentes de vision, audio, voz y full-duplex, mientras que el modelo upstream y su GGUF conservan el modelo omni completo. No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Este archivo contiene solo el backbone de texto: no incluye el encoder de vision, el encoder de audio, la sintesis de voz ni el bucle full-duplex del modelo omni original.
- Las capas de prediccion multi-token (MTP) no estaban en el GGUF de origen y no estan presentes.
- El formato KNOT no es GGUF; requiere el runtime Aether/Gnosis y no es compatible directamente con llama.cpp, Ollama o vLLM.
- El tokenizer no esta incluido: debe obtenerse del GGUF upstream mediante TOKENIZER_GGUF_PATH.
- La ventana de 262.144 tokens es declarada; el limite real de servicio depende de la configuracion y del consumo de memoria KV.
- Solo se soportan ingles y chino; no se documentan otros idiomas.
- No se documenta soporte de tool calling ni de agentes.
- Licencia Apache 2.0: permite uso comercial con atribucion; la conversion no anade terminos adicionales.
- La model card upstream declara que los desarrolladores no asumen responsabilidad por problemas derivados del uso del modelo, incluidos riesgos de seguridad de datos, reacciones publicas adversas o danos por salidas enganosas.
- Al ser una conversion de cuantizacion Q4_K_M, cabe esperar perdida de precision frente al modelo en precision completa, aunque no se publican mediciones de esa degradacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto reciente con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/forkjoin-ai/minicpm-o-5_5-knot
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GGUF upstream: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf/blob/main/MiniCPM-o-5_5-Q4_K_M.gguf
- Runtime Aether: https://github.com/forkjoin-ai/aether
- Edgework.ai: https://edgework.ai
- Perfil del autor: https://huggingface.co/forkjoin-ai
- GitHub del autor: https://github.com/forkjoin-ai
- Declaracion del proyecto MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/project_en.md#statement
