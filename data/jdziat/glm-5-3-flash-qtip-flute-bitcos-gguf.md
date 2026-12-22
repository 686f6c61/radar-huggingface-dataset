# jdziat/GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF

## Resumen

GLM-5.3-Flash es un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por Z.ai (zai-org), con 314.000 millones de parámetros totales y una arquitectura híbrida de atención GDN/DSA sobre 288 expertos sin podar. Esta ficha corresponde a una colección de builds GGUF cuantizados y post-entrenados publicada por el usuario jdziat bajo el identificador `jdziat/GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF`, que reempaqueta el modelo base `zai-org/GLM-5.3-Flash` en formatos de compresión agresiva (FLUTE 4 bits, QTIP 2 bits, BITCOS ternario, PolarQuant, SpQR y k-quants clásicos) con el objetivo de hacer viable su despliegue en hardware de 96 GB o configuraciones multi-GPU de gama alta.

La relevancia de esta publicación radica en que demuestra que un modelo de 314B parámetros puede comprimirse hasta 83,72 GiB manteniendo un rendimiento competitivo en tareas de código: la variante FLUTE4-RLVR alcanza un 77,71 % en LiveCodeBench v6, a 2,8 puntos de la versión FP8 completa de 314 GiB y con la mitad del tamaño. El repositorio incluye además una cabeza de decodificación especulativa MTP emparejada y requiere el runtime Newt, ya que `llama.cpp` upstream no soporta estos formatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención GDN/DSA (MLA absorbido nope-only + k-pool DSA), 288 expertos sin podar, MTP |
| Parámetros totales | 314B (205.386.449.990 según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de despliegue usan `-c 16384`) |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M, PolarQuant AllPQ4_1 (4,125 bpw), FLUTE 4-bit, QTIP 2-bit con healing, BITCOS ternario, SpQR, IQ2_XXS |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (multi-shard, shards < 45 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 314B parámetros con 288 expertos y atención híbrida GDN/DSA, que combina atención lineal (gated delta network) con atención dispersa DSA y MLA absorbido nope-only. Incluye niveles nativos de esfuerzo de razonamiento (`reasoning_effort_levels`) y una cabeza MTP (multi-token prediction) para decodificación especulativa.

El post-entrenamiento aplicado por el autor del repositorio comprende SFT con EP=8, DQ-OPD/EOPD, RLVR online con DAPO y WiSE-FT. Las variantes cuantizadas incorporan técnicas específicas: FLUTE 4-bit, QTIP 2-bit con 80 pasos de healing, BITCOS con densidad cero (ternario), bypass Super-Expert (SE4/Top-8 SE), SpQR, sesgo de canal plegado KBVQ y PolarQuant con transformada de Hadamard de escala única. La variante QTIP2-Healed recupera un +70,81 % de la brecha KL respecto a la cuantización de 2 bits sin healing.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento configurable mediante `--reasoning-budget N` y etiquetas think nativas.
- Generación de código de alta calidad: 77,71 % en LiveCodeBench v6 con la variante FLUTE4-RLVR.
- Resolución de problemas de programación en tres niveles de dificultad (Easy, Medium, Hard).
- Decodificación especulativa multi-token mediante la cabeza MTP emparejada (`GLM-5.3-Flash-MTP-Q8_0.gguf`).
- Capacidades de agente y razonamiento multi-paso implícitas en el entrenamiento RLVR, aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el modelo es text-only según la model card).

## Casos de uso

- Generación de código en producción: la variante FLUTE4-RLVR ofrece un 96,95 % en HumanEval y un 96,83 % en MBPP, adecuada para asistentes de código integrados en IDE o pipelines de revisión automática.
- Despliegue en una única GPU de 96 GB: la variante BITCOS-Hybrid ocupa 83,72 GiB (86,8 GiB de VRAM con `-ngl 99 -fa on`), lo que permite servir el modelo en una RTX PRO 6000 96 GB con unos 9 GiB libres.
- Servicio de inferencia de bajo coste con 2 bits: la variante QTIP2-Healed (99,31 GiB) mantiene un 68 % en LiveCodeBench v6 y un 96,2 % en Coding-26 High, útil cuando el presupuesto de VRAM es de 128-192 GB unificados.
- Aceleración de latencia mediante decodificación especulativa: emparejar cualquier variante con la cabeza MTP Q8_0 (8,62 GiB) reduce el coste por token en cargas interactivas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece siete variantes del mismo modelo base con métricas publicadas, lo que permite estudiar la relación entre bits por peso y calidad en modelos MoE de gran escala.
- Investigación en compresión de modelos: las técnicas FLUTE, QTIP, BITCOS, PolarQuant y SpQR aplicadas sobre 288 expertos sirven como referencia reproducible para experimentos de cuantización extrema.
- Atención al cliente o chat multi-turno en inglés y chino: el modelo soporta conversación y contexto configurable (16K en los ejemplos), aunque la longitud máxima no está documentada.

