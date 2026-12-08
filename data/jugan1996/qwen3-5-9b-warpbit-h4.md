# Jugan1996/Qwen3.5-9B-WarpBit-H4

## Resumen

Qwen3.5-9B-WarpBit-H4 es un checkpoint cuantizado del modelo Qwen/Qwen3.5-9B, publicado por el usuario Jugan1996 y basado en la herramienta de cuantizacion WarpBit de Lishu-Technologies. Se trata de una cuantizacion GPTQ de 4,125 bits por peso (INT4 simetrico con escalas FP16 de grupo 128) aplicada en el dominio ortogonal de Walsh-Hadamard, que comprime el 100% de las proyecciones lineales y las capas de vocabulario (embed_tokens y lm_head), a diferencia de los checkpoints AWQ/GPTQ convencionales que dejan estas capas en FP16/BF16.

El modelo hereda la arquitectura y capacidades del Qwen3.5-9B original, un transformer de aproximadamente 9.000 millones de parametros con atencion lineal hibrida, pero su interes principal es el de eficiencia de despliegue: reduce la huella de pesos en VRAM un 39,0% (de 7,53 GiB a 4,59 GiB) frente a AWQ-Marlin oficial de vLLM, y permite ejecutar contextos de 16K tokens en una unica GPU de consumo RTX 3060 de 12 GB donde AWQ-Marlin agota la memoria. El autor reporta un incremento de throughput del 55,5% a B=1 y del 43,1% a B=4 en la misma GPU.

