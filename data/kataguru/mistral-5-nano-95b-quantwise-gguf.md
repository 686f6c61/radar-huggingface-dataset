# kataguru/Mistral-5-Nano-95B-QuantWise-GGUF

## Resumen

Mistral-5-Nano-95B-QuantWise-GGUF es una coleccion de cuantizaciones GGUF mixtas de precision generadas por el usuario kataguru a partir del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El modelo base es un transformer MoE de espacio latente con 95.192.439.439 parametros totales y unos 7.000 millones activos por token, expertos con activacion `squared_relu`, vision Pixtral y un cabezal MTP de decodificacion especulativa. La ficha del repositorio publica dos variantes principales: una de 43,11 GiB orientada a 48 GiB de VRAM y otra de 30,05 GiB pensada para una unica RTX 5090 de 32 GiB.

El aporte tecnico del autor es doble. Por un lado, la tecnica `zsign-v2_full` corrige el sesgo DC positivo que introduce `llama-quantize` al mapear a `+1` los pesos exactamente cero de los expertos `squared_relu` en cuantizaciones IQ2_S e IQ3_S, usando los primeros momentos de `llama-imatrix`. Por otro, aplica una asignacion de precision diferenciada segun la ley observada de que `ffn_up_exps` requiere mas precision que `ffn_down_exps`, con los 28 bloques `ffn_up_exps` completos en MXFP4 en la variante de 42 GiB.

Es relevante ahora porque demuestra que un MoE de 95.000 millones de parametros puede ejecutarse en hardware de consumo (dos RTX 5090 o una sola RTX 5090) con perdida minima de calidad medida: KLD medio de 0,0447 en la variante grande y GPQA-198 de 75,25 % frente al 75,76 % del modelo nativo. El repositorio incluye tambien el proyector multimodal BF16 y el cabezal MTP como GGUF independientes, con sumas SHA-256 y recetas de reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de espacio latente con activacion `squared_relu`, vision Pixtral y cabezal MTP; modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto: MXFP4, IQ3_S + zsign-v2_full, IQ2_S + zsign-v2_full, IQ2_XS + zsign-v2_full, Q8_0, Q4_K_M, Q6_K; proyector vision en BF16; cabezal MTP en MXFP4/BF16 |
| Idiomas soportados | en, fi, de, fr, it, cs, hu |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | GGUF (safetensors no disponible) |

Variantes publicadas:

| Fichero | Tamano | Hardware objetivo | Contenido |
|---|---|---|---|
| `Mistral-5-Nano-95B-QuantWise-v2-42GiB.gguf` | 43,11 GiB | 48 GiB VRAM (2x 24 GiB, 2x 32 GiB, Mac 64 GiB+) | 28 `ffn_up_exps` en MXFP4; Top-4 `ffn_down_exps` en MXFP4; siguientes 6 en IQ3_S + zsign-v2_full; 18 restantes en IQ2_S + zsign-v2_full; tronco no experto en Q8_0 |
| `Mistral-5-Nano-95B-QuantWise-v2-29GiB.gguf` | 30,05 GiB | 1x RTX 5090 32 GiB o Mac 48 GiB+ | `L01 up` en MXFP4; Top-17 `up` en IQ2_S; 10 capas mas frias en IQ2_XS; 28 `down` en IQ2_S + zsign-v2_full; tronco Q4_K_M y embd/output Q6_K |
| `mmproj-Mistral-5-Nano-95B-A7B-BF16.gguf` | 3,15 GiB | GPU (variante 42GiB) o CPU con `--no-mmproj-offload` (variante 29GiB) | Proyector multimodal Pixtral BF16 |
| `mtp-Mistral-5-Nano-95B-A7B-MXFP4-BF16.gguf` | 4,75 GiB | Borrador especulativo opcional (`-md`) | Cabezal MTP independiente (bloque `blk.40` extraido con `--no-mtp` en los modelos principales) |

El repositorio completo ocupa 87,0 GB e incluye ademas los directorios `recipes/` (ficheros `--tensor-type-file`, C/OpenMP `zsign_opt.c` y `apply_zsign_opt_gguf.py`) y `SHA256SUMS.txt`.

## Arquitectura y entrenamiento

El modelo base es un MoE de espacio latente con 95.192.439.439 parametros totales y unos 7.000 millones activos, con expertos cuya activacion es `squared_relu(h) = (max(0, W_up · x))²`, sin puerta `gateless`, alimentando `ffn_down_exps`. Incorpora vision Pixtral (`mmproj` en BF16) y un cabezal MTP para decodificacion especulativa. No hay datos disponibles sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF, DPO u otras tecnicas de alineamiento. Tampoco se indica la longitud de contexto maxima.

