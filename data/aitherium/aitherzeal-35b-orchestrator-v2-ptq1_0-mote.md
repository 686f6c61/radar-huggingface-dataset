# Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE es un modelo de lenguaje multimodal de tipo Mixture-of-Ternary-Experts (MoTE) desarrollado por Aitherium, obtenido a partir de Qwen/Qwen4-35B-A3B (Apache-2.0) mediante destilacion secuencial a nivel de secuencia (SFT) y entrenamiento con cuantizacion consciente (QAT) con destilacion de profesor congelado y KL simetrica. Emplea rotacion Walsh-Hadamard por bloques de 512 y cuantizacion ternaria de 1,75 bits por peso (bpw) en los expertos enrutados, con exportacion al tipo GGUF 143 (TYPE_PTQ1_0).

El artefacto principal ocupa 8,81 GiB en GPU (21,93 GiB totales en GGUF, con 13,11 GiB de embeddings por capa en Q5_0 en RAM del host) y esta disenado para despliegue en estaciones de trabajo con una unica GPU consumer de gama alta (RTX 5090). Incluye vision nativa mediante proyector ViT de 27 capas, decodificacion especulativa con cabezas MTP (Multi-Token Prediction) y soporte de contexto de hasta 1 millon de tokens. Su relevancia actual radica en que combina un modelo MoE de 35B con cuantizacion ternaria agresiva, vision y contexto extremo en un unico paquete GGUF ejecutable en local, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE) basada en Qwen/Qwen4-35B-A3B, con rotacion Walsh-Hadamard por bloques de 512 y cuantizacion ternaria PTQ1_0 (GGUF tipo 143) |
| Parametros totales | 39.401.452.672 (~35B activos segun nomenclatura A3B; metadatos del Hub: 39,4B) |
| Parametros activos | 3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 1.016.167 tokens (1M+), verificado en 24/24 pruebas de 36K a 1M+ |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bpw en expertos enrutados), Q5_0 para embeddings por capa (PLE), Q8_0 y F16 para el proyector de vision (mmproj) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE de aproximadamente 39,4 mil millones de parametros totales con unos 3B activos por token. Sobre esa base, Aitherium aplica un proceso en dos etapas: primero una destilacion secuencial a nivel de secuencia mediante SFT, y despues un entrenamiento con cuantizacion consciente (QAT) con profesor congelado y divergencia KL simetrica, anadiendo dropout estocastico de router con probabilidad p = 0,08. La exportacion final usa cuantizacion ternaria PTQ1_0 (tipo GGUF 143) con rotacion Walsh-Hadamard por bloques de 512, lo que reduce los expertos enrutados a 1,75 bits por peso.

El paquete incluye varios componentes adicionales: cabezas de decodificacion especulativa MTP de una capa (blk.40 v2 de 236,08 MiB y v1 de 252,58 MiB) que alcanzan entre 2,8 y 4,3 tokens por paso con paridad greedy sin diferencias; un proyector de vision nativo de 27 capas ViT con fusion espacial 2x2 (mmproj en Q8_0 de 580,7 MiB o F16 de 855,9 MiB); y una variante podada de 128 expertos (AitherZeal-35B-v2-128E) de 5,49 GiB en GPU para portatiles de 12 GB. El modelo tambien soporta LoRAs intercambiables en caliente de 25 a 36 MiB.

## Capacidades

