# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B Uncensored (HauhauCS Aggressive) for Tenstorrent Tensix es una cuantizacion en formato BFP4 (block-floating-point de 4 bits) del fine-tune sin censura de HauhauCS sobre el modelo base Qwen/Qwen3.6-35B-A3B. El autor de esta release es hletrd, que parte del fichero GGUF `Q8_K_P` publicado por HauhauCS, lo dequantiza, lo mapea de vuelta a los nombres y layouts de tensores del modelo base y lo recuantiza con GPTQ y busqueda de exponente por bloque para su ejecucion en NPUs Tensix de Tenstorrent mediante tt-metal y ttnn.

El modelo conserva la arquitectura MoE del base, con 34.660.610.688 parametros totales (aproximadamente 35B) y 3B activos por token, e incorpora capas de atencion lineal Gated DeltaNet combinadas con atencion clasica. El objetivo de esta release es permitir desplegar el modelo en hardware de Tenstorrent con un peso de repositorio de 69,3 GB y un checkpoint cuantizado de unos 21 GB, manteniendo una fidelidad respecto al checkpoint de referencia de 0,0497 de divergencia KL media.

La relevancia actual reside en dos frentes: por un lado, es una de las pocas conversiones publicas de un MoE de ~35B a formato BFP4 para aceleradores Tensix, con verificacion de empaquetado por matriz; por otro lado, hereda del fine-tune de HauhauCS la ausencia de entrenamiento de rechazo, lo que lo hace inadecuado para despliegues sin salvaguardas propias. Esta release es solo de texto: no incluye torre de vision ni capa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet lineal en 30 capas y atencion clasica en 10 capas) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) para proyecciones de atencion, Gated DeltaNet y expertos; bf16 para LM head, embeddings, normas y gate del experto compartido |
| Idiomas soportados | no disponible (la evaluacion cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), con metadatos `quant4.json` para empaquetado en ttnn |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con 40 capas. La arquitectura combina 30 capas con atencion lineal Gated DeltaNet (proyecciones q, k, v, z, a, b y output) y 10 capas con atencion clasica (q, k, v, o). Los expertos enrutados (gate, up, down) y el experto compartido se distribuyen en las 40 capas. Esta release no incluye capa MTP ni torre de vision, ya que el GGUF de origen solo contiene el modelo de lenguaje.

El proceso de cuantizacion parte del fichero `Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Q8_K_P.gguf` (revision `f12a584f`, sha256 `d5efc2a1...`), lo dequantiza a un checkpoint de referencia y lo recuantiza con GPTQ y busqueda de exponente por bloque al formato bfloat4_b de tt-metal. Todas las proyecciones de atencion, Gated DeltaNet y expertos usan BFP4; el gate del experto compartido, el LM head, los embeddings y las normas se mantienen en bf16. No hay release en BF16 de este modelo: el checkpoint dequantizado del GGUF es la referencia. No se dispone de informacion sobre el dataset de entrenamiento del fine-tune de HauhauCS ni sobre el proceso de RLHF/DPO aplicado al base.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.6-35B-A3B, si bien no se han publicado evaluaciones de capacidad en esta release.
- Soporte de texto multilingue limitado a lo que herede del base; la evaluacion de fidelidad cubre ingles y coreano.
- Sin capacidad de vision: la release es solo texto y debe cargarse con `AutoModelForCausalLM`.
- Sin capa MTP, por lo que no hay decodificacion especulativa nativa en este checkpoint.
- Sin entrenamiento de rechazo: el fine-tune de HauhauCS elimina las negativas del base y la model card indica que no rechaza peticiones.
- Tool calling y comportamiento agentico: no confirmados en esta release; dependen del base y no se documentan en la model card.

## Casos de uso

