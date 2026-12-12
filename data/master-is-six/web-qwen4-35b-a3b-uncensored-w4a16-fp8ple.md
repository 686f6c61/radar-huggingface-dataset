# master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE es una cuantizacion de precision mixta del modelo multimodal Qwen4-35B-A3B, publicada por el usuario master-is-six en Hugging Face. Parte de una variante "uncensored" (abliterated) afinada por el mismo autor sobre el modelo base oficial de Qwen, y aplica un esquema de cuantizacion W4A16 (pesos INT4, activaciones de 16 bits) con tablas PLE (Engram) en FP8 E4M3, empaquetado con `compressed-tensors` para su despliegue en vLLM y SGLang. El objetivo es hacer viable un modelo MoE multimodal de gran tamano en hardware de consumo, concretamente una RTX 5090 de 32 GB o dos GPU de 24 GB en tensor parallel.

El modelo conserva la columna vertebral critica en BF16 (torre de vision, atencion, capas Linear-Attn/SSM, expertos compartidos, routers, hyper-connections, `embed_tokens`, `lm_head` y la espina no-experta del MTP), mientras que las proyecciones de los expertos enrutados se cuantizan a INT4. El repo ocupa 45,7 GB y declara 56.823.261.843 parametros totales en safetensors, aunque el nombre comercial del modelo indica 35B, lo que sugiere que la cifra real incluye tablas auxiliares o que el etiquetado del autor no coincide con el conteo del repositorio.

Es relevante ahora porque demuestra una tendencia practica: tomar modelos MoE multimodales de gran escala y comprimirlos con esquemas oficiales de `compressed-tensors` para que quepan en una sola GPU de consumo, manteniendo supuestamente una fidelidad de cuantizacion alta (coseno minimo de 0,995202 declarado por el autor). La licencia Apache-2.0 facilita su uso comercial, aunque la naturaleza "uncensored" del ajuste introduce consideraciones eticas y de seguridad que deben valorarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con atencion, capas Linear-Attn/SSM, hyper-connections y MTP; torre de vision |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4 (group_size=32, pack-quantized) + FP8 E4M3 en tablas PLE; columna vertebral en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 28 shards, 42,59 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Qwen con pipeline `image-text-to-text`, es decir, acepta imagenes y texto y genera texto. La variante aqui publicada incorpora capas denominadas Linear-Attn/SSM, hyper-connections y un modulo MTP (multi-token prediction), ademas de una torre de vision. El autor aplica un post-entrenamiento por dominios ("multi-stage domain post-training") sobre el modelo oficial y despues una cuantizacion de precision mixta: los expertos enrutados pasan a INT4 con busqueda de escalas BF16 optimizada por MSE, mientras que la torre de vision (333/333 modulos), atencion, SSM, expertos compartidos, routers, hyper-connections, embeddings, `lm_head` y la espina no-experta del MTP permanecen en BF16. Las tablas PLE/Engram se almacenan en FP8 E4M3 y pueden descargarse a disco o RAM.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor declara una auditoria de cuantizacion con coseno minimo por capa de 0,995202, RMSE relativo maximo de 0,09784 y cero NaN/Inf en 31.488 proyecciones de expertos cuantizadas. Tambien menciona un "dual-mode" de comportamiento (modo censurado y no censurado) y tecnicas de decodificacion especulativa mediante MTP, aunque sin cifras de rendimiento asociadas.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto y produce respuestas textuales.
- Comprension de imagenes: la torre de vision se mantiene en BF16, lo que preserva la calidad de la representacion visual.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- Soporte declarado de tool calling y function calling por herencia del modelo base Qwen4, aunque no se documenta explicitamente en la ficha.
- Modo dual "uncensored": el autor indica un comportamiento dual (censurado y no censurado) que puede seleccionarse, sin detallar el mecanismo.
- Decodificacion especulativa mediante MTP (multi-token prediction) para acelerar la generacion.
- Compatibilidad con vLLM y SGLang como motores de inferencia de produccion.

## Casos de uso