- Generacion de texto y razonamiento en ingles con modo conversacional.
- Generacion de codigo y edicion de codigo/JSON con soporte de tool calling y function calling (5/5 en pruebas de tool-calling estilo OpenAI, con tool_reach=0,9333 y workflow=0,9333 en AitherBench).
- Razonamiento agente multi-paso y orquestacion de flujos de trabajo (routing_model=0,9333).
- Vision nativa: entrada image-text-to-text con proyector ViT de 27 capas, OCR de planos de ingenieria y lectura de indicadores (4/4, 100% en pruebas de OCR de planos e indicadores).
- Contexto largo de hasta 1M+ tokens con 24/24 pruebas superadas entre 36K y 1.016.167 tokens.
- Decodificacion especulativa mediante cabezas MTP (hasta 168-179 tok/s en tareas de codigo y edicion JSON/code en RTX 5090).
- Soporte de LoRAs intercambiables en caliente (25-36 MiB).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Orquestacion de agentes de codigo en local: el modelo puede actuar como orchestrator en pipelines agente con tool calling y routing de subtareas, gracias a su ventana de 1M tokens y a la paridad greedy de las cabezas MTP que aceleran la generacion sin perdida de calidad.
- Asistente de programacion en estacion de trabajo: con 8,81 GiB en GPU cabe en una RTX 5090 y ofrece 86,9-90,1 tok/s a batch=1, adecuado para autocompletado, refactorizacion y edicion de JSON/code con 168-179 tok/s en modo especulativo.
- Analisis de planos e imagenes tecnicas: el proyector ViT nativo permite OCR de planos de ingenieria e indicadores (4/4 en pruebas), util para extraccion de datos de documentacion tecnica escaneada.
- Procesamiento de documentos largos: con 1M+ tokens de contexto verificado, el modelo puede resumir, buscar y razonar sobre repositorios completos, contratos extensos o libros tecnicos en una sola pasada.
- Despliegue en portatiles de 12 GB: la variante podada de 128 expertos (5,49 GiB en GPU) permite ejecutar el modelo a 55-73 tok/s en un portatil consumer, para prototipado y tareas de asistencia offline.
- Atencion al cliente tecnica en ingles: el modelo mantiene conversaciones multi-turno con contexto largo y tool calling, integrable en backends compatibles con la API de OpenAI (endpoints_compatible).
- Generacion de codigo en CI/CD: el soporte de function calling y la paridad greedy de MTP permiten integrarlo en pipelines automatizados de revision de codigo y generacion de parches con resultados reproducibles.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AitherBench (345 tareas, 23 dimensiones) | 0,7377 +/- 0,0029 (345/345 evaluadas) | tool_reach=0,9333; workflow=0,9333; routing_model=0,9333; RTX 5090, coste 0,00 USD |
| AitherBench 65 items (k=16, Eq. 4) | 0,8735 | Comparado con 0,8894 de AitherZeal-35B-v2.1 |
| Contexto largo (36K a 1.016.167 tokens) | 24/24 (100%) | 86,9-90,1 tok/s a batch=1; TTFT en cache 116-218 ms; KV tq2 de 4,805 GiB |
| Decodificacion especulativa MTP-v1 | 168,17 tok/s (codigo nuevo); 179,33 tok/s (edicion JSON/code) | 18/18 paridad greedy hasta 16K de contexto |
| Decodificacion especulativa MTP-v2 (blk.40) | 2,8-4,3 tok/step | 0 diferencias greedy en RTX 5090 y DGX Spark |
| Vision (encode + decode) | 118,14-126,82 ms encode; 57,11-57,66 tok/s decode; 132,93 tok/s E2E | OCR de planos e indicadores 4/4 (100%) |
| Variante 128E podada | 66,7% (228/345) en AitherBench; 55-73 tok/s | Portatil de 12 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 8,81 GiB en GPU para el cuerpo principal (21,93 GiB totales en GGUF, con 13,11 GiB de PLE en Q5_0 en RAM del host); 4,805 GiB adicionales de KV en tq2 para contexto de 1M; 580,7 MiB (Q8_0) o 855,9 MiB (F16) para el proyector de vision; 236-253 MiB para las cabezas MTP.
- GPU recomendadas: RTX 5090 como plataforma de referencia (86,9-90,1 tok/s a batch=1, 132,93 tok/s E2E con vision); DGX Spark verificado con MTP-v2; la variante podada 128E cabe en portatiles de 12 GB (55-73 tok/s).
- Cabe en GPU consumer: si, en RTX 5090 y GPUs de gama alta con al menos 12 GB (variante 128E); el cuerpo principal requiere ~9 GB de VRAM mas el offload de PLE a RAM del host.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), endpoints compatibles con la API de OpenAI, Aither Model Forge (app.aitherium.com/forge/models); no se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: 86,9-90,1 tok/s a batch=1 en RTX 5090; TTFT en cache de 116-218 ms; 168,17-179,33 tok/s con MTP-v1; 55-73 tok/s en portatil de 12 GB con la variante 128E.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | ~39,4B totales, 3B activos | 1M+ | 0,7377 en AitherBench 345 tareas; 0,8735 en 65 items | Apache-2.0 | Hugging Face (13.609 descargas) |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | ~39,4B totales, 3B activos | 1M+ | 0,8894 en 65 items (k=16, Eq. 4); 128-145 tok/s en RTX 5090 | Apache-2.0 | Hugging Face (linea research/high-bench) |
| AitherZeal-35B-v2-128E-PTQ1_0-MoTE | 35B podado a 128 expertos | no disponible | 66,7% (228/345) en AitherBench; 55-73 tok/s | Apache-2.0 | Incluido en el mismo repo (5,49 GiB en GPU) |
| Qwen/Qwen4-35B-A3B (modelo base) | ~39,4B totales, 3B activos | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- La cuantizacion ternaria PTQ1_0 (1,75 bpw) puede degradar la precision en tareas fuera de las suites evaluadas (AitherBench), aunque el autor reporta paridad greedy con el modelo sin cuantizar en contexto de hasta 16K.
- Los benchmarks publicados son propietarios (AitherBench) y no incluyen MMLU, HumanEval ni GSM8K, lo que dificulta la comparacion externa.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo es conversacional y de proposito general.
- El despliegue completo requiere offload de 13,11 GiB de PLE a RAM del host, lo que exige una maquina con al menos 22 GiB de memoria total ademas de la VRAM.
- El contexto de 1M+ tokens consume 4,805 GiB de KV en tq2; en GPUs con menos VRAM habra que reducir la ventana o usar cuantizaciones de KV mas agresivas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado.
- El modelo es reciente (creado en diciembre de 2026) y cuenta con pocas valoraciones (5 likes), por lo que la validacion comunitaria es limitada.
- No se dispone de informacion sobre sesgos conocidos ni sobre restricciones adicionales de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante research: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Variante frontier 552B: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- AitherBits-4B-v3-Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- AitherBits-4B-v2-PTQ1_0: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Aither-AudioProj-v3-WhisperSmall: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Aither Model Forge: https://app.aitherium.com/forge/models
- Aither pool: https://aitherium.com/pool
- Repositorio aitherkvcache: https://github.com/Aitherium/aitherkvcache
- Paper referenciado en tags: arxiv:2504.11651
