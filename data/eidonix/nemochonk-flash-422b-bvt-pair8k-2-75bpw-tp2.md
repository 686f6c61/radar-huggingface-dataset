# eidonix/NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2

## Resumen

NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2 es una compilacion de cuantizacion post-entrenamiento (PTQ) del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario eidonix. Se trata de un checkpoint en formato safetensors ya particionado para tensor parallel de 2 (TP=2), construido con el esquema BVT v3.3 PAIR8K (identificador de contrato bvt_pair_e4m3_v1) a una tasa efectiva de 2,75 bits por peso (bpw) sobre las 36 capas MoE enrutadas. El objetivo es ejecutar un modelo MoE de 422B parametros totales en dos GPU NVIDIA RTX PRO 6000 Blackwell de 96 GiB sin descarga a memoria anfitrion.

El checkpoint conserva en BF16 nativo las capas densas, las proyecciones de atencion, las capas GDN/GDP, los expertos compartidos, los embeddings y las cabezas de salida; solo los expertos enrutados se cuantizan. Ademas aplica una compactacion sin perdidas de neuronas muertas (Safe256) en cinco capas MoE tempranas y un proceso de PTQ ponderado por sensibilidad por experto calibrado con 1,64 millones de tokens. El formato embebe una tabla de codigos de 8 KiB (codebook_lut_u16) por fragmento, de modo que cualquier motor que implemente BVT v3.3 PAIR8K puede cargarlo sin ficheros auxiliares.

