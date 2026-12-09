# ciruai/Qwen4-35B-A3B-CiruHaloUltra

## Resumen

Qwen4-35B-A3B-CiruHaloUltra es una cuantización GGUF optimizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario ciruai bajo licencia Apache 2.0. El paquete está diseñado específicamente para ejecutarse en hardware AMD Strix Halo (APU Ryzen AI Max+ 395 con GPU integrada Radeon 8060S y 128 GB de memoria unificada), utilizando el runtime hrx-loom 0.3.0 sobre ROCm. No se trata de un modelo nuevo, sino de una distribución de pesos cuantizados junto con kernels y configuraciones de despliegue afinados para maximizar el rendimiento en esa plataforma concreta.

La propuesta de valor es la fidelidad respecto al modelo BF16 original: la variante Ultra utiliza Q8_0 en expertos, pesos densos y embeddings PLE, alcanzando un 94,455 % de coincidencia en el token más probable frente al BF16 de referencia, con una divergencia KL media de 0,016871 y una perplejidad de 7,250937 (frente a 7,245450 del BF16 en WikiText-2). El paquete incluye además un borrador MTP-3 (Q8_0, 2,01 GB) y un proyector de visión BF16 (0,90 GB), lo que sugiere capacidades multimodales heredadas del modelo base.

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE (Mezcla de Expertos) de aproximadamente 55.518 millones de parámetros totales según los safetensors reportados, con contexto nativo declarado de 1M de tokens. La ficha del autor no detalla la composición del entrenamiento ni los datos de preentrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen4-35B-A3B; incluye atencion GDN, hiperconexiones y cabecera MTP |
| Parametros totales | 55.518.065.792 (55,5 mil millones, segun safetensors del repo) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | 1.048.576 tokens nativos (1M); preset `chat` configurado a 262.144 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (expertos, pesos densos, embeddings PLE e hiperconexiones); variante Fast102 usa H32+IQ4_NL con PLE Q8_0 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dentro de un paquete Loom con model.json, borrador MTP y proyector de vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. La distribucion CiruHaloUltra conserva la arquitectura original e incorpora en el runtime Loom kernels especificos: decodificacion MoE coalescente (`qwen4_moe_decode_coal`), decodificacion Q8 (`q8_decode_sk8`), hiperconexiones (`hyperconnection_s4`), commit fusionado de GDN (`gdn_commit_fused`), seleccion y atencion QSA (`qsa_select_decode`, `qsa_attention_decode`) y una cabecera MTP compacta para decodificacion especulativa de tres tokens. El prefill se gestiona con `prefill_capacity=16384` y prefill GDN troceado (`gdn_chunk_card`), con `--pool_backing=fixed` y 8 ranuras concurrentes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion destacable de esta distribucion es la ingenieria de cuantizacion y de kernels: la variante Ultra prioriza fidelidad al BF16 con Q8_0 en todos los componentes criticos, mientras que Fast102 reduce el tamano a 42,53 GB con cuantizacion H32+IQ4_NL y un microkernel WMMA de atencion para RDNA3. Ambas emplean decodificacion especulativa MTP-3.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (soporte multilingue no detallado en la informacion).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen4-35B-A3B.
- Capacidades de vision mediante el proyector BF16 incluido en el paquete (0,90 GB).
- Decodificacion especulativa con borrador MTP-3 para acelerar la generacion.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de contexto largo: hasta 262.144 tokens por peticion en el preset `chat`, con techo de salida de 65.536 tokens.
- Concurrencia de hasta 8 flujos simultaneos configurados.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Modo thinking o etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local de un LLM de gran contexto en una estacion de trabajo AMD Strix Halo: el paquete esta afinado para un Ryzen AI Max+ 395 con 128 GB de memoria unificada, permitiendo ejecutar un modelo de 55,5 mil millones de parametros en local sin GPU dedicada.
- Asistente conversacional de contexto largo: con 262.144 tokens por peticion y 65.536 de salida, es adecuado para analisis de documentos extensos, resumenes de repositorios de codigo o conversaciones multi-turno sobre corpus grandes.
- Servicio multiusuario ligero: las 8 ranuras concurrentes y un rendimiento agregado de 233,3 a 239,3 tok/s permiten atender a varios usuarios simultaneos desde una sola maquina.
- Procesamiento por lotes de documentos: el prefill de 3.666,8 tok/s a 32K tokens hace viable el analisis de entradas largas en pipelines de extraccion o clasificacion.
- Prototipado de aplicaciones con vision: el proyector BF16 incluido permite experimentar con tareas de imagen y texto sobre la misma pila de inferencia.
- Evaluacion e investigacion en cuantizacion: la publicacion de `results.json` con metricas de fidelidad (KL, perplejidad, acuerdo top-1) sirve como referencia para estudiar el impacto de Q8_0 frente a BF16 en modelos MoE.
- Integracion en entornos compatibles con la API de OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks existentes sin cambios de codigo.

