# gpustack/MiniCPM5-15B-A2.5B-MLX-5bit-dynamic

## Resumen

MiniCPM5-15B-A2.5B-MLX-5bit-dynamic es una cuantizacion de precision mixta del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture of Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token (segun la nomenclatura A2.5B del nombre). El trabajo lo publica gpustack y esta orientado de forma especifica a Apple Silicon mediante la libreria MLX.

El modelo no introduce pesos nuevos: es una conversion del modelo base de OpenBMB a formato MLX con cuantizacion afina de 5 bits y grupo de tamano 64, aplicando precision mixta (BF16 para lm_head, embed_tokens, normalizaciones y routers MoE; 8 bits para las proyecciones de atencion y MLP; 5 bits para el resto). El resultado ocupa unos 10,57 GiB de pesos en 6 shards, lo que lo hace manejable en equipos Mac con memoria unificada de 16-24 GB.

Su relevancia es practica: permite ejecutar un MoE de 15.000 millones de parametros en hardware de consumo Apple sin GPU dedicada, con integracion directa en genie, mlx-lm, omlx y splash. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (minicpm5_moe) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (segun denominacion A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 5-bit dinamica (group_size = 64, metodo rtn) con overrides: BF16 sin cuantizar, 8-bit Q8G64 y 5-bit Q5G64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, alineados a cabecera de 64 bytes), 6 shards, ~10,57 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla por expertos (MoE), tal como indica el identificador de arquitectura minicpm5_moe. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original de OpenBMB y no se incluye en el repositorio de gpustack.

La innovacion tecnica de esta version es el esquema de cuantizacion de precision mixta: las capas de embeddings y la cabeza de salida (lm_head) se mantienen en BF16, las proyecciones q, k, o, gate, up y down (196 overrides en total) se cuantizan a 8 bits con grupo 64, y el resto de proyecciones queda en 5 bits con grupo 64. Los routers MoE (mlp.gate, e_score_correction_bias) y las normalizaciones se preservan en BF16, lo que evita degradar la seleccion de expertos. El empaquetado usa el formato affine estandar de MLX con cabeceras alineadas a 64 bytes y sin claves de relleno virtual.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento y generacion de codigo, segun el ejemplo de la model card (funcion de Fibonacci en Python).
- Arquitectura MoE con ~2.500 millones de parametros activos, lo que reduce el coste de computo por token frente a un modelo denso de 15.000 millones.
- Ejecucion nativa en Apple Silicon mediante mlx-lm, genie, omlx y splash.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Desarrollo local en Mac: un desarrollador puede servir el modelo con `genie serve` y usarlo como asistente de codigo en su equipo sin depender de la nube, gracias a los ~10,57 GiB de pesos y a la integracion nativa con MLX.
- Prototipado de aplicaciones conversacionales: con mlx-lm se puede generar texto multi-turno en local para validar prompts y flujos antes de desplegar en produccion.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, el codigo del usuario no sale del equipo, lo que encaja en equipos con politicas estrictas de datos.
- Evaluacion comparativa de cuantizaciones: el esquema de precision mixta permite medir la perdida de calidad de 5 bits frente a 8 bits y BF16 sobre el mismo modelo base en tareas de generacion y razonamiento.
- Educacion e investigacion: sirve para estudiar el comportamiento de un MoE de 15.000 millones de parametros con solo 2.500 millones activos en hardware asequible.
- Inferencia embebida en herramientas de escritorio para macOS: la libreria mlx y los formatos safetensors alineados facilitan integrar el modelo en aplicaciones nativas de Apple Silicon.
- Automatizacion de tareas de redaccion y resumen en local: adecuado para pipelines por lotes en equipos Mac donde no se dispone de GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~10,57 GiB solo para pesos; con cache KV y overhead de runtime, se recomienda un minimo de 16 GB de memoria unificada y 24 GB para contextos largos o lotes mayores.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA ni CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX no es compatible con esos entornos sin conversion previa a otro formato.
- Cabe en equipos de consumo Apple: si, en Mac con 16 GB o mas de memoria unificada.
- Opciones de despliegue: genie (`genie serve --model ...`), mlx-lm (`python -m mlx_lm generate ...`), omlx y splash.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gpustack/MiniCPM5-15B-A2.5B-MLX-5bit-dynamic | 15.002.556.640 | ~2.500 millones | no disponible | MLX safetensors 5-bit mixto | Apache 2.0 | Hugging Face (0 descargas) |
| openbmb/MiniCPM5-15B-A2.5B | 15.002.556.640 | ~2.500 millones | no disponible | safetensors original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | no disponible | MLX (4/6/8-bit) | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y a variantes de cuantizacion del mismo, ya que la informacion proporcionada no incluye datos de rendimiento ni de contexto que permitan contrastarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion a 5 bits en la mayoria de proyecciones puede introducir degradacion en tareas sensibles a precision, como matematicas complejas o generacion de codigo largo; conviene validar frente al modelo base.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; esos riesgos heredan del modelo base de OpenBMB y deben consultarse alli.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable en modelos de generacion de texto de este tamano.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin pruebas.
- Longitud de contexto no disponible; planificar despliegues con margen de memoria para la cache KV.
- Compatibilidad limitada a Apple Silicon y a las librerias MLX (mlx-lm, genie, omlx, splash); no es portable directamente a vLLM, llama.cpp, Ollama o TGI sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base openbmb/MiniCPM5-15B-A2.5B por si anaden condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpustack/MiniCPM5-15B-A2.5B-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentacion de genie: no disponible en la informacion proporcionada
- Paper o blog de MiniCPM5: no disponible en la informacion proporcionada
