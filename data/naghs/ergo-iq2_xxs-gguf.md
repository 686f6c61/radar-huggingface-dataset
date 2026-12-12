# naghs/Ergo-IQ2_XXS-GGUF

## Resumen

Ergo IQ2_XXS es una cuantizacion GGUF del modelo Amazon-FMR/Ergo, un transformer de tipo mezcla de expertos (MoE) desarrollado por Amazon con aproximadamente 1,1 billones de parametros totales. Esta version concreta la publica el usuario naghs en Hugging Face y esta pensada para su ejecucion en llama.cpp, empleando una matriz de importancia (imatrix) para minimizar la perdida de calidad al comprimir los pesos a una media de 2,20 bits por peso. El objetivo es hacer viable la inferencia de un modelo de escala frontera en hardware con unos 284 GiB de VRAM, algo imposible con los pesos en BF16 o MXFP4 originales.

La relevancia de esta ficha radica en que demuestra una ruta de cuantizacion agresiva pero controlada: todos los expertos enrutados se mantienen en IQ2_XXS y ningun tensor baja a 1 bit, mientras que atencion, expertos compartidos, capa densa, embeddings y cabeza de salida se conservan en Q8_0 y los routers y normalizaciones en F32. El resultado es un unico conjunto de ficheros de 304,5 GB dividido en partes de menos de 50 GB, con un contexto que puede alcanzar los 128K tokens con un coste de cache KV relativamente bajo gracias a su mezcla de capas de atencion completa y de ventana deslizante.

No se dispone de informacion sobre los idiomas soportados ni de resultados de benchmarks publicados por el autor mas alla de una prueba de humo con perplejidad. La licencia es la Amazon Ergo Open Weights License, que impone condiciones adicionales y una politica de uso aceptable, por lo que su uso comercial requiere revisar los terminos adjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (63 capas MoE, 16 capas de atencion completa y 48 de ventana deslizante de 512 tokens) |
| Parametros totales | 1.105.550.933.760 (~1,1 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K tokens (segun el autor, ~8 GiB de cache KV a 16 bits) |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados), Q8_0 (atencion, expertos compartidos, capa densa, embeddings, cabeza de salida), F32 (routers, normas, escalas); media de 2,20 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Amazon Ergo Open Weights License (con politica de uso aceptable) |
| Formato de pesos | GGUF (dividido en partes de menos de 50 GB) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer de mezcla de expertos con 63 capas MoE y un total de 1,1 billones de parametros. La arquitectura combina 16 capas de atencion completa con 48 capas de atencion de ventana deslizante de 512 tokens, lo que reduce el coste de la cache KV: a 16 bits, las capas completas consumen 64 KiB por token (unos 8 GiB a 128K de contexto) y las de ventana deslizante anaden unos 96 MiB por secuencia. Los pesos originales de Amazon se distribuyen con los expertos enrutados en MXFP4 y el resto en BF16.

Esta cuantizacion se genero en dos pasos. Primero se convirtio la revision `6c3135eb` del modelo original con `convert_hf_to_gguf.py` de llama.cpp (commit `1f48d0c2`) en modo `--outtype bf16`, que reempaqueta los expertos MXFP4 bit a bit. Despues se aplico `llama-quantize` con `--allow-requantize` y la matriz de importancia `ergo-imatrix.gguf` de HumanjavaEnterprises (revision `3e60d498`), junto con un mapa de tipos de tensor derivado de `build/recipes/ergo-onecard-typemap.txt` (commit `4d06f2df`) en el que las 58 lineas de `ffn_up_exps` que apuntaban a IQ1_M se reasignaron a IQ2_XXS. Los tensores no listados en el mapa toman el tipo base Q8_0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables de un modelo de escala frontera, aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta relleno.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia de un modelo de escala frontera en un unico nodo con multiples GPU: con unos 284 GiB de VRAM mas RAM del sistema, esta cuantizacion permite ejecutar un modelo de 1,1 billones de parametros en configuraciones de 4 a 8 GPU de 80 GB, algo inviable con los pesos originales.
- Procesamiento de documentos largos: la ventana de hasta 128K tokens con una cache KV de unos 8 GiB a 16 bits permite analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Despliegue en llama.cpp para entornos controlados: el formato GGUF y la division en partes de menos de 50 GB facilitan la distribucion y carga progresiva de los ficheros en servidores con almacenamiento limitado.
- Experimentacion e investigacion: util para estudiar el impacto de la cuantizacion IQ2_XXS con imatrix en modelos MoE de gran escala, comparando perplejidad y calidad frente a los pesos completos.
- Generacion de texto conversacional en produccion interna: la etiqueta `conversational` y la compatibilidad con endpoints sugieren su uso en asistentes y chatbots, siempre que se valide la calidad tras la cuantizacion.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para medir la degradacion de un modelo MoE de 1,1 billones de parametros a 2,20 bits por peso frente a alternativas como IQ1_M o Q4.

