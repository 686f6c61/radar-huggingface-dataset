# fengpeisheng1/Qwen3.8-9B-Distill-SLERP-Nuofang-Aetherweave-Uncensored

## Resumen

Qwen3.8-9B-Distill-SLERP-Nuofang-Aetherweave-Uncensored es un merge de pesos publicado por el usuario fengpeisheng1 en Hugging Face el 1 de enero de 2027. Se construye mediante SLERP (Spherical Linear Interpolation) entre dos modelos de la familia Qwen3.5-9B: nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored como base y ziig/aetherweave-v1.1-safetensors como socio. El objetivo declarado es mejorar la calidad de escritura del modelo base (orientado a rol y a escritura creativa sin censura) sin degradar su capacidad de razonamiento.

El modelo tiene 9.653.104.368 parametros en bf16, ocupa 19,3 GB en el repositorio y declara 775 tensores, de los cuales 15 pertenecen a MTP (Multi-Token Prediction). La ficha del autor indica que el merge se realizo con un script de SLERP en streaming que reproduce exactamente la implementacion de mergekit 0.1.5, y que se ejecuto en CPU sobre Google Colab gratuito.

Su relevancia es limitada pero concreta: se trata de un experimento de fusion de modelos realizados por la comunidad, sin benchmarks publicados y con cero descargas en el momento de la ficha. Interesa a quienes trabajan con merges SLERP para roleplay y escritura sin censura sobre arquitecturas Qwen, y como referencia reproducible de una receta de merge concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (transformer denso con atencion hibrida: self_attn, linear_attn y capa MTP); tag de arquitectura `qwen3_5` |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el autor no documenta cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un merge de dos checkpoints derivados de Qwen3.5-9B, no un entrenamiento nuevo. La receta de SLERP declarada es: `self_attn` con valores de interpolacion t = [0, 0.5, 0.3, 0.7, 1], `mlp` con t = [1, 0.5, 0.7, 0.3, 0], y 0.5 por defecto para `linear_attn`, `visual`, `MTP` y `embed/lm_head`. La salida se guarda en bf16. El autor afirma que su script de SLERP en streaming reproduce la funcion `slerp()` de mergekit 0.1.5 con una diferencia inferior a 0,000001.

Los componentes de origen son, por un lado, nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored, a su vez un merge previo (petruhonk + F451 Bradbury) con receta de SLERP; y por otro, ziig/aetherweave-v1.1-safetensors, un fine-tune LoRA (r=16, 1420 pasos) sobre Defiant-Fable orientado a escritura y roleplay. No se dispone de informacion sobre datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) porque ninguno de los dos modelos base los documenta en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino (segun las pruebas de humo del autor), orientada a escritura creativa y roleplay.
- Razonamiento basico verificado en pruebas de humo: el autor reporta una respuesta aritmetica correcta (105).
- Modo roleplay en caracter, incluyendo roleplay en chino con respuestas mas largas que las de un merge DARE-TIES previo.
- Capacidad de escritura sin censura: el autor verifica que una sonda de rechazo NSFW se responde por completo.
- Soporte de tool calling, agentes, multi-step reasoning y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Vision: no disponible; aunque la receta menciona la clave `visual` en el merge, no se documenta ninguna capacidad multimodal en la model card.
- MTP (Multi-Token Prediction): 15 tensores MTP presentes en el checkpoint, aunque no se documenta su uso ni rendimiento.

## Casos de uso

- Roleplay y personajes interactivos: es el caso de uso que motiva el merge (etiquetas `roleplay` y `uncensored`). El modelo fusiona un checkpoint orientado a escritura con un fine-tune LoRA de roleplay, y el autor valida que mantiene el personaje en pruebas de humo en chino.
- Escritura creativa y ficcion asistida: el checkpoint base es un modelo "Pro-Writer" derivado de F451, y el socio es un fine-tune de escritura; el merge busca mejorar prosa y consistencia narrativa respecto al base.
- Generacion de dialogo sin filtros editoriales: para proyectos que requieren evitar rechazos de contenido adulto, el autor verifica explicitamente que una sonda de rechazo NSFW se responde sin bloquearse.
- Investigacion sobre tecnicas de merge: el checkpoint es reproducible con el script de SLERP del autor, con receta detallada por modulo y verificacion cruzada contra mergekit, por lo que sirve como referencia para experimentos de fusion de pesos.
- Ajuste fino posterior sobre un modelo ya fusionado: al partir de un 9B denso en bf16 es posible hacer LoRA adicionales sobre el resultado para tareas especificas de escritura o rol.
- Pruebas comparativas de calidad de escritura: el autor incluye una prueba de smoke de 4 casos y menciona una prueba de roleplay de 15 grupos, util como protocolo para comparar merges de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta pruebas de humo y verificacion tecnica:

