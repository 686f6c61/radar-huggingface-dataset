# AntonDziuin/UDream-1.0-Base-RCO-1.58bit-GGUF

## Resumen

UDream-1.0-Base-RCO-1.58bit-GGUF es una cuantizacion ternaria extrema del modelo base UDream/UDream-1.0-Base, publicada por AntonDziuin. Se trata de una arquitectura hibrida MoE con atencion SWA (sliding window attention) y capas NoPE (sin codificacion posicional explicita), comprimida mediante una tecnica propietaria de cuantizacion consciente del entrenamiento (QAT) con destilacion KL y transformada de Hadamard por bloques. El resultado es un fichero GGUF de 1,47 GB que reduce el modelo original en BF16 (8,40 GB) en un factor de 5,71x.

La relevancia de esta ficha reside en que demuestra que es posible llevar un MoE de 4,20 mil millones de parametros totales (con unos 1,50 mil millones activos) a un alfabeto de pesos ternario {-1, 0, +1} manteniendo una fidelidad notable: la perplejidad en ucraniano retenido sube de 16,42 (BF16) a 17,76, con un KL de logits de 0,1927 y un 76,37% de coincidencia Top-1. El modelo esta especializado en ucraniano, aunque soporta tambien ingles, ruso, polaco, checo y bielorruso.

El punto critico para el desarrollador es que la arquitectura es personalizada y no funciona con las herramientas estandar del ecosistema (Ollama, LM Studio, vLLM, SGLang ni llama.cpp upstream). Requiere compilar una rama especifica del fork de llama.cpp del autor o usar un cargador PyTorch propio, lo que limita seriamente su adopcion en produccion pese a su interes tecnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion SWA y capas NoPE; cuantizacion ternaria RCO 1.58-bit con FWHT |
| Parametros totales | 4.142.817.088 (4,14B en GGUF; 4,20B en PyTorch) |
| Parametros activos | ~1,44B (GGUF); ~1,50B (BF16 original) |
| Longitud de contexto | Hasta 32K (con puente NoPE de contexto largo) |
| Tipos de cuantizacion | Ternaria 1.58-bit (Q2_0 FWHT en GGUF, 2,844 bpw); safetensors empaquetado a 2,897 bpw |
| Idiomas soportados | uk, en, ru, pl, cs, be |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (nativo llama.cpp) y safetensors empaquetado (model_rco_1.58bit.safetensors) |
| Tamano del fichero | 1.472.848.448 bytes (1,47 GB / 1.404,6 MiB) |
| Bits por peso efectivos | 2,844 bpw (GGUF); 2,897 bpw (PyTorch) |
| Grupo de cuantizacion | g=128 ternario; bloques Q2_0 de 64 pesos con escala FP16 |
| Biblioteca | llama.cpp (rama udream-rco-1.58bit) |

## Arquitectura y entrenamiento

El modelo base UDream-1.0-Base emplea una arquitectura hibrida que combina atencion de ventana deslizante (SWA) en 22 capas con 4 capas de atencion global sin codificacion posicional (NoPE) en las posiciones 5, 11, 17 y 23. Incluye un sistema MoE con 32 expertos enrutados por capa mas expertos compartidos, y un subsistema de condicionamiento hormonal 8D (hormones, film1, film2, h_router, h_logit_a, h_logit_b) que aporta 58,7 millones de parametros. En la exportacion a GGUF para inferencia base, este subsistema se pliega matematicamente en attn_norm, ffn_norm, ffn_gate_inp.bias y output.bias con un preset fijo (hormones.null).

La cuantizacion se realizo en dos etapas sobre una unica RTX 5080 de 16 GB. La etapa 1 aplico FWHT (transformada de Hadamard-Walsh normalizada de Sylvester) con block_size=128 sobre 232 tensores (3.967,81M parametros, el 94,44% del total) y los cuantizo a ternario {-1, 0, +1} por grupos de 128 con STE, usando destilacion KL y entropia cruzada al 50/50 desde un profesor BF16 congelado (T=1.024, corpus 70% UK FineWeb-2, 15% UK Wiki, 15% EN Wiki). La etapa 2 anadio 240 pasos mas de pulido WSD (total 17,7M tokens de QAT) con las 4 capas NoPE globales congeladas para evitar deriva en contexto corto. Los tensores protegidos por RCO (routers, RMSNorms, capas NoPE, embeddings atados) se mantienen en BF16/F16/F32.

## Capacidades

- Generacion de texto conversacional en ucraniano, ingles, ruso, polaco, checo y bielorruso.
- Razonamiento de contexto largo estable hasta 32K tokens, con degradacion controlada (delta de +0,095 a +0,130 nats entre el tramo 0K-4K y el 24K-32K).
- Recuperacion de informacion en contexto largo: 100% (48/48) en NIAH a 4K, 8K y 16K; 75% (24/32) a 32K.
- Capacidad multilingue limitada a las seis lenguas declaradas, con especial enfasis en ucraniano.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo thinking, vision ni audio.
- Inferencia en navegador via WebGPU (demo en vivo, ~102 tok/s en RTX 5080).

## Casos de uso

