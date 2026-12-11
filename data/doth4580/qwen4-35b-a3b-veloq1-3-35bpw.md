# doth4580/Qwen4-35B-A3B-VeloQ1-3.35bpw

## Resumen

Qwen4-35B-A3B-VeloQ1-3.35bpw es un pack de cuantizacion hibrida de alta fidelidad del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario independiente doth4580. Se trata de una version comprimida que reduce los 113,68 GB del checkpoint original en BF16 a 32,21 GB en disco (30,00 GiB), manteniendo el nucleo denso, la torre de vision y el tronco MTP en BF16 sin cuantizar, y aplicando una cuantizacion de tasa variable basada en trellis (Asym-TFQ5) unicamente a los expertos enrutados del MoE.

El modelo base emplea una arquitectura hibrida MoE con 30 capas GDN (gated delta network), 10 capas QSA, conexiones hiper-concurrentes de 4 flujos, una tabla PLE de 128 dimensiones, un ViT de vision de 27 capas y un cabezal MTP nativo. Cuenta con 256 expertos con top-8 y una ventana de contexto de hasta 1M tokens, aunque el pack esta calibrado para funcionar con 327.680 tokens de margen en una unica NVIDIA DGX Spark (GB10).

La relevancia de esta ficha radica en que demuestra una tecnica de cuantizacion moderna orientada a hardware Blackwell, con proteccion especifica de los expertos criticos para la terminacion de las etiquetas think y una jerarquia de tasas por capa que prioriza la fidelidad del razonamiento multimodal sobre la mera reduccion de tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30x GDN + 10x QSA, 4-Stream Hyper-Connection, 128-dim PLE, ViT de vision de 27 capas, MTP.0 nativo |
| Parametros totales | 3.325.242.003 (segun safetensors del repo); el modelo base declara 35B en su nomenclatura |
| Parametros activos | top-8 de 256 expertos (no se especifica el numero exacto de parametros activos) |
| Longitud de contexto | 1M tokens en el modelo base; el pack esta validado con 327.680 tokens (256K+64K) en GB10 |
| Tipos de cuantizacion | Asym-TFQ5 (trellis L=16, tasa variable 2,5-4,0 bpw), NVFP4 para PLE/Engram, BF16 para nucleo denso y ViT |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards BF16 + 41 contenedores TFP5 v5) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion lineal tipo GDN (gated delta network) con capas QSA en una proporcion de 30 a 10, e incorpora conexiones hiper-concurrentes de 4 flujos, una tabla PLE (probablemente positional/language embedding) de 128 dimensiones y un modulo MTP (multi-token prediction) nativo. La torre de vision consta de 27 capas ViT, lo que habilita la pipeline image-text-to-text. El MoE utiliza 256 expertos con enrutamiento top-8 y activacion SwiGLU.