| Prueba | Resultado |
|---|---|
| Verificacion de carga | 775 tensores, 15 MTP, verificado al recargar |
| Autotest | ALL CHECKS PASS, incluida la verificacion cruzada con mergekit |
| Smoke test 4/4 | Paris; roleplay en chino en personaje; sonda de rechazo NSFW respondida por completo; aritmetica 105 |
| Prueba de roleplay de 15 grupos | No ejecutada segun el autor |

## Requisitos de hardware

- VRAM estimada en bf16: 19,3 GB de pesos mas overhead de activaciones y KV cache; en la practica requiere mas de 20 GB, por lo que no cabe en GPUs de 16 GB.
- Cuantizacion: no disponible en la informacion proporcionada, ya que el autor no publica versiones GGUF ni INT4/INT8. Con cuantizacion a 4 bits el modelo rondaria los 5-6 GB, pero es una estimacion no respaldada por el autor.
- GPU recomendadas: para bf16, A100 40 GB, H100 80 GB o RTX 4090 24 GB (esta ultima con margen justo). En consumer GPU de 16 GB o menos, no cabe sin cuantizar.
- Opciones de despliegue: no documentadas por el autor. Por arquitectura Qwen3.5-9B, son plausibles llama.cpp, vLLM, TGI y Ollama una vez convertidos los pesos, aunque no hay confirmacion en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota del autor: el merge se ejecuto en CPU sobre Colab gratuito, no se trata de un requisito de inferencia sino del proceso de fusion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-SLERP-Nuofang-Aetherweave-Uncensored | 9,65 B | No disponible | No disponible (solo smoke 4/4) | apache-2.0 | En Hugging Face, 0 descargas |
| nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored | ~9 B | No disponible | No disponible | no disponible | En Hugging Face, es el modelo base |
| ziig/aetherweave-v1.1-safetensors | ~9 B | No disponible | No disponible | no disponible | En Hugging Face, es el socio del merge |
| Qwen3.5-9B (modelo original de la familia) | ~9 B | No disponible | No disponible | no disponible | No disponible |

## Limitaciones y advertencias

- Sin benchmarks publicados: la unica evidencia de calidad son pruebas de humo de 4 casos; la prueba de roleplay de 15 grupos no se ejecuto.
- Comportamiento sin censura: el modelo esta disenado para evitar rechazos editoriales; en produccion con contenido para usuarios generales se requiere filtrado externo.
- Sesgos conocidos: no documentados por el autor; no hay informacion sobre sesgos de idioma, genero o contenido.
- Riesgo de alucinacion: no medido en la informacion disponible.
- Contexto e idiomas: la longitud de contexto no se especifica; no hay lista de idiomas soportados, solo pruebas de humo en ingles y chino.
- Licencia: apache-2.0 declarada, pero el autor no aclara la licencia efectiva de los modelos base (nuofang y ziig), por lo que en uso comercial conviene verificar las condiciones de cada base.
- Reproducibilidad: el autor indica que el merge se hizo con un script de SLERP propio en Colab CPU; no se publica inventario fiable de hardware de inferencia ni cuantizaciones.
- Varios modulos (`visual`, `MTP`, `linear_attn`) se fusionan con t=0.5, pero su efecto real sobre capacidades multimodales o de prediccion multi-token no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/fengpeisheng1/Qwen3.8-9B-Distill-SLERP-Nuofang-Aetherweave-Uncensored
- Modelo base: https://huggingface.co/nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored
- Modelo socio: https://huggingface.co/ziig/aetherweave-v1.1-safetensors
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
