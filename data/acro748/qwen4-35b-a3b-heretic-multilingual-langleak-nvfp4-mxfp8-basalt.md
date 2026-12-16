# Acro748/Qwen4-35B-A3B-Heretic-Multilingual-Langleak-NVFP4-MXFP8-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-Multilingual-Langleak-NVFP4-MXFP8-Basalt es un empaquetado cuantizado en formato Basalt derivado de `synthetic0x/Qwen4-35B-A3B-Heretic`, un modelo Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE) en su variante "abliterated". El autor, Acro748, publica dos variantes (A y B) que fusionan dos LoRA sobre la base Heretic: una correccion multilingue en `lm_head` y un "langleak-fix" que actua sobre 190 modulos de atencion, ademas de una correccion opcional de proyeccion ortogonal en `ssm_out`.

El modelo resuelve el problema de distribuir un MoE grande con vision y contexto largo en un formato de pesos de baja precision: expertos enrutados en NVFP4, bordes en MXFP8 en las capas 0-3 y 36-39, proyecciones densas en Q8_0, cabeza en int8, hiperconexiones E4M3 y capas MTP de borrador oficiales extraidas de los shards 31-33 de `Qwen/Qwen4-35B-A3B`. Es relevante ahora porque permite ejecutar un MoE multimodal de 35B en GPUs con soporte de FP4/FP8 de nueva generacion (Blackwell), con decodificacion especulativa integrada y una licencia Apache 2.0 permisiva.

