# doth4580/Hy4.1-flash-VeloQ2-4.00bpw

## Resumen
Hy4.1-flash-VeloQ2-4.00bpw es un pack de cuantizacion VeloQ2 publicado por doth4580 sobre el modelo base tencent/Hy4.1-flash, un LLM multimodal (image-text-to-text) de arquitectura MoE latente desarrollado por Tencent Hunyuan. El modelo original combina un backbone disperso MLA+Sparse Attention de 42 capas con 512 expertos y seleccion top-16, una memoria N-gram Engram de 4 capas, un ViT de vision de 27 capas y un decodificador especulativo por difusion de bloques DFly2.1 de 5 capas. En total declara 220,3B de parametros, 1M de tokens de contexto y 410,29 GiB en BF16.

La variante VeloQ2 reduce el peso en disco a 139,24 GiB (149,51 GB, 2,95x menor que BF16) mediante cuantizacion trellis TFP5 uniforme a 4,0000 bpw para las 62.976 matrices de expertos enrutados, NVFP4 selectivo con fallbacks BF16 para la espina dorsal densa y DFly2.1, y una tabla Engram en FP8 exacta de 0 ULP. Es relevante ahora porque permite ejecutar un modelo multimodal de mas de 220B de parametros en hardware Blackwell (GB10 / RTX Blackwell) combinando precision de 4 bits en la parte MoE con Tensor Cores NVFP4 en la parte densa, sin descargar shards externos.

El pack se apoya en dos articulos tecnicos referenciados por el autor (arXiv:2612.01389 y arXiv:2612.02036), incluye hashes XXH3-128 precalculados para despliegues tensor-parallel de 2 a 8 nodos y no requiere dependencias externas al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MLA + SWA-512 con Compressed-Indexer, 4 streams iHC, MoE latente top-16, memoria N-gram Engram, ViT 27 capas y decodificador especulativo DFly2.1 por difusion de bloques |
| Parametros totales | 220,3B en el modelo base (155,5B backbone de 42 capas, 63,5B Engram, 0,43B ViT, 0,90B DFly2.1); 6.040.482.861 parametros en los tensores de pesos del repo cuantizado |
| Parametros activos | Backbone MoE de 8,3B activos en la espina dorsal no-MoE; seleccion top-16 sobre 512 expertos en 41 capas MoE |
| Longitud de contexto | 1M tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | VeloQ2-TFP5 trellis a 4,0000 bpw (rx2 = 8), CHALICE-NVFP4 con QDA 0,065, BF16 para atencion Q/KV, routers, normas, embeddings y lm_head; tabla Engram en F8_E4M3FN exacta |
| Idiomas soportados | en, zh, code |
| Licencia | tencent-hy-license (propietaria de Tencent Hunyuan, licencia "other") |
| Formato de pesos | Contenedores binarios TFP5 v5 (.tffp5) para MoE, safetensors para la espina dorsal no-MoE y la tabla Engram, shard_hashes.json para verificacion distribuida |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura hibrida poco convencional. El backbone de 42 capas usa atención MLA (Multi-head Latent Attention) con indice comprimido y atención local deslizante de 512 tokens (SWA-512), junto con 4 streams de interconexion iHC y un MoE latente de 512 expertos con seleccion top-16 y activacion SwiGLU de dimension 1536 en el cuello de botella. La memoria Engram es un modulo N-gram de 4 capas y 63,5B de parametros, con una tabla de 660.006.416 filas x 96 columnas almacenada en FP8 exacta (98 B por fila: 96 bytes F8_E4M3FN mas un amax BF16), recreada sin error de reconstruccion (0 ULP). Ademas se incluye un ViT de 27 capas para vision y un decodificador DFly2.1 de 5 capas y 0,90B con decodificacion especulativa por difusion de bloques de 8 tokens y correccion de logits de bajo rango.

