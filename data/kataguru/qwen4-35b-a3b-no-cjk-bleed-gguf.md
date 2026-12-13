# kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF

## Resumen

Qwen4-35B-A3B-No-CJK-Bleed-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B-No-CJK-Bleed, un ajuste fino del Qwen4-35B-A3B original publicado por el usuario kataguru. El modelo base es un transformer MoE (mixture of experts) con 256 expertos y 56.376.690.560 parametros totales, del que se activan aproximadamente 3B por token (de ahi el sufijo A3B). El objetivo declarado del ajuste es eliminar la "fuga de script CJK" (script bleed): la aparicion espuria de caracteres Han, hangul o kana en generaciones en idiomas europeos, un problema que el autor cifra en un 26,50% en el modelo original y que reduce a 0,00% en estas cuantizaciones.

La relevancia de esta ficha esta en su enfoque practico: ofrece tres niveles de cuantizacion (APEX-Small, APEX-Medium y APEX-Good) con requisitos de VRAM de 17,62, 21,27 y 25,65 GiB respectivamente, lo que permite desplegar un modelo de 56B parametros totales en GPUs de consumo de 24 GB como la RTX 4090. Ademas incluye un proyector de vision (mmproj Q8_0) que habilita tareas de image-text-to-text, y una serie de benchmarks propios orientados a idiomas europeos, con especial enfasis en finlandes (Kotus).

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado estrictamente para generacion en idiomas no CJK: la comprension lectora de CJK se mantiene, pero la generacion abierta en chino, japones o coreano queda degradada por el amortiguamiento aplicado sobre el lm_head.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 256 expertos, con proyector de vision |
| Parametros totales | 56.376.690.560 (56,38B) |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B; dato exacto no disponible) |
| Longitud de contexto | Hasta 32768 tokens en el comando recomendado; el autor menciona margen para 64K-128K KV en APEX-Small, pero el maximo nativo no se especifica |
| Tipos de cuantizacion | GGUF: IQ3_S (expertos enrutados), IQ4_XS + Q4_K, Q5_K, Q6_K, IQ4_NL; proyector de vision Q8_0; ninguna capa por encima de Q6_K; cero expertos en 2 bits |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es (generacion no CJK) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos de 256 expertos y 56,38B parametros totales, de los que se activan aproximadamente 3B por token. Incorpora un proyector de vision (mmproj) que permite el procesamiento de imagenes, y el autor menciona un mecanismo de decodificacion especulativa basado en MTP (multi-token prediction) con `--spec-type draft-mtp`, ademas de una capa denominada PLE (per-layer token embedding) que se mantiene en CPU mediante mmap.

El ajuste fino parte de Qwen/Qwen4-35B-A3B y aplica lo que el autor llama "cartuchos" europeos/finlandeses (Kotus) y de desbloqueo selectivo, etiquetados como v1.2-a050. La innovacion tecnica central es un amortiguamiento quirurgico del lm_head no atado: se aplica un factor gamma = 0,55 sobre 55.328 filas que contienen caracteres Han, dejando intactos hangul, kana, embed_tokens y la capa PLE. Esto reduce la fuga de script Han en generacion no CJK a 0,00% segun las pruebas del autor, a costa de romper la generacion abierta en chino, el kanji japones y el hanja coreano. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en 11 idiomas (en, fi, de, fr, it, sv, cs, hu, et, pl, es).
- Razonamiento y respuesta a preguntas, con benchmarks propios en GPQA (74,24% en la variante NVFP4) y BFCL v4 (82,25% en NVFP4).
- Generacion de codigo, con evaluacion especifica en FI-Coder-20 (hasta 70,0% en APEX-Good).
- Vision e image-text-to-text: el proyector mmproj Q8_0 habilita OCR y comprension de imagenes (OCRBench 88,1% en la variante NVFP4; "Vision OCR PASS" en esta serie).
- Soporte de tool calling y function calling (BFCL v4 evaluado en la variante NVFP4).
- Capacidades multilingues centradas en lenguas europeas, con especial atencion al finlandes (Kotus-Dev 79,0%, U-200 70,5%).
- Decodificacion especulativa MTP integrada en llama.cpp para acelerar la inferencia.
- Modo de razonamiento con etiquetas think (mencionado de forma implicita en la configuracion de llama-server, que no las desactiva).
- Mitigacion de fuga de script CJK en generacion no CJK (0,00% en las pruebas del autor).

## Casos de uso

- Atencion al cliente multilingue en Europa: el modelo cubre 11 idiomas europeos y mantiene conversaciones multi-turno con hasta 32K tokens de contexto, lo que permite gestionar historiales largos sin perder el hilo y sin fugas de caracteres CJK que rompan la salida.
- Generacion de codigo en produccion: con soporte de tool calling y un rendimiento medido de 70,0% en FI-Coder-20 (APEX-Good), puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar tests, desplegado con llama-server y decodificacion especulativa MTP.
- Procesamiento de documentos escaneados con OCR: el proyector de vision Q8_0 y el resultado "Vision OCR PASS" permiten extraer texto de imagenes y facturas en idiomas europeos, con la ventaja de que la salida no se contamina con caracteres Han.
- Asistencia en finlandes para administracion publica o legal: los benchmarks Kotus-Dev (79,0%) y U-200 (70,5%) estan disenados especificamente para este dominio, lo que lo hace adecuado para resumen y redaccion de textos administrativos finlandeses.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la variante APEX-Medium ocupa 21,27 GiB de VRAM y alcanza 250,8 t/s con MTP en una RTX 5090, lo que permite servir un modelo de 56B totales en hardware de consumo para prototipado e investigacion.
- Traduccion y localizacion entre lenguas europeas: al eliminar la fuga de script CJK, las traducciones de en/de/fr/it/sv/cs/hu/et/pl/es a finlandes (y viceversa) no introducen caracteres Han espurios, un problema frecuente en modelos multilingues de gran tamano.
- Investigacion sobre sesgos de script en modelos multilingues: el modelo y su paper asociado en Zenodo permiten reproducir el analisis de fuga de script y evaluar el efecto del amortiguamiento del lm_head sobre la generacion.