- Despliegue en una sola RTX 5090: el modelo cabe en 32 GB con descarga de la tabla PLE a NVMe, lo que permite servir un MoE multimodal de gran escala en una estacion de trabajo de consumo.
- Servidores de inferencia de alta concurrencia con vLLM o SGLang: el esquema W4A16 reduce el peso de los expertos y libera VRAM para el cache KV, mejorando el throughput en cargas multi-usuario.
- Procesamiento de documentos con imagenes: al aceptar image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios en pipelines de digitalizacion.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de W4A16 + FP8 PLE en modelos MoE multimodales, con artefactos de auditoria incluidos.
- Prototipado de asistentes sin filtros editoriales: el ajuste "uncensored" permite explorar respuestas en dominios creativos o de investigacion donde los filtros estandar resultan restrictivos, siempre bajo responsabilidad del usuario.
- Evaluacion comparativa de formatos: el autor publica una linea de ocho formatos (GGUF, MLX, NVFP4, FP8, BF16), lo que facilita comparar precision y latencia en distintos hardwares.
- Fine-tuning posterior: la version BF16 de 105,9 GB sirve como fuente para ajustes adicionales, mientras que esta version cuantizada se reserva para inferencia.

## Benchmarks y rendimiento

El autor declara en la model card una auditoria de 3.196 + 1.559 muestras con un resultado agregado del 89,27 %, que segun el propio autor supera al modelo stock en +0,35 pp, con "DNA 93,72 % / 89,67 %" y "0,000/1k AI slop". No se especifica que benchmarks estandar (MMLU, HumanEval, GSM8K) componen esa cifra ni se aportan resultados por tarea, por lo que no es posible presentar una tabla comparable con otros modelos. Los datos de fidelidad de cuantizacion (coseno minimo 0,995202, RMSE relativo maximo 0,09784) son los unicos verificables de forma objetiva en la informacion disponible.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 42,59 GiB totales, de los cuales aproximadamente 22 GiB son pesos activos y unos 20,5 GiB corresponden a la tabla FP8 Engram/PLE, descargable a NVMe o RAM.
- GPU recomendadas: 1x RTX 5090 (32 GB) o RTX PRO 6000 con offload de Engram; 2x RTX 3090 o 2x RTX 4090 (24 GB) en tensor parallel TP=2.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB y en configuraciones de 2x24 GB; en una sola GPU de 24 GB no cabe sin offload adicional.
- Opciones de despliegue: vLLM y SGLang (soporte nativo de `compressed-tensors`); el autor ofrece formatos alternativos GGUF para llama.cpp, LM Studio y Ollama, MLX para Apple Silicon y NVFP4 para Blackwell.
- Latencia y throughput: no disponibles; el autor menciona decodificacion especulativa por MTP pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE | 56,8B (safetensors) | no disponible | safetensors W4A16 + FP8 PLE | Apache-2.0 | Hugging Face |
| Web-Qwen4-35B-A3B-Uncensored-FP8 | no disponible | no disponible | FP8 block-128 | Apache-2.0 | Hugging Face (mismo autor) |
| Web-Qwen4-35B-A3B-Uncensored (BF16) | no disponible | no disponible | BF16 safetensors | Apache-2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros desarrolladores (por ejemplo, otros MoE multimodales de tamano similar) no esta disponible en la informacion proporcionada. Las alternativas listadas son variantes de cuantizacion del mismo modelo, utiles para elegir formato segun hardware.

## Limitaciones y advertencias

- El ajuste "uncensored" o abliterated elimina o reduce los filtros de seguridad del modelo base; puede generar contenido sensible sin las salvaguardas habituales.
- El autor declara neutralidad de herramienta y traslada al usuario toda la responsabilidad legal y etica del uso, lo que exige revision propia antes de desplegarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion INT4 de los expertos, que puede introducir degradacion sutil no capturada por las metricas agregadas.
- Idiomas soportados limitados a ingles y chino; el castellano no figura como idioma declarado, por lo que el rendimiento en espanol no esta garantizado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas con ventanas largas.
- La discrepancia entre el nombre comercial (35B) y el conteo de parametros en safetensors (56,8B) debe verificarse antes de dimensionar el hardware.
- El despliegue requiere vLLM o SGLang con soporte de `compressed-tensors` y, en GPUs de 32 GB, configuracion de offload de Engram a disco, lo que anade latencia y dependencia de almacenamiento NVMe.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza del ajuste puede incumplir politicas de plataformas o normativas sectoriales; conviene una revision legal especifica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 del autor: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Strata: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-Strata
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante FP8: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8
- Coleccion vLLM/SGLang: https://huggingface.co/collections/master-is-six/vllm-sglang-production-uncensored-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Coleccion GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