Su relevancia es practica: permite servir un MoE de gran escala con 171,0 GiB de pesos residentes en GPU (85,57 GiB por GPU), un pool de KV en VRAM pura de 1,81 millones de tokens y un rendimiento de decodificacion de hasta 462,8 tok/s agregados con concurrencia 8 usando MTP-5. La licencia es Apache 2.0 y el repo ocupa 177,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capas GDN/GDP y expertos compartidos; arquitectura heredada del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Parametros totales | 422B (segun el identificador del modelo base; recuento no verificado en el repo) |
| Parametros activos | 24B (segun el identificador del modelo base; recuento no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada; capacidad de KV medida de 1.811.072 tokens (sin MTP) y 1.779.328 (MTP-5) en el entorno de 2x RTX PRO 6000 |
| Tipos de cuantizacion | BVT v3.3 PAIR8K (codec bvt_pair_e4m3_v1, formato bvt_v33_pair8k), efectivo 2,7500 bpw en las 36 capas MoE enrutadas; capas densas y demas componentes en BF16 nativo; soporte de mxfp8 (GDP), bf12 (lm-head) y nvfp4 (cabeza draft) al exportar con FLARE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (72 fragmentos BVT + 10 fragmentos BF16 no-expertos, bvt_manifest.json y SHA256SUMS.txt) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un MoE de 422B parametros totales con 24B activos segun el identificador. La cuantizacion afecta exclusivamente a las 36 capas MoE enrutadas; las capas densas, proyecciones de atencion, capas GDN/GDP, expertos compartidos, embeddings y cabezas permanecen en BF16 nativo. La tasa resultante es de 2,7500 bpw, con un total enrutado de 125,17 GiB, es decir, 62,58 GiB por GPU, ya pre-particionado para TP=2.

El proceso de cuantizacion incluye tres componentes tecnicos destacables. Primero, una compactacion de neuronas muertas Safe256(max) en cinco capas MoE tempranas (L05 de 7168 a 5376, L07 de 7168 a 6400, L12 de 7168 a 5632, L16 de 7168 a 2560 y L21 de 7168 a 6400), sin descartar ninguna neurona viva en los 18.432 expertos; en las 31 capas restantes las filas w1 estrictamente muertas se anulan antes de la transformada de Hadamard para evitar dispersion de ruido. Segundo, un PTQ ponderado por sensibilidad por experto calibrado con 1,64 millones de tokens reales (401 secuencias multi-dominio) con conservacion exacta de aciertos (591.298.560 de 591.298.560) y asignacion por programacion dinamica convexa ponderada por route_counts^0.75 * layer_sensitivity, con reparto de expertos por matriz entre 475 y 6899 segun el nivel. Tercero, plegado de ganancia por rango con un unico escalar beta_e hacia w2_row_scales.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo base Mistral y su cabecera LM, con decodificacion especulativa MTP (hasta 5 tokens draft por ronda).
- Razonamiento, matematicas y generacion de codigo: la model card reporta una prueba de saneamiento Gate-B con 3 de 3 aciertos en matematicas, codigo y razonamiento (finish_reason=stop y respuestas exactas).
- Soporte de contexto largo verificado por capacidad: el pool de KV en VRAM pura alcanza 1,81 millones de tokens sin MTP y 1,78 millones con MTP-5 en 2 GPU.
- Servicio concurrente: soporta hasta concurrencia 32 con tamano de chunk de prefill 4096 segun la configuracion recomendada de FLARE.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues y de vision/audio: no disponibles en la informacion proporcionada.
- Mode de pensamiento (etiquetas think) o modo `thinking`: no disponible.

## Casos de uso

- Inferencia de gran escala en hardware Blackwell: el checkpoint esta disenado para servir un MoE de 422B en dos RTX PRO 6000 Blackwell (96 GiB cada una) con 0 GiB de descarga a memoria anfitrion, usando TP=2 y DCP=2, lo que permite ejecutar el modelo sin servidores con multiples GPU interconectadas.
- Servicio de agente conversacional con contexto largo: el pool de KV de 1,81 millones de tokens y los 181 slots de snapshot GDN permiten mantener conversaciones multi-turno extensas con historial muy largo en un unico par de GPU.
- Generacion de codigo asistida con decodificacion especulativa: con MTP-5 y concurrencia 8 se midieron 462,8 tok/s agregados (57,8 tok/s por usuario), lo que resulta adecuado para complementos de IDE o asistentes de codigo con varios usuarios activos.
- Evaluacion de modelos base y destilacion: al conservar en BF16 las capas densas, proyecciones de atencion, expertos compartidos y cabezas, el checkpoint sirve como punto de partida limpio (Step-0) para QAD (quantization-aware distillation) y para comparar distancias KL frente al teacher sin cuantizar.
- Investigacion en cuantizacion de MoE: el par (formato BVT, manifiesto con metadatos y tabla de codigos embebida) permite probar algoritmos de cuantizacion de expertos y validar metricas de fidelidad (KL, acuerdo top-1, TV95) contra el modelo original.
- Despliegue con motores compatibles con BVT: la tabla codebook_lut_u16 embebida y bvt_manifest.json permiten que cualquier runtime que implemente BVT v3.3 PAIR8K cargue el checkpoint directamente, sirviendo de referencia para implementaciones de terceros.
- Punto de control para exportacion a FLARE: el comando de exportacion proporcionado (ignition export con opciones de cuantizacion mxfp8, bf12 y nvfp4) permite generar una build optimizada en memoria (libera unos 6,4 GiB por GPU) y con un incremento de KL de solo +0,00056 en Dev-384.

## Benchmarks y rendimiento

Calidad (KLD exacto de logits sin MTP frente al teacher stock TP=4 MXFP4):

| Particion | KL global (IC 95%) | Acuerdo top-1 | KL prefill_all | KL eval_ood_source | TV95 | KL p99 |
|---|---:|---:|---:|---:|---:|---:|
| Dev-384 (384 filas, 6515 posiciones) | 0,03538 [0,03108; 0,04029] | 94,72% | 0,02269 | 0,03028 | 0,20295 | 0,58750 |
| Sealed Confirm-1152 (1152 filas) | 0,04143 [0,03855; 0,04461] | 94,63% | 0,02545 | 0,03792 | 0,21593 | 0,75464 |

Rendimiento de servicio en 2x RTX PRO 6000 Blackwell con TP=2 y DCP=2:

| Metrica | Medido |
|---|---:|
| Memoria de pesos residente en GPU (0,0 GiB host offload) | 171,0 GiB (85,57 GiB por GPU) |
| Pool de KV en VRAM pura (sin MTP / MTP-5) | 1.811.072 / 1.779.328 tokens |
| Slots de snapshot GDN compartido (sin MTP / MTP-5) | 181 / 178 |
| Prefill en frio (7936 / 31581 tokens de prompt) | 6053 / 6251 tok/s |
| Decodificacion MTP-5 C=1 | 110,6 tok/s (0,77 drafts aceptados por ronda) |
| Decodificacion MTP-5 C=4 | 294,8 tok/s (73,7 tok/s por usuario, 1,04 aceptados) |
| Decodificacion MTP-5 C=8 | 462,8 tok/s (57,8 tok/s por usuario, 0,94 aceptados) |
| Saneamiento Gate-B (matematicas / codigo / razonamiento) | 3/3 aprobado |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 171,0 GiB de pesos residentes en GPU en total, es decir, 85,57 GiB por GPU en configuracion TP=2, con 0,0 GiB de descarga a memoria anfitrion. El repo pesa 177,1 GB en disco.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell de 96 GiB (la configuracion de referencia con la que se validaron los benchmarks, usando TP=2 y DCP=2). El checkout esta pre-particionado para TP=2, por lo que la exportacion recomendada usa dos GPU.
- Compatibilidad con GPU de consumo: no cabe en GPU de consumo. El checkpoint de 171,0 GiB residentes excede ampliamente la memoria de una RTX 4090 (24 GiB) o incluso de configuraciones multi-GPU consumer tipicas.
- Opciones de despliegue: el autor recomienda FLARE con `ignition export` (TP=2, DCP=2). El soporte nativo de BVT v3.3 PAIR8K en FLARE esta pendiente de revision en PRs: local-inference-lab/flashinfer PRs #767 y #787, y local-inference-lab/hyperflare-blackwell-recipes PRs #730 y #747. Cualquier motor que implemente BVT v3.3 PAIR8K puede cargarlo gracias a la tabla codebook_lut_u16 embebida y a bvt_manifest.json.
- Latencia y throughput estimados: prefill en frio de 6053 a 6251 tok/s; decodificacion de 110,6 tok/s a concurrencia 1, 294,8 tok/s a concurrencia 4 y 462,8 tok/s a concurrencia 8 con MTP-5. La cuantizacion mxfp8 en GDP y bf12 en lm-head multiplica por 1,20 a 1,24 la decodificacion y libera unos 6,4 GiB por GPU a cambio de +0,00056 de KL.
- Nota de exportacion: el parametro `--gpus 0-1` se indica como recomendado porque el checkpoint ya esta pre-particionado para TP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eidonix/NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2 | 422B totales, 24B activos (segun id del base) | KV medido de 1,81M tokens en 2x RTX PRO 6000 | KL 0,03538 (Dev-384) frente al teacher; 462,8 tok/s C=8 | Apache 2.0 | Hugging Face, safetensors; 0 descargas y 0 likes |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B totales, 24B activos | No disponible | Teacher stock TP=4 MXFP4 de referencia | No disponible | Hugging Face |
| Otros checkpoints cuantizados del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las metricas de calidad se comparan contra un teacher MXFP4 a TP=4, no contra los pesos FP/BF16 del modelo de origen; los valores de KL y acuerdo top-1 son relativos a esa referencia.
- El soporte nativo en FLARE depende de varios PRs sin fusionar (flashinfer #767 y #787, hyperflare-blackwell-recipes #730 y #747); hasta que se integren, la exportacion puede requerir parches manuales.
- El recuento de parametros no esta verificado en el repo (la propia model card advierte de que el recuento de parametros no es verificable y no debe usarse para inferir tamano de pesos ni VRAM).
- La cuantizacion es especifica de hardware Blackwell (SM120/SM121) en la implementacion de referencia; no hay datos de ejecucion en generaciones anteriores ni en GPU AMD.
- No se dispone de informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni sobre capacidades de tool calling o agentes.
- El estado del repositorio es inicial: 0 descargas y 0 likes, creado y actualizado el 2026-12-27, por lo que no hay validacion independiente de terceros.
- Aunque la licencia Apache 2.0 permite uso comercial del checkpoint, el modelo base puede tener sus propias condiciones; conviene verificarlas antes de usar el modelo en produccion.
- El paquete de cuantizacion elimina filas w1 estrictamente muertas en cinco capas; aunque el autor reporta compactacion sin perdidas, cualquier discrepancia en la deteccion de neuronas muertas afecta a la calidad y debe validarse con evaluaciones propias.
- La configuracion de servicio documentada es con concurrencia 32 y chunk de prefill 4096; valores distintos requieren revalidar memoria y latencia.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/eidonix/NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- PRs de FLARE (runtime BVT): local-inference-lab/flashinfer PRs #767 y #787; local-inference-lab/hyperflare-blackwell-recipes PRs #730 y #747 (referenciados en la model card, sin URL directa en la informacion proporcionada)
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