## Benchmarks y rendimiento

Datos medidos por el autor en un GMKtec EVO-X2 (Ryzen AI Max+ 395, Radeon 8060S, 128 GB, 120 W) con hrx-loom 0.3.0 y MTP de tres tokens:

| Metrica | Fast102 | Ultra | Loom default |
|---|---:|---:|---:|
| Acuerdo top-1 con BF16 | 89,497 % | 94,455 % | 88,056 % |
| Divergencia KL media | 0,060319 | 0,016871 | 0,080361 |
| Perplejidad (BF16: 7,245450) | 7,300323 | 7,250937 | 7,391541 |
| Prefill ~1K (tok/s) | 2.974,4 | 2.562,7 | 2.370,6 |
| Prefill ~2K (tok/s) | 3.273,1 | 3.052,9 | 2.611,8 |
| Prefill ~8K (tok/s) | 3.457,8 | 3.575,9 | 2.445,1 |
| Prefill ~16K (tok/s) | 3.725,3 | 3.661,7 | 2.674,0 |
| Prefill ~32K (tok/s) | 3.699,5 | 3.666,8 | 2.574,4 |
| Generacion corta, 300 tok (tok/s) | 97,26 | 77,73 | 84,87 |
| Generacion tras ~2K de entrada (tok/s) | 96,50 | 75,73 | 92,59 |
| Generacion tras ~32K de entrada (tok/s) | 89,91 | 74,35 | 79,23 |
| Agregado 8 flujos (tok/s) | 304,4-314,4 | 233,3-239,3 | no disponible |
| Tamano GGUF (GB decimales) | 42,53 | 59,10 | 36,01 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete Ultra ocupa 59,10 GB de pesos, mas 2,01 GB de borrador MTP y 0,90 GB de proyector de vision; el modo `elastic` del autor usa un limite fisico de 106.000.000.000 bytes.
- Hardware objetivo: APU AMD Ryzen AI Max+ 395 con GPU Radeon 8060S (gfx1151) y 128 GB de memoria unificada. Requiere x86-64, glibc 2.39 o superior (por ejemplo Ubuntu 24.04 LTS) y Python 3.12 o superior.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090; el paquete esta orientado a ROCm sobre Strix Halo.
- Cabe en GPU de consumo: si, en el sentido de que el hardware objetivo es una APU de consumo con memoria unificada; no se contempla su ejecucion en tarjetas graficas consumer convencionales de 24 GB.
- Despliegue: runtime hrx-loom 0.3.0 (`loom-serve`) con API compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 77,73 tok/s en generacion corta monoflujo y 233,3-239,3 tok/s agregados en 8 flujos para Ultra; 97,26 tok/s y 304,4-314,4 tok/s respectivamente para Fast102, a 120 W de TDP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-CiruHaloUltra | 55,5 mil millones (MoE) | 1M nativo; 262.144 por peticion | Apache 2.0 | Cuantizacion Q8_0 de alta fidelidad para Strix Halo |
| Qwen4-35B-A3B-CiruHalo-Fast102 | 55,5 mil millones (MoE) | Igual | Apache 2.0 | Cuantizacion H32+IQ4_NL, menor tamano (42,53 GB), mayor velocidad |
| Qwen/Qwen4-35B-A3B (base) | 55,5 mil millones (MoE) | 1M | Apache 2.0 | Pesos BF16 de referencia |
| Loom default (paquete de referencia) | 55,5 mil millones (MoE) | Igual | Apache 2.0 | Configuracion base de Loom, menor fidelidad y velocidad |

## Limitaciones y advertencias

- La distribucion esta optimizada exclusivamente para AMD Strix Halo (gfx1151) y el runtime hrx-loom; no es portable directamente a otras pilas de inferencia sin conversion adicional.
- La cuantizacion Q8_0 introduce una divergencia medible frente al BF16: 94,455 % de acuerdo top-1 y KL de 0,016871, no una equivalencia exacta.
- El rendimiento depende del TDP configurado (120 W en las mediciones); a 85 W los resultados son notablemente inferiores.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- No se detallan los idiomas soportados; el unico ejemplo de uso esta en ingles.
- El soporte de tool calling, function calling y modo thinking no esta confirmado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- El contexto nativo de 1M tokens no implica que el preset por defecto lo aproveche: `chat` limita a 262.144 tokens por peticion.
- El repositorio ocupa 125,5 GB, muy por encima del tamano de los pesos, lo que exige espacio de almacenamiento considerable para la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHaloUltra
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint base (commit): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Benchmark completo AMD: https://llm.ciru.ai/research/qwen4-35b-ciru-ultra/
- Datos medidos (results.json): https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHaloUltra/blob/main/results.json
- Edicion Fast102: https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHalo-Fast102
- Paquete AMD Rama c69b: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom/tree/c69b59dc
- Runtime Loom: https://py