Es relevante ahora porque demuestra que la cuantizacion de extremo a extremo (incluyendo vocabulario) con kernels CUDA especializados puede habilitar despliegues de modelos de 9B en hardware consumer con ventanas de contexto y concurrencia notablemente mayores, manteniendo una precision de generacion practicamente identica al original segun la metrica de acierto Top-1 en ficcion reportada (44,43% frente a 44,12% de GGUF Q4_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal hibrida (heredada de Qwen3.5-9B); cuantizacion WarpBit H4-G128-GPTQ |
| Parametros totales | Aproximadamente 9.000 millones (modelo base Qwen3.5-9B); no se detalla el recuento exacto en la informacion disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 16K tokens verificado en RTX 3060 12 GB (91.168 tokens de capacidad de KV cache a 16K); el maximo nativo del modelo base no se detalla |
| Tipos de cuantizacion | 4,125 bits por peso (INT4 simetrico + escala FP16 de grupo 128 en dominio Walsh-Hadamard de bloque 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint WarpBit autocontenido para vLLM (no safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura transformer con proyecciones de atencion lineal hibridas, segun se deduce de la mencion a "hybrid linear-attention projections" en la model card. Sobre ese modelo, WarpBit aplica una cuantizacion GPTQ secuencial en el dominio de Hadamard: cada bloque de 128 pesos se transforma mediante una transformada rapida de Walsh-Hadamard (FWHT-128) ortogonal antes de la cuantizacion INT4 simetrica con escalas FP16 de grupo 128. La calibracion se realiza con un subconjunto de entrenamiento disjunto de WikiText-2-raw-v1 de 96 secuencias de 1.024 tokens (98.304 tokens en total), aplicando GPTQ con Hessiano secuencial a las 32 capas del decoder y a lm_head.

La innovacion tecnica reside en los kernels CUDA: un FWHT-128 con Warp-Shuffle y cero memoria compartida (3,40 microsegundos a B=8 y K=4096), una implementacion de decodificacion sin tablas de busqueda mediante la instruccion PTX `lop3.b32` en registros, y multiplicacion matricial con Tensor Cores `mma.f16` que alcanza 314,3 GB/s de pico en RTX 3060. No se especifica en la informacion disponible si el modelo base fue sometido a RLHF, DPO u otras etapas de alineamiento, ni el volumen o composicion de su dataset de preentrenamiento.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.5-9B.
- Generacion de codigo y matematicas (capacidad esperada del modelo base; no se detalla en la model card del checkpoint).
- Soporte de tool calling y function calling a traves del servidor compatible con la API de OpenAI de vLLM (`warpbit serve`).
- Despliegue como agente multi-paso mediante la API compatible con OpenAI, con contexto extendido a 16K tokens verificado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.
- Vision o audio: no disponibles (el flag `--language-model-only` sugiere que el checkpoint se limita al componente de lenguaje).

## Casos de uso

- Atencion al cliente automatizada en hardware de consumo: con 75.589 tokens de capacidad de KV cache a 4K de contexto en una RTX 3060, el modelo puede mantener conversaciones multi-turno concurrentes (hasta 18,45 veces la ventana base) sin agotar VRAM, lo que permite servir varios usuarios simultaneos en una sola GPU.
- Generacion de codigo en pipelines de CI/CD: al exponerse mediante API compatible con OpenAI, puede integrarse en herramientas de revision automatica, generacion de tests o documentacion, con throughput de 241 tok/s a B=4 suficiente para tareas por lotes.
- Asistentes de documentacion tecnica con contexto largo: la capacidad de 16K tokens (91.168 tokens de KV cache) permite procesar manuales extensos, contratos o bases de codigo completas sin truncamiento, algo inviable con AWQ-Marlin en la misma GPU.
- Prototipado e investigacion en estaciones de trabajo con GPU consumer: desarrolladores con RTX 3060, 4060 Ti o 4090 pueden evaluar un modelo de 9B cuantizado con precision cercana al original (44,43% Top-1 en ficcion frente a 44,12% de GGUF Q4_K_M) sin invertir en GPUs de datacenter.
- Despliegue en el borde o entornos con restricciones de memoria: la huella de 4,59 GiB de pesos deja margen en GPUs de 12 GB para el KV cache y otros procesos, habilitando inferencia local en portatiles con GPU dedicada o servidores de gama baja.
- Generacion creativa y escritura asistida: la metrica de acierto Top-1 en ficcion reportada por el autor sugiere que la cuantizacion preserva la calidad de generacion narrativa, adecuada para herramientas de redaccion o generacion de contenido.
- Fine-tuning ligero o evaluacion de tecnicas de cuantizacion: investigadores pueden usar el checkpoint como referencia para comparar WarpBit frente a AWQ, GPTQ y GGUF en terminos de precision, latencia y consumo de memoria.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones de eficiencia y una metrica de precision de generacion, verificadas en una unica RTX 3060 de 12 GB con vLLM 0.34.0. No se reportan resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K).

| Metrica | WarpBit-H4 | AWQ-Marlin oficial | GGUF Q4_K_M |
|---|---|---|---|
| Huella de pesos en GPU | 4,59 GiB (4,62 GB en disco) | 7,53 GiB | 5,78 GB |
| Capacidad KV cache a 4K | 75.589 tokens (18,45x) | 18.711 tokens (4,36x) | no disponible |
| Capacidad KV cache a 16K | 91.168 tokens (5,50x) | OOM (maximo 11.520) | no disponible |
| Throughput 1K / B=1 | 71,19 tok/s (14,4 ms) | 45,78 tok/s (22,1 ms) | no disponible |
| Throughput 1K / B=4 | 241,30 tok/s (17,5 ms) | 168,62 tok/s (23,8 ms) | no disponible |
| Throughput 1K / B=8 | 416,88 tok/s (pico 461,3) | 342,34 tok/s (27,0 ms) | no disponible |
| Precision Top-1 en ficcion | 44,43% | no disponible | 44,12% |

## Requisitos de hardware

- VRAM estimada para inferencia: 4,59 GiB de pesos; con KV cache a 4K y concurrencia moderada, el consumo total se mantiene por debajo de los 12 GB en una RTX 3060. A 16K de contexto cabe en 12 GB segun el autor.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor), RTX 4090, L20, L40S, A100 y H100 (mencionadas para ajuste de kernels). Arquitecturas soportadas: `sm_80`, `sm_86`, `sm_89`, `sm_90`.
- Cabe en GPU consumer: si, en RTX 3060 12 GB y superiores con al menos 12 GB de VRAM; el autor no confirma modelos con menos VRAM.
- Opciones de despliegue: vLLM >= 0.30 con WarpBit instalado (`warpbit serve`), que expone una API compatible con OpenAI. No es compatible con llama.cpp, Ollama ni TGI, ya que requiere los kernels CUDA propios.
- Requisitos de software: Linux o WSL2, CUDA Toolkit con `nvcc`, PyTorch >= 2.3.
- Latencia y throughput: 14,4 ms por token a B=1 y 71,19 tok/s; 17,5 ms y 241,30 tok/s a B=4; 27,0 ms y 342,34 tok/s a B=8 en RTX 3060. El kernel FWHT-128 tarda 3,40 microsegundos a B=8 y K=4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-WarpBit-H4 | ~9B | 16K verificado | 4,125 bits (WarpBit H4-G128) | Apache 2.0 | Hugging Face, requiere WarpBit |
| Qwen3.5-9B AWQ-Marlin | ~9B | 16K (OOM en 12 GB) | 4 bits AWQ | Apache 2.0 | vLLM estandar |
| Qwen3.5-9B GGUF Q4_K_M | ~9B | no disponible | 4 bits GGUF | Apache 2.0 | llama.cpp, Ollama |
| Qwen3.5-9B (FP16/BF16) | ~9B | no disponible | 16 bits | Apache 2.0 | Hugging Face, vLLM |

No se dispone de datos de benchmarks academicos para comparar el rendimiento cognitivo frente a estos modelos; la unica comparacion publicada es la precision Top-1 en ficcion (44,43% frente a 44,12% de GGUF Q4_K_M) y las metricas de eficiencia ya presentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredarse del modelo base Qwen3.5-9B, es previsible que arrastre los sesgos de su dataset de preentrenamiento, pero no se aportan datos concretos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto.
- Limitaciones de contexto o idioma: el contexto maximo verificado es de 16K tokens en RTX 3060; el maximo nativo del modelo base no se especifica. Los idiomas soportados no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue requiere compilar los kernels CUDA de WarpBit, cuyo repositorio puede tener condiciones adicionales para uso empresarial (la model card menciona WarpBit Vault como producto de pago para pesos cifrados).
- Dependencia de hardware y software: solo funciona en GPUs NVIDIA con arquitectura `sm_80` o superior, Linux o WSL2, CUDA Toolkit y vLLM >= 0.30. No es compatible con llama.cpp, Ollama, TGI ni GPUs AMD o Apple Silicon.
- Dependencia de una unica verificacion: todas las metricas proceden de una sola GPU (RTX 3060 12 GB) y una sola version de vLLM (0.34.0); no hay validacion independiente ni en otras GPUs.
- Madurez del formato: WarpBit es una herramienta reciente con 0 descargas y 0 likes en el momento de la publicacion; el ecosistema de herramientas y la comunidad son limitados.
- El flag `--language-model-only` sugiere que el checkpoint no incluye capacidades multimodales aunque el modelo base pudiera tenerlas; conviene verificar antes de usarlo en tareas de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/Qwen3.5-9B-WarpBit-H4
- Repositorio de WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
