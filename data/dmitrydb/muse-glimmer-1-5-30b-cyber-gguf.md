# DmitryDB/Muse-Glimmer-1.5-30B-Cyber-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Cyber-GGUF es un conjunto de cuantizaciones GGUF calibradas con imatrix del modelo sergiogmn/Muse-Glimmer-1.5-30B-Cyber, un checkpoint denso de 30.000 millones de parametros derivado de meta-models/Muse-Glimmer-1.5-30B y orientado a investigacion de seguridad autorizada, red teaming y analisis de vulnerabilidades. El paquete lo publica el usuario DmitryDB bajo licencia Apache 2.0 e incluye siete variantes de cuantizacion (desde Q4_K_M hasta UD3_Mini), un proyector de vision, un drafter DFlash-2 para decodificacion especulativa y la imatrix de calibracion.

El modelo base emplea una arquitectura hibrida con atencion de ventana deslizante de 2048 tokens combinada con 13 capas de atencion completa sobre un total de 52 capas, y 2 cabezas KV. El contexto declarado en los benchmarks alcanza 1M de tokens (949.208 tokens rellenados en las pruebas), lo que lo situa en la categoria de modelos de contexto ultralargo. La relevancia actual reside en que permite ejecutar un modelo de 30B con contexto de hasta 1M en GPUs de 24 GB (incluidos portatiles) o en configuraciones de doble GPU de 12 GB, gracias a cuantizaciones quirurgicas calibradas y a la decodificacion especulativa DFlash-2.

