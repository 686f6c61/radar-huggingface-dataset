# ddh0/Qwen4-35B-A3B-GGUF

## Resumen

ddh0/Qwen4-35B-A3B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Alibaba Qwen. El repositorio lo mantiene el usuario ddh0 y su funcion es ofrecer versiones optimizadas para inferencia local y despliegue en llama.cpp, incluyendo una cuantizacion mixta de 5,12 bits por peso (bpw) calibrada con una matriz de importancia (imatrix) propia.

El modelo base emplea una arquitectura MoE con 56.376.690.560 parametros totales (segun los safetensors del modelo original) y activa un subconjunto de expertos por token, lo que permite un equilibrio entre capacidad y coste computacional. El nombre comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parametros con unos 3 mil millones activos, aunque el recuento real de parametros totales reportado en safetensors es de 56,38 mil millones, una discrepancia que conviene tener en cuenta al planificar el despliegue.

La relevancia de este repositorio radica en que facilita el uso del modelo en hardware de consumo mediante cuantizaciones de 8 bits y de 5,12 bpw, e incluye la capa MTP (Multi-Token Prediction) en el fichero del modelo para habilitar decodificacion especulativa. Ademas, fusiona las proyecciones gate y up de los expertos en un solo tensor (`ffn_gate_up_exps`), lo que reduce ligeramente el coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0 y mixta de 5,12 bpw (iq4_nl en `per_layer_token_embd` y `ffn_gate_up_exps`, q6_k en `ffn_down_exps`, f32 en `ple_conv1d`, `beta_alpha` y `output_hc_`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos (MoE). Las cuantizaciones de este repositorio conservan la estructura del modelo original pero fusionan los tensores `ffn_up_exps` y `ffn_gate_exps` en un unico tensor `ffn_gate_up_exps`, lo que simplifica el grafo de computo y reduce ligeramente el overhead de inferencia. Ademas, se incluye la capa MTP (Multi-Token Prediction) en el fichero GGUF como `blk.40`, lo que permite usar decodificacion especulativa con un borrador integrado en el propio modelo.

La cuantizacion de 5,12 bpw se genero con `llama-quantize` usando una imatrix calibrada con el fichero `ddh0_imat_calibration_data_v2.txt`, aplicando tipos de tensor especificos por capa: `iq4_nl` para embeddings por capa y para las proyecciones gate+up de los expertos, `q6_k` para las proyecciones down de los expertos, y `f32` para `ple_conv1d`, `beta_alpha` y `output_hc_`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta multi-turno (inferido del caracter conversacional del modelo base).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integracion en servidores de inferencia.
- Decodificacion especulativa mediante la capa MTP incluida en el fichero (`blk.40`), que acelera la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo: las cuantizaciones Q8_0 y de 5,12 bpw permiten ejecutar el modelo en llama.cpp sobre hardware con suficiente memoria, reduciendo el peso respecto a BF16.
- Despliegue en servidores con llama.cpp: el formato GGUF y la compatibilidad con endpoints facilitan montar un servidor de inferencia compatible con la API de OpenAI para aplicaciones conversacionales.
- Generacion de texto conversacional en produccion: el modelo esta etiquetado como conversacional y puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta confirmada.
- Aceleracion de la generacion con decodificacion especulativa: la capa MTP incluida en el fichero permite usar un borrador interno para reducir la latencia por token en tareas de generacion larga.
- Experimentacion e investigacion: la cuantizacion mixta de 5,12 bpw con imatrix propia es util para estudiar el impacto de la calibracion por capas en la calidad del modelo.
- Fine-tuning o evaluacion comparativa: al disponer de BF16 y Q8_0 en el mismo repositorio, se puede comparar la degradacion de calidad entre precisiones en tareas concretas.
- Integracion en pipelines de CI/CD para pruebas de modelos: el formato GGUF y la disponibilidad de varias cuantizaciones permiten automatizar pruebas de regresion de calidad entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 419,6 GB en total, pero cada fichero individual pesa menos. La cuantizacion de 5,12 bpw sobre 56,38 mil millones de parametros requiere aproximadamente 36 GB de memoria; Q8_0 requiere en torno a 60 GB; BF16 requiere unos 113 GB.
- GPU recomendadas: para BF16, multiples A100/H100 de 80 GB o un nodo con memoria agregada; para Q8_0, una H100 de 80 GB o dos A100 de 40 GB; para 5,12 bpw, una A100 de 40 GB o una RTX 6000 Ada de 48 GB.
- Cabe en GPU de consumo: la cuantizacion de 5,12 bpw puede caber en una RTX 4090 de 24 GB solo con offloading parcial a RAM; no cabe integra en ninguna GPU de consumo actual con 24 GB o menos.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF (llama-server, Ollama, entre otros). vLLM y TGI no son opciones directas para GGUF sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ddh0/Qwen4-35B-A3B-GGUF | 56,38 mil millones (segun safetensors) | no disponible | no disponible | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 56,38 mil millones | no disponible | no disponible | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables confirmados en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; antes de un uso comercial es imprescindible consultar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El recuento real de parametros totales (56,38 mil millones) no coincide con la nomenclatura "35B" del nombre, lo que puede llevar a subestimar los requisitos de memoria.
- La cuantizacion de 5,12 bpw introduce perdida de calidad respecto a BF16; conviene validar el rendimiento en la tarea concreta antes de usarla en produccion.
- La longitud de contexto no esta confirmada en la informacion disponible, lo que impide garantizar conversaciones de contexto largo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del modelo base.
- El uso de decodificacion especulativa con la capa MTP requiere compatibilidad del runtime con dicha capa; no todos los clientes GGUF la soportan.
- El repositorio tiene 0 likes y un autor no oficial (ddh0), por lo que conviene verificar la integridad de los ficheros frente al modelo base original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ddh0/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de correccion del draft acceptance: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Datos de calibracion de la imatrix: https://huggingface.co/ddh0/imatrices/raw/main/ddh0_imat_calibration_data_v2.txt
