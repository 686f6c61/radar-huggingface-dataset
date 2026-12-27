# Bill09219/Qwen4-35B-A3B-QAT-3.5bit-MLX

## Resumen

Qwen4-35B-A3B-QAT-3.5bit-MLX es una cuantización de 3,5 bits (3b/4b) en formato MLX del modelo multimodal Qwen4-35B-A3B, publicada por el usuario Bill09219. Se trata de una variante QAT (quantization-aware training) con anclaje KL y post-entrenamiento mediante DPO y RFT, pensada especificamente para ejecutarse de forma nativa en Apple Silicon con 24 GB de memoria unificada. El repositorio ocupa 28,8 GB en disco, de los cuales la columna vertebral multimodal (`backbone`) residente en memoria son 17,24 GB y el resto corresponde a la tabla `ple4` de 11,52 GB que se transmite desde SSD con una caché de 128 MB en RAM.

El objetivo del modelo es ofrecer una alternativa de baja precision que evite pesos de 2 bits en las 40 capas principales, use escalas nativas en BF16 en 876/876 tensores y mantenga calidad proxima al modelo profesor BF16 (segun el autor, mejora la perplejidad del profesor en 8/8 dominios). Sirve tanto para inferencia de texto con razonamiento y codigo como para tareas multimodales de tipo image-text-to-text, con soporte declarado para flujos agénticos.

Su relevancia actual radica en que demuestra que es posible ejecutar un modelo MoE multimodal de aproximadamente 35B parametros totales con tan solo 3B activos en un Mac de 24 GB, dejando 7-9 GB libres para el sistema operativo y otras aplicaciones, con throughput medido de 170,8 tokens/s en texto y 153,9 tokens/s en multimodal sobre un M5 Pro. La licencia Apache 2.0 facilita su uso comercial, aunque los datos de entrenamiento y evaluacion proceden exclusivamente de la model card del autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) basada en transformer, con capas de vision y proyeccion imagen-texto; cuantizacion QAT KL-anchored |
| Parametros totales | no disponible (el nombre del modelo indica 35B, pero los datos de parametros no estan verificados) |
| Parametros activos | no disponible (el nombre del modelo indica A3B, es decir, aproximadamente 3B activos) |
| Longitud de contexto | no disponible (la model card menciona configuraciones de 96K y 256K en los modos medidos) |
| Tipos de cuantizacion | 3,5 bits (combinacion de 3b y 4b en capas principales), escalas nativas BF16, sin pesos de 2 bits en las 40 capas principales |
| Idiomas soportados | no disponible (la model card incluye chino en los benchmarks de throughput) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal con torre de vision y pipeline image-text-to-text. La cuantizacion aplica QAT con anclaje KL sobre las capas del mezclador de expertos: segun la model card, las 40 capas principales no contienen pesos de 2 bits, usando 3 bits y 4 bits con escalas nativas en BF16 (876/876 escalas en BF16, 0 en F16). El `lm_head`, las capas QSA y el embedding se mantienen en 6 bits, y la torre de vision permanece en BF16. La tabla `ple4` de 11,52 GB (4 bits en g64) se transmite desde SSD con una caché de 128 MB en RAM, lo que permite reducir el footprint residente a 17,24 GB.

El post-entrenamiento combina DPO, RFT (rejection fine-tuning) y una etapa de KL-anchored QAT. Segun el autor, el resultado supera la perplejidad de referencia del profesor BF16 en 8 de 8 dominios, con un Top-1 del 92,50% y una divergencia KL64 de 0,0531. Se recomienda emparejar el modelo con el draft model oficial incoai/Qwen4-35B-A3B-DFlash2 para decodificacion especulativa. Los datos de entrenamiento concretos (tokens, composicion del dataset, fases de RLHF o DPO) no estan detallados en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Generacion y comprension de codigo, con evaluacion publicada en LiveCodeBench v6 (subconjunto de 35 problemas).
- Capacidades multimodales image-text-to-text: la pipeline declarada es image-text-to-text y la torre de vision se mantiene en BF16.
- Razonamiento de multiples pasos y flujos agénticos (la model card menciona "agentic" y un harness DeepSeek, DSH, con recomendaciones de uso).
- Soporte de modos de esfuerzo (`effort=high` en el benchmark de codigo).
- Soporte multilingue parcial segun los benchmarks de throughput que incluyen chino.
- Compatibilidad con decodificacion especulativa mediante un draft model externo (incoai/Qwen4-35B-A3B-DFlash2).
- Capacidad de razonamiento estructurado en salida JSON, con throughput medido especificamente para JSON (245,1 tokens/s en M5 Pro).

