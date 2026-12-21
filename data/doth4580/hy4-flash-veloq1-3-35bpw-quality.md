# doth4580/Hy4-flash-VeloQ1-3.35bpw-Quality

## Resumen

Hy4-flash-VeloQ1-3.35bpw-Quality es un pack de cuantizacion de la familia VeloQ1 creado por el usuario doth4580 sobre el modelo base tencent/Hy4-flash, un modelo multimodal de tipo image-text-to-text con arquitectura LatentMoE. El pack comprime el backbone completo de 313,81 GB en BF16 a 79,16 GB en disco (3,96 veces mas pequeno), manteniendo el nucleo denso (MLP denso, atencion Gated MLA, proyecciones Engram, ViT de 27 capas y decodificador especulativo DFly2 de 5 capas) en BF16/FP32 sin cuantizar.

El modelo base declara 220,3B parametros totales (155,5B de backbone, 63,5B de Engram, 0,43B de ViT y 0,85B de DFly2), con 11,3B parametros activos en texto, 42 capas, 512 expertos LatentMoE con top-16 mas un experto compartido y una ventana de contexto de 1M tokens. La cuantizacion se aplica exclusivamente a los 62.976 matrices de expertos enrutados (58,21 GiB), con una tasa media de 3,3429 bpw mediante trellis Asym-TFQ5 de 16 bits y asignacion variable por experto (RTAQ).

Su relevancia practica es que permite ejecutar un modelo MoE multimodal de gran escala en una unica NVIDIA DGX Spark (GB10, 128 GiB de memoria unificada) con unos 48 GiB libres para cache KV de 256K, o escalar en TP=2/4/8 con tablas Engram externas compartidas. El runtime veloGB10 para servir Hy4-flash nativamente esta en desarrollo, por lo que los comandos de despliegue son plantillas no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LatentMoE con atencion Gated MLA (12 capas Compressed-Indexer Sparse MLA + 30 capas SWA-512 MLA), 4-stream iHC, 4 capas Engram, ViT de 27 capas y decodificador especulativo DFly2 de 5 capas |
| Parametros totales | 220,3B (155,5B backbone + 63,5B Engram + 0,43B ViT + 0,85B DFly2); metadatos del Hub: 8.311.561.126 |
| Parametros activos | 11,3B (texto) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VeloQ1: trellis Asym-TFQ5 de 16 bits (RTAQ + CMPQ + JointQ + GHA) a 3,3429 bpw en expertos enrutados; denso en BF16/FP32 |
| Idiomas soportados | Ingles, chino y codigo (segun tags de la model card) |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors + contenedores binarios TFP5 v5 (41 ficheros moe_L01.tffp5 a moe_L41.tffp5) y codebook PWV5 v5 |
| Tamano en disco | 79,16 GB (73,72 GiB); backbone BF16 original: 313,81 GB |
| Capas | 42 |
| Expertos | 512 LatentMoE top-16 + 1 experto compartido, en cuello de botella latente de 1536 dimensiones |

## Arquitectura y entrenamiento

El modelo base Hy4-flash emplea una arquitectura MoE latente (LatentMoE) con SwiGLU, atencion Gated MLA y un esquema mixto de atencion: 12 capas con Compressed-Indexer Sparse MLA y 30 capas con SWA-512 MLA. Incluye 4 flujos iHC (interleaved hidden channels), 4 capas Engram con 63,5B parametros, una torre de vision ViT de 27 capas y un decodificador especulativo DFly2 de 5 capas empaquetado. Los detalles de datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La cuantizacion VeloQ1 aplica un esquema de trellis codificado de 16 bits (Asym-TFQ5) con asignacion de tasa variable por experto (RTAQ, tau=0,80, tasas de 2,5 a 4,0 bpw) sobre las 62.976 matrices SwiGLU enrutadas, con calibracion Hessiana FragCal-DC de 384x1.024 sin solapamiento. Los expertos criticos de terminacion (328 expertos, 1,56%, 8 por capa) se fijan a 4,00 bpw. CMPQ (lambda=0,05) atenua la deriva secuencial entre capas, JointQ re-resuelve escalas acopladas con aceptacion del 100%, y GHA incorpora una permutacion de signos Hadamard aprendida sin coste en inferencia. El resultado declarado es 18,21 dB de W_SNR medio y 23,19 dB de H_SNR medio, con 0 proyecciones densas cuantizadas.

## Capacidades

- Generacion de texto conversacional multimodal (entrada de imagen y texto).
- Razonamiento de largo alcance y multi-paso gracias a la ventana de 1M tokens.
- Generacion de codigo (tag `code` en la model card).
- Capacidades matematicas y de razonamiento (mencionadas en la descripcion del pack).
- Procesamiento de vision mediante torre ViT de 27 capas.
- Decodificacion especulativa integrada mediante DFly2 de 5 capas.
- Soporte multilingue limitado a ingles y chino.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: la model card menciona el token de terminacion id 120030 asociado a etiquetas think, pero no detalla su funcionamiento.

## Casos de uso