El trabajo de cuantizacion de kataguru se apoya en dos observaciones sobre esta arquitectura. La primera es `zsign-v2_full`: el modelo usa pesos nativos MXFP4 con entre un 9,3 % y un 29,7 % de valores exactamente cero (`L00 = 29,70 %`, `L03 = 21,04 %`, `L02 = 19,48 %`, `L01 = 16,39 %`). `llama-quantize` estandar asigna todos esos ceros a valores positivos de la rejilla (`+1`) en IQ2_S e IQ3_S, lo que introduce un sesgo DC positivo severo con `Mean KLD = 0,7763` (referencia `ggml-org/llama.cpp#35179`). En lugar de alternar signos por indice de columna (`+ - + -`), `zsign-v2_full` calcula el error esperado real de cada peso cero a partir de los primeros momentos de `llama-imatrix` (media `mu_j = in_sum / counts`), inicializa el acumulador de equilibrio de cada fila con el residual de cuantizacion de los pesos no nulos y asigna de forma codiciosa los bits de signo de los ceros de mayor a menor peso. El resultado, sin ningun byte de sobrecoste y compatible con `llama.cpp`, LM Studio y Ollama sin cambios, reduce el sesgo DC por fila 662 veces (de 0,0834 a 0,000126), rebaja la KLD 15,7 veces respecto al `llama-quantize` estandar (de 0,7763 a 0,0494) y supera al alternado ingenuo en todos los dominios probados (KLD de codigo un 13,7 % menor).

La segunda es la ley de asignacion `UP > DOWN`: al elevar al cuadrado la activacion, los errores de `ffn_up_exps` se elevan al cuadrado y cambian el soporte de disparo, mientras que `ffn_down_exps` es lineal una vez corregido el sesgo DC, por lo que `ffn_up_exps` debe recibir mayor precision. El perfilado de 58,72 millones de neuronas en 46 areas multilingues, codigo, STEM y creatividad mostro que las 12 capas MoE superiores concentran el 89,61 % de la energia protegida (`L01`/`blk.04` sola supone el 30,67 %), mientras que las 10 capas mas frias (35,7 % de los bytes de expertos) solo aportan el 2,93 %. Ademas, extraer la capa `blk.40` (MTP) a un GGUF independiente libera entre 1,0 y 1,6 GiB de VRAM sin perder capacidad especulativa.

## Capacidades

- Generacion de texto conversacional de proposito general en siete idiomas: ingles, fines, aleman, frances, italiano, checo y hungaro.
- Vision y entrada imagen-texto mediante el proyector Pixtral `mmproj-Mistral-5-Nano-95B-A7B-BF16.gguf`; verificado OCR de imagen en ambas cuantizaciones.
- Razonamiento cientifico evaluado en GPQA-198: simple eleccion entre respuestas no vacias y scoring estricto.
- Codigo y HTML5 Canvas: la variante de 29 GiB genera un script Python de 459 lineas con 6 de 6 tests superados y un canvas HTML5 de 600 lineas que pasa `node --check`.
- Decodificacion especulativa con cabezal MTP opcional (`-md`): mejora de un 19,8 % en velocidad de codificacion Python (170,8 a 204,5 tok/s).
- Soporte multilingue evaluado en fines finlandes (`Kotus-200`) y dominio tecnico PLC/CNC en fines (`Ind80`), con ausencia de contaminacion CJK y cirilico en `Euro-120` (0 de 120 en ambas variantes).
- No se menciona en la informacion disponible soporte de tool calling, function calling, comportamiento de agente ni modo de razonamiento explicito con etiquetas think. El autor tampoco documenta una longitud de contexto especifica ni capacidades de audio.

## Casos de uso