## Benchmarks y rendimiento

| Variante | Tamaño | LiveCodeBench v6 | HumanEval / HE+ | MBPP / MBPP+ | Coding-26 High |
|---|---:|---:|---:|---:|---:|
| FLUTE4-RLVR | 159,71 GiB | 77,71 % (97,67 % Easy, 88,46 % Medium, 60,00 % Hard) | 96,95 % / 92,68 % | 96,83 % / 82,28 % | no disponible |
| QTIP2-Healed-RLVR | 99,31 GiB | 68,00 % (100,00 % Easy, 80,77 % Medium) | 95,12 % / 88,41 % | 93,92 % / 79,89 % | 25/26 (96,2 %) |
| BITCOS-Hybrid-RLVR | 83,72 GiB | no disponible | no disponible | no disponible | 22/26 |
| Referencia FP8 completa | 314 GiB | ~80,5 % (inferido: FLUTE4 a 2,8 pts) | no disponible | no disponible | no disponible |

Las métricas se obtuvieron con modo de pensamiento `Max` y parámetros de muestreo `T=1.0, top_p=0.95`. La variante FLUTE4-RLVR registró solo 5 truncamientos en 175 tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 86,8 GiB (BITCOS-Hybrid, con `-ngl 99 -fa on`) hasta 310,31 GiB (Q8_0).
- GPU recomendadas por variante: 4× 96 GB, 3× H200 o 512 GB unificados para Q8_0; 3× 96 GB o 2× H200 para Q6_K; 3× Strix Halo o 2× 96 GB+ para Q4_K_M y AllPQ4_1; 2× 64-96 GB o 1× H200 para QTIP2-Healed; una sola GPU de 96 GB (RTX PRO 6000) para BITCOS-Hybrid.
- Cabe en GPU consumer: no en GPUs de consumo convencionales (RTX 4090 24 GB); requiere al menos 96 GB de VRAM o memoria unificada de 128-192 GB.
- Opciones de despliegue: runtime Newt (obligatorio para los formatos FLUTE, QTIP, BITCOS, SpQR y Super-Expert), con `llama-cli` y `llama-server` compatibles según la model card. `llama.cpp` upstream no soporta estos formatos.
- Latencia y throughput: no disponibles; la decodificación especulativa con la cabeza MTP Q8_0 está pensada para acelerar la generación multi-token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash (este repo, FLUTE4) | 314B totales (MoE, 288 expertos) | no disponible | MIT | GGUF multi-shard, runtime Newt |
| GLM-5.3-Flash base (zai-org) | 314B totales | no disponible | MIT | FP8/BF16 en Hugging Face |
| Modelos comparables de 300B+ MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el entrenamiento en inglés y chino puede implicar un rendimiento inferior en otros idiomas.
- Riesgo de alucinación: no cuantificado en la model card; como todo modelo generativo de gran escala, requiere validación en producción.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; la longitud máxima de contexto no está documentada y los ejemplos usan 16K tokens.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; conviene verificar las condiciones del modelo base `zai-org/GLM-5.3-Flash`.
- Dependencia de runtime: los formatos FLUTE, QTIP, BITCOS, SpQR y Super-Expert no funcionan en `llama.cpp` upstream; es obligatorio usar Newt, lo que limita la portabilidad.
- Tamaño del repositorio: 2.487,3 GB en total; cada variante debe descargarse por shards (< 45 GB) en el mismo directorio.
- Degradación por cuantización: la variante de 2 bits pierde aproximadamente 9,7 puntos en LiveCodeBench v6 respecto a FLUTE4-RLVR (68,00 % frente a 77,71 %).
- Fecha de creación del repositorio: 16 de diciembre de 2026; el modelo base y las técnicas aplicadas son recientes y pueden carecer de validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jdziat/GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Runtime Newt (releases): https://github.com/jdziat/newt/releases
- Resultado de búsqueda web no relacionado con el modelo (HackRF): https://www.reddit.com/r/hackrf/comments/kmk3no/hackrf_firmware_flashing_issue_solution/
