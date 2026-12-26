# doth4580/Hy4-flash-VeloQ1-2.00bpw-Speed

## Resumen
Hy4-flash-VeloQ1-2.00bpw-Speed es un paquete de cuantizacion hibrida de tipo variable-rate, calibrada con Hessian, del modelo multimodal tencent/Hy4-flash. Lo publica el usuario doth4580 en Hugging Face bajo la metodologia VeloQ1 y el runtime VeloEngine. El modelo base es un transformer MoE multimodal con LatentMoE, atencion MLA con compresion de indice (sparse MLA) y ventana deslizante de 512 tokens (SWA-512), que combina codificacion de estado y capas densas.

La variante Speed aplica cuantizacion Asym-TFQ5 a 2.00 bits por peso (bpw) en las capas LatentMoE enrutadas, CHALICE-NVFP4 en el MLP denso con fallback automatico a BF16, y mantiene en BF16/FP32 las proyecciones criticas (MLA con Gate, iHC de 4 flujos, proyecciones Engram, el ViT de 27 capas y el decodificador especulativo DFly2). El objetivo es permitir la ejecucion de un modelo de aproximadamente 220.300 millones de parametros totales en hardware de baja capacidad de memoria, como una unica NVIDIA DGX Spark (GB10, 128 GiB de memoria unificada), reduciendo el backbone de 313,81 GB a 53,91 GB en disco (5,82 veces menor).

Resulta relevante ahora porque demuestra que un MoE multimodal de contexto 1M puede servir en hardware de escritorio o edge con un formato de cuantizacion especializado y un runtime optimizado (VeloEngine v0.9.0+), con capacidades de decodificacion especulativa y vision integradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (LatentMoE con MLA comprimida-espaciada y SWA-512, 4-stream iHC, ViT de 27 capas, decodificador DFly2) |
| Parametros totales | 220,3 B (155,5 B backbone + 63,5 B Engram + 0,43 B ViT + 0,85 B DFly2) |
| Parametros activos | 11,3 B (texto, top-16 sobre 512 expertos + 1 compartido) |
| Longitud de contexto | 1M (entrenamiento); 327.680 tokens en runtime con VeloEngine |
| Tipos de cuantizacion | Asym-TFQ5 a 2.00 bpw (routed LatentMoE), CHALICE-NVFP4 (MLP denso con fallback BF16), BF16/FP32 (MLA con Gate, iHC, Engram, ViT, DFly2) |
| Idiomas soportados | Ingles, chino y codigo (segun tags) |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (containers VeloQ1 `.tffp5` para capas MoE + safetensors para el resto) |

## Arquitectura y entrenamiento
El modelo base tencent/Hy4-flash tiene 42 capas: 12 bloques de Compressed-Indexer Sparse MLA y 30 de SWA-512 MLA. Emplea un LatentMoE con 512 expertos y top-16 mas un experto compartido, 4 flujos de iHC (interleaved Hyper Connections), una capa Engram de 4 niveles y una torre de vision ViT de 27 capas. El decodificador especulativo DFly2 de 5 capas se incluye de forma opcional para acelerar la generacion. No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO.

La cuantizacion VeloQ1 combina una trellis de bitshift de L = 16 con cuantizacion asimetrica TFQ5 (variables rate), calibrada por matrices Hessian, mas RTAQ, CMPQ, JointQ y GHA. Utiliza una tabla LUT gaussiana PWV5 v5 de 2048 entradas (16 KiB, verificada con XXH64). Las capas sensibles se mantienen en BF16/FP32, y el MLP denso usa CHALICE-NVFP4 con QDA de autofallback. No hay datos publicados sobre los datos de entrenamiento del modelo base dentro de la informacion disponible.

