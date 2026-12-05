# hletrd/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen3.6-35B-A3B de Qwen Team, adaptada especificamente para su ejecucion en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo firma hletrd, con el utillaje de cuantizacion publicado por Xylolabs en el repositorio tensix-bfp-gptq. El modelo base resuelve tareas de generacion de texto, razonamiento, codigo y comprension de imagenes (pipeline image-text-to-text), y esta variante traslada esas capacidades al ecosistema de NPUs de Tenstorrent mediante pesos en formato block-floating-point bfloat4_b.

La relevancia de esta ficha esta en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: demuestra que un modelo de 35.951.822.704 parametros puede comprimirse de 69,32 GB (BF16) a 20,991 GB manteniendo una divergencia KL media de 0,05013 frente a BF16, ligeramente por encima del Q4_K_M de llama.cpp (0,0404) pero dentro del margen aceptado. El modelo base emplea una arquitectura hibrida con atencion lineal (DeltaNet) y mezcla de expertos, con 3B de parametros activos por token segun su nomenclatura A3B.

La licencia Apache 2.0, heredada del modelo base, permite uso comercial sin restricciones adicionales mas alla de las del propio Qwen3.6. El repositorio tiene un tamano de 71,9 GB e incluye los pesos empaquetados y scripts de verificacion para Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (DeltaNet) y mezcla de expertos (MoE) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atencion, DeltaNet y expertos enrutados/compartidos; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para ttnn) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B combina capas de atencion lineal DeltaNet con capas de atencion completa y una estructura de mezcla de expertos, segun se deduce de los nombres de modulo presentes en los pesos (`linear_attn.in_proj_a`, expertos enrutados y compartidos). Esta variante no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block-floating-point con formato bfloat4_b sobre las matrices de atencion, DeltaNet y expertos, dejando el resto de tensores en bf16. El utillaje de cuantizacion es tensix-bfp-gptq, publicado por Xylolabs bajo la misma licencia Apache 2.0.

La evaluacion de calidad se realizo midiendo la divergencia KL frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media fijado en 1,5 veces la referencia Q4_K_M de llama.cpp. El resultado (0,05013 frente a 0,0404) cumple ese criterio. El repositorio incluye `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices en el formato ttnn y verificar el round-trip de los valores empaquetados.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredados del modelo base Qwen3.6.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Generacion de codigo y matematicas, segun las capacidades declaradas del modelo base.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal y ttnn.
- Compatibilidad con transformers para inferencia en GPU convencional usando los pesos empaquetados.
- Capacidades de tool calling y agentes: no confirmadas en la informacion disponible para esta variante.
- Capacidades multilingues: no confirmadas; la evaluacion de calidad solo cubre ingles y coreano.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Permite ejecutar un modelo de 35,9B parametros en Wormhole o Blackhole con 20,991 GB de pesos empaquetados, reduciendo el coste energetico y de memoria frente a BF16 en el mismo acelerador.
- Investigacion en cuantizacion block-floating-point: sirve como referencia reproducible para comparar BFP4 frente a Q4_K_M en terminos de KL, con scripts de verificacion incluidos.
- Inferencia multimodal en entornos con NPU: el pipeline image-text-to-text permite procesar imagenes y texto en despliegues donde no hay GPU disponible pero si aceleradores Tensix.
- Prototipado de asistentes tecnicos: con 3B de parametros activos por token, el coste de inferencia por peticion es bajo, adecuado para asistentes de documentacion o soporte interno.
- Evaluacion de pipelines tt-forge y tt-metal: el repositorio incluye un demo de pytest (`models/demos/blackhole/qwen36/demo/text_demo.py`) que sirve para validar la pila de software de Tenstorrent con un modelo real.
- Generacion de codigo asistida en estaciones de trabajo con NPU: el modelo base esta orientado a coding agentico, y esta variante permite ejecutarlo en hardware Tensix sin GPU dedicada.
- Benchmarking de infraestructura: util para medir throughput y latencia de BFP4 en Tensix frente a cuantizaciones GGUF en CPU/GPU.

## Benchmarks y rendimiento

| Metrica | BFP4 (esta variante) | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|
| Tamano empaquetado (GB) | 20,991 | 69,32 | 21,713 |
| KL media vs BF16 | 0,05013 | 0 | 0,0404 |
| Posiciones evaluadas | 8.188 (WikiText-2 test + Wikipedia coreano) | - | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21 GB solo para pesos empaquetados; con cache KV y overhead, el consumo real sera mayor y depende de la longitud de contexto (no disponible).
- GPU recomendadas para la ruta transformers: A100 40/80 GB, H100, o GPUs consumer con 24 GB o mas (RTX 3090, RTX 4090) siempre que quepan pesos y cache.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole, con tt-metal v0.81.1 segun el demo incluido.
- Cabe en GPU consumer: si, en RTX 3090/4090 con 24 GB para contextos cortos; para contextos largos se necesita mas memoria.
- Opciones de despliegue: transformers (ruta GPU), ttnn/tt-metal (ruta Tensix), y potencialmente llama.cpp si se convierte el formato, aunque no se documenta en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (BF16) | 35,95B (3B activos) | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B-Tensix-BFP4 | 35,95B (3B activos) | no disponible | safetensors (ttnn) | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B Q4_K_M | 35,95B (3B activos) | no disponible | GGUF | Apache 2.0 | llama.cpp |
| Modelos comparables de otro tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa natural es contra el propio modelo base y su cuantizacion GGUF: esta variante ocupa menos espacio que Q4_K_M (20,991 frente a 21,713 GB) con una KL ligeramente superior (0,05013 frente a 0,0404), ambas muy por debajo del limite de 1,5x. No se dispone de datos para comparar con modelos de otras familias de tamano similar.

## Limitaciones y advertencias

- Modelo de nicho: solo es util si se dispone de hardware Tenstorrent Tensix; en GPU convencional la ruta recomendada es el modelo base o una cuantizacion GGUF.
- Calidad de cuantizacion: la KL media (0,05013) es un 24% superior a la de Q4_K_M (0,0404), aunque dentro del criterio aceptado. Puede haber degradacion en tareas sensibles a precision.
- Evaluacion limitada: la validacion de KL solo cubre ingles y coreano, no castellano ni otros idiomas.
- Idiomas soportados no declarados: no hay informacion oficial sobre cobertura multilingue de esta variante.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y las condiciones del modelo base Qwen3.6-35B-A3B.
- Fecha de publicacion futura (noviembre de 2026): verificar la vigencia de los enlaces y la version de tt-metal antes de desplegar.
- Dependencia de version: el demo requiere tt-metal v0.81.1; otras versiones pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Referencia del autor del modelo base (Xylolabs): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
