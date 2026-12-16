# doth4580/Qwen3.6-35B-A3B-VeloQ1-3.35bpw

## Resumen

`doth4580/Qwen3.6-35B-A3B-VeloQ1-3.35bpw` es un empaquetado de cuantizacion hibrida de tercera generacion del modelo multimodal `Qwen/Qwen3.6-35B-A3B`, publicado por el usuario doth4580. Se trata de una cuantizacion de variable rate con calibracion de Hessian, orientada a reducir el peso del modelo de 35 mil millones de parametros totales y 3 mil millones activos hasta 16,59 GiB en disco (3,35 bits por peso en las capas MoE enrutadas), manteniendo la calidad mediante tecnicas de asignacion de bits consciente del enrutamiento (`RTAQ`), atenuacion secuencial de deriva (`CMPQ`) y calibracion conjunta de gate/up/down (`JointQ`).

El modelo base es un transformer hibrido con arquitectura MoE (256 expertos, top-8) que combina 30 capas de Gated DeltaNet (atencion lineal) con 10 capas de atencion completa, incorpora un ViT de vision de 27 capas y una cabeza de prediccion multi-token (MTP.0) para decodificacion especulativa. Su contexto entrenado alcanza los 262.144 tokens. La relevancia de este pack radica en que comprime el modelo completo a 17,81 GB, lo que permite ejecutarlo en hardware de un solo nodo como NVIDIA DGX Spark (GB10) con escalado TP=1 a 8, y con decodificacion especulativa nativa activada por defecto.

La cuantizacion emplea dos formatos: `Asym-TFQ5` con trellis de bitshift L=16 para los 31.488 matrices MoE enrutadas (13,04 GiB) y `CHALICE-NVFP4` para las 318 matrices densas de atencion, GDN y expertos compartidos (3,53 GiB), mientras que embeddings, LM head, routers, normas y el ViT de vision permanecen en BF16 exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 30 capas GDN (linear attention) + 10 capas de atencion completa, ViT de 27 capas y MTP.0 nativo |
| Parametros totales | 35B (2.210.350.960 segun metadatos del Hub para el pack cuantizado) |
| Parametros activos | 3B (MoE top-8 sobre 256 expertos) |
| Longitud de contexto | 262.144 tokens (entrenado) |
| Tipos de cuantizacion | Asym-TFQ5 (trellis L=16, variable rate 3,32-3,51 bpw) para MoE enrutado; CHALICE-NVFP4 para matrices densas; BF16 para embeddings, LM head, routers, normas y ViT |
| Idiomas soportados | en, zh, fr, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards nonmoe) + 41 ficheros `.tffp5` (formato trellis propio) + `pw_v5_tables.bin` + tokenizer y manifiestos |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.6-35B-A3B` es un transformer hibrido que alterna capas de Gated DeltaNet (atencion lineal con estado recurrente, segun los tags `gdn` y `linear-attention`) con capas de atencion completa (10 de 40), lo que reduce el coste computacional en contextos largos hasta 262K tokens. La componente MoE utiliza 256 expertos con activacion top-8 y proyecciones SwiGLU, con 3B parametros activos sobre 35B totales. Se incluye un ViT de 27 capas para entrada de imagen y una cabeza MTP.0 (multi-token prediction) que permite decodificacion especulativa nativa sin modelo draft externo.

El pack de cuantizacion aplica `RTAQ` (routing-aware bitrate allocation, tau=0.8) para asignar presupuesto de bits segun la frecuencia de activacion de cada experto, `CMPQ` (sequential drift attenuation, lambda=0.05) para atenuar la deriva acumulada entre capas, `JointQ` para calibrar conjuntamente gate/up/down con informacion de Hessian, y `GHA` (learned Hadamard sign-permutation) absorbida sin coste en inferencia. Las capas frontera (L00-L03, L38, L39 y MTP.0) reciben 3,5078 bpw frente a 3,320 bpw en el interior (L04-L37). El resultado medido es un SNR medio ponderado por Hessian de 23,64 dB en MoE y 30,37 dB en las matrices densas, con una tasa de aceptacion JointQ del 99,97% y cero fallbacks QDA.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): acepta imagenes junto con texto.
- Capacidades de codigo, matematicas y razonamiento multi-paso.
- Soporte de tool calling / function calling (inferido del pipeline conversacional y el modelo base; no detallado explicitamente en la model card).
- Capacidades de agente y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning_effort: 0` aparece en los benchmarks).
- Multilingue: ingles, chino, frances y codigo.
- Vision: ViT de 27 capas en BF16 exacto, sin cuantizar.
- Decodificacion especulativa nativa mediante MTP.0 (d=4 en los benchmarks), sin necesidad de modelo draft separado.
- Contexto largo de hasta 262.144 tokens gracias a la mezcla de atencion lineal y atencion completa.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 262K tokens, lo que permite mantener historiales largos o documentos de referencia extensos sin truncar, y el pipeline image-text-to-text admite capturas o documentos escaneados.
- Generacion de codigo en produccion: los tags `code` y la licencia Apache 2.0 permiten integrarlo en pipelines de CI/CD; el soporte de tool calling y el razonamiento multi-paso facilitan tareas de refactorizacion, generacion de tests y revision automatica.
- Analisis de documentos con imagenes: la combinacion de ViT de 27 capas y contexto de 262K tokens permite procesar facturas, informes escaneados o diagramas tecnicos junto con texto extenso, un caso de uso directamente alineado con el pipeline `image-text-to-text`.
- Despliegue en hardware de borde o nodo unico: el pack de 17,81 GB cabe en una NVIDIA DGX Spark (GB10) con TP=1 y alcanza 116-180 tok/s en decodificacion segun carga, lo que lo hace adecuado para asistentes locales con requisitos de privacidad.
- Investigacion sobre cuantizacion de MoE: el pack incluye telemetria completa por capa (`quant_manifest.json`, SNR por capa, aceptacion JointQ, L2 relativo) que sirve como referencia reproducible para estudiar el impacto de la cuantizacion trellis en modelos MoE de 35B.
- Traduccion y generacion de prosa multilingue: con soporte para en, zh y fr y velocidades medidas de 112-132 tok/s en prosa, es viable para generacion de contenido en esos idiomas.
- Resumen de documentos largos: la carga "Long Summary" alcanza 179,8 tok/s en c=1 con TTFT de 199 ms, lo que lo hace adecuado para resumen de documentos extensos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona unicamente metricas de fidelidad de cuantizacion y throughput medido en NVIDIA DGX Spark (GB10).