- Procesamiento de documentos largos en ucraniano: el modelo mantiene perplejidad estable hasta 32K tokens, lo que permite resumir o extraer informacion de articulos, informes o expedientes extensos sin truncar el contexto.
- Analisis de contratos y textos legales multilingues: con soporte para uk, ru, pl y cs, puede comparar clausulas entre versiones linguisticas de un mismo documento dentro de una sola ventana de contexto.
- Despliegue en hardware de gama media: con 1,47 GB de pesos, cabe en GPUs consumer con 4-8 GB de VRAM, lo que habilita inferencia local en portatiles o estaciones de trabajo modestas.
- Demo interactiva en navegador: la integracion WebGPU permite ofrecer un chatbot sin instalacion ni backend, util para prototipos y validacion de concepto.
- Investigacion en cuantizacion extrema: sirve como caso de estudio reproducible de QAT ternario con destilacion KL y FWHT sobre una arquitectura MoE hibrida.
- Generacion de texto asistida en lenguas minoritarias: al cubrir bielorruso y checo ademas de ucraniano, puede emplearse para tareas de redaccion o traduccion asistida en entornos con pocos recursos linguisticos.
- Fine-tuning ligero sobre la representacion empaquetada: el safetensors de 1,52 GB permite experimentar con adaptaciones sobre los pesos ternarios sin necesidad de los 8,40 GB del modelo BF16.

## Benchmarks y rendimiento

| Metrica | BF16 original | RCO 1.58-bit GGUF |
|---|---|---|
| Perplejidad UK held-out PPL@1K | 16,42 | 17,76 |
| KL de logits | 0 (referencia) | 0,1927 |
| Coincidencia Top-1 | 100% | 76,37% |
| Top-1 dentro del Top-5 BF16 | 100% | 96,63% |
| NIAH a 4K / 8K / 16K | no disponible | 100% (48/48) |
| NIAH a 32K | no disponible | 75,0% (24/32) |
| Decode (RTX 5080, 16 GB) | no disponible | 419,3 tok/s |
| Decode a 32K de profundidad | no disponible | 368,7 tok/s |
| Prefill (RTX 5080) | no disponible | 20.258 tok/s |
| WebGPU (RTX 5080) | no disponible | ~102 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para los pesos mas overhead de contexto; el fichero GGUF ocupa 1.404,6 MiB.
- Cabe holgadamente en GPUs consumer: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090 y RTX 5080 (medida de referencia del autor).
- GPU profesionales: A100 y H100 sobradas, aunque el modelo no aprovecha su ancho de banda por su tamano reducido.
- Opciones de despliegue: exclusivamente la rama udream-rco-1.58bit del fork antondziuin/llama.cpp, o el cargador PyTorch personalizado con model_rco_1.58bit.safetensors. Ollama, LM Studio, vLLM, SGLang y llama.cpp upstream NO son compatibles.
- Demo WebGPU en navegador Chrome/Edge sin instalacion, con pesos shardeados de 1.218 MiB.
- Throughput medido en RTX 5080: 419,3 tok/s en decode, 368,7 tok/s a 32K de profundidad y 20.258 tok/s en prefill.
- Latencia en otras GPU no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue estandar | Notas |
|---|---|---|---|---|---|
| UDream-1.0-Base-RCO-1.58bit | 4,14B totales / ~1,44B activos | 32K | Apache 2.0 | Solo fork propio de llama.cpp | Ternario 1,58-bit, enfoque ucraniano |
| UDream-1.0-Base (BF16) | 4,20B totales / ~1,50B activos | 32K | Apache 2.0 | Requiere loader propio | Modelo original sin cuantizar |
| BitNet b1.58 (referencia conceptual) | variable | variable | MIT (segun version) | llama.cpp con soporte parcial | Estandar de cuantizacion ternaria |
| Modelos MoE de ~4B (p. ej. Qwen3-4B) | ~4B | 32K-128K | Apache 2.0 | vLLM, llama.cpp, Ollama | No ternarios, ecosistema maduro |

La comparacion directa con alternativas comerciales o open source de proposito general no esta disponible en la informacion proporcionada, dado que UDream es un modelo especializado en ucraniano con arquitectura no estandar.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona con Ollama, LM Studio, vLLM, SGLang ni llama.cpp upstream. Los snippets de despliegue autogenerados por Hugging Face fallaran.
- Requiere compilar el fork antondziuin/llama.cpp (rama udream-rco-1.58bit) o usar un cargador PyTorch propio, lo que anade friccion operativa y riesgo de mantenimiento.
- Perdida de fidelidad respecto a BF16: KL de 0,1927 y solo 76,37% de coincidencia Top-1, lo que puede afectar a tareas sensibles a la precision del token exacto.
- Degradacion en contexto largo: la recuperacion NIAH cae al 75% a 32K frente al 100% hasta 16K.
- Cobertura linguistica limitada a seis idiomas; el rendimiento fuera de ellos no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de sesgo ni de robustez.
- El subsistema hormonal se pliega con un preset fijo (hormones.null) en la exportacion GGUF, por lo que las capacidades de condicionamiento del modelo base no estan disponibles en esta version.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de la comunidad.
- Aunque la licencia es Apache 2.0, la dependencia de un fork no auditado de llama.cpp debe evaluarse antes de un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntonDziuin/UDream-1.0-Base-RCO-1.58bit-GGUF
- Modelo base: https://huggingface.co/UDream/UDream-1.0-Base
- Fork de llama.cpp (rama udream-rco-1.58bit): https://github.com/antondziuin/llama.cpp/tree/udream-rco-1.58bit
- Demo WebGPU: https://huggingface.co/spaces/AntonDziuin/UDream-1.0-Base-WebGPU