## Casos de uso

- Asistente de codigo local en Mac de 24 GB: el modelo ejecuta un bucle de generacion y revision de codigo con LiveCodeBench v6 en el 77,14% de un subconjunto de 35 problemas, adecuado para desarrolladores que trabajan sin conexion con un portatil Apple Silicon.
- Analisis de capturas y diagramas en flujos de ingenieria: la pipeline image-text-to-text permite pasar imagenes (diagramas de arquitectura, capturas de error, tablas) junto con texto y obtener explicaciones, con un modo multimodal medido a 153,9 tokens/s en M5 Pro.
- Agentes autonomos con multiples pasos: la model card documenta practicas para Harness DeepSeek (DSH) multi-turno, lo que permite encadenar llamadas de herramienta y razonamiento en local, reduciendo dependencia de servicios en la nube.
- Generacion estructurada JSON para integraciones de backend: el modelo alcanza 245,1 tokens/s generando JSON en M5 Pro, util en pipelines que requieren respuestas parseables y baja latencia.
- Atencion al cliente o asistencia tecnica interna con contexto largo: las configuraciones medidas (96K y 256K de contexto) permiten manejar conversaciones extensas y documentos largos en un Mac con 24 GB.
- Revision de codigo automatizada en pre-commit o CI local: el modelo puede ejecutarse en un Mac de desarrollo para revisar diffs y sugerir cambios antes de abrir un pull request.
- Investigacion de modelos MoE cuantizados: sirve como referencia QAT reproducible (con codigo en un repositorio GitHub del autor) para estudiar el impacto de cuantizaciones de 3-4 bits con escalas BF16 en Apple Silicon.

## Benchmarks y rendimiento

Los datos disponibles proceden de la model card del autor y no estan verificados de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| Hard30 (temp=0,0) | 29/30 (96,67%) a 176,4 tokens/s | Comparado con Community Q4 22,5 GB: 29/30 |
| LiveCodeBench v6 (subconjunto LCB-35, effort=high) | 27/35 (77,14%) | Easy 12/12, Medio 7/8, Dificil 8/15; Flagship en el mismo subconjunto: 25/35 |
| Fidelidad KL-QAT en 8 dominios | 92,50% Top-1 (KL64=0,0531) | Mejora el PPL del profesor BF16 en 8/8 dominios |
| Throughput texto (M5 Pro 307 GB/s, 100% residente) | 170,8 tokens/s | Modo 96K, 18G, off |
| Throughput multimodal (M5 Pro, equilibrado) | 153,9 tokens/s | Modo 256K, 18G, auto |
| Throughput JSON (M5 Pro) | 245,1 tokens/s | Medido en modo texto |
| Throughput Ultra-Headroom (M5 Pro) | 119,4 tokens/s | Modo 256K, 16G, auto |