El pipeline declarado es `image-text-to-text`, el tamano del repositorio es de 95,4 GB y la libreria de carga es `basalt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion lineal e indexada, hiperconexiones (E4M3) y capas MTP; pipeline image-text-to-text |
| Parametros totales | 35B (denominacion del modelo; no se detalla el desglose exacto) |
| Parametros activos | 3B (denominacion "A3B") |
| Longitud de contexto | Hasta 65.536 tokens en la suite de calidad; el pack declara `--kv nvfp4 256k` (256k de cache KV) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (bordes capas 0-3 y 36-39), Q8_0 (proyecciones densas), int8 (cabeza), E4M3 (hiperconexiones) |
| Idiomas soportados | No disponible (etiqueta "multilingual"; la variante B reporta 0% de fuga a otros idiomas en pruebas en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, 20 secciones por pack); no se publican GGUF ni safetensors en este repo |

## Arquitectura y entrenamiento

El modelo parte de `synthetic0x/Qwen4-35B-A3B-Heretic`, una variante abliterada del Qwen4-35B-A3B oficial. La arquitectura es un MoE con atencion hibrida: combina atencion lineal (`in_proj_qkv/z/a/b/out_proj`) con atencion indexada (`q/k/v/o`), hiperconexiones cuantizadas en E4M3 y capas de prediccion multi-token (MTP) tomadas de los shards 31-33 del modelo oficial `Qwen/Qwen4-35B-A3B`. El pipeline declarado es image-text-to-text, por lo que admite entrada de imagen y texto.

La cadena de fusion documentada es: (1) base Heretic abliterada; (2) `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`, solo en `lm_head`, escala alpha/r = 1,0; (3) LoRA denso `Qwen4-35B-A3B-Heretic-V2-DenseOnly.gguf` sobre capas 8-33, rango 3, escala 1,5; (4) correccion de proyeccion ortogonal en `ssm_out` para eliminar el artefacto de permutacion de columnas del paso 3, con dos variantes: ninguna (A) o 1,5x (B); (5) LoRA `langleak-fix` de Baguvics (PEFT, r=16, alpha=16, escala 1,0) aplicado a 190 modulos de atencion. La cuantizacion reempaqueta los expertos enrutados en NVFP4 y las capas 0-3 y 36-39 en MXFP8; el bloque de expertos ocupa 21.139.423.232 bytes tras el reempaquetado y `hc_fp8` ocupa 353.740.800 bytes incluyendo filas MTP. Los artefactos del tokenizer son identicos a los del repo V3.2 para permitir comparaciones cruzadas. El pack incluye el drafter DFlash2 para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte multilingue reforzado mediante la LoRA en `lm_head`; la variante B reporta 0% de fuga a idiomas extranjeros en pruebas en coreano.
- Atencion hibrida (lineal + indexada) con corregido "langleak-fix" sobre 190 modulos de atencion.
- Decodificacion especulativa mediante capas MTP oficiales y drafter DFlash2.
- Modo "abliterated" (Heretic): el modelo reduce rechazos, con mayor "directness" en la variante B.
- Contexto largo de hasta 65.536 tokens en la evaluacion de calidad, con cache KV NVFP4 de hasta 256k.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal de 35B en GPU Blackwell: al usar NVFP4 en expertos y MXFP8 en bordes, el pack cabe en GPUs con soporte nativo de FP4 (serie B200/RTX 50) reduciendo la huella frente a BF16.
- Inferencia de baja latencia con decodificacion especulativa: las capas MTP y el drafter DFlash2 permiten generar varios tokens por paso, adecuado para asistentes interactivos con 3B de parametros activos.
- Atencion al cliente multilingue: la correccion en `lm_head` y el `langleak-fix` sobre atencion mejoran la pureza idiomatica; la variante B es la recomendada si el caso de uso es en coreano.
- Procesamiento de documentos con imagen y texto en contexto largo: el pipeline image-text-to-text y los 65.536 tokens de contexto permiten analizar capturas, formularios o paginas escaneadas junto con texto extenso.
- Evaluacion de cuantizacion y calibracion: el repo publica una suite de calidad (KLD, top-1, PPL ratio) frente a Qwen4 BF16 de referencia, util para investigadores que comparan esquemas NVFP4/MXFP8.
- Investigacion sobre modelos abliterados: la variante A preserva mejor la distribucion de referencia (KLD 0,1413, top-1 90,26%), lo que la hace preferible cuando se necesita fidelidad al modelo base; la B prioriza "directness" y pureza de idioma.
- Comparativa controlada de merges LoRA: la cadena de fusion y los artefactos de tokenizer identicos al repo V3.2 permiten aislar el efecto de cada LoRA en experimentos reproducibles.

## Benchmarks y rendimiento

Suite de calidad del autor frente a Qwen4 BF16 oficial (`ref_qwen4_35b.safetensors`, role=assistant, top=256, max_context=65536, boot=2000, `--kv nvfp4 256k`; 417 conversaciones / 205.459 filas):

| Variante | KLD media | Mediana | p99.9 | Max | Top-1 igual | Ratio PPL |
|---|---|---|---|---|---|---|
| A — sin correccion + langleak | 0,1413 ± 0,0063 | 0,00203 | 4,56 | 11,20 | 90,26% | 1,1347 |
| B — correccion 1,5x + langleak | 0,1654 ± 0,0077 | 0,00209 | 5,36 | 12,32 | 89,65% | 1,1593 |

Referencia del repo V3.2 (misma suite, sin langleak): NVFP4 uniforme 0,1292 KLD / 91,31% top-1; bordes MXFP8 en capas 0-3 y 36-39 0,1271 KLD / 91,34% top-1.

El autor indica que anadir `langleak-fix` multiplica por ~2,4 la KLD mediana respecto a packs sin esa LoRA, a cambio de mejorar la estabilidad en la cola extrema y la pureza multilingue.

## Requisitos de hardware

- VRAM estimada: el repo pesa 95,4 GB en disco en formato Basalt; el bloque de expertos tras el reempaquetado MXFP8 ocupa 21,1 GB y `hc_fp8` 353,7 MB. La VRAM de inferencia depende de la cache KV (hasta 256k en NVFP4) y del drafter DFlash2; no se publica una cifra exacta.
- GPU recomendadas: no disponible de forma explicita; el uso de NVFP4 y MXFP8 implica GPUs con soporte nativo FP4/FP8 (Blackwell: B200, RTX 50) para aprovechar el formato sin de-cuantizacion.
- GPU de consumo: no confirmado; el peso completo (95,4 GB) excede la VRAM de cualquier GPU de consumo actual en una sola tarjeta.
- Opciones de despliegue: libreria `basalt` (formato `.basalt`); no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (variante A) | 35B totales / 3B activos | 65.536 (hasta 256k KV NVFP4) | 0,1413 / 90,26% | Apache 2.0 | Hugging Face (basalt) |
| Este pack (variante B) | 35B totales / 3B activos | 65.536 (hasta 256k KV NVFP4) | 0,1654 / 89,65% | Apache 2.0 | Hugging Face (basalt) |
| Qwen4-35B-A3B BF16 oficial | 35B totales / 3B activos | No disponible | Referencia (0 KLD) | No disponible | No disponible |
| Pack V3.2 (NVFP4 uniforme) | 35B totales / 3B activos | No disponible | 0,1292 / 91,31% | No disponible | Repo companion |
| Pack V3.2 (MXFP8 edges) | 35B totales / 3B activos | No disponible | 0,1271 / 91,34% | No disponible | Repo companion |

## Limitaciones y advertencias

- Modelo abliterado: la base Heretic reduce rechazos de forma deliberada, lo que puede incrementar la generacion de contenido sensible o no deseado en produccion sin filtros adicionales.
- Divergencia respecto al modelo de referencia: la KLD media de 0,1413 (A) y 0,1654 (B) frente a BF16 implica degradacion medible; el ratio de PPL es 1,1347 y 1,1593 respectivamente.
- La LoRA `langleak-fix` multiplica por ~2,4 la KLD mediana, sacrificando fidelidad en filas tipicas a cambio de robustez en la cola.
- La variante B tiene mayor divergencia (p99.9 de 5,36 frente a 4,56) y menor top-1 (89,65% frente a 90,26%).
- El formato Basalt y la libreria `basalt` son poco extendidos; no se documenta compatibilidad con ecosistemas estandar como vLLM, llama.cpp u Ollama.
- Tamano del repo de 95,4 GB: requiere almacenamiento y ancho de banda considerables.
- Idiomas soportados no declarados formalmente; la evidencia de pureza idiomatica se limita a pruebas en coreano.
- Sin datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de tool calling o agentes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- Fecha de creacion del repo: 16 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Acro748/Qwen4-35B-A3B-Heretic-Multilingual-Langleak-NVFP4-MXFP8-Basalt
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- GGUF base Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Modelo oficial Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
