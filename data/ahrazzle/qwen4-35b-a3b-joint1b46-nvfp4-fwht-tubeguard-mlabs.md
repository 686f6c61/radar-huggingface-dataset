# ahrazzle/Qwen4-35B-A3B-Joint1b46-NVFP4-FWHT-TubeGuard-mlabs

## Resumen

SiliQwen4-35B-A3B-Joint1b46-NVFP4 es una copia cuantizada de 5,5625 bits por peso del modelo Qwen4-35B-A3B de Qwen, un modelo de mezcla de expertos (MoE) de gran tamano que procesa texto e imagenes y genera respuestas, donde solo un subconjunto de subredes expertas se activa por token. La release ha sido empaquetada por el autor ahrazzle a partir de los pesos originales, comprimiendo las capas de expertos enrutados a un formato de 4 bits con bloques de 6 valores (NVFP4) mientras que routers, atencion, encoder de vision, embeddings y cabeza de salida permanecen en 16 bits.

El modelo esta pensado para ejecutarse en una GPU de estacion de trabajo con al menos 32 GiB de VRAM y 48 GB de memoria de sistema, y para investigacion sobre cuantizacion de bajo bit en expertos, no como un modelo nuevo. Se carga mediante un loader de PyTorch sin dependencias incluido o con transformers estandar usando trust_remote_code=True, y el kernel CUDA fusionado para Blackwell se publica por separado. El compromiso declarado por el autor es una perplejidad WikiText-2 de 9,3132 frente a 9,2252 del original en 16 bits, con 22,2630 dB de relacion senal-cuantizacion-ruido y 88,75% de acuerdo top-1, mientras el backbone en GPU se reduce 2,45x hasta 26,954 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion Gated DeltaNet y QSA, encoder de vision y tabla de embeddings hasheada PLE |
| Parametros totales | 35B en el modelo base (32.212.254.720 parametros en las 10.240 proyecciones MoE enrutadas); recuento sin verificar |
| Parametros activos | A3B segun el nombre del modelo base (no disponible el desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 Joint1b x 4/6 (5,5625 bits por peso, micro-bloque b=16); routers, atencion, vision, embeddings y cabeza en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards, maximo 4,497 GB por shard) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos con 40 capas y 256 expertos por capa, con proyecciones MoE enrutadas que suman 32.212.254.720 parametros. Incluye bloques shared_expert, proyecciones de atencion Gated DeltaNet y QSA, un encoder de vision y una tabla PLE (hashed n-gram) de 160M x 128 en BF16 que ocupa 40,960 GB y permanece fijada en CPU. La release cuantizada no reentrena el modelo: parte de los pesos originales y aplica un esquema de compresion por bloques.

La innovacion tecnica principal es Joint1b: cada bloque de 16 pesos evalua dos codificaciones (NVFP4 4/6 bits sin rotar y una version rotada mediante transformada rapida de Walsh-Hadamard con media centrada) y conserva la de menor error, registrando la eleccion de 1 bit en una mascara empaquetada. Cada experto recibe su propia escala global ajustada a su rango de pesos. Se anade TubeGuard, un monitor en tiempo de ejecucion que observa el margen entre los dos tokens mas probables y marca los pasos inciertos (AUROC 0,9423, tau_cal=0,50). Los routers (41,943 MB), shared_expert, atencion, encoder de vision, normas, embeddings y LM head quedan bit-identicos en BF16 para no alterar que expertos visita cada token.

## Capacidades