La cuantizacion VeloQ2 aplica tecnicas de calibracion especificas: Hessians no ponderadas sobre las entradas de las rutas MoE con guardia de hessiana para el attention sink de la posicion 0, atenuacion de deriva secuencial CMPQ con lambda 0,05 (H_SNR medio por capa de 28,94 dB en L01 a 28,23 dB en L41), Viterbi JointQ de dos pasadas con L = 16 que acepta el 100% de las matrices en 41 capas, calibracion post-cuantizacion de SwiGLU con clamp a 10,0, equilibrado Sinkhorn en FP16 sobre los factores su/sv y una transformada FWHT-128 ortonormal bilateral. La permutacion de signos aprendida GHA se absorbe en los escalados su/sv y las escalas intermedias de SwiGLU, sin coste en tiempo de ejecucion. Para la espina dorsal densa se usan 266 proyecciones NVFP4 de cuantizacion cuarta generacion con 26 fallbacks BF16 quirurgicos y QDA 0,065, mientras que atencion Q/KV, routers, normas, embeddings y lm_head se mantienen en BF16.

No se dispone de informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset) ni sobre el proceso de RLHF/DPO del modelo original tencent/Hy4.1-flash.

## Capacidades
- Generacion de texto conversacional multimodal, con entrada de imagenes y texto (pipeline image-text-to-text).
- Razonamiento multi-paso y ejecucion de agentes con tool calling / function calling (segun los tags de la model card).
- Generacion y comprension de codigo, con datos de calibracion que incluyen codigo, matematicas y uso agentico de herramientas.
- Procesamiento de contexto muy largo: 1M de tokens de ventana entrenada, adecuado para documentos extensos y conversaciones multi-turno de gran duracion.
- Capacidades multilingues limitadas explicitamente a ingles, chino y codigo.
- Decodificacion especulativa integrada mediante DFly2.1 con bloques de 8 tokens para reducir la latencia de generacion.
- Memoria N-gram Engram para recuperacion de patrones secuenciales de gran alcance.
- Vision imagenes a texto mediante el ViT de 27 capas incluido en el pack.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener el historial completo de una conversacion extensa sin truncar, y la seleccion top-16 sobre 512 expertos reduce la carga computacional en comparacion con un modelo denso de 220B.
- Analisis de documentos largos con imagenes: combinacion de entrada image-text-to-text y contexto de un millon de tokens para extraer informacion de informes, planos o capturas junto a texto extenso.
- Generacion de codigo en produccion: el modelo esta calibrado en codigo y soporta tool calling, por lo que puede integrarse en pipelines de asistencia de codigo o en revision automatizada de cambios.
- Agentes multi-paso: las capacidades de razonamiento agentico y el soporte de herramientas permiten construir flujos que planifican, invocan APIs y verifican resultados antes de responder.
- Razonamiento matematico y analitico: uso del contexto largo para trabajar con enunciados extensos o series de datos y del modo de razonamiento multi-paso para descomponer el problema.
- Despliegue en clusters Blackwell pequenos: con shard_hashes.json y verificacion XXH3-128 precalculada, el pack permite arrancar en menos de un segundo el intercambio de shards sobre RoCEv2 y unos 7,8 segundos de arranque en caliente con TP=4.
- Procesamiento de conversaciones bilingues ingles-chino: el modelo cubre los dos idiomas de forma nativa, lo que permite atender comunicaciones o documentacion en ambos idiomas sin modelos auxiliares.
- Generacion especulativa de baja latencia: DFly2.1 con bloques de 8 tokens y correccion de logits de bajo rango reduce los pasos de decodificacion en escenarios interactivos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Mean H_SNR (matrices MoE) | 27,13 dB |
| Mean W_SNR (matrices MoE) | 22,12 dB |
| Minimum global W_SNR | 19,87 dB |
| Acceptacion JointQ | 100,00% en las 41 capas MoE |
| Ratios de compresion | 2,95x frente a BF16 en disco (139,24 GiB frente a 410,29 GiB) |
| Error tabla Engram | 0 ULP (reconstruccion bit-exacta) |