- Analisis de documentos e imagenes en un unico equipo: el modelo acepta image-text-to-text y su backbone cuantizado cabe en una DGX Spark con 48 GiB libres, lo que permite procesar capturas, diagramas o paginas escaneadas junto con texto largo sin infraestructura de multiples GPU.
- Asistencia de codigo en repositorios extensos: con 1M tokens de contexto y el nucleo denso en BF16, se pueden cargar ficheros y dependencias completas para tareas de refactorizacion o generacion de tests con fidelidad numerica alta.
- Razonamiento de largo horizonte en agentes: la combinacion de 11,3B parametros activos y contexto de 1M permite mantener trazas largas de herramientas y observaciones, con decodificacion especulativa DFly2 para reducir latencia.
- Despliegue en cluster pequeno con TP=2/4/8: los pesos se reparten en aproximadamente 37 GiB por rango con TP=2, 18,5 GiB con TP=4 y 9,2 GiB con TP=8, lo que facilita servir el modelo en nodos con memoria modesta compartiendo las tablas Engram externas.
- Evaluacion de cuantizacion en investigacion: el pack documenta tasas por matriz, SNR y aceptacion de JointQ, por lo que sirve como referencia reproducible para estudiar el impacto de trellis de 16 bits en modelos MoE.
- Prototipado multimodal en estacion de trabajo: la variante Speed Tier de 2,00 bpw (50,21 GiB) permite iterar rapidamente y cambiar a la variante Quality de 3,35 bpw cuando se necesita maxima fidelidad.
- Servicio interno de preguntas y respuestas sobre documentacion tecnica en ingles y chino, aprovechando el soporte bilingue declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| W_SNR medio | 18,21 dB |
| H_SNR medio | 23,19 dB |
| Aceptacion JointQ | 100,00% |
| Tasa media en expertos enrutados | 3,3429 bpw |
| Proyecciones densas cuantizadas | 0 |
| H_SNR capa L40 | 22,98 dB |
| H_SNR capa L41 | 25,05 dB |
| Reduccion del backbone | 3,96x |

## Requisitos de hardware

- VRAM/UMA estimada: 79,16 GB en disco para los pesos; en una DGX Spark GB10 (128 GiB de memoria unificada coherente) quedan aproximadamente 48 GiB libres para cache KV de 256K.
- Reparto en tensor parallelism: TP=2 con unos 37 GiB por rango, TP=4 con unos 18,5 GiB por rango y TP=8 con unos 9,2 GiB por rango, compartiendo las tablas Engram externas.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a) como objetivo principal; no se indican otras GPU compatibles en la informacion proporcionada.
- GPU de consumo: no disponible; el pack esta orientado a Blackwell/GB10 y no declara compatibilidad con RTX 4090 u otras consumer GPU.
- Opciones de despliegue: runtime veloGB10 (en desarrollo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que se publicaran benchmarks de calidad y rendimiento cuando finalice la integracion del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-VeloQ1-3.35bpw-Quality | 220,3B totales / 11,3B activos | 1M | safetensors + TFP5 v5 | tencent-hy-license | Hugging Face, 42 descargas |
| Hy4-flash-VeloQ1-2.00bpw-Speed | 220,3B totales / 11,3B activos | 1M | safetensors + TFP5 v5 + CHALICE-NVFP4 | tencent-hy-license | Hugging Face, 50,21 GiB |
| tencent/Hy4-flash (BF16) | 220,3B totales / 11,3B activos | 1M | safetensors BF16 | tencent-hy-license | Hugging Face, 440,53 GB |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otras familias.

## Limitaciones y advertencias

- La licencia tencent-hy-license es de tipo "other"; no se detallan en la informacion proporcionada las restricciones concretas para uso comercial.
- El runtime veloGB10 para servir Hy4-flash nativamente esta en desarrollo; los comandos de despliegue son plantillas asumidas y no verificadas.
- Los pesos requieren el formato TFP5 v5 y el codebook PWV5 v5, por lo que no son directamente compatibles con herramientas estandar como llama.cpp o vLLM.
- La cuantizacion introduce perdida frente al BF16 original (18,21 dB de W_SNR medio); no hay benchmarks de tareas que cuantifiquen el impacto en calidad final.
- El soporte de idiomas declarado se limita a ingles, chino y codigo; no se garantiza un buen rendimiento en castellano.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- El modelo esta orientado a Blackwell/GB10 y no declara compatibilidad con GPU de consumo.
- El repositorio tiene solo 42 descargas y 1 like, por lo que la validacion comunitaria es muy limitada.
- La model card menciona etiquetas think y un token de terminacion especifico; no se detalla el comportamiento del modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/Hy4-flash-VeloQ1-3.35bpw-Quality
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Variante Speed Tier: https://huggingface.co/doth4580/Hy4-flash-VeloQ1-2.00bpw-Speed
- Metodologia VeloQ1: https://veloengine.ai/veloq.html
- Runtime veloGB10: https://github.com/sf-stav/veloGB10
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper GHA: https://arxiv.org/abs/2612.01389
- Paper adicional citado en tags: https://arxiv.org/abs/2611.22019
