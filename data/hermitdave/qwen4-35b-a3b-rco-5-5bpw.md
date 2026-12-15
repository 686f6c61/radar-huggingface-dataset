# hermitdave/Qwen4-35B-A3B-RCO-5.5bpw

## Resumen

Qwen4-35B-A3B-RCO-5.5bpw es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave en Hugging Face. El modelo base es un VLM MoE (mixture of experts) de Qwen con 35B parametros totales y aproximadamente 3B parametros activos por token, distribuidos en 256 expertos enrutados con top-8 y una cabeza MTP (multi-token prediction) de una capa. La cuantizacion emplea el metodo RCO con precision mixta y un promedio nominal de 5,5 bits por peso (5,239 de media real en los bits de peso), con group size 64 (group size 32 en los shards PLE) y refit LSQ ponderado por imatrix.

El checkpoint esta empaquetado en formato MLX (afin packed) y en el layout de runtime de oMLX, lo que permite cargarlo como modelo vision-lenguaje en oMLX 0.8.5+ con MTP Lightning, o como modelo de texto en mlx-lm (linea del PR #2140). Su relevancia actual radica en que ofrece una via para ejecutar un MoE de 35B con capacidades multimodales en Apple Silicon mediante tecnicas de offload selectivo (tablas PLE en SSD y expertos en SSD), reduciendo el requisito de RAM residente desde 56 GB hasta 16 GB en el modo mas agresivo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp VLM (qwen4_moe conditional generation), transformer MoE con hyper-connections y cabeza MTP de 1 capa |
| Parametros totales | 35B (segun model card; recuento no verificado) |
| Parametros activos | ~3B (256 expertos enrutados, top-8) |
| Longitud de contexto | No disponible de forma explicita; las estimaciones de RAM asumen hasta 32k tokens |
| Tipos de cuantizacion | RCO mixed-precision affine, group size 64 (PLE group 32), imatrix-weighted LSQ refit; 5,5 bpw nominal (5,239 de media en bits de peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX packed affine, layout de runtime oMLX, safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas mas 1 capa MTP, hidden size de 2048 y 256 expertos enrutados con top-8 por token. Incluye hyper-connections (con pesos down almacenados en split de down [256] + block_inject_weight [4] en 80 modulos) y tablas PLE (n-gram embedding) que suman 12,8 GB del checkpoint. La cabeza MTP permite decodificacion especulativa con profundidad fija 1 en oMLX.

Esta version concreta es una cuantizacion, no un reentrenamiento: los pesos del backbone son identicos a los del checkpoint RCO de texto, solo convertidos al layout de runtime oMLX (renombrado de modulos, configuracion y escalas en BF16). La cuantizacion RCO aplica asignacion uniforme a expertos y sensibilidad incrementada a no-expertos, con refit LSQ ponderado por imatrix. Las proyecciones de atencion se recuantizaron a 8-bit/g64 (205 tensores) para corregir el fallback por defecto a 4-bit. La actualizacion dirigida del 14 de diciembre de 2026 recuantizo 420 modulos (PLE n-gram de 4 a 5 bits, MTP experts/shared/fc de 4 a 5 bits, shared principal de 4/6 a 8 bits), con 1.116 ficheros de tensores modificados y verificacion de manifiesto de 0 cambios no intencionados. El 7 de diciembre de 2026 se actualizo la cabeza MTP a la revision upstream "Update MTP weights", recuantizada in situ a los mismos bitwidths por modulo.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B activos.
- Capacidades vision-lenguaje: el pipeline es image-text-to-text y el repo incluye Qwen4VLProcessor (processing_qwen4.py) para peticiones de imagen via image_url en /v1/chat/completions.
- Decodificacion especulativa mediante cabeza MTP (profundidad fija 1 en oMLX).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: cargar el checkpoint en oMLX 0.8.5+ con model_type_override vlm y trust_remote_code, y atender peticiones de imagen y texto a traves del endpoint compatible con OpenAI. Es adecuado porque el layout ya esta adaptado al runtime y el procesador VLM viene incluido.
- Despliegue en Mac con 64 GB o mas de memoria unificada: el modo totalmente residente requiere 56 GB estimados (42,4 GB de pesos + ~6 GB de headroom para KV cache hasta 32k), lo que permite ejecutar el modelo completo sin offload.
- Despliegue en Mac con 48 GB: activando PLE SSD offload (qwen4_ple_ssd_offload: true) se memory-mapean las tablas n-gram de 12,8 GB y solo se paginan las filas de 128 dimensiones tocadas por el token actual (~50 KB/token), con una penalizacion estimada de decodificacion inferior al 10-20% con cache de paginas caliente.
- Despliegue en Mac con 16 GB: activando PLE + expert offload con fraccion residente de 0,25 (solo un cuarto de los pesos de expertos en memoria), el modelo cabe en 16 GB estimados a costa de decodificacion limitada por almacenamiento (estimado de un solo digito a low-teens tok/s en NVMe interno).
- Procesamiento de texto con mlx-lm: cargar el checkpoint con trust_remote_code en un build de mlx-lm con soporte Qwen4 MoE (linea PR #2140) para tareas de generacion de texto sin la capa VLM.
- Evaluacion de tecnicas de cuantizacion mixta: el repo documenta el patron de asignacion RCO, el refit LSQ y la actualizacion dirigida con manifiesto verificable, lo que lo convierte en referencia para investigar cuantizacion de MoE con precision mixta.
- Servicio de chat multimodal en entornos con recursos limitados: al exponer /v1/chat/completions con partes image_url, puede integrarse en pipelines que necesiten descripcion de imagenes o preguntas visuales en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las cifras de PPL y zero-shot no se ven afectadas por la actualizacion de la cabeza MTP, pero no incluye valores numericos. Tampoco se proporcionan mediciones de throughput; las estimaciones de tok/s del modo con offload de expertos se describen como no medidas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (Apple Silicon, memoria unificada, estimaciones derivadas de los bytes de tensores del checkpoint mas ~6 GB de headroom para KV cache hasta 32k):
  - Totalmente residente: 42,4 GB de pesos, 56 GB de RAM minimos estimados.
  - PLE SSD offload: 29,6 GB residentes, 48 GB de RAM minimos estimados.
  - PLE + expert offload (25% de expertos residentes): 12,7 GB residentes, 16 GB de RAM minimos estimados.
- GPU recomendadas: no disponible para GPU dedicadas; el formato MLX esta orientado a Apple Silicon (unified memory).
- Cabe en consumer GPU: no disponible; el checkpoint esta en formato MLX, no en GGUF ni safetensors para CUDA.
- Opciones de despliegue: oMLX 0.8.5+ (con model_type_override: vlm, trust_remote_code: true y mtp_enabled: true) y mlx-lm con soporte Qwen4 MoE (linea PR #2140) y carga de shards basada en indice. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos. Se estima que el modo con expert offload queda limitado por almacenamiento, con lecturas de expertos de aproximadamente 0,53 GB por token antes de aciertos de cache de paginas, y decodificacion de un solo digito a low-teens tok/s en NVMe interno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hermitdave/Qwen4-35B-A3B-RCO-5.5bpw | 35B totales, ~3B activos | No disponible (estimado hasta 32k) | MLX packed affine, layout oMLX | Apache 2.0 | Hugging Face, 269 descargas |
| hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw | 35B totales, ~3B activos | No disponible | MLX packed affine | Apache 2.0 | Hugging Face (variante por defecto de 4,5 bpw) |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | Pesos originales del modelo base | Apache 2.0 | Hugging Face |

La variante de 4,5 bpw comparte el patron de asignacion RCO (expertos uniformes, no-expertos con sensibilidad incrementada, refit LSQ ponderado por imatrix) pero con distinto ancho de expertos. El modelo base Qwen/Qwen4-35B-A3B es la referencia sin cuantizar.

## Limitaciones y advertencias

- El recuento de parametros de 35B no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Las estimaciones de RAM son estimaciones derivadas de los bytes de tensores, no minimos medidos.
- El modo con offload de expertos degrada la decodificacion a un regimen limitado por almacenamiento; en discos externos o cache fria el rendimiento es peor.
- El checkpoint esta en formato MLX y layout oMLX; no es directamente utilizable en stacks CUDA (vLLM, TGI, llama.cpp) sin conversion.
- Requiere trust_remote_code para el modelo y el tokenizer en mlx-lm, y un build con soporte Qwen4 MoE (linea PR #2140); sin el, la carga falla.
- La model card advierte de que las cifras de throughput son anteriores a la actualizacion de la cabeza MTP del 7 de diciembre de 2026.
- No se declaran idiomas soportados, sesgos conocidos ni riesgos de alucinacion en la informacion disponible.
- El uso comercial esta permitido por la licencia Apache 2.0, pero debe verificarse el cumplimiento de la licencia del modelo base.
- No hay soporte documentado de tool calling ni de agentes en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-5.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante por defecto de 4,5 bpw: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