- Generacion de texto y respuestas conversacionales en ingles.
- Procesamiento de imagenes y texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo heredados del modelo base (no se detallan capacidades especificas en la informacion disponible).
- Capacidad multimodal: encoder de vision mantenido en BF16.
- Monitor de incertidumbre TubeGuard para detectar tokens con margen top-2 bajo.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion en cuantizacion de bajo bit: el modelo permite estudiar el efecto de NVFP4 con seleccion por bloque (Joint1b) sobre la perplejidad y la tasa de cambio de router en un MoE real de 35B, comparando contra el original en BF16.
- Despliegue en estacion de trabajo con GPU de 32 GiB: al residir en 26,954 GiB de VRAM, cabe en GPUs como RTX 5090 o A6000 para experimentos de inferencia multimodal sin cluster.
- Analisis de incertidumbre en produccion: TubeGuard marca pasos con margen top-2 bajo (AUROC 0,9423) para que el sistema pida mas computo o revise la respuesta en puntos concretos.
- Evaluacion de modelos multimodales texto-imagen: el pipeline image-text-to-text permite prototipar tareas de descripcion o pregunta-respuesta sobre imagenes en ingles.
- Benchmarking de kernels Blackwell: el kernel CUDA fusionado publicado por separado permite medir latencia y throughput de inferencia NVFP4 en H200/B200.
- Estudio de tasas de cambio de router: con 47,50% de flips sobre 40 capas, sirve para analizar estabilidad de enrutamiento en MoE cuantizados.

## Benchmarks y rendimiento

| Metrica | Este modelo | Original BF16 |
|---|---|---|
| Perplejidad WikiText-2 | 9,3132 | 9,2252 |
| SQNR | 22,2630 dB | no aplica |
| Acuerdo top-1 | 88,75% | no aplica |
| Tasa de cambio de router | 47,50% (40 capas) | no aplica |
| AUROC TubeGuard | 0,9423 [0,9349, 0,9497] | no aplica |
| Carga en frio (H200) | 23,07 s | no disponible |
| VRAM residente | 26,954 GiB | 66,094 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que los benchmarks de vision y OCR quedan para trabajo posterior.

## Requisitos de hardware

- VRAM estimada: 26,954 GiB en GPU para el backbone cuantizado; el modelo base requiere 66,094 GiB en BF16.
- Memoria de sistema: aproximadamente 40,96 GB para la tabla PLE de embeddings en BF16 fijada en CPU, mas 48 GB recomendados de host.
- GPU recomendadas: H200 (carga en frio medida en 23,07 s), GPUs Blackwell con el kernel CUDA fusionado; cualquier GPU con al menos 32 GiB de VRAM.
- Cabe en GPU de consumo: si, en modelos con 32 GiB o mas (por ejemplo RTX 5090); no cabe en GPUs de 24 GiB.
- Opciones de despliegue: loader de PyTorch sin dependencias incluido, transformers con trust_remote_code=True, kernel CUDA fusionado para Blackwell publicado por separado.
- Latencia y throughput: no disponible (solo se reporta tiempo de carga en frio de 23,07 s en H200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM (cuantizado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen4-35B-A3B-Joint1b46-NVFP4 (este) | 35B MoE (A3B) | no disponible | 26,954 GiB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B MoE (A3B) | no disponible | 66,094 GiB | Apache 2.0 | Hugging Face |
| ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit | 35B MoE (A3B) | no disponible | 23,532 GiB | Apache 2.0 | Hugging Face |
| ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro | 35B MoE (A3B) | no disponible | 8 GiB (consumo) | Apache 2.0 | Hugging Face |

La release v3 logra menor VRAM (23,532 GiB) con perplejidad 9,7502, mientras que esta v4 prioriza menor perplejidad (9,3132) y menor tasa de cambio de router en 39/39 capas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente al modelo base; TubeGuard solo senala incertidumbre, no corrige errores.
- Limitaciones de idioma: solo ingles declarado.
- Limitaciones de contexto: longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0, uso comercial permitido segun la licencia del modelo base.
- Caveats para produccion: es una release de investigacion sobre cuantizacion, no un modelo nuevo; los benchmarks de vision y OCR no se han evaluado; requiere trust_remote_code=True o el loader incluido; la tabla PLE de 40,96 GB exige memoria de host; el kernel CUDA fusionado solo esta publicado para Blackwell; el recuento de parametros no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-Joint1b46-NVFP4-FWHT-TubeGuard-mlabs
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper referenciado: arxiv:2512.02010
- Releases previas del autor: ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro, ahrazzle/siliqwen4-v2-b2pro, ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit
