# IteraCompute/Qwen3.5-4B-3D-Coder-MXFP4

## Resumen

Qwen3.5-4B-3D-Coder-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo multimodal ccore/Qwen3.5-4B-3D-Coder, un VLM (vision-language model) especializado en generacion de codigo Three.js y escenas 3D, a su vez fine-tuned sobre Qwen/Qwen3.5-4B. El artefacto lo publica IteraCompute, un tercero que no desarrolla el modelo base sino que produce versiones cuantizadas de pesos abiertos para reducir requisitos de memoria. El modelo resuelve el problema de desplegar un VLM de 4B con contexto de 256K en GPUs de consumo: comprime los pesos de 8,46 GiB en FP16 a 3,58 GiB en MXFP4, una reduccion del 57,7%.

La relevancia de esta ficha es doble. Por un lado, el modelo base esta orientado a una tarea muy concreta (codigo 3D con Three.js) que normalmente exige modelos mucho mayores. Por otro, la cuantizacion MXFP4 con `compressed-tensors` es un formato emergente del ecosistema OCP que permite ejecutar el modelo en NVIDIA Blackwell de forma nativa, en Ampere/Ada/Hopper mediante Marlin W4A16 y en AMD ROCm, dentro de una unica GPU de 6-8 GB.

Conviene senalar que este repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y que la model card incluye afirmaciones de marketing ("world's first", "viral") que no estan respaldadas por benchmarks publicados. La ficha refleja los datos declarados por el autor y marca explicitamente lo que no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas con combinacion de DeltaNet (Gated DeltaNet) y atencion completa, mas un encoder visual de 24 bloques (`model.visual.*`) |
| Parametros totales | No disponible de forma verificada. El nombre del modelo indica 4B; la model card no desglosa el recuento |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K segun la model card del upstream; el ejemplo de despliegue con vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, grupo de 32, exponente compartido E8M0 en uint8 mediante busqueda MSE de 3 candidatos); 200 matrices lineales del decoder cuantizadas; 1,81 GiB de pesos sensibles mantenidos en FP16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (heredada del upstream) |
| Formato de pesos | safetensors con `compressed-tensors`; 1 shard, 3,58 GiB (3,84 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida que alterna capas Gated DeltaNet (una forma de atencion lineal con estado recurrente) con capas de atencion completa, lo que permite sostener ventanas de contexto largas (256K declarados) con un coste de memoria subcuadratico en las capas DeltaNet. Sobre esa base, ccore/Qwen3.5-4B-3D-Coder anade un encoder visual de 24 bloques y un merger para procesar imagenes junto con texto, y realiza un fine-tuning especifico para generacion de codigo Three.js y escenas 3D. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica de este repositorio concreto es la cuantizacion. IteraCompute aplica MXFP4 solo a 200 matrices lineales del decoder (1,76 GiB empaquetados), dejando en FP16 nativo (1,81 GiB) el encoder visual completo, las puertas de estado y convolucion de las 24 capas Gated DeltaNet, los embeddings compartidos de 248K, las QK-norms y las LayerNorms. El autor declara un SQNR medio de reconstruccion de pesos de 18,977 dB (minimo 18,64 dB, RMSE equivalente del 11,25%) medido sobre 923 tensores de salida frente a la revision `4b9f05f3` del upstream, verificado con sumas SHA256 y sin valores NaN/Inf. Esta verificacion es una auditoria de integridad de pesos, no una evaluacion de calidad de tarea.

## Capacidades

- Generacion de codigo Three.js y JavaScript para escenas 3D, tarea principal del fine-tuning.
- Procesamiento multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, con encoder visual de 24 bloques.
- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Razonamiento multi-paso y uso de herramientas: no hay confirmacion explicita en la model card; el tag `endpoints_compatible` sugiere compatibilidad con APIs tipo OpenAI, pero no se documenta tool calling.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan modos especiales como thinking mode, audio o video.

## Casos de uso

- Generacion de escenas Three.js en un IDE o editor web: el modelo recibe una descripcion textual (o una captura de referencia) y devuelve codigo Three.js; su fine-tuning especifico en 3D es la razon para elegirlo frente a un modelo generalista del mismo tamano.
- Prototipado de visualizaciones 3D en portatiles con GPU de 6-8 GB: al ocupar 3,58 GiB en MXFP4, cabe en GPUs de consumo donde la version FP16 de 8,46 GiB no entraria, lo que permite iterar localmente sin servidor.
- Asistente de refactorizacion de codigo 3D existente: con 256K de contexto declarados puede ingerir ficheros grandes de escena y proponer cambios, siempre que el despliegue configure `max-model-len` en consecuencia.
- Generacion de codigo a partir de imagenes de referencia: el pipeline image-text-to-text permite pasar una captura de una escena y pedir una reconstruccion aproximada en Three.js.
- Despliegue en infraestructura AMD ROCm: es una de las pocas cuantizaciones MXFP4 con soporte declarado para ROCm, util en clústeres con aceleradores AMD.
- Servicio de inferencia con vLLM en produccion ligera: el repositorio incluye un comando `vllm serve` listo para usar con `--dtype bfloat16` y `--gpu-memory-utilization 0.90`, adecuado para endpoints de baja concurrencia.
- Evaluacion comparativa de cuantizacion: el artefacto sirve para medir el impacto de MXFP4 frente a FP16 en una tarea concreta (codigo 3D), dado que el autor publica el SQNR pero no benchmarks de tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` del repositorio declara una entrada con la lista `results` vacia. El unico dato numerico de rendimiento es el SQNR de reconstruccion de pesos (18,977 dB medio, 18,64 dB minimo), que mide fidelidad de pesos y no calidad de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 3,58 GiB en disco; el autor indica que cabe en una GPU de 6-8 GB, margen que cubre pesos, cache KV y overhead de runtime con contexto moderado. Con 256K de contexto la cache KV crece de forma significativa y puede exceder ese margen.
- GPU recomendadas: NVIDIA Blackwell (SM100+) con soporte nativo MXFP4; Ampere, Ada y Hopper mediante Marlin W4A16; AMD con ROCm.
- GPU de consumo: si, el objetivo declarado es una RTX de 6-8 GB o equivalente AMD. No se especifican modelos concretos.
- Opciones de despliegue: vLLM (>=0.8.5) con `compressed-tensors` y `transformers>=4.51.0`; el autor no menciona llama.cpp, Ollama ni TGI, y el formato `compressed-tensors` no es directamente compatible con llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/Qwen3.5-4B-3D-Coder-MXFP4 | 4B (segun nombre) | 256K declarados | MXFP4, 3,58 GiB | Apache 2.0 | Cuantizacion de tercero; 0 descargas |
| ccore/Qwen3.5-4B-3D-Coder | 4B (segun nombre) | 256K declarados | FP16, 8,46 GiB | Apache 2.0 | Upstream; el autor declara 613K+ descargas/mes |
| Qwen/Qwen3.5-4B | 4B (segun nombre) | No disponible | FP16 | Apache 2.0 | Modelo base generalista, sin fine-tuning 3D |
| IteraCompute/Qwen3.5-4B-3D-Coder-NVFP4 | 4B (segun nombre) | 256K declarados | NVFP4 | Apache 2.0 | Variante NVFP4 del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes porque no hay benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado principalmente en ingles y chino, el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion: no cuantificado; el SQNR de 18,977 dB indica una reconstruccion de pesos con RMSE del 11,25%, lo que puede degradar la precision en tareas sensibles respecto al FP16.
- Limitaciones de contexto e idioma: solo ingles y chino; el contexto de 256K es una cifra del upstream y el ejemplo de despliegue limita a 32.768 tokens, por lo que el contexto efectivo depende de la configuracion y de la VRAM disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del fine-tuning de ccore, ya que la licencia se hereda.
- Caveats de produccion: el repositorio tiene 0 descargas y 0 likes y fue creado el 25 de diciembre de 2026, sin historial de uso; las afirmaciones de la model card ("world's first", "viral", "613K+ DL/mo") son declaraciones del autor no verificadas en esta ficha. El soporte de MXFP4 depende de versiones recientes de vLLM y `compressed-tensors`, y en GPUs no Blackwell se usa Marlin W4A16, con rendimiento distinto al nativo.
- La model card incluye enlaces promocionales a la API y al producto de escritorio de IteraCompute; no son requisitos tecnicos del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Qwen3.5-4B-3D-Coder-MXFP4
- Modelo upstream (fine-tuning 3D): https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante NVFP4: https://huggingface.co/IteraCompute/Qwen3.5-4B-3D-Coder-NVFP4
- Coleccion de cuantizaciones FP4/FP8 del autor: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/41_colab_qwen3_5_4b_3d_coder_nvfp4_mxfp4.ipynb
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma del autor: https://iteracompute.com/models/
- Producto de escritorio del autor: https://iteracompute.com/harness/
