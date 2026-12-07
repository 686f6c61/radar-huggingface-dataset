# Grawnch/ERNIE-5.5-Flash-Preview-WV-v6.4-2.89bpw-SM120

## Resumen

ERNIE-5.5-Flash-Preview-WV-v6.4-2.89bpw-SM120 es una cuantizacion de precision mixta (aproximadamente 2,89 bits por peso efectivos) del modelo base baidu/ERNIE-5.5-Flash-Preview-BF16, publicada por el usuario Grawnch en Hugging Face. El modelo base es un transformer MoE de gran escala desarrollado por Baidu, con 280 mil millones de parametros totales y 14 mil millones activos por token, disenado para generacion de texto y tareas de razonamiento. Esta version cuantizada reduce el peso en VRAM hasta unos 92,58 GiB, lo que permite ejecutarlo de forma 100% residente en una unica GPU Blackwell de 96 GB (RTX PRO 6000), algo inviable con los pesos BF16 originales.

La relevancia de esta ficha radica en que demuestra una via practica para desplegar un MoE fronterizo de 280B en hardware profesional de una sola tarjeta, mediante un esquema de cuantizacion por capas en forma de U que asigna mas bits a las capas criticas (densa de entrada, prelude y finale) y menos a las capas intermedias HCA. El autor emplea tecnicas de cuantizacion vectorial (VQ-4096, 4-Coset VQ8, SWZ8_G32) combinadas con rotaciones FWHT y optimizacion tipo Knapsack para minimizar la perdida de calidad.

No obstante, la model card indica que el proceso se encuentra en fase de streaming (Phase 1 PTQ) y que las metricas finales de verificacion (KLD, PPL, Top-1%) se publicaran al completarse. Esto implica que, en el momento de redactar esta ficha, no hay resultados de benchmarks verificados disponibles para esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida HCA (37x) + MLA-DSA (6x), 4-stream mHC, activacion SiTU-GLU |
| Parametros totales | 280B (modelo base) |
| Parametros activos | 14B (modelo base, MoE con 512 expertos por capa) |
| Longitud de contexto | 128K (se menciona KV cache HCA de 128K) |
| Tipos de cuantizacion | Precision mixta ~2,891 bpw: SWZ8_G32 (8,5 bpw en L00), VQ-4096 (3,3125 bpw), 4-Coset VQ8 (2,25 bpw), combinaciones por capa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 101,1 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo base ERNIE-5.5-Flash-Preview-BF16 presenta una arquitectura MoE de 43 capas: una capa densa inicial (L00) seguida de 42 capas con 512 expertos y Multi-Router Latent MoE. La atencion es hibrida: 37 capas usan HCA (probablemente un mecanismo de atencion lineal o de bajo coste) y 6 capas usan MLA-DSA (Multi-head Latent Attention con DeepSeek Sparse Attention). Incorpora ademas un esquema de 4 streams mHC y activacion SiTU-GLU. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

Esta version cuantizada aplica un esquema de cuantizacion post-entrenamiento (PTQ) en forma de U: la capa densa L00 se mantiene a 8,5 bpw (SWZ8_G32), las capas prelude L01-L07 a 3,047 bpw, las capas intermedias HCA L08-L36 a 2,516 bpw, las capas MLA-DSA L14/L21/L28/L35 a 2,715 bpw y las capas finale L37-L42 a 2,781 bpw. El autor emplea tecnicas como Pure-Act-Snake, SplitMix32 RandSign, rotacion FWHT-2048, Cholesky batching, Mahalanobis MBCD, ratchet monotono, Knapsack de 80 swaps y SVD rank-8 en dominio rotado para w2. Los embeddings se mantienen en BF16 sin perdida en CPU (1,535 GiB). No se detalla si el modelo base fue sometido a RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en el modelo base (pipeline text-generation).
- Razonamiento y matemáticas: capacidades propias del modelo base ERNIE-5.5-Flash-Preview, aunque no verificadas en esta cuantizacion.
- Codigo: presumiblemente soportado por el modelo base, sin datos especificos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 280B en una unica GPU: esta cuantizacion permite ejecutar el modelo completo en una RTX PRO 6000 Blackwell de 96 GB, habilitando experimentacion con modelos fronterizos en entornos de una sola tarjeta.
- Investigacion en cuantizacion extrema: util para estudiar el impacto de precisiones sub-3-bit en MoEs de gran escala, comparando la calidad frente al BF16 original.
- Generacion de texto de alta calidad en produccion: el modelo base esta orientado a generacion de texto; esta version permite servirlo con menor huella de VRAM aunque con posibles perdidas de calidad no verificadas.
- Prototipado de asistentes conversacionales con contexto largo: la ventana de 128K y el KV cache HCA permiten conversaciones multi-turno extensas en una sola GPU.
- Evaluacion de pipelines de inferencia con transformers: al estar en formato safetensors y libreria transformers, se puede integrar en flujos existentes de Hugging Face.
- Benchmarking de tecnicas de cuantizacion (VQ, FWHT, Knapsack): el repositorio documenta un stack de optimizacion reutilizable por otros investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas finales de verificacion (KLD, PPL, Top-1% sobre All_Val_32768) se publicaran al completarse el proceso de co-destilacion global.

## Requisitos de hardware

- VRAM estimada: 92,58 GiB en GPU (100% residente) + 1,535 GiB en CPU pinned para embeddings BF16; total 94,12 GiB.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell (96 GB) o superior; requiere arquitectura SM120.
- Cabe en GPU consumer: no; se necesita una GPU profesional de 96 GB. No cabe en RTX 4090 (24 GB) ni en A100 (40/80 GB) por falta de memoria.
- Opciones de despliegue: transformers (libreria indicada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-WV-v6.4-2.89bpw (esta ficha) | 280B / 14B | 128K | Apache 2.0 | Hugging Face (Grawnch) |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | 280B / 14B | 128K | Apache 2.0 | Hugging Face (Baidu) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a ~2,89 bpw puede degradar la calidad respecto al BF16 original; las metricas de verificacion aun no estan publicadas.
- El proceso se encuentra en fase de streaming (Phase 1 PTQ); los pesos pueden no ser definitivos.
- Requiere hardware muy especifico (GPU Blackwell SM120 de 96 GB); no es desplegable en GPUs consumer.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y las condiciones de la cuantizacion.
- El autor no documenta resultados de evaluacion, por lo que su uso en produccion conlleva riesgo no cuantificado.
- La model card incluye terminologia tecnica muy especifica (WV-v6.4, g4_resident_289) sin explicacion externa; la reproducibilidad del esquema no esta garantizada.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Grawnch/ERNIE-5.5-Flash-Preview-WV-v6.4-2.89bpw-SM120
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