Metricas de fidelidad de cuantizacion:

| Metrica | Resultado |
|---|---|
| Bitrate medio MoE enrutado | 3,3520 bpw (3,320 interior; 3,508 frontera) |
| SNR medio ponderado por Hessian (MoE) | 23,64 dB (rango 22,61-29,05 dB) |
| SNR medio ponderado por pesos (MoE) | 18,44 dB (minimo global 12,73 dB) |
| Aceptacion JointQ | 99,97% (minimo 99,61%) |
| SNR CHALICE-NVFP4 (318 matrices) | 30,37 dB H_SNR / 19,98 dB W_SNR |
| L2 relativo de salida (denso) | 0,0337 medio, 0,0625 maximo (guardia 0,070, 0 fallbacks) |
| Tamano total del pack | 16,59 GiB (17,81 GB) |

Throughput medido en DGX Spark GB10 (TP=1, MTP.0 d=4, reasoning_effort 0):

| Carga | Concurrencia | Temp | Decode agregado (tok/s) | TTFT |
|---|---|---|---|---|
| Prosa francesa | c=1 | T=0.0 / 0.7 | 132,2 / 129,3 | 48,5 / 24,5 ms |
| Prosa inglesa | c=1 | T=0.0 / 0.7 | 116,5 / 112,9 | 43,8 / 25,2 ms |
| Resumen largo | c=1 | T=0.0 / 0.7 | 179,8 / 172,7 | 199,1 / 28,5 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 16,59 GiB (17,81 GB) en disco; con overhead de KV cache y activaciones para 262K de contexto, se recomienda al menos 24 GB de VRAM para contexto corto y 48-64 GB para contexto largo.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a) es el hardware de referencia medido, con escalado TP=1/2/3/4/6/8. Los tags mencionan `blackwell`, `gb10`, `nvfp4` y `bf16`, lo que sugiere soporte optimizado para arquitecturas Blackwell con NVFP4.
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas (RTX 4090, RTX 5090) para contexto moderado; el formato trellis propio puede requerir kernels especificos no disponibles en todos los backends.
- Opciones de despliegue: el modelo usa `library_name: custom` y formatos propios (`.tffp5`, `pw_v5_tables.bin`), por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin adaptacion. El autor referencia `veloGB10` como runtime medido.
- Latencia y throughput: 112-180 tok/s en decodificacion c=1 en DGX Spark GB10, con TTFT de 24-199 ms segun carga y temperatura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B total / 3B activos | 262.144 | apache-2.0 | safetensors BF16 | Modelo original sin cuantizar; mayor huella de memoria |
| doth4580/Qwen3.6-35B-A3B-VeloQ1-3.35bpw | 35B total / 3B activos | 262.144 | apache-2.0 | safetensors + `.tffp5` (custom) | Pack cuantizado a 3,35 bpw, 16,59 GiB; requiere runtime propio |
| Alternativas cuantizadas GGUF/AWQ del mismo base | 35B total / 3B activos | 262.144 | apache-2.0 | GGUF / AWQ | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del pack frente al modelo base ni frente a otras cuantizaciones, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- El pack utiliza un formato de pesos propio (`.tffp5`, `pw_v5_tables.bin`) y `library_name: custom`, por lo que no es directamente ejecutable con los backends estandar (vLLM, llama.cpp, Ollama, TGI) sin adaptacion o kernels especificos.
- Las metricas de fidelidad (SNR, L2 relativo) son indicadores de reconstruccion de pesos, no de calidad de tareas downstream; no hay benchmarks de MMLU, HumanEval o GSM8K que confirmen el impacto real de la cuantizacion a 3,35 bpw.
- El modelo base es un modelo en desarrollo (Qwen3.6) con fecha de creacion 2026-12-16; la informacion disponible puede estar incompleta o sujeta a cambios.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 35B, no cuantificado en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; el modelo base puede heredar sesgos de sus datos de entrenamiento (no detallados).
- Cobertura de idiomas limitada a en, zh, fr y code; el espanol no figura entre los idiomas declarados, lo que puede degradar la calidad en castellano.
- El uso comercial esta permitido por la licencia Apache 2.0, pero la cuantizacion no ha sido validada por el autor del modelo base.
- El despliegue en hardware distinto de NVIDIA DGX Spark (GB10) no esta medido en la informacion proporcionada; el escalado TP=1 a 8 solo se ha verificado en esa plataforma.
- El contexto de 262.144 tokens es el entrenado; no se especifica si el pack cuantizado mantiene esa longitud efectiva en la practica.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Qwen3.6-35B-A3B-VeloQ1-3.35bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia: https://huggingface.co/doth4580/Qwen3.6-35B-A3B-VeloQ1-3.35bpw/blob/main/LICENSE
