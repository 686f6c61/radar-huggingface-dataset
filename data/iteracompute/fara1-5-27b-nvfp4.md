# IteraCompute/Fara1.5-27B-NVFP4

## Resumen

Fara1.5-27B-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits con escalas de bloque FP8) del modelo multimodal microsoft/Fara1.5-27B, un agente de uso de ordenador (computer-use / GUI agent) de 27B parametros con arquitectura hibrida y ventana de contexto de 262.144 tokens. La cuantizacion la ha realizado IteraCompute y se distribuye bajo licencia MIT en Hugging Face con el formato `compressed-tensors` W4A16, compatible con vLLM.

El modelo original combina un codificador de vision de 27 bloques (hidden 1152, patch size 16, salida 5120) con un decodificador hibrido de 64 capas: 48 capas Gated DeltaNet (recurrentes) y 16 capas de atencion completa, con hidden size 5120 e intermediate size 17408. Esta combinacion esta orientada a trayectorias largas de interaccion con interfaces graficas, donde el estado recurrente de DeltaNet ayuda a mantener coherencia entre pasos.

La relevancia de esta version es de despliegue: reduce el peso de 50,96 GiB en BF16 a 18,39 GiB (-63,9%), lo que permite ejecutar el modelo en una unica GPU de 24 GB (RTX 4090 o L4) o de 32 GB (RTX 5090 / Blackwell), manteniendo en BF16 nativo el codificador de vision, las puertas de estado de DeltaNet, los embeddings de 248K tokens y `lm_head`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`): codificador de vision de 27 bloques + decodificador hibrido de 64 capas (48 Gated DeltaNet + 16 atencion completa) |
| Parametros totales | 27B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens maximos (configuracion recomendada en vLLM: 32.768) |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`, `nvfp4-pack-quantized`): E2M1 de dos niveles, grupo 16, escala de bloque FP8 E4M3 + escala global FP32; 400 matrices lineales del decodificador cuantizadas; vision tower, puertas DeltaNet, embeddings y `lm_head` en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (5 shards, 19,74 GB; 18,39 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal hibrido. El decodificador alterna 48 capas Gated DeltaNet, un mecanismo recurrente con estado lineal, con 16 capas de atencion completa, lo que reduce el coste de atencion en secuencias largas manteniendo capacidad de recuperacion exacta en las capas de atencion. El codificador de vision procesa imagenes de alta resolucion con patch size 16, hidden 1152 y proyeccion a 5120, pensado para localizar elementos de interfaz, iconos pequenos y coordenadas de cursor con precision.

La cuantizacion NVFP4 se aplica solo a las 400 matrices lineales del decodificador (12,74 GiB empaquetados). Se preservan en BF16 5,64 GiB de tensores criticos: todo `model.visual.*`, las puertas `A_log`, `dt_bias`, `conv1d`, `in_proj_a` e `in_proj_b` de las 48 capas DeltaNet, los embeddings de 248K tokens, `lm_head`, QK-norms y LayerNorms. La reconstruccion de pesos medida tiene un SQNR medio de 20,461 dB (minimo 20,43 dB, RMSE equivalente del 9,48%) sobre 1.984 tensores de salida frente a `microsoft/Fara1.5-27B@299c8406`, verificado con auditoria SHA256 y sin NaN/Inf.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (`image-text-to-text`).
- Computer-use y GUI agents: prediccion de acciones de raton y teclado, localizacion de elementos de interfaz y coordenadas sobre capturas de pantalla.
- Razonamiento multi-paso sobre trayectorias largas de interaccion con la interfaz, apoyado en el estado recurrente de DeltaNet y en la ventana de 262.144 tokens.
- Soporte de conversaciones multi-turno con historial extenso.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de navegador web: el modelo recibe capturas de pantalla y emite acciones (clic, escritura, scroll) para completar tareas como rellenar formularios o extraer datos, aprovechando el codificador de vision en BF16 para localizar botones e iconos pequenos.
- Agentes de escritorio (RPA): control de aplicaciones nativas mediante capturas de pantalla, con trayectorias de decenas de pasos que se benefician del estado recurrente de DeltaNet para no acumular deriva.
- Testing automatizado de interfaces: generacion de secuencias de interaccion para validar flujos de usuario en pipelines de QA, ejecutandose en una sola GPU de 24 GB.
- Asistente de soporte con capturas: interpretacion de pantallas enviadas por el usuario y respuesta con instrucciones paso a paso, en ingles o chino.
- Extraccion de informacion de interfaces: lectura de tablas, formularios y paneles en imagenes para convertirlos en datos estructurados.
- Despliegue en edge o estaciones de trabajo: al ocupar 18,39 GiB, cabe en RTX 4090, L4 o RTX 5090, lo que permite ejecutar el agente en local sin depender de APIs externas.
- Investigacion en agentes GUI: reproduccion de experimentos con vLLM en configuraciones de una GPU, con kernels Marlin en Ampere, Ada, Hopper y Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una entrada vacia (`results: []`). El unico dato de rendimiento publicado es el SQNR de reconstruccion de pesos de la cuantizacion: 20,461 dB de media (minimo 20,43 dB, RMSE equivalente 9,48%).

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en 18,39 GiB; con KV cache y overhead de runtime, el autor indica como objetivo minimo una GPU de 24 GB (RTX 4090 / L4) o 32 GB (RTX 5090 / Blackwell). En BF16 el modelo base requiere 50,96 GiB y una GPU de 80 GB (H100 / A100).
- GPU recomendadas: RTX 4090 (24 GB), L4 (24 GB), RTX 5090 (32 GB); en el modelo base, H100 o A100 de 80 GB.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090 con kernels Marlin para NVFP4.
- Opciones de despliegue: vLLM >= 0.8.5 con `compressed-tensors` (comando `vllm serve` con `--dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.92`); Transformers >= 4.51.0 con `AutoModelForImageTextToText`. No se documenta soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Fara1.5-27B-NVFP4 | 27B | 262.144 | NVFP4 W4A16, 18,39 GiB | MIT | Hugging Face (0 descargas, 0 likes) |
| microsoft/Fara1.5-27B | 27B | 262.144 | BF16, 50,96 GiB | MIT | Hugging Face |
| IteraCompute/Fara1.5-27B-MXFP4 | 27B | 262.144 | MXFP4 (OCP) | MIT | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes ni con otros agentes GUI de la misma categoria.

## Limitaciones y advertencias

- Solo se soportan ingles y chino; no hay soporte documentado de espanol.
- El SQNR de cuantizacion de 20,46 dB implica un error de reconstruccion de pesos del orden del 9,5% en RMSE, que puede degradar tareas de precision fina como la localizacion de coordenadas; no se han publicado evaluaciones de tareas GUI tras la cuantizacion.
- Riesgo de alucinacion en la prediccion de acciones y elementos de interfaz no documentado; en agentes GUI, un error de coordenadas puede provocar acciones incorrectas en el sistema.
- La cuantizacion NVFP4 requiere kernels especificos (Marlin en Ampere/Ada/Hopper, Blackwell nativo); no se documenta compatibilidad con llama.cpp, Ollama u otros runtimes fuera de vLLM y Transformers.
- El recuento de parametros no esta verificado y la model card no incluye benchmarks ni datos de entrenamiento del modelo base.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base microsoft/Fara1.5-27B para uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Fara1.5-27B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Fara1.5-27B
- Version MXFP4: https://huggingface.co/IteraCompute/Fara1.5-27B-MXFP4
- Coleccion NVFP4/MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/37_colab_fara1_5_27b_nvfp4_mxfp4.ipynb