## Capacidades
- Generacion de texto conversacional y razonamiento multi-turno con contexto largo.
- Capacidades multimodales image-text-to-text (torre ViT de 27 capas integrada).
- Generacion de codigo (tag explicito `code`).
- Soporte de decodificacion especulativa sin reentrenamiento mediante el DFly2 de 5 capas.
- Modo thinking mediante etiquetas think en la plantilla de chat nativa.
- Errores: no se especifica tool calling ni function calling en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con hasta 327.680 tokens de contexto en VeloEngine, con cache de prefijo persistente.
- Analisis de documentos extensos e imagenes combinadas: la torre ViT y el contexto de 327.680 tokens permiten procesar informes con graficos, tablas o figuras junto a texto.
- Generacion de codigo asistida en local: el tag `code` y el throughput de 42 tok/s en GB10 lo hacen viable para asistentes de programacion en una estacion de trabajo individual.
- Prototipado multimodal en hardware edge: cabe en una DGX Spark (GB10) con ~70 GiB libres, ideal para laboratorios o desarrolladores sin acceso a H100.
- Investigacion de cuantizacion y formatos alternativos: util como referencia para evaluar TFQ5, NFVP4 y VeloQ1 frente a BF16.
- Razonamiento con contexto largo en legal, financiero o medico: la ventana de 327.680 tokens permite analizar contratos o expedientes completos.
- Despliegue escalado en cluster: mediante TP = 2, 4 u 8 con RoCEv2 y hasta 76 tok/s en TP = 2 con concurrencia 8.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K o equivalentes) en la informacion proporcionada. Los unicos datos de rendimiento publicados son mediciones de throughput en VeloEngine v0.9.0 sobre DGX Spark GB10:

| Configuracion | Decodificacion | Throughput |
|---|---|---|
| TP=1, GB10, T=0.0 | 26,0 tok/s | - |
| TP=1, GB10, T=0.7 Code | 29,4-42,0 tok/s | c=2: 35,9; c=4: 42,3; c=8: 45,9 tok/s |
| TP=2, GB10, T=0.0 | 45,9 tok/s | - |
| TP=2, GB10, T=0.7 Code | 63,5 tok/s | c=2: 60,1; c=4: 70,5; c=8: 76,0 tok/s |
| ViT 1024x1024, TP=2 | 1,77 s (procesamiento) | - |

## Requisitos de hardware
- VRAM estimada: ~53,91 GB en disco; ~70+ GiB libres en GB10 para KV cache y prefijos persistentes con contexto 256K-1M.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a, arquitectura Blackwell) es la referencia oficial. Tambien escala en cluster TP=2 (~25 GiB/rank), TP=4 (~13 GiB/rank) y TP=8 (~6,3 GiB/rank).
- Cabe en GPU de consumo: no disponible; se disena explicitamente para GB10 y clusters, no para RTX 4090u otras consumer (el kernel CHALICE-NVFP4 y el runtime VeloEngine apuntan a sm_121a/Blackwell).
- Despliegue: VeloEngine v0.9.0+ (comando `velo_inference`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks. ViT 1024x1024 en 1,77 s con TP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| doth4580/Hy4-flash-VeloQ1-2.00bpw-Speed | 220,3 B totales / 11,3 B activos | 1M (327.680 en runtime) | tencent-hy-license | Variante Speed, 53,91 GB en disco |
| doth4580/Hy4-flash-VeloQ1-3.35bpw-Quality | 220,3 B totales / 11,3 B activos | 1M | tencent-hy-license | Variante Quality, 73,72 GiB, W_SNR 18,21 dB, H_SNR 23,19 dB |
| tencent/Hy4-flash (base BF16) | 220,3 B totales / 11,3 B activos | 1M | tencent-hy-license | 440,53 GB raw BF16 |
| Otros MoE multimodales de tamaÃ±o similar | no disponible | no disponible | no disponible | No aportados en la informacion |

## Limitaciones y advertencias
- La cuantizacion a 2.00 bpw penaliza la calidad frente al BF16 original y a la variante Quality 3.35 bpw; la ficha no incluye metricas de degradacion (W_SNR, H_SNR) para esta variante Speed.
- El runtime requerido (VeloEngine v0.9.0+) es un proyecto propio del autor, sin soporte mainstream en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Los kernels CHALICE-NVFP4 apuntan a arquitecturas Blackwell (sm_121a) y GB10; no se garantiza su funcionamiento en generaciones anteriores.
- Sesgos y tasas de alucinacion no documentados en la informacion disponible.
- El idioma se limita a ingles, chino y codigo; el rendimiento en castellano real puede ser inferior al no aparecer en el reparto linguistico.
- Licencia tencent-hy-license: se trata de una licencia no estandar, restrictiva; se deben revisar los terminos de uso comercial antes de produccion.
- Los datos de rendimiento provienen del propio autor; no hay verificacion externa independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/doth4580/Hy4-flash-VeloQ1-2.00bpw-Speed
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Variante Quality: https://huggingface.co/doth4580/Hy4-flash-VeloQ1-3.35bpw-Quality
- Metodologia VeloQ1: https://veloengine.ai/veloq.html
- Repositorio VeloEngine: https://github.com/sf-stav/VeloEngine
- Papers asociados (referencias en tags): arxiv:2612.02036, arxiv:2612.01389, arxiv:2611.22019