El checkpoint hereda del modelo base un comportamiento de rechazo reducido de forma intencionada para investigacion de seguridad autorizada, lo que exige sandboxing estricto en cualquier despliegue con ejecucion de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 52 capas, atencion SWA-2048 en la mayoria de capas + 13 capas de atencion completa, n_kv_head = 2 |
| Parametros totales | 30B (dato del nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1M tokens (949.208 tokens rellenados en benchmarks) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, UD4_Slim, UD3_Smart, Laptop24-VL, UD3_Mini, MXFP4_FFN (todos GGUF); drafter DFlash-2 en INT4-Q4_K; proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con 52 capas que combina atencion de ventana deslizante de 2048 tokens (SWA-2048) con 13 capas de atencion completa, y solo 2 cabezas KV (n_kv_head = 2). Esta configuracion reduce drasticamente el coste de memoria de la cache KV, lo que explica que se puedan alcanzar contextos de 1M de tokens en GPUs de 24 GB usando cuantizacion de cache Q8_0/Q4_0. Las cuantizaciones incluidas se han calibrado con una imatrix propia y verificadas tensor a tensor (731/731 tensores) contra la referencia Q8_0, cuyo PPL base es 2.615469, medido sobre un corpus KLD de 12×512.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable del paquete es la decodificacion especulativa mediante el drafter DFlash-2 oficial (1.755 GiB, INT4-Q4_K), que segun el autor ofrece aproximadamente 2× de aceleracion en decodificacion, con tasas de aceptacion del draft entre el 45% y el 73% segun configuracion y contexto. El paquete tambien incluye un proyector de vision (mmproj Q8_0, 1.914 GiB), aunque la version de llama-server b13146 no lo soporta todavia y requiere una build mas reciente de llama.cpp (PR #35153).

## Capacidades

- Generacion de texto conversacional (pipeline image-text-to-text).
- Razonamiento y analisis tecnico orientado a ciberseguridad: reproduccion de exploits, analisis de vulnerabilidades y red teaming autorizado, con rechazo reducido de forma intencionada.
- Capacidades de vision por imagen mediante el proyector mmproj incluido (requiere build reciente de llama.cpp).
- Contexto ultralargo de hasta 1M de tokens, con rendimiento medido hasta 949.208 tokens rellenados.
- Decodificacion especulativa con drafter DFlash-2 para acelerar la generacion.
- Compatibilidad con llama.cpp y llama-server (tags endpoints_compatible, conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de vulnerabilidades sobre repositorios extensos: con hasta 1M de tokens de contexto, el modelo puede ingerir arboles de codigo completos, historiales de commits y configuraciones para localizar patrones de vulnerabilidad sin trocear el contexto.
- Red teaming autorizado y reproduccion de exploits en entornos aislados: el checkpoint tiene rechazo reducido de forma intencionada para investigacion de seguridad, por lo que encaja en laboratorios sandboxeados con ejecucion de herramientas restringida.
- Ejecucion local en portatil con GPU de 24 GB: la variante Laptop24-VL (15.167 GiB, KLD 0.033140) permite mantener contextos de 128K-1M en hardware de portatil, con 215.5 t/s de generacion medidos a 118.810 tokens en emulacion de 24 GB.
- Servicio de inferencia de alta concurrencia con swarms: las variantes UD3_Smart y UD3_Mini permiten servir multiples slots de 128K-256K por GPU (hasta 701.5 t/s agregados con 16 slots de 128K en 32 GB), adecuado para plataformas de analisis de seguridad por lotes.
- Auditoria de documentos tecnicos y normativos extensos: el contexto de 1M tokens permite analizar manuales, politicas y especificaciones completas en una sola pasada con decodificacion especulativa para reducir latencia.
- Despliegue en estaciones de trabajo con doble GPU de 12 GB: la variante IQ4_XS (8.80/8.94 GiB por tarjeta) o UD3_Smart (7.91/8.12 GiB) permiten ejecutar el modelo en configuraciones 2×RTX 3080 Ti con split por capas.
- Analisis de imagenes tecnicas (diagramas de red, capturas) combinado con texto: mediante el proyector mmproj Q8_0, una vez actualizado llama.cpp a una build con soporte para el tipo de proyector muse-glimmer-1.5.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia reales con llama-server b13146 sobre RTX 5090 (32 GB), con `-fa on`, `token_embd.weight` en CPU y drafter DFlash-2 activo. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

Calidad de cuantizacion frente a Q8_0 (corpus KLD 12×512):

| Cuantizacion | Tamano (GiB) | KLD | KLD p99 | Same Top-1 | PPL ratio |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 17.924 | 0.009157 | 0.113841 | 96.928% | 1.008158 |
| IQ4_XS | 17.321 | 0.009802 | 0.105089 | 96.797% | 1.012338 |
| UD4_Slim | 16.830 | 0.014634 | 0.159105 | 96.536% | 1.014528 |
| UD3_Smart | 15.617 | 0.031083 | 0.397558 | 94.739% | 1.036569 |
| Laptop24-VL | 15.167 | 0.033140 | 0.380833 | 94.739% | 1.031959 |
| UD3_Mini | 14.999 | 0.038581 | 0.437848 | 94.706% | 1.040592 |
| MXFP4_FFN | 17.321 | 0.079330 | 0.849292 | 91.569% | 1.083793 |

Rendimiento en RTX 5090 32 GB con IQ4_XS (1M, Q4/Q4, n_max=15):

| Contexto rellenado | pp (t/s) | tg (t/s) | Aceptacion draft | VRAM libre |
|---:|---:|---:|---:|---:|
| 126.738 | 3292.8 | 191.5 | 50.2% | 4029 MiB |
| 253.274 | 2221.8 | 236.2 | 57.1% | 3895 MiB |
| 593.325 | 1392.2 | 124.5 | 47.7% | 4030 MiB |
| 949.208 | 943.3 | 94.5 | 45.3% | 3947 MiB |

A 126.738 tokens con `--spec-draft-n-max 7` se obtuvieron 3255.2 t/s de prefill, 205.3 t/s de generacion y 72.9% de aceptacion del draft. En emulacion de 24 GB con Laptop24-VL se midieron 215.5 t/s de generacion a 118.810 tokens (128K, Q8/Q4) y 143.5 t/s a 949.208 tokens (1M, Q4/Q4).

## Requisitos de hardware

- VRAM estimada: entre 15.0 GiB (UD3_Mini) y 17.9 GiB (Q4_K_M) solo para los pesos; con cache KV Q8/Q4 y contexto de 128K el consumo medido ronda 17.5-18.4 GiB; a 1M de tokens el delta medido es de 19.86-20.11 GiB.
- GPU de 32 GB: RTX 5090, con 3.9-4.0 GiB de VRAM libre a 949K tokens usando IQ4_XS y drafter DFlash-2.
- GPU de 24 GB: portatiles y estaciones con 24 GB usando Laptop24-VL (15.167 GiB) o UD3_Smart (15.617 GiB); Q4_K_M queda muy justo con DFlash-2.
- Doble GPU de 12 GB: 2×RTX 3080 Ti con split por capas; IQ4_XS es la mejor opcion para un solo slot y UD3_Smart el respaldo mas seguro para 1M y swarms de 8×128K. Q4_K_M sufre throttling por memoria compartida en Windows con ese presupuesto.
- Opciones de despliegue: llama.cpp / llama-server (comando recomendado en la model card con `-ngl 99 -fa on -c 262144 -ctk q8_0 -ctv q4_0 --jinja --no-context-shift` y `token_embd.weight` en CPU para ahorrar 1.33 GiB de VRAM). vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Throughput: 191.5-236.2 t/s de generacion en RTX 5090 con IQ4_XS y DFlash-2; 94.5 t/s a 949K tokens; 701.5 t/s agregados en swarm de 16 slots de 128K con UD3_Smart en 32 GB; ~73 t/s estimados por slot en 2×RTX 3080 Ti con IQ4_XS.
- Nota de compatibilidad: el proyector de vision requiere una build de llama.cpp posterior a b13146 (PR #35153); b13146 falla con "unknown projector type: muse-glimmer-1.5".

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. La comparativa se limita a las variantes internas del propio paquete:

| Variante | Tamano (GiB) | KLD | Uso recomendado por el autor |
|---|---:|---:|---|
| Q4_K_M | 17.924 | 0.009157 | Maxima calidad, justo en 24 GB con DFlash-2 |
| IQ4_XS | 17.321 | 0.009802 | Mejor opcion global (32 GB y 2×12 GB) |
| UD4_Slim | 16.830 | 0.014634 | Opcion 4-bit reducida |
| UD3_Smart | 15.617 | 0.031083 | Swarms densos y respaldo seguro en 2×12 GB |
| Laptop24-VL | 15.167 | 0.033140 | Mejor para portatil de 24 GB y contexto 1M |
| UD3_Mini | 14.999 | 0.038581 | Swarm mas pequeno |
| MXFP4_FFN | 17.321 | 0.079330 | Incluida por completitud, no recomendada |

## Limitaciones y advertencias

- El checkpoint tiene rechazo reducido de forma intencionada para investigacion de seguridad autorizada; cualquier ejecucion de herramientas debe hacerse en sandbox. El uso fuera de entornos autorizados puede tener implicaciones legales y eticas.
- La variante MXFP4_FFN presenta un KLD de 0.079330 y un 91.569% de coincidencia top-1, muy por debajo del resto; el autor no la recomienda.
- El proyector de vision no funciona en llama-server b13146; se necesita una build mas reciente de llama.cpp (PR #35153).
- El contexto de 1M degrada el throughput: en RTX 5090 con IQ4_XS baja de 191.5 t/s a 126.738 tokens hasta 94.5 t/s a 949.208 tokens.
- En configuraciones ajustadas de doble GPU de 12 GB con Windows, Q4_K_M provoca throttling por memoria compartida (46.0 t/s medidos).
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El recuento de parametros de 30B procede del nombre del modelo y no esta verificado; no debe inferirse VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento de rechazo reducido del checkpoint exige evaluacion de riesgos propia antes de produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente de las cifras publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DmitryDB/Muse-Glimmer-1.5-30B-Cyber-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficiales del modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Pull request de llama.cpp para el proyector muse-glimmer-1.5: PR #35153 (sin URL directa en la informacion disponible)
