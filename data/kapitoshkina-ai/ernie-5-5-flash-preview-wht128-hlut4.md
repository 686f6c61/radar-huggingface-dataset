# kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4

## Resumen

ERNIE-5.5-Flash-Preview-WHT128-HLUT4 es una cuantizacion de 4 bits del checkpoint maestro BF16 de Baidu `baidu/ERNIE-5.5-Flash-Preview`, publicada por el usuario `kapitoshkina-ai`. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 299.567.118.278 parametros totales, del cual el autor declara 14B parametros activos por token. El modelo base pertenece a la familia ERNIE 5.5 de Baidu y esta orientado a generacion de texto en ingles y chino, con una ventana de contexto declarada de 1.048.576 tokens.

La relevancia de esta publicacion no reside en el modelo en si, sino en el esquema de cuantizacion y el empaquetado de cumplimiento normativo que anade el autor: cuantizacion W4A16 derivada de BF16 con acumulador FP32, transformada de Walsh-Hadamard de 128 puntos y tabla de busqueda Lloyd-Max de 4 bits (WHT128-HLUT4), junto con un denominado `iso-audit-pack/` que incluye SBOM CycloneDX 1.5, firmas post-cuanticas SLH-DSA (FIPS 205) y documentacion de historia de diseno. El autor afirma preservar el backbone no-experto, el indexador disperso DSA y la cache KV completa en BF16/FP32 sin cuantizar.

El repositorio ocupa 331,2 GB e incluye pesos en safetensors. La libreria declarada es `bespoke-ernie55-cpp17`, un motor propio en C++17 sin dependencias de Python, con soporte declarado para AMD gfx906 (MI50), Tenstorrent Blackhole P150A, Google Cloud TPU v6e y NVIDIA Blackwell SM120/SM121a. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas backbone + 3 capas draft DSpark), atencion dispersa DSA con FlashIndexer |
| Parametros totales | 299.567.118.278 |
| Parametros activos | 14B (declarado por el autor) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), acumulador FP32, esquema WHT128-HLUT4 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | baidu/ERNIE-5.5-Flash-Preview-BF16 |
| Tamano del repositorio | 331,2 GB |
| Descargas | 2.314 |
| Fecha de creacion | 2026-11-25 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 42 capas de backbone y 3 capas draft adicionales del esquema DSpark para decodificacion especulativa multi-token. Segun la model card, las 3 capas draft contienen 23.040 expertos enrutados. La atencion emplea un mecanismo disperso denominado DSA (Dynamic Sparse Attention) con un indexador de 8 cabezas (FlashIndexer). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original de Baidu.

La cuantizacion se aplica exclusivamente a los tensores de expertos: el autor declara que el backbone no-experto, el indexador DSA y la cache KV completa de 1M tokens permanecen en BF16/FP32 sin cuantizar. El esquema WHT128-HLUT4 combina una transformada de Walsh-Hadamard de 128 puntos con una tabla de cuantizacion Lloyd-Max de 4 bits derivada por descomposicion LDLQ (Cholesky). El autor reporta una divergencia KLD de 0,012301 nats sobre el vocabulario completo y una relacion senal-ruido de cuantizacion (SQNR) media de 19,3858 dB. El motor de inferencia es un binario C++17 propio, sin ficheros Python, con enlace estatico y sin salida de red en tiempo de enlace (zero-egress).

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento multi-paso con contexto de hasta 1.048.576 tokens.
- Decodificacion especulativa mediante las 3 capas draft DSpark del modelo base.
- Atencion dispersa DSA para eficiencia en contextos largos.
- Inferencia determinista y reproducible bit a bit (declarado por el autor).
- Ejecucion en entornos aislados (air-gapped) sin salida de red.
- Soporte declarado de multiples backends de hardware: AMD gfx906, Tenstorrent Blackhole, Google TPU v6e y NVIDIA Blackwell SM120/SM121a.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros tecnicos completos, expedientes o historiales en una sola pasada sin fragmentacion, aprovechando la cache KV completa en BF16.
- Generacion de codigo asistida en pipelines aislados: el motor C++17 sin Python y sin salida de red permite integrar el modelo en entornos de CI/CD con requisitos de aislamiento estricto.
- Procesamiento bilingue ingles-chino: adecuado para traduccion, resumen y generacion en pares de idiomas en y zh, los dos unicos declarados.
- Despliegue en infraestructura no convencional: el soporte declarado para Tenstorrent Blackhole y TPU v6e permite ejecutar el modelo en aceleradores alternativos a NVIDIA, util para diversificar la cadena de suministro.
- Escenarios de cumplimiento normativo estricto: el `iso-audit-pack/` con SBOM, firmas FIPS 205 y documentacion de historia de diseno facilita la trazabilidad en auditorias de software regulado.
- Investigacion en cuantizacion: el esquema WHT128-HLUT4 con metricas KLD y SQNR publicadas sirve como referencia reproducible para estudiar el impacto de la cuantizacion 4 bits en modelos MoE de gran escala.
- Inferencia determinista en entornos clinicos o de metrologia: el autor orienta el paquete a soporte a la decision clinica y metrologia, donde la reproducibilidad bit a bit es un requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta metricas de cuantizacion y de rendimiento del motor de inferencia:

