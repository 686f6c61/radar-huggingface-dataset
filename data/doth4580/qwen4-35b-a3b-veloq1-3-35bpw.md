# doth4580/Qwen4-35B-A3B-VeloQ1-3.35bpw

## Resumen

Qwen4-35B-A3B-VeloQ1-3.35bpw es un empaquetado de cuantizacion hibrida de alta fidelidad del modelo multimodal Qwen4-35B-A3B, desarrollado por el usuario doth4580 sobre el modelo base de Qwen. No se trata de un modelo nuevo, sino de una redistribucion cuantizada del original que combina una cuantizacion de tasa variable calibrada por Hessiano (Asym-TFQ5 con trellis de 16 bits) a 3,35 bits por peso en los expertos enrutados del MoE, junto con un nucleo denso almacenado integramente en BF16 sin perdida.

El objetivo es reducir el espacio en disco de los 113,68 GB en BF16 originales hasta 30,00 GiB (32,21 GB), un factor de compresion de 3,53x, manteniendo una calidad medida de 23,78 dB de SNR ponderada por Hessiano y 24/24 en recuperacion de contexto largo de 2 saltos entre 16K y 131K tokens. Esta pensado para ejecutarse en una unica NVIDIA DGX Spark (GB10, sm_121a, 128 GiB de memoria unificada) con margen para contexto de 256K+64K.

La relevancia actual radica en que permite desplegar un modelo MoE multimodal de 35B parametros totales (con arquitectura hibrida de atencion lineal y vision) en hardware de una sola unidad con memoria unificada, algo inviable con los pesos en precision completa. El modelo base emplea 256 expertos con top-8, contexto de 1M tokens y una torre de vision ViT de 27 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30x GDN + 10x QSA, 4-Stream Hyper-Connection, 128-dim PLE, ViT de vision de 27 capas, MTP.0 nativo; SwiGLU en expertos |
| Parametros totales | 3.325.242.003 (pesos del checkpoint cuantizado); modelo base 35B (A3B) |
| Parametros activos | top-8 de 256 expertos (arquitectura A3B del base) |
| Longitud de contexto | 1M tokens (modelo base); pack probado con headroom de 256K+64K (327.680 tokens) |
| Tipos de cuantizacion | VeloQ1: Asym-TFQ5 trellis L=16 (RTAQ + CMPQ + JointQ + GHA) a 3,35 bpw en MoE enrutado; denso en BF16 sin cuantizar; PLE/Engram en NVFP4 128-dim; soporta NVFP4, MXFP8, BF16, bf12 en runtime |
| Idiomas soportados | en, zh, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards) + contenedores TFP5 v5 binarios (moe_L00.tffp5 .. moe_L39.tffp5, moe_mtp.tffp5) + codebook PWV5 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE hibrido que combina 30 capas de atencion lineal GDN (Gated DeltaNet o similar) con 10 capas de atencion QSA, mas conexiones hiper-4-stream, una tabla PLE (Per-Layer Embedding) de 128 dimensiones y un cabezal MTP.0 nativo para decodificacion especulativa. Los expertos enrutados usan SwiGLU con 256 expertos y top-8. Incluye una torre de vision ViT de 27 capas que habilita la modalidad image-text-to-text.

Este pack de cuantizacion no reentrena el modelo: aplica una asignacion de tasa variable por experto (RTAQ) calibrada con informacion de Hessiano, con cuatro niveles entre 2,5 y 4,0 bpw y una media de 3,3521 bpw sobre las 31.488 matrices enrutadas. Los 167 expertos criticos para la terminacion de las etiquetas think se fijan a 4,0 bpw. El nucleo denso (proyecciones GDN, QSA, routers, expertos compartidos, embeddings, lm_head, tronco MTP y ViT completo) se mantiene integramente en BF16 sin cuantizar. Se aplica ademas atenuacion secuencial de deriva (CMPQ, lambda=0,05) para eliminar la deriva de calibracion en capas tardias. No se documentan datos de entrenamiento originales en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) gracias a la torre ViT de 27 capas.
- Razonamiento multi-paso con modo thinking (etiquetas think) y proteccion especifica de expertos de terminacion.
- Capacidades de codigo (etiqueta code en idiomas) y matematicas propias del modelo base.
- Soporte de contexto largo de hasta 1M tokens en el base, con headroom probado de 327.680 tokens.
- Decodificacion especulativa integrada mediante el cabezal MTP.0 nativo, o mediante drafters companeros (DWarp-v2-NVFP4 de 448 MiB o Dflash2-NVFP4 de 438 MiB).
- Capacidades multilingues limitadas a ingles, chino y codigo.
- No se documenta soporte explicito de tool calling ni de audio en la informacion disponible.