## Requisitos de hardware
- VRAM estimada para inferencia: el peso total en disco es de 139,24 GiB (149,51 GB). Para inferencia en FP8/BF16 se necesita al menos hardware con aproximadamente 150 GiB de memoria combinada; en configuracion distribuida, el pack soporta TP = 2, 3, 4, 6 y 8.
- GPU recomendadas: Blackwell GB10 con 273 GB/s de LPDDR5X (objetivo declarado del pack), RTX Blackwell, y en general GPUs con soporte NVFP4 y sm_121a para aprovechar los kernels CHALICE-NVFP4 y FWHT-128 en shared memory. No se declara soporte para A100 o H100 en la informacion disponible.
- Cabe en consumer GPU: no, por el tamano de 139 GiB no es posible en tarjetas individuales de consumo; el diseño esta orientado a nodos GB10 o clusters RTX Blackwell.
- Opciones de despliegue: motor propietario VeloEngine/veloGB10 (libreria custom). No se mencionan vLLM, llama.cpp, Ollama ni TGI. Los datos MoE usan contenedores TFP5 propietarios y los no-MoE safetensors.
- Latencia y throughput: no se publican valores de tokens por segundo. Si se indica que el arranque en caliente con TP=4 tarda unos 7,8 segundos y que la verificacion de shards con XXH3-128 es inferior a 1 segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash (base, BF16) | 220,3B | 1M | tencent-hy-license | Hugging Face (tencent/Hy4.1-flash) |
| Hy4.1-flash-VeloQ2-4.00bpw (esta ficha) | 220,3B en 139,24 GiB | 1M | tencent-hy-license | Hugging Face (doth4580) |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos de la misma categoria (MoE multimodal >200B con contexto de 1M) para una comparativa completa. La comparacion natural es con el modelo base tencent/Hy4.1-flash, cuya version BF16 ocupa 410,29 GiB frente a los 139,24 GiB del pack cuantizado, manteniendo la misma arquitectura y contexto.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse en ingles y chino, el comportamento en otros idiomas puede degradarse.
- Riesgo de alucinacion: inherente a modelos de este tamano; la cuantizacion a 4 bits puede degradar la precision en tareas muy sensibles, aunque no se publican evaluaciones de alucinacion.
- Limitaciones de idioma: solo se declaran ingles, chino y codigo; el castellano no esta soportado oficialmente.
- Restricciones de licencia: la licencia tencent-hy-license es propietaria de Tencent Hunyuan, no abierta; es necesario revisar los terminos en LICENSE antes de un uso comercial, y no se especifica en esta ficha si permite redistribucion o servicio gestionado.
- Requisitos de hardware muy especificos: el pack depende de kernels NVFP4 y capacidades de GPU Blackwell (GB10, RTX Blackwell, sm_121a); no hay despliegue documentado en arquitecturas anteriores.
- Formato propietario: usa contenedores binarios TFP5 y el motor VeloEngine, lo que limita la portabilidad a motores estandar como vLLM, llama.cpp u Ollama.
- Dependencia del base model: al ser una cuantizacion de tencent/Hy4.1-flash, todo el comportamiento y las restricciones del modelo original se heredan; no se aporta informacion sobre su entrenamiento ni evaluacion.
- Advertencia sobre las etiquetas think: no se menciona en la model card ningun uso de etiquetas think, por lo que no aplica su validacion.
- Hashes de integridad: la verificacion XXH3-128 precalculada es util en despliegue, pero si los shards se modifican o se parte el pack, los digests dejaran de coincidir.

## Enlaces
- Hugging Face: https://huggingface.co/doth4580/Hy4.1-flash-VeloQ2-4.00bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Paper: https://arxiv.org/abs/2612.01389
- Paper: https://arxiv.org/abs/2612.02036