| Metrica | Valor |
|---|---|
| KLD sobre vocabulario completo (expertos) | 0,012301 nats |
| SQNR media | 19,3858 dB |
| Restauracion de cache `.kvblk` en DDR4 | 2.689M tok/s |
| Prefill M=2048 por encima de 507K tokens | 619,6 tok/s (2,43x) |
| Prefill por chunks por encima de 532K tokens | 579,7 tok/s |
| Decodificacion en vivo (pico) | 44,05 tok/s (80,9% SA) |
| Decodificacion en vivo por encima de 533K tokens | 37,58 tok/s |

Estas cifras corresponden al motor propio del autor sobre el hardware declarado y no son comparables directamente con implementaciones estandar.

## Requisitos de hardware

- VRAM estimada: el repositorio de pesos ocupa 331,2 GB, por lo que la inferencia requiere al menos esa capacidad agregada en memoria de acelerador o un esquema de offload a memoria del sistema.
- El autor documenta despliegue sobre 5x AMD Instinct MI50 (gfx906) con 2x Tenstorrent Blackhole P150A, sobre Google Cloud TPU Trillium v6e-8 y sobre 2x NVIDIA RTX PRO 6000 SM120 mas 2x DGX Spark SM121a.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) por el tamano total del checkpoint.
- Opciones de despliegue: exclusivamente el motor propio `bespoke-ernie55-cpp17` (C++17) documentado por el autor. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; las cifras publicadas corresponden a la configuracion de hardware del autor.

## Comparativa con modelos similares

No disponible. No se dispone de datos de benchmarks del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion rigurosa de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-WHT128-HLUT4 | 299,6B totales / 14B activos | 1M | Apache-2.0 | safetensors (W4A16) |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | no disponible | 1M (declarado) | Apache-2.0 | safetensors (BF16) |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declaran ingles y chino como idiomas soportados; el rendimiento en castellano no esta documentado.
- No se han publicado evaluaciones de calidad (benchmarks estandar) del modelo cuantizado ni del base en la informacion disponible, por lo que el impacto real de la cuantizacion en tareas downstream es desconocido.
- El esquema de cuantizacion es propietario y solo es compatible con el motor C++17 del autor; no hay soporte declarado en ecosistemas estandar como vLLM, llama.cpp o transformers.
- Las metricas de rendimiento publicadas (KLD, SQNR, throughput) provienen del propio autor y no han sido verificadas de forma independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- El modelo base puede arrastrar sesgos de sus datos de entrenamiento, no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el cumplimiento de las certificaciones y marcos regulatorios citados (ISO, FDA QMSR, EO 14363) es una declaracion del autor y requeriria auditoria independiente.
- El repositorio de 331,2 GB y la dependencia de hardware poco comun (gfx906, Tenstorrent, TPU v6e) limitan su adopcion en infraestructura convencional.
- No se documenta soporte de tool calling ni de agentes, lo que restringe su uso en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Repositorio del motor C++17 (AMD/Tenstorrent): https://github.com/bespokeontology/ernie55-flash-preview-wht128-hlut4
- Repositorio TPU: https://github.com/bespokeontology/ernie55-flash-preview-tpu
- Repositorio NVIDIA Blackwell: https://github.com/bespokeontology/ernie55-flash-preview-cuda-spark
- Executive Order 14363 (Genesis Mission): https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/