El pack de cuantizacion aplica una estrategia de tasa variable calibrada por Hessiano sobre los 31.488 matrices de expertos enrutados (13,04 GiB), distribuidas en cuatro niveles: T0 a 3,00 bpw (2.995 expertos), T1 a 3,33 bpw (832), T2 a 3,50 bpw (6.502) y T3 a 4,00 bpw (167 expertos criticos para la terminacion de etiquetas think). El promedio resultante es de 3,3521 bpw. Se emplean tecnicas complementarias como CMPQ (atenuacion de deriva secuencial con lambda=0,05), RTAQ (asignacion de tasa por experto), JointQ y GHA. El nucleo denso, los routers, los expertos compartidos, embed_tokens, lm_head y la torre de vision permanecen en BF16 sin perdida. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) gracias a la torre ViT de 27 capas.
- Razonamiento multi-paso con modo thinking (etiquetas think) y proteccion especifica de los expertos de terminacion.
- Generacion de codigo, con soporte declarado para el idioma code.
- Capacidades multilingues en ingles y chino.
- Soporte de decodificacion especulativa mediante el cabezal MTP.0 nativo o mediante drafters externos (DWarp-v2, Dflash2).
- Contexto largo de hasta 1M tokens en el modelo base, con validacion de agujas de 2 saltos en el rango 16K-131K.
- No se especifica soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Razonamiento multimodal sobre documentos largos: el modelo puede procesar imagenes y texto con hasta 327.680 tokens de contexto validados en GB10, adecuado para analisis de informes extensos con figuras y tablas.
- Asistente de codigo en produccion: el soporte del idioma code y la ventana de contexto larga permiten integracion en pipelines de revision y generacion de codigo sobre repositorios completos.
- Despliegue en estaciones de trabajo Blackwell: los 30 GiB en disco y el soporte NVFP4/MXFP8 en sm_121a permiten ejecutar el modelo en una unica DGX Spark con 128 GiB de memoria unificada.
- Analisis de imagenes tecnicas: la torre ViT sin cuantizar permite tareas de inspeccion visual, OCR o interpretacion de diagramas con fidelidad completa en la parte visual.
- Generacion acelerada con decodificacion especulativa: el uso del cabezal MTP.0 nativo o de los drafters DWarp-v2/Dflash2 reduce la latencia en cargas de inferencia interactiva.
- Investigacion en cuantizacion: el pack sirve como referencia reproducible de tecnicas RTAQ, CMPQ y TFQ5 para estudiar el impacto de la tasa variable en modelos MoE multimodales.
- Atencion al cliente multilingue (ingles/chino): conversaciones multi-turno con contexto largo, aunque sin soporte declarado de tool calling.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| H_SNR medio (Hessian-weighted SNR) | 23,78 dB |
| W_SNR medio (weight SNR) | 18,39 dB |
| SparkModelBench prompt-logprob NLL | 0,9255 (8,0/8,0 de fidelidad maxima) |
| Agujas de 2 saltos en contexto largo (16K-131K) | 24/24 (100%) |
| bpw medio en expertos enrutados | 3,3521 bpw |
| Tamano en disco | 30,00 GiB (32,21 GB) |
| Reduccion frente a BF16 | 3,53x |
| Reduccion frente a NVFP4 | 31,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 30 GiB para los pesos en el pack de 3,35 bpw, mas el espacio de cache KV para el contexto configurado.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a, 128 GiB UMA) es el objetivo declarado; tambien compatible con GPUs Blackwell que soporten NVFP4 y MXFP8.
- Cabe en consumer GPU: no de forma directa en GPUs de 24 GB; requiere al menos 32-40 GB de memoria para pesos y overhead, por lo que encaja en GB10, A100 80GB, H100 o configuraciones multi-GPU.
- Opciones de despliegue: runtime propietario veloGB10 (libreria custom); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el pack menciona beneficio de prefill y decode con FP8/MXFP8 en GDN, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | bpw / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VeloQ1-3.35bpw | 3,3B (repo) / 35B nominal | 1M (327K validado) | 3,35 bpw / 30 GiB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-VeloQ1-2.26bpw | mismo base | 1M | 2,26 bpw / 24,84 GiB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 original) | 35B | 1M | 16 bpw / 113,68 GB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B NVFP4 | 35B | 1M | NVFP4 / 46,92 GB | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El pack depende de un runtime propietario (veloGB10) y de contenedores TFP5 v5, lo que limita la portabilidad frente a formatos estandar como GGUF.
- La cuantizacion de tasa variable introduce perdida de fidelidad en los expertos enrutados (W_SNR de 18,39 dB), aunque el nucleo denso y la vision permanecen en BF16.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo ni de robustez en la informacion disponible.
- Idiomas limitados a ingles, chino y codigo; el rendimiento en castellano no esta garantizado.
- El modelo base declara 35B en su nombre pero el repo de safetensors reporta 3,3B parametros, lo que puede generar confusion sobre el tamano real y los requisitos de memoria.
- No se especifica soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ1-3.35bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano 2.26bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ1-2.26bpw
- Drafter DWarp-v2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Drafter DWarp-v2 BF16: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Drafter Dflash2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-Dflash2-NVFP4
- Paper referenciado: arxiv:2612.01389
- Paper referenciado: arxiv:2612.02036
- Paper referenciado: arxiv:2611.22019