- Atencion al cliente multilingue en el norte y centro de Europa: la cobertura de en, fi, de, fr, it, cs y hu permite atender consultas en el idioma del usuario con un unico modelo desplegado en dos RTX 5090; la variante de 43 GiB ofrece una KLD de 0,0447, adecuada para produccion.
- Asistente de codigo en estaciones de trabajo con una sola GPU: la variante de 29 GiB (30,05 GiB) corriene una RTX 5090 de 32 GiB a 200,2 tok/s y genera ficheros Python e HTML5 verificables, por lo que sirve para autocompletado y generacion de scripts sin servidor dedicado.
- Procesamiento de documentos escaneados con OCR: el proyector Pixtral en BF16 mas cualquiera de las dos cuantizaciones permite extraer texto de imagenes; la prueba de OCR paso en 6,7 s con la variante grande y 13,5 s con la pequena, sin deriva CJK.
- Razonamiento cientifico y soporte de investigacion: la variante de 43 GiB conserva el 75,25 % en GPQA-198 frente al 75,76 % del modelo nativo, con lo que se utiliza para responder preguntas de nivel graduado en entornos sin acceso a la version de 54 GiB.
- Documentacion tecnica industrial y normativa finesa: el modelo base y los archivos soportan fines de nivel competitivo (`Kotus-200` con 88,3 % de respuestas no vacias en la variante grande); la variante de 29 GiB degrada la recuperacion de hechos y estatutos poco frecuentes, por lo que debe reservarse a la de 43 GiB para este caso.
- Despliegue en Mac con 64 GiB o en servidores de 48 GiB: al tratarse de GGUF estandar compatible con llama.cpp, LM Studio y Ollama, la variante de 43 GiB se ejecuta en Apple Silicon sin recompilar, lo que cubre desarrollo local y demostraciones.
- Codificacion acelerada con decodificacion especulativa en produccion: cargar `mtp-Mistral-5-Nano-95B-A7B-MXFP4-BF16.gguf` como borrador con `-md` eleva la velocidad de 170,8 a 204,5 tok/s en Python, util cuando la latencia importa sin salir de la infraestructura de 2x RTX 5090.
- Evaluacion comparativa y auditoria de cuantizaciones: el repositorio incluye recetas y el codigo `zsign_opt.c`, por lo que investigadores pueden reproducir los resultados de KLD y sesgo DC en sus propios MoE `squared_relu`.

## Benchmarks y rendimiento

Resultados publicados por el autor con `llama.cpp b13709`, `--no-mtp` y ajustes identicos para el modelo nativo y las dos cuantizaciones:

| Modelo (`llama.cpp b13709`, `--no-mtp`) | Tamano | Hardware | Velocidad | GPQA-198 (no vacio) | Kotus-200 FI (no vacio) | Ind80 FI PLC/CNC | FI-Coder-20 (sandbox) | Euro-120 CJK/CYR | OCR vision (`mmproj`) |
|---|---|---|---|---|---|---|---|---|---|
| Nativo oficial MXFP4/BF16 | 54,04 GiB | 2x RTX 5090 | 122,9 tok/s | 75,76 % (87,2 %) | 65,00 % (82,3 %) | 81,25 % | 100,0 % (20/20) | 0 / 0 (94,2 %) | no disponible |
| QuantWise-v2-42GiB | 43,11 GiB | 2x RTX 5090 | 170,8 tok/s (+38,9 %) | 75,25 % (90,3 %) | 56,50 % (88,3 %) | 75,00 % | 100,0 % (20/20) | 0 / 0 (97,5 %) | PASS (6,7 s, 0 CJK) |
| QuantWise-v2-29GiB | 30,05 GiB | 1x RTX 5090 | 200,2 tok/s (+62,9 %) | 68,18 % (83,3 %) | 50,50 % (66,9 %) | 67,50 % | 85,0 % (17/20) | 0 / 0 (97,5 %) | PASS (13,5 s, no disponible) |

Metricas de fidelidad de cuantizacion:

| Metrica | `llama-quantize` estandar | zsign-v2_full | Mejora |
|---|---|---|---|
| KLD medio | 0,7763 | 0,0494 | 15,7x menor |
| Sesgo DC por fila | 0,0834 | 0,000126 | 662x menor |
| KLD en codigo | referencia | -13,7 % frente a alternado `+-` | no disponible |
| KLD medio en la variante de 42 GiB | no disponible | 0,0447 | no disponible |

Decodificacion especulativa con MTP: la variante de 42 GiB pasa de 170,8 a 204,5 tok/s en codificacion Python con el borrador `mtp-*.gguf`, una mejora del 19,8 %. La variante de 29 GiB se anuncia en el rango de 200 a 213 tok/s en 1x RTX 5090.

## Requisitos de hardware

- Variante de 42 GiB: necesita 48 GiB de VRAM. Funciona en 2x RTX 5090 (2x 32 GiB), 2x 24 GiB y Mac con 64 GiB o mas. La velocidad medida es de 170,8 tok/s en 2x RTX 5090, con MTP 204,5 tok/s.
- Variante de 29 GiB: cabe en una unica RTX 5090 de 32 GiB o en Mac de 48 GiB o mas, a 200,2 tok/s (hasta 213 tok/s segun el autor).
- Proyector multimodal: `mmproj-...-BF16.gguf` de 3,15 GiB se carga en GPU con la variante de 42 GiB; con la variante de 29 GiB en una sola 5090 se recomienda `--no-mmproj-offload` para ejecutarlo en CPU.
- Cabezal MTP: 4,75 GiB adicionales si se usa decodificacion especulativa con `-md`.
- No se han documentado pruebas en A100, H100 ni GPUs de 16 GiB; el tamano minimo publicado es 30,05 GiB, por lo que no cabe en GPUs de consumo de 24 GiB sin otras reducciones no descritas.
- Opciones de despliegue validadas: `llama.cpp b13709` con recetas `--tensor-type-file`, LM Studio y Ollama; los ficheros son GGUF estandar sin sobrecoste. No se documentan vLLM, TGI ni otros motores.
- Latencia de OCR: 6,7 s en la variante de 42 GiB y 13,5 s en la de 29 GiB.