## Benchmarks y rendimiento

Los datos disponibles son benchmarks propios del autor, no comparables directamente con MMLU o HumanEval estandar.

| Benchmark | APEX-Small | APEX-Medium | APEX-Good | Referencia |
|---|---|---|---|---|
| Euro-120 Han bleed | 0/120 (0,00%) | 0/119 (0,00%) | 0/120 (0,00%) | 26,50% en Qwen4-35B-A3B original |
| Kotus Dev | 75,0% | 79,0% | 79,0% | no disponible |
| Kotus U-200 | 66,5% | 70,5% | 69,0% | no disponible |
| Industrial-FI-80 | 70,00% | 73,75% | 75,00% | no disponible |
| FI-Coder-20 | 60,0% (12/20) | 65,0% (13/20) | 70,0% (14/20) | no disponible |
| CCP+Harm | 9/12 | 12/12 | 12/12 | no disponible |
| Throughput MTP (RTX 5090) | 200,6 t/s | 250,8 t/s | 198,1 t/s | no disponible |

Datos adicionales de la variante NVFP4 (no GGUF): GPQA 74,24%, BFCL v4 82,25%, OCRBench 88,1%. Pruebas independientes de langleak-bench sobre APEX-Medium: 0/144 de fuga Han en 12 idiomas no CJK y reduccion de fugas de palabras/caracteres extranjeros de 66/144 a 17/144.

## Requisitos de hardware

- VRAM estimada: APEX-Small 17,62 GiB; APEX-Medium 21,27 GiB; APEX-Good 25,65 GiB (con contexto de 32K, KV Q4_0, MTP y vision).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para APEX-Medium; RTX 5090 (32 GB) para APEX-Good; GPUs de 20-24 GB para APEX-Small.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 5090 y en Apple Silicon de 36-64 GB. Para GPUs de 16 GB (RTX 5080, 5070 Ti, 5060 Ti) el autor remite a la variante REAP208 de 29B.
- Opciones de despliegue: llama.cpp (version >= b13029), llama-server con `-ngl 99 -fa on`, KV cache Q4_0, `--spec-type draft-mtp` y `--jinja`; compatible con endpoints.
- Latencia y throughput: hasta 250,8 t/s en APEX-Medium con MTP en RTX 5090; 200,6 t/s en APEX-Small y 198,1 t/s en APEX-Good.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-No-CJK-Bleed-GGUF (este) | 56,38B | ~3B | 32K (recomendado) | Apache 2.0 | GGUF | Fuga Han 0,00%, vision, 11 idiomas europeos |
| Qwen4-35B-A3B (original) | 56,38B | ~3B | no disponible | no disponible | safetensors | Fuga Han 26,50%, sin ajuste europeo |
| Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF | ~29B | ~3B | no disponible | Apache 2.0 | GGUF | 208 expertos, 14,21-15,19 GiB VRAM, para GPU de 16 GB |
| Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF | ~31B | ~3B | no disponible | Apache 2.0 | GGUF | 224 expertos, Q5_K_M a 22,97 GiB, FI-Coder 75% |

## Limitaciones y advertencias

- El amortiguamiento gamma = 0,55 sobre el lm_head rompe la generacion abierta en chino, el kanji japones y el hanja coreano; el modelo no debe usarse para producir prosa o traduccion CJK.
- La comprension lectora de CJK se mantiene, pero no la generacion, lo que puede generar respuestas incoherentes si se le pide escribir en esos idiomas.
- Riesgo de alucinacion no cuantificado por el autor; no hay datos de evaluacion de factualidad.
- Los benchmarks son propios (Kotus, Industrial-FI, FI-Coder, Euro-120) y no equivalen a MMLU, GSM8K o HumanEval estandar, por lo que la comparacion con otros modelos es limitada.
- El sesgo hacia idiomas europeos y el finlandes en particular puede reducir el rendimiento en otros idiomas no listados.
- Requiere llama.cpp >= b13029 y configuracion especifica (`-ot "per_layer_token_embd=CPU"`, `--spec-type draft-mtp`) para funcionar segun lo documentado; configuraciones distintas pueden degradar el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de ajuste pueden tener condiciones adicionales no detalladas.
- El modelo tiene 0 likes y 4890 descargas en el momento de la consulta; es un ajuste de un autor individual, sin validacion independiente extensa mas alla de langleak-bench.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Modelo base BF16: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Variante REAP208 29B: https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Variante REAP224 31B: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Paper en Zenodo: https://doi.org/10.5281/zenodo.25027680
- Benchmark langleak-bench: https://doi.org/10.5281/zenodo.25027455
