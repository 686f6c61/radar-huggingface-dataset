# mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-liberated-GGUF es un repositorio de conversiones a formato GGUF y derivados con entrenamiento consciente de cuantizacion (QAT) del modelo `mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-kl3`, a su vez derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El autor del repositorio es `mrsirg97-rgb` y el modelo original pertenece a Mistral, distribuido bajo la Mistral 5 Ecosystem Open-Weight License. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de 95,2 mil millones de parametros totales con aproximadamente 7 mil millones activos por token (denominacion A7B), orientado a tareas conversacionales y de imagen-texto.

La relevancia de este repositorio radica en que ofrece compilaciones GGUF v3 nativas para la arquitectura Mistral 5 (`general.architecture = "mistral5"`), pensadas para el runtime `libosmos` v0.35.0 o superior, con dos variantes de cuantizacion claramente diferenciadas: una version `MXFP4` sin perdida de 54,50 GiB y una version `IQ1_M` con QAT de triple precision de 28,86 GiB que cabe integramente en una unica GPU de 32 GB (RTX 5090). El repositorio incluye ademas un codificador visual Pixtral de 30 capas compartido (`mmproj`) en BF16 de 3,11 GiB.

La propuesta tecnica destaca por un mapeo de precision por capa obtenido mediante un barrido de sensibilidad KL por bloque sobre los 28 bloques MoE del tronco, combinado con entrenamiento STE (straight-through estimator) por experto y entrenamiento consciente de la cache KV en `Q4_0`, lo que permite reducir la perplexidad de cuantizacion de 8,96 a 6,23 en el conjunto de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5, `general.architecture = "mistral5"`), con atencion DSA y torre visual Pixtral de 30 capas |
| Parametros totales | 95,2 B (dato de la model card; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | Aproximadamente 7 B (denominacion A7B) |
| Longitud de contexto | Hasta 1 M tokens con `--kv-q4` en la variante IQ1_M (segun la model card) |
| Tipos de cuantizacion | MXFP4 (expertos sin perdida), MXFP8/UE8M0 (densas), BF16 (GDP/latent/embed/lm_head), Q2_0, IQ1_M, Q4_0 (cache KV), Q4_K (token_embd), Q5_K y Q8_0 (overlays de densas) |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | GGUF v3 (multipartito, con `mmproj` separado para vision) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 28 bloques en el tronco, 14.336 expertos enrutados y 8 capas de atencion DSA (probablemente alguna variante de atencion dispersa o de estado lineal, el acronimo no se desarrolla en la informacion disponible). Incluye proyecciones GDP y DSA, FFN densas, `shared_experts` y prediccion multi-token (MTP) en linea de 3 tokens. La torre visual es un codificador Pixtral de 30 capas en BF16/F32, compartido entre ambas compilaciones.

El entrenamiento QAT de la variante `IQ1_M` se realizo en 288 pasos sobre 2,62 millones de tokens, con captura de imatrix estratificada de 524.000 tokens. El proceso parte de un barrido de sensibilidad KL por bloque que revelo una dispersion de 6,7x entre bloques, con picos en la cresta media del tronco (B14 = 0,02280 KL, B13 = 0,01664, B12 = 0,01366, B10 = 0,01122) y en los bloques emparejados DSA (B17, B22). A partir de ese mapa se asigno precision por capa: 2 bloques en MXFP4 sin perdida (B13, B14), 4 bloques en Q2_0 con QAT STE por experto (B10, B12, B17, B22, con rango 16 y alpha 32, 318,8 M de parametros STE) y 22 bloques en IQ1_M (1,75 bpw). Ademas se aplico QAT denso y latente en profundidad completa sobre 312 modulos (rango 32, alpha 64, 65,2 M de parametros) y entrenamiento consciente de cache KV en Q4_0 sobre las 8 capas DSA. Los routers, normas, `lm_head` y la torre Pixtral permanecen sin tocar.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 1 M tokens con cache KV en Q4_0).
- Comprension de imagen y texto (pipeline `image-text-to-text`) mediante el codificador Pixtral de 30 capas.
- Razonamiento y generacion de codigo (capacidad inferida de la categoria Mistral Large; no se detallan benchmarks en la informacion disponible).
- Soporte multilingue en 50 idiomas, incluidos espanol, catalan no listado pero si ga, y una cobertura amplia de lenguas indoeuropeas y asiaticas.
- Prediccion multi-token (MTP) en linea de 3 tokens, que habilita decodificacion especulativa con ganancias de hasta 276 tok/s en S=1.
- Compatibilidad con el runtime `libosmos` v0.35.0+ y con el formato GGUF v3 nativo de Mistral 5.
- No se menciona soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1 M tokens en la variante IQ1_M con `--kv-q4`, lo que permite mantener historiales largos de cliente sin truncar y con una huella de cache KV de unos 3,0 GiB.
- Asistentes multimodales en local: gracias al codificador Pixtral de 30 capas y a la compilacion GGUF, se puede desplegar un asistente que responda a capturas de pantalla o documentos escaneados en una unica RTX 5090 con la variante IQ1_M (25,31 GiB con overlay Q5_K).
- Generacion de codigo en entornos sin conexion: la variante MXFP4 de 54,50 GiB o la IQ1_M de 28,86 GiB permiten ejecutar el modelo en estaciones de trabajo con 2x RTX 5090 o en Strix Halo de 64-128 GB, sin depender de API externas.
- Procesamiento de documentos largos en idiomas europeos: la cobertura de 50 idiomas y el contexto de 1 M tokens lo hacen adecuado para resumen y extraccion sobre contratos, informes o expedientes en espanol, frances, aleman o portugues.
- Investigacion sobre cuantizacion QAT: el repositorio documenta el mapeo de precision por capa y las metricas KL, lo que lo convierte en una referencia practica para estudiar tecnicas de cuantizacion consciente de sensibilidad y de cache KV.
- Despliegue en Apple Silicon: la variante MXFP4 (51,9 GiB con overlay Q8_0) cabe en equipos con 64 GB de memoria unificada, lo que permite ejecutar el modelo en portatiles Mac de gama alta.
- Evaluacion comparativa de decodificacion especulativa: el MTP en linea de 3 tokens y los datos de throughput (hasta 589,5 tok/s en S=8 con 2x RTX 5090) sirven para medir el impacto de la decodificacion especulativa en produccion.

