# gpustack/Cyber-Frost-35B-MLX-8bit-dynamic

## Resumen

Cyber-Frost-35B-MLX-8bit-dynamic es una cuantizacion mixta de 8 bits en formato MLX del modelo multimodal Blackfrost-AI/Cyber-Frost-35B, publicada por gpustack. El modelo base emplea la arquitectura `qwen4_moe` (transformer con mezcla de expertos) y procesa entradas de imagen y texto (`image-text-to-text`). Esta variante esta pensada exclusivamente para Apple Silicon y se distribuye junto con un drafter especulativo (Blackfrost-AI/Cyber-Frost-35B-DFlash2) en el subdirectorio `speculator/`.

La relevancia de esta ficha radica en que ofrece un checkpoint de ~56,69 GiB de pesos en 33 shards, con cuantizacion afin de grupo 64 (`group_size = 64`, metodo `rtn`) y overrides de precision por modulo en `config.json`. Se preservan en BF16 el tower de vision, los routers MoE, las normas y varias proyecciones criticas (`lm_head`, `embed_tokens`, `in_proj_a`, `in_proj_b`, `shared_expert_gate`, `index_qk_proj`), lo que busca mantener la calidad del modelo original reduciendo el peso para memoria unificada de Mac.

El ecosistema de ejecucion recomendado es Genie (motor de inferencia de un solo binario para Apple Silicon con kernels Metal/Metal 4, cache de prefijos radix y carga automatica del drafter). La licencia declarada es Apache 2.0, tanto para el modelo objetivo como para el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (transformer con mezcla de expertos) multimodal, con tower de vision |
| Parametros totales | 35B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dinamica mixta (preset `q8-dynamic`), `affine` con `group_size = 64`, metodo `rtn`; BF16 sin cuantizar en modulos seleccionados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (33 shards, cabeceras alineadas a 64 bytes), ~56,69 GiB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `qwen4_moe`, una arquitectura de transformer con mezcla de expertos y capacidad multimodal (entrada de imagen y texto). Esta publicacion no entrena un modelo nuevo: es una cuantizacion de Blackfrost-AI/Cyber-Frost-35B realizada con MLX, aplicando empaquetado `affine` estandar con `group_size = 64` y cuantizacion post-entrenamiento por redondeo al vecino mas cercano (`rtn`). Los tensores cuantizados usan 8 bits (`Q8G64`) y se aplican 112 overrides de precision por modulo en `config.json` para mantener en BF16 `lm_head`, `embed_tokens`, `in_proj_a`, `in_proj_b`, `shared_expert_gate` e `index_qk_proj`.

Ademas, se preservan en BF16 el tower de vision completo (`vision_tower.*`), las normas, los routers MoE (`mlp.gate`), `A_log`, `dt_bias` y `conv1d`. El checkpoint incluye bajo `speculator/` el drafter Blackfrost-AI/Cyber-Frost-35B-DFlash2, que habilita decodificacion especulativa cuando se ejecuta con Genie. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (`conversational`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`, pipeline declarado).
- Tower de vision preservado en BF16, lo que mantiene la fidelidad de la rama visual respecto al modelo original.
- Decodificacion especulativa mediante el drafter DFlash2 incluido en `speculator/`.
- Razonamiento, codigo y matematicas: no hay informacion explicita en la model card sobre estas capacidades, aunque el modelo base es de proposito general.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir imagenes y texto y responder en conversacion, ejecutandose integramente en Apple Silicon con memoria unificada, sin depender de la nube.
- Analisis de documentos con imagenes: extraccion y descripcion de contenido visual (capturas, diagramas, fotos) combinado con preguntas en texto, aprovechando el tower de vision en BF16.
- Generacion de codigo asistida en un IDE local: el checkpoint puede servirse con `genie serve` y consumirse via endpoint local para autocompletado y explicacion de codigo, con la decodificacion especulativa del drafter reduciendo la latencia.
- Prototipado de agentes multimodales: al exponerse como servicio local con Genie, puede integrarse en pipelines de agentes que necesiten interpretar imagenes y texto en un entorno controlado.
- Evaluacion de cuantizacion: util como referencia para comparar la perdida de calidad de `q8-dynamic` frente al modelo BF16 original en tareas de vision y lenguaje.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local en un Mac, permite procesar imagenes y texto sensibles sin salida a servicios externos.
- Investigacion en decodificacion especulativa: el bundle con `speculator/` sirve para medir el speedup del drafter DFlash2 sobre el modelo objetivo en hardware Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~56,69 GiB de pesos en 8-bit dinamico; se necesita memoria unificada adicional para el contexto KV y el tower de vision en BF16. No se dispone de una cifra oficial de memoria total requerida.
- GPU recomendadas: exclusivamente Apple Silicon (Mac con chip de la familia M). La model card indica macOS 14.0+ compatible y macOS 26.0+ recomendado. No es ejecutable en GPU NVIDIA/AMD con este formato.
- Cabe en consumer GPU: no en el sentido habitual (GPU dedicada); requiere un Mac con memoria unificada suficiente para alojar ~57 GiB de pesos mas overhead, lo que en la practica apunta a configuraciones de gama alta de Apple Silicon.
- Opciones de despliegue: Genie (`genie serve`, `genie start`, `genie generate`) es el motor recomendado; la libreria declarada es `mlx` y los tags incluyen `mlx-vlm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible. La model card menciona que Genie aplica kernels Metal/Metal 4, cache de prefijos radix sin copia y carga automatica del drafter, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| gpustack/Cyber-Frost-35B-MLX-8bit-dynamic | 35B (sin verificar) | no disponible | MLX safetensors 8-bit dinamico | apache-2.0 | Apple Silicon (Genie/MLX) |
| Blackfrost-AI/Cyber-Frost-35B | 35B (sin verificar) | no disponible | BF16 (modelo base) | apache-2.0 | Multiplataforma segun runtime |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | no disponible | no disponible | drafter especulativo | apache-2.0 | Apple Silicon con Genie |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce perdida de precision frente al modelo BF16 original; aunque se preservan en BF16 modulos criticos y el tower de vision, no hay evaluaciones publicadas que cuantifiquen el impacto.
- El checkpoint esta atado al ecosistema MLX y a Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversion.
- El recuento de parametros de 35B proviene del nombre del modelo y no esta verificado; no debe usarse para inferir VRAM ni tamano de pesos.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto.
- No hay informacion sobre sesgos, riesgo de alucinacion ni datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del drafter por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- Requiere Node.js 18+ para instalar Genie y memoria unificada considerable (~57 GiB solo en pesos).

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Cyber-Frost-35B-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter especulativo: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor Genie: https://github.com/gpustack/genie
