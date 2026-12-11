# hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por el usuario hletrd y orientada especificamente a las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una conversion de pesos en la que las capas MLP se almacenan en formato block floating point de 4 bits (bfloat4_b), las capas de atencion en bfloat8_b y el resto de tensores permanecen en bf16. El objetivo es reducir el espacio ocupado y permitir la ejecucion sobre hardware Tensix mediante las pilas tt-metal, ttnn y tt-forge.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros totales (dato real de los safetensors) y una ventana de contexto de 32.768 tokens segun la especificacion del modelo base. La publicacion incluye tanto los pesos en formato de rejilla convencional como versiones empaquetadas en tiles Tensix, y ofrece metricas de divergencia KL frente a bf16 para justificar la eleccion de cuantizacion.

Es relevante ahora porque la cuantizacion BFP4 especifica para aceleradores no-GPU es un nicho poco cubierto: la mayoria de los formatos cuantizados populares (GGUF, AWQ, GPTQ) estan pensados para GPU o CPU, mientras que esta ficha demuestra un flujo completo de empaquetado, verificacion y ejecucion sobre NPU con una perdida de calidad medida y acotada (KL media de 0,0470 frente a bf16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), con cuantizacion block floating point en MLP y atencion |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5 soporta multitud de idiomas, pero la ficha declara solo ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (rejilla convencional y tiles Tensix empaquetados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El proceso de entrenamiento original del modelo base incluye preentrenamiento sobre un corpus multilingue amplio y un post-entrenamiento con ajuste supervisado y optimizacion por preferencias, aunque la model card de esta publicacion no detalla esos datos y remite al modelo base.

La innovacion de esta ficha no esta en el entrenamiento sino en la conversion: se aplica cuantizacion block floating point (BFP) con el codigo tensix-bfp-gptq del autor. Las capas MLP se cuantizan a bfloat4_b, la atencion a bfloat8_b y el resto de tensores se mantienen en bf16. La publicacion reporta la divergencia KL frente a bf16 sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,0470 para BFP4 y 0,00158 para BFP8. Las variantes empaquetadas en tiles Tensix contienen exactamente los mismos valores que las de rejilla (salvo el signo del cero negativo), por lo que comparten las mismas metricas de precision.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat de Qwen2.5.
- Razonamiento y resolucion de problemas de complejidad media, heredados del modelo base.
- Generacion de codigo y matematicas, con soporte de instrucciones estructuradas.
- Tool calling y function calling, segun las capacidades del modelo base Qwen2.5-7B-Instruct.
- Razonamiento multi-paso y flujos de agente, limitados por la ventana de contexto de 32.768 tokens.
- Capacidades multilingues del modelo base (aunque la ficha declara solo ingles).
- Ejecucion sobre NPU Tensix mediante ttnn, tt-metal y tt-forge, ademas de carga estandar en transformers.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para cargarse directamente en NPU Tensix con ttnn o tt-forge, lo que permite servir generacion de texto sin depender de GPU.
- Prototipado en transformers: las carpetas de rejilla se cargan con AutoModelForCausalLM en bf16, lo que facilita validar la calidad antes de pasar al acelerador.
- Evaluacion de cuantizacion BFP4: util para investigadores que quieran medir el impacto de bfloat4_b en MLP frente a bf16 usando la KL publicada como referencia.
- Asistentes conversacionales de dominio acotado: con 32.768 tokens de contexto puede gestionar historiales largos y documentos de referencia en una sola ventana.
- Generacion de codigo asistida: el modelo base soporta instrucciones y tool calling, adecuado para integrarse en editores o pipelines de revision.
- Investigacion en aceleradores: sirve como banco de pruebas para comparar latencia y precision entre BFP4, BFP8 y bf16 sobre la misma NPU.
- Fine-tuning ligero sobre pesos cuantizados: las variantes de rejilla permiten trabajar con safetensors estandar antes de reempaquetar a tiles.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se reportan metricas de divergencia KL frente a bf16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 6,262 | 0,0470 |
| BFP4 empaquetado (`bfp4-packed/`) | 6,269 | 0,0470 |
| BFP8 (`bfp8/`) | 9,114 | 0,00158 |
| BFP8 empaquetado (`bfp8-packed/`) | 9,121 | 0,00158 |

La KL se calcula sobre 16.104 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el destino principal es NPU Tensix; para carga en GPU en bf16 se necesitan aproximadamente 15-16 GB, y las carpetas cuantizadas reducen el peso en disco a 6,26 GB (BFP4) o 9,11 GB (BFP8).
- GPU recomendadas si se usa transformers: A100, H100 o RTX 4090 para bf16; tarjetas con 8-12 GB pueden alojar variantes cuantizadas si el runtime lo permite.
- Cabe en GPU de consumo: si, en RTX 4090 y tarjetas con al menos 16 GB para bf16; las variantes BFP4 reducen el requisito de memoria.
- Opciones de despliegue: transformers (carga en bf16), ttnn/tt-metal para Tensix, tt-forge con torch_xla y backend tt, y tensix-runner para las variantes empaquetadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tensix-BFP4-MLP | 7,6 B | 32.768 | Apache 2.0 | Hugging Face, orientado a Tensix |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 | Apache 2.0 | Hugging Face, GPU/CPU |
| Qwen2.5-7B-Instruct-Tensix-BFP8 (mismo autor) | 7,6 B | 32.768 | Apache 2.0 | Hugging Face, mayor precision, mayor tamano |

No se dispone de datos de rendimiento de tareas para comparar con alternativas; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0470) que puede degradar tareas sensibles a la precision numerica.
- La ficha declara solo ingles como idioma, aunque el modelo base es multilingue; el soporte real de otros idiomas no esta verificado en esta publicacion.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Las variantes empaquetadas requieren tensix-runner 1cd8d64 o posterior y tt-metal v0.81.1 con `--use_hf_rope`; fuera de ese entorno no son cargables directamente.
- El modelo esta pensado para hardware Tensix; en GPU o CPU funciona, pero sin las ventajas de rendimiento del acelerador.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5.
- No hay benchmarks de tareas publicados, por lo que la calidad en produccion debe validarse por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia: arxiv:2407.10671
