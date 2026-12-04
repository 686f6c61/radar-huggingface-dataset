# IceKnight/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una cuantización GGUF del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un derivado "abliterated" (sin censura) del Qwen4-35B-A3B de Alibaba. El modelo original emplea una arquitectura MoE con 35.896 millones de parámetros totales y 3.000 millones activos por token (de ahí el sufijo A3B), combinando atención lineal, atención completa, expertos compartidos y enrutados, y un mecanismo de n-gramas PLE (engram). Esta versión GGUF la publica el usuario IceKnight bajo licencia Apache 2.0.

El interés de esta ficha reside en dos aspectos. Primero, la cuantización está diseñada específicamente para preservar los tensores que OBLITERATUS modifica en el proceso de abliteración (proyecciones de salida de atención, down_proj de expertos, lm_head con una "lexotomía" quirúrgica de 37 tokens), usando precisiones mixtas Q8_0, Q6_K, Q5_K y Q4_K calibradas con una importance matrix. Segundo, incluye la capa MTP (multi-token prediction) para decodificación especulativa, lo que permite acelerar la inferencia en llama.cpp.

El resultado es un archivo de 25,40 GB a 5,66 bits por peso (BPW) que puede ejecutarse en GPUs de consumo alto o en configuraciones multi-GPU, manteniendo el comportamiento del modelo base sin censura y con la capa especulativa intacta. Es relevante para quienes necesitan un modelo MoE grande, multimodal (image-text-to-text) y sin restricciones de contenido, con un pipeline de cuantización documentado y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal, atención completa, GDN (gated delta net), expertos compartidos y enrutados, hyper-connections y capa MTP especulativa |
| Parametros totales | 35.896.231.808 (35,9 B) |
| Parametros activos | 3 B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL mixta (Q8_0, Q6_K, Q5_K, Q4_K, BF16 según grupo de tensores); también se menciona Q4_K_M en tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), archivo principal `Qwen4-35B-A3B-OBLITERATED-no-ple-Q4_K_XL.gguf` de 25,40 GB, 911 tensores |
| Pipeline | image-text-to-text (multimodal) |
| BPW | 5,66 |
| Modelo base | OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que combina varios mecanismos: capas de atención lineal y atención completa, componentes GDN (gated delta net) identificados en los tensores `ssm_*`, expertos compartidos (`shared_expert`) y expertos enrutados (`ffn_*_exps`), además de hyper-connections (`output_hc_*`) para el enrutamiento. Incorpora indexadores QSA (`indexer.q_proj`, `indexer.k_proj`) y proyecciones PLE (`ple_key`, `ple_value`, `ple_conv1d`) que implementan una tabla de n-gramas o engram. Dispone de una capa MTP (`blk.40`) para decodificación especulativa multi-token.

El proceso de abliteración de OBLITERATUS modifica grupos de tensores concretos: `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj`, `mlp.experts.down_proj` en las capas 6 a 39, y `lm_head.weight` con una lexotomía quirúrgica de 37 tokens en la salida. Además aplica una edición de 1,65x en las capas tardías (L20–L39). La cuantización de IceKnight preserva estos grupos a Q8_0 o superior y calibra los expertos enrutados con una importance matrix de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) y modo no-thinking, con parámetros de muestreo diferenciados.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que sugiere capacidades multimodales de entrada.
- Modelo sin censura (abliterated): no aplica rechazos por contenido en la mayoría de casos.
- Decodificación especulativa mediante la capa MTP (`blk.40`), que acelera la generación.
- Soporte de n-gramas PLE (engram) para mejorar la coherencia en contextos largos o repetitivos.
- Compatibilidad con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Capacidades de tool calling y agentes: no confirmadas explícitamente en la información disponible.

## Casos de uso

- Investigación sobre alineación y censura: permite estudiar el comportamiento de un modelo abliterated frente al original, comparando respuestas en tareas sensibles y analizando qué tensores concentran el efecto de la abliteración.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera contenido adulto o temas que los modelos alineados rechazan, con la ventaja de un MoE de 3 B activos que reduce el coste por token.
- Asistentes conversacionales de dominio abierto: el modo thinking y el contexto conversacional permiten gestionar diálogos multi-turno; se recomienda sampling específico para cada modo.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede emplearse para extraer información de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Inferencia en local con llama.cpp: el archivo GGUF de 25,40 GB cabe en GPUs de consumo con 24 GB o más (con offload parcial) o en configuraciones multi-GPU, permitiendo despliegue sin servicios en la nube.
- Evaluación de cuantizaciones: sirve como caso de estudio de cuantización selectiva por grupos de tensores, útil para quien quiera replicar la receta Q4_K_XL con imatrix en otros modelos MoE.
- Aceleración de pipelines con decodificación especulativa: la capa MTP restaurada permite medir el impacto del speculative decoding en throughput dentro de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal ocupa 25,40 GB; se necesita al menos esa cantidad más overhead de contexto y caché KV. Con contexto largo, prever 28–32 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 6000 Ada, o configuraciones multi-GPU (2x RTX 4090/3090 con 24 GB cada una).
- GPU de consumo: no cabe entera en una RTX 4090 (24 GB) sin offload parcial a RAM; con `--n-gpu-layers` ajustado puede ejecutarse parcialmente. Una RTX 5090 (32 GB) o similar sí podría albergarlo completo.
- Opciones de despliegue: llama.cpp (verificado con commit c3e91d6), llama-cli, llama-server; compatible con endpoints compatibles. No se menciona soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. La capa MTP permite decodificación especulativa, lo que en teoría mejora el throughput, pero no se aportan cifras.
- Requiere un archivo engram PLE adicional (p. ej. `Qwen4-35B-A3B-engram-Q8_0.gguf_file` de unsloth) para el modo `--ple`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 35,9 B totales / 3 B activos | no disponible | Apache 2.0 | GGUF Q4_K_XL | Abliterated, multimodal, MTP, sin censura |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35,9 B / 3 B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar, mismo comportamiento |
| Qwen/Qwen4-35B-A3B | 35,9 B / 3 B | no disponible | Apache 2.0 | safetensors | Modelo original alineado, con censura |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9 B / 3 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estándar del original, incluye engram |

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de rechazos implica que puede generar contenido dañino, ilegal o sesgado sin filtro; no apto para despliegue público sin moderación externa.
- Riesgo de alucinación: como todo LLM, puede inventar datos; la abliteración no corrige este comportamiento y puede agravarlo en dominios factuales.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe; se asume herencia del Qwen4 base, pero sin confirmación.
- Longitud de contexto no disponible: no se puede planificar el uso en contextos largos sin verificar la configuración del modelo base.
- Dependencia del archivo engram PLE: sin el archivo `--ple` correspondiente, el modelo pierde la funcionalidad de n-gramas; hay que emparejarlo con la versión correcta.
- La capa MTP se restauró desde el modelo stock, no desde el abliterated; podría haber una discrepancia menor con el resto de pesos modificados.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas locales; la responsabilidad recae en el desplegador.
- Cuantización mixta: aunque preserva los tensores críticos, la pérdida de precisión en expertos enrutados (Q4_K/Q5_K) puede degradar ligeramente el rendimiento frente al BF16.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la calidad tras la cuantización ni de la abliteración.

## Enlaces

- Hugging Face: https://huggingface.co/IceKnight/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Cuantizaciones de referencia y engram: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