## Casos de uso

- Despliegue en un unico DGX Spark (GB10): el pack de 30 GiB cabe en los 128 GiB de memoria unificada con margen para KV de contexto largo, permitiendo servir el modelo completo en una sola unidad sin cluster.
- Analisis de documentos e imagenes de gran extension: la ventana de 1M tokens del base y la torre ViT permiten procesar contratos, informes o capturas con contexto acumulado de cientos de miles de tokens.
- Recuperacion de contexto largo en pipelines RAG: los 24/24 en recuperacion de 2 saltos entre 16K y 131K tokens lo hacen adecuado para responder sobre corpus extensos con multiples saltos de razonamiento.
- Generacion de codigo asistida: la etiqueta code y el soporte de contexto largo permiten trabajar sobre repositorios completos en una sola pasada.
- Razonamiento con modo thinking en produccion: la proteccion de los expertos de terminacion a 4,0 bpw reduce el riesgo de truncamiento en cadenas de razonamiento largas.
- Inferencia de baja latencia con decodificacion especulativa: el uso del cabezal MTP.0 integrado o de drafters NVFP4 acelera el decode sin descargas adicionales.
- Servicio multilingue ingles-chino: adecuado para atencion o traduccion tecnica entre ambos idiomas y codigo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| H_SNR media (ponderada por Hessiano) | 23,78 dB |
| W_SNR media (pesos) | 18,39 dB |
| NLL teacher-forced FP64 en prompt | 0,9255 (55.671 tokens) |
| Recuperacion de contexto largo 2 saltos (16K-131K) | 24/24 (100%) |
| Tamano en disco | 30,00 GiB (32,21 GB) |
| Factor de compresion vs BF16 (113,68 GB) | 3,53x |
| Reduccion vs NVFP4 (46,92 GB) | 31,4% |
| Tasa media MoE enrutado | 3,3521 bpw (2,5-4,0 bpw) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 30,00 GiB para los pesos; con KV de contexto largo se recomienda al menos 64 GiB, y el pack esta disenado para los 128 GiB de memoria unificada del GB10.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a) como plataforma objetivo; tambien valido en GPUs Blackwell con suficiente memoria.
- Cabe en GPU de consumo: no de forma directa en tarjetas de 24 GB; requiere multiples GPU o memoria unificada de gama alta.
- Opciones de despliegue: runtime propietario veloGB10 (libreria custom); soporta seleccion de precision densa en runtime (--dense-dtype auto o bf16) y drafters via --draft-dir. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona aceleracion por decodificacion especulativa con MTP.0 o drafters NVFP4, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VeloQ1-3.35bpw | 35B (A3B), 3,33B en checkpoint | 1M (base) | 30,00 GiB | apache-2.0 | Cuantizacion de alta fidelidad, denso en BF16 |
| Qwen4-35B-A3B-VeloQ1-2.26bpw | 35B (A3B) | 1M (base) | 24,84 GiB | apache-2.0 | Hermano compacto, menor footprint y calidad |
| Qwen4-35B-A3B (BF16) | 35B (A3B) | 1M | 113,68 GB | apache-2.0 | Modelo base sin cuantizar |
| Qwen4-35B-A3B NVFP4 | 35B (A3B) | 1M | 46,92 GB | apache-2.0 | Cuantizacion NVFP4 de referencia |

## Limitaciones y advertencias

- Modelo cuantizado: la perdida de calidad, aunque medida (23,78 dB H_SNR), existe frente al base BF16; tareas muy sensibles pueden degradarse.
- Idiomas limitados a ingles, chino y codigo; el castellano no figura como idioma soportado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- El runtime es una libreria custom (veloGB10) sin soporte documentado en ecosistemas estandar como vLLM o llama.cpp, lo que limita portabilidad.
- Dependencia de hardware Blackwell (sm_121a) para el maximo rendimiento; en otras plataformas el comportamiento no esta documentado.
- El checkpoint declara 3.325.242.003 parametros de pesos, muy por debajo de los 35B del nombre, por lo que hay que verificar la integridad de la carga en el runtime.
- Aunque la licencia es apache-2.0, conviene revisar los terminos del modelo base Qwen4-35B-A3B para uso comercial.
- Sin datos publicados de benchmarks estandar, la evaluacion de calidad en tareas reales queda pendiente de validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ1-3.35bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano compacto 2.26bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ1-2.26bpw
- Drafter DWarp-v2-NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Drafter DWarp-v2 BF16: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Drafter Dflash2-NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-Dflash2-NVFP4
- Paper arxiv:2612.01389 (referenciado en tags)
- Paper arxiv:2612.02036 (referenciado en tags)
- Paper arxiv:2611.22019 (referenciado en tags)