No hay resultados publicados para benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: 17,24 GB de backbone residente en memoria, con 28,76 GB de disco total (el resto es la tabla `ple4` transmitida desde SSD). En un Mac de 24 GB deja aproximadamente 7-9 GB libres para macOS y otras aplicaciones.
- GPU recomendadas: Apple Silicon con memoria unificada. La model card reporta mediciones reales en M5 Pro (307 GB/s) y proyecciones lineales teoricas para M4 Pro (273 GB/s), M5 (153 GB/s), M4 (120 GB/s) y M1-M3 (100 GB/s).
- Cabe en GPU de consumo: si, en Macs de 24 GB (por diseno) y en Macs de 32 GB o 48 GB o superiores con la variante 4,5 bits del autor. No hay datos para GPU NVIDIA consumer en la informacion disponible.
- Opciones de despliegue: MLX (libreria nativa del repositorio) y el ecosistema "Splash" referenciado en la model card (Splash 1.8.1). Se recomienda el draft model incoai/Qwen4-35B-A3B-DFlash2 para decodificacion especulativa.
- Latencia y throughput estimados: 170,8 tokens/s en texto 100% residente en M5 Pro; 153,9 tokens/s en multimodal; 119,4 tokens/s en modo Ultra-Headroom; 245,1 tokens/s generando JSON en modo texto. En M1-M3 las proyecciones del autor indican 55,6 tokens/s en texto residente y 38,9 tokens/s en modo Ultra-Headroom.

## Comparativa con modelos similares

| Modelo | Memoria/disco | Precision | Calidad (Hard30 / LCB-35) | Throughput (M5 Pro) | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-3.5bit-MLX (este) | 17,24 GB / 28,76 GB | 3,5 bits sin 2-bit en 40 capas | 29/30 (96,7%) / 27/35 (77,14%) | 170,8 tokens/s texto | Apache 2.0 |
| Qwen4-35B-A3B-DPO-4.5bit-MLX | 23,50 GB / 35,02 GB | 4,5 bits (pure g64) | 30/30 (100%) / 61,71% en LCB v6 completo (175 problemas) | 144,1 tokens/s | Apache 2.0 |
| Qwen4-35B-A3B-QAT-2.6bit-MLX | 13,56 GB / 25,08 GB | 2,6 bits | 30/30 (100%) / 20/35 (57,14%) | 147,2 tokens/s texto (16 GB) | Apache 2.0 |
| Qwen4-35B-A3B (base, BF16) | no disponible | BF16 (profesor) | Referencia de PPL; este modelo lo supera en 8/8 dominios segun el autor | no disponible | Apache 2.0 |

Los tres modelos cuantizados de la suite del autor forman un continuo: mas precision implica mayor footprint y ligeramente menor throughput; este modelo intermedio maximiza throughput y deja mas memoria libre que la variante de 4,5 bits.

## Limitaciones y advertencias

- Los resultados de calidad, throughput y benchmarks publicados proceden de la model card del autor y no se han verificado de forma independiente.
- Las cifras de throughput para M4 Pro, M5, M4 y M1-M3 son proyecciones teoricas lineales (BW/307), no mediciones reales.
- El benchmark de codigo se realizo sobre un subconjunto de 35 problemas (LCB-35) y no es directamente comparable con evaluaciones sobre el conjunto completo de 175 problemas.
- La cuantizacion de 3,5 bits puede introducir degradacion fuera de los 8 dominios evaluados por el autor; no hay datos sobre idiomas distintos del ingles y el chino.
- El modelo depende de MLX y Apple Silicon: no hay soporte declarado para vLLM, llama.cpp o GPU NVIDIA en la informacion disponible.
- El modelo tiene un unico tensor de 2 bits (capa auxiliar `mtp.layers.0` del MoE), que la model card indica que DFlash2 no utiliza; conviene revisar su uso si se cambia de draft model.
- Riesgo de alucinacion y sesgos no documentados en la informacion disponible; deberia validarse en los casos de uso concretos antes de produccion.
- Licencia Apache 2.0: permite uso comercial siempre que se respeten las condiciones de atribucion y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad todavia no ha validado el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-3.5bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Apple Silicon Precision Suite: https://huggingface.co/collections/Bill09219/qwen4-35b-a3b-apple-silicon-precision-suite-6b310aed16faac3c93c276db
- Repositorio GitHub del autor: https://github.com/heerte869-droid/qwen4-mlx-qat
- Variante 4,5 bits: https://huggingface.co/Bill09219/Qwen4-35B-A3B-DPO-4.5bit-MLX
- Variante 2,6 bits: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-2.6bit-MLX
- Draft model recomendado: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
