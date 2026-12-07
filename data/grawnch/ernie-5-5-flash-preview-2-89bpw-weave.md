# Grawnch/ERNIE-5.5-Flash-Preview-2.89bpw-Weave

## Resumen

ERNIE-5.5-Flash-Preview-2.89bpw-Weave es una cuantizacion de pesos de tipo post-training (PTQ) del modelo baidu/ERNIE-5.5-Flash-Preview-BF16, publicada por el usuario Grawnch bajo licencia Apache 2.0. El modelo base es un transformer MoE de gran escala con 280.000 millones de parametros totales y 14.000 millones activos, distribuidos en 43 capas: una capa densa inicial y 42 capas de tipo Multi-Router Latent MoE con 512 expertos cada una. La atencion combina 37 capas HCA con 6 capas MLA-DSA, e incorpora un esquema de cuatro flujos mHC y activacion SiTU-GLU.

El objetivo de esta publicacion es reducir el espacio en memoria del modelo original en BF16 hasta 92,58 GiB de VRAM residente en GPU, mas 1,535 GiB de embed_tokens en BF16 fijados en CPU, para un total de 94,12 GiB y una media efectiva de 2,891 bits por peso. Con ello el modelo cabe integramente en una unica GPU Blackwell RTX PRO 6000 de 96 GB (arquitectura sm120), dejando mas de 3 GiB de margen para la cache KV HCA de 128K.

Es relevante porque demuestra que un MoE de 280.000 millones de parametros puede desplegarse en hardware de una sola tarjeta profesional mediante una estrategia de cuantizacion por capas en forma de U, sin expertos por debajo de 2 bits y con verificacion KLD/PPL/Top-1% pendiente de publicacion. La model card indica que las metricas finales verificadas se publicaran al completarse el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: L00 densa + L01..L42 Multi-Router Latent MoE (512 expertos), 37 capas HCA + 6 capas MLA-DSA, mHC de 4 flujos, activacion SiTU-GLU |
| Parametros totales | 280.000 millones (modelo base) |
| Parametros activos | 14.000 millones |
| Longitud de contexto | 128K (cache KV HCA de 128K, inferior a 1 GiB) |
| Tipos de cuantizacion | WV-v6.4 (g4_resident_289): SWZ8_G32 (8,5 bpw) en capa densa; mezcla VQ-4096 (3,3125 bpw) y 4-Coset VQ8 (2,25 bpw) en expertos; media efectiva 2,891 bpw; embed_tokens en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio transformers, 101,1 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 43 capas: una capa densa inicial (L00) seguida de 42 capas Multi-Router Latent MoE con 512 expertos cada una. La atencion es hibrida, con 37 capas HCA y 6 capas MLA-DSA (probablemente en las posiciones L14, L21, L28 y L35, segun el esquema de cuantizacion). Incorpora un mecanismo mHC de cuatro flujos y activacion SiTU-GLU. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion es la cuantizacion WV-v6.4, que aplica un schedule de bits en forma de U por capas: la capa densa se mantiene a 8,5 bpw, las capas prelude (L01..L07) a 3,047 bpw, las capas MLA-DSA intermedias a 2,715 bpw, las capas HCA centrales a 2,516 bpw y las capas finale (L37..L42) a 2,781 bpw. Ningun experto baja de 2 bits. El stack de optimizacion incluye rotaciones FWHT-2048 con RandSign SplitMix32, proyeccion latente fc1 fusionada sin latencia, doble Gram RMT MP-DG, Cholesky por lotes de [w1; w3], homotopia espectral WhH, Mahalanobis exacto sin sincronizacion (MBCD), ratchet monotono posterior, knapsack de 80 swaps ponderado por 1/U_inv y pesos fc2, SVD Rank-8 en dominio rotado para w2 y cuantizacion SWZ8_G32 cerrada para atencion, shared, densa y lm_head, con FP32 exacto en mHC, multi-routers, RMSNorms, VHA y multimax. La model card indica que se encuentra en fase de co-destilacion global E2E de las 43 capas (Arm B3 v3-STE) y verificacion ciega KLD/PPL/Top-1% sobre All_Val_32768.

## Capacidades

- Generacion de texto autoregresiva en el pipeline text-generation.
- Razonamiento y respuesta multi-turno con contexto de hasta 128K tokens, gracias a la cache KV HCA.
- Procesamiento eficiente tipo MoE: solo se activan 14.000 millones de parametros de los 280.000 millones totales por token.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la libreria transformers.

## Casos de uso

- Despliegue en una unica GPU Blackwell RTX PRO 6000 de 96 GB: al ocupar 92,58 GiB en VRAM mas 1,535 GiB en CPU, permite servir el modelo sin paralelismo de tensor, simplificando la infraestructura.
- Generacion de texto de contexto largo: con 128K tokens de ventana y una cache KV HCA inferior a 1 GiB, es adecuado para resumir documentos extensos, analizar contratos o procesar bases de codigo completas en una sola pasada.
- Servicio de chat multi-turno: la arquitectura MoE con 14B parametros activos reduce el coste computacional por token frente a un modelo denso de 280B, lo que lo hace viable para atencion al cliente o asistentes conversacionales con latencia contenida.
- Investigacion en cuantizacion extrema: el schedule en U y el stack WV-v6.4 sirven como referencia para estudiar el impacto de 2,5-3 bpw en capas MoE con 512 expertos.
- Evaluacion comparativa de tecnicas PTQ: util para medir KLD, PPL y Top-1% frente al modelo BF16 original en tareas de generacion abierta.
- Prototipado de pipelines de razonamiento sobre hardware sm120: permite validar flujos de inferencia en transformers antes de migrar a motores optimizados.
- Fine-tuning ligero o evaluacion de adaptadores: al estar en formato transformers y safetensors, puede cargarse con las herramientas habituales del ecosistema Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas verificadas de KLD, PPL y Top-1% sobre All_Val_32768 se publicaran al completarse la fase de co-destilacion y verificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 92,58 GiB en GPU (100% residente) mas 1,535 GiB de embed_tokens en BF16 fijados en CPU; total 94,12 GiB.
- GPU recomendada: una unica NVIDIA Blackwell RTX PRO 6000 de 96 GB (sm120), con mas de 3 GiB de margen para la cache KV HCA de 128K.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en configuraciones multi-GPU convencionales sin sharding adicional; el tag sm120 sugiere dependencia de la arquitectura Blackwell.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-2.89bpw-Weave | 280B / 14B | 128K | 2,891 bpw efectivos (WV-v6.4) | apache-2.0 | Hugging Face, transformers |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | 280B / 14B | 128K | BF16 | no disponible | Hugging Face |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de otros autores en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,891 bpw efectivos puede degradar la calidad frente al modelo BF16 original; las metricas de verificacion (KLD, PPL, Top-1%) aun no se han publicado.
- El modelo esta disenado para GPUs sm120 (Blackwell); su uso en arquitecturas anteriores no esta garantizado.
- Los pesos estan en un formato de cuantizacion propietario (WV-v6.4) que requiere el stack de inferencia adecuado; la compatibilidad con motores estandar no esta confirmada.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se han documentado evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue equilibrado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base baidu/ERNIE-5.5-Flash-Preview-BF16, cuya licencia no se detalla en la informacion disponible.
- La model card describe un estado "Streaming Phase 1" con verificacion pendiente; los pesos podrian actualizarse y las metricas finales no estan confirmadas.
- El repositorio tiene 101,1 GB, lo que exige espacio en disco y ancho de banda considerables para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/ERNIE-5.5-Flash-Preview-2.89bpw-Weave
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