## Benchmarks y rendimiento

La model card incluye datos de progresion del QAT en terminos de perplexidad y divergencia KL, no benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Valor |
|---|---|
| `kl_text` PPL antes del QAT (Step-0) | 8,96 |
| `kl_text` PPL tras QAT (288 pasos) | 6,23 |
| Reduccion de KL en Step-0 | -70,6 % |
| `held` KL antes del QAT | 0,642 |
| `held` KL tras QAT | 0,264 |
| Throughput IQ1_M, S=1 drafted (1x RTX 5090) | 216,9 tok/s |
| Throughput IQ1_M, S=8 plain (1x RTX 5090) | 521,7 tok/s |
| Throughput IQ1_M, S=1 drafted multi-turno (1x RTX 5090) | 290,4 tok/s |
| Throughput MXFP4, S=1 drafted (2x RTX 5090) | 276,0 tok/s |
| Throughput MXFP4, S=8 plain (2x RTX 5090) | 589,5 tok/s |
| Impacto de `Q4_K` en `token_embd` | +0,00001 KL (6,2350 vs 6,2351 con Q8_0) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Variante MXFP4: 54,50 GiB base; 51,9 GiB con overlay Q8_0; 50,9 GiB con overlay Q5_K. Pensada para Strix Halo de 64-128 GB, Apple Silicon de 64 GB o superior y configuraciones de 2x GPU de 32 GB (2x RTX 5090).
- Variante IQ1_M: 28,86 GiB base; 25,31 GiB con overlay Q5_K; 26,32 GiB con overlay Q8_0. Cabe integramente en una unica RTX 5090 de 32 GB, con 25,76 GiB de VRAM en vivo a 32K de contexto.
- Codificador visual: 3,11 GiB adicionales en BF16 si se usa la parte multimodal.
- Cache KV: hasta 1 M de contexto en aproximadamente 3,0 GiB con `--kv-q4` en la variante IQ1_M.
- Opciones de despliegue: runtime `libosmos` v0.35.0 o superior (unico runtime mencionado en la informacion disponible). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Throughput estimado: hasta 216,9 tok/s (S=1 drafted) y 521,7 tok/s (S=8 plain) en una RTX 5090 con IQ1_M; hasta 276,0 tok/s (S=1 drafted) y 589,5 tok/s (S=8 plain) en 2x RTX 5090 con MXFP4.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. La unica referencia interna es el modelo base `mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-kl3` y el original `mistralai/NemoChonk-Nano-95B-A7B-Preview`, de los que este repositorio es una conversion GGUF y una derivacion QAT respectivamente.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (Mistral) | 95,2 B totales / ~7 B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-liberated-kl3 | 95,2 B totales / ~7 B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Este repositorio (GGUF) | 95,2 B totales / ~7 B activos | hasta 1 M tokens con `--kv-q4` | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

## Limitaciones y advertencias

- El recuento de parametros del repositorio figura como no verificado; el dato de 95,2 B proviene de la model card y no debe usarse para inferir tamano de pesos o VRAM.
- La licencia es Mistral 5 Ecosystem Open-Weight License, con condiciones especificas que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva generica.
- La cuantizacion agresiva (IQ1_M a 1,75 bpw en 22 bloques) implica una perdida de calidad medible: la perplexidad de cuantizacion pasa de 8,96 a 6,23, aunque el impacto en tareas concretas no se detalla.
- La cache KV en Q4_0 introduce una degradacion adicional no cuantificada de forma independiente en la informacion disponible.
- El repositorio esta orientado exclusivamente al runtime `libosmos`; no se confirma compatibilidad con otras herramientas de inferencia, lo que limita su portabilidad.
- El modelo esta marcado como "Preview" y con fecha de creacion en 2026, por lo que su soporte y mantenimiento a largo plazo no estan garantizados.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El soporte de tool calling y de agentes multi-paso no se menciona explicitamente, por lo que no debe asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-GGUF
- Modelo base (derivado kl3): https://huggingface.co/mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-kl3
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime libosmos: https://github.com/mrsirg97-rgb/libosmos
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-GGUF/blob/main/LICENSE.md