## Benchmarks y rendimiento

El autor solo reporta una prueba de humo con `llama-perplexity` sobre 3 fragmentos de 512 tokens (el `README.md` y `docs/build.md` de llama.cpp), con un resultado de PPL 4,49 ± 0,45. El propio autor advierte que esta cifra solo demuestra que el modelo carga y predice texto coherente, no es una medida de calidad y no se ha comparado con la version de precision completa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Resultado | Contexto |
|---|---|---|
| Perplejidad (llama-perplexity) | 4,49 ± 0,45 | 3 fragmentos de 512 tokens, textos de llama.cpp |
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 284 GiB para los pesos, mas RAM del sistema adicional segun el autor.
- Cache KV: unos 8 GiB a 128K de contexto con precision de 16 bits para las 16 capas de atencion completa, mas unos 96 MiB por secuencia en las 48 capas de ventana deslizante.
- GPU recomendadas: configuraciones multi-GPU de clase A100 (80 GB) o H100 (80 GB); se necesitarian al menos 4 GPU de 80 GB solo para los pesos.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una o dos GPU de gama alta.
- Opciones de despliegue: llama.cpp (compilacion con soporte para Ergo; el autor uso y probo el commit `1f48d0c2`). No se documenta soporte para vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo IQ2_XXS (esta ficha) | ~1,1 billones | hasta 128K | GGUF (2,20 bits/peso) | Amazon Ergo Open Weights License | Hugging Face (naghs) |
| Amazon-FMR/Ergo (original) | ~1,1 billones | no disponible | safetensors (MXFP4/BF16) | Amazon Ergo Open Weights License | Hugging Face (Amazon-FMR) |
| Alternativas de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La unica evaluacion de calidad es una prueba de humo de perplejidad; no hay comparacion con la version de precision completa ni benchmarks estandar, por lo que la degradacion real de la cuantizacion IQ2_XXS es desconocida.
- La cuantizacion a 2,20 bits por peso puede afectar a tareas sensibles como razonamiento complejo, matematicas o generacion de codigo; se recomienda validacion propia antes de usarla en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado en esta ficha.
- Idiomas soportados: no disponible, lo que impide garantizar un rendimiento adecuado en castellano u otros idiomas.
- La licencia Amazon Ergo Open Weights License incluye una politica de uso aceptable y condiciones adicionales; es obligatorio revisar `LICENSE.md` antes de cualquier uso comercial.
- Requiere una compilacion de llama.cpp que soporte Ergo; versiones mas antiguas o sin ese soporte no cargaran el modelo.
- El consumo de recursos (unos 284 GiB de VRAM mas RAM del sistema) limita su uso a infraestructura de gran escala.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/naghs/Ergo-IQ2_XXS-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Matriz de importancia y GGUF upstream: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Repositorio de recetas de cuantizacion: https://github.com/HumanjavaEnterprises/ergo-upstream
- Herramientas de conversion y cuantizacion: https://github.com/ggml-org/llama.cpp