- Despliegue en NPUs Tenstorrent Tensix: el formato BFP4 y los metadatos `quant4.json` permiten empaquetar cada matriz con `ttnn.as_tensor` y ejecutar inferencia en hardware Tensix con un checkpoint de unos 21 GB, adecuado para entornos con aceleradores de Tenstorrent en lugar de GPU.
- Investigacion sobre cuantizacion de MoE: la release publica la divergencia KL media (0,0497) y el top-1 (89,90 %) frente al checkpoint de referencia, lo que permite estudiar el impacto de BFP4 en modelos con atencion hibrida y expertos enrutados.
- Generacion de texto sin filtros en entornos controlados: util para estudiar el comportamiento de modelos sin entrenamiento de rechazo, siempre con salvaguardas externas y en despliegues aislados.
- Prototipado de asistentes conversacionales de texto: la plantilla de chat y la carga con `AutoModelForCausalLM` permiten integrarlo en pipelines de transformers existentes sin cambios de API.
- Evaluacion comparativa de formatos de cuantizacion: el repositorio incluye `pack_tensix.py` y `verify_grid.py` para verificar el empaquetado matriz a matriz y comparar BFP4 con BFP8, lo que facilita estudios de fidelidad numerica.
- Benchmarking de hardware Tensix: el modelo sirve como carga de trabajo representativa de un MoE de ~35B para medir latencia y throughput en NPUs Tensix, aunque no se publican cifras concretas en la model card.

## Benchmarks y rendimiento

| Cuantizacion | Tamano (GB) | KL media al referencia | Top-1 (%) |
|---|---:|---:|---:|
| hletrd BFP4 | 20,991 | 0,04970 | 89,90 |

La evaluacion cubre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano. El Q4_K_M de referencia se genero con llama.cpp v0.9.0 (`cd959bae`) sin importance matrix. Frente al Q4_K_M de HauhauCS, la KL de este modelo es 1,84 veces mayor. La verificacion de capacidad (answer check) esta pendiente sobre estos pesos. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint cuantizado ocupa 20,991 GB, por lo que se necesita al menos esa cantidad mas overhead de activaciones y cache KV; el repositorio completo pesa 69,3 GB.
- GPU recomendadas: no disponible para GPU; el destino principal es hardware Tenstorrent Tensix con tt-metal y ttnn.
- Cabe en consumer GPU: no confirmado; 21 GB supera la VRAM de la mayoria de GPUs de consumo, aunque podria caber en modelos con 24 GB o mas si el runtime lo permite, sin datos publicados.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="auto"`; empaquetado en Tensix mediante `ttnn.as_tensor` y los scripts `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd Qwen3.6-35B-A3B Uncensored Tensix (este) | 34,66B totales, 3B activos | no disponible | BFP4 + bf16 parcial | Apache 2.0 | Hugging Face, solo texto |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | no disponible | no disponible | GGUF (Q8_K_P y otros) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.6-35B-A3B | ~35B totales, 3B activos | no disponible | bf16 y otras | Apache 2.0 | Hugging Face, modelo base |

La comparativa se limita a la familia de origen porque no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La diferencia clave de esta release es el formato BFP4 para Tensix y la ausencia de vision y MTP respecto al base.

## Limitaciones y advertencias

- Modelo sin censura: el fine-tune de HauhauCS elimina las negativas y la model card indica que no rechaza peticiones; es imprescindible anadir salvaguardas propias antes de cualquier despliegue.
- Solo texto: no incluye torre de vision, por lo que no puede procesar imagenes a pesar del tag `image-text-to-text` del repositorio.
- Sin capa MTP: no hay decodificacion especulativa nativa en este checkpoint.
- Fidelidad limitada: la KL media es 1,84 veces la del Q4_K_M de HauhauCS y la verificacion de capacidad esta pendiente, por lo que el impacto en tareas reales no esta cuantificado.
- Riesgo de alucinacion: inherente al modelo base y no evaluado en esta release.
- Idiomas: no se declaran idiomas soportados; la evaluacion solo cubre ingles y coreano.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del fine-tune sin censura.
- Dependencia de hardware: el formato BFP4 esta pensado para Tensix; su uso en GPU requiere dequantizacion o conversion previa.
- Sin datos de contexto maximo ni de rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Modelo fuente (fine-tune sin censura): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix/blob/main/LICENSE