## Comparativa con modelos similares

| Criterio | Mistral-5-Nano-95B-QuantWise-v2-42GiB | Mistral-5-Nano-95B-QuantWise-v2-29GiB | NemoChonk-Nano-95B-A7B-Preview MXFP4/BF16 |
|---|---|---|---|
| Parametros totales / activos | 95,19B / ~7B | 95,19B / ~7B | 95,19B / ~7B |
| Tamano en disco | 43,11 GiB | 30,05 GiB | 54,04 GiB |
| Hardware minimo | 48 GiB VRAM | 1x RTX 5090 32 GiB | 2x RTX 5090 |
| Velocidad medida | 170,8 tok/s (2x 5090) | 200,2 tok/s (1x 5090) | 122,9 tok/s (2x 5090) |
| GPQA-198 no vacio | 75,25 % | 68,18 % | 75,76 % |
| Kotus-200 FI no vacio | 88,3 % | 66,9 % | 82,3 % |
| FI-Coder-20 | 20/20 | 17/20 | 20/20 |
| Vision | Pixtral BF16 (PASS OCR) | Pixtral BF16 (PASS OCR) | no evaluado en el repositorio |
| Licencia | mistral-5-ecosystem-open-weight-license | misma | la del modelo base (no disponible en detalle) |

Al no haber datos de otros modelos de tamano o categoria comparables en la informacion proporcionada, la comparativa se limita a las tres variantes de esta familia.

## Limitaciones y advertencias

- La variante de 29 GiB degrada la calidad en hechos poco frecuentes y normativa: poca recuperacion en `Kotus-200` (66,9 % frente a 82,3 % del nativo) y -7,6 puntos porcentuales en GPQA-198, ademas de 17/20 en `FI-Coder-20` frente a 20/20. No es adecuada para tareas de precision factual o legal.
- La variante de 42 GiB evalua 75,25 % en GPQA-198 frente a 75,76 % del nativo: la perdida global es baja pero no nula, y los benchmarks son autoinformados por el autor con 198 preguntas, sin verificacion independiente.
- El modelo base es una vista previa (`Preview`) y las cuantizaciones se publicaron el mismo dia, con 0 descargas y 0 likes; no hay validacion comunitaria.
- La licencia es `mistral-5-ecosystem-open-weight-license` con `license: other`; las condiciones exactas estan en `LICENSE.md` del repositorio y no se detallan en la informacion disponible. Es necesario revisarlas antes de uso comercial.
- Los idiomas soportados se limitan a en, fi, de, fr, it, cs y hu; el propio autor documenta contaminacion CJK y cirilico en `Euro-120`, aunque la medicion fue de 0 de 120 en las dos variantes. No hay datos sobre otros idiomas.
- No se documenta la longitud de contexto del modelo base, lo que impide estimar el comportamiento en conversaciones o documentos largos.
- Riesgo de alucinacion no medido en benchmarks: los unicos indicadores son tasas de respuestas no vacias en GPQA-198 y `Kotus-200` y una prueba de codigo; no hay evaluacion de fidelidad factual ni de sesgos.
- La tecnica `zsign-v2_full` es una invencion del autor, publicada junto con el codigo `zsign_opt.c` y las recetas, pero sin revision por pares independiente.
- La decodificacion especulativa requiere cargar 4,75 GiB adicionales del cabezal MTP y solo aporta un 19,8 % de mejora en codificacion Python; en otros dominios no se publican resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Mistral-5-Nano-95B-QuantWise-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Issue de referencia en llama.cpp sobre el sesgo de ceros: https://github.com/ggml-org/llama.cpp/issues/35179
- Licencia: `LICENSE.md` dentro del repositorio de Hugging Face
- Integridad: `SHA256SUMS.txt` dentro del repositorio de Hugging Face
- Recetas y codigo: directorio `recipes/` (ficheros `--tensor-type-file`, `zsign_opt.c`, `apply_zsign_opt_gguf.py`) dentro del repositorio de Hugging Face
