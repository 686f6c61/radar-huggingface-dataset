# giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-6.08bpw-hq2-h8-ng8

## Resumen

Qwen4-35B-A3B-Unbound v2.0 EXL3 6.08 bpw es una cuantizacion de alta precision del modelo Qwen4-35B-A3B-Unbound v2.0, un modelo MoE multimodal de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion la firma giacomoferretti y se ha realizado con ExLlamaV3 1.7.5 en formato EXL3 a 6,08 bits por peso, orientada a preservar casi al completo la fidelidad del modelo original en BF16.

El modelo base, desarrollado por nokeepai, es un MoE con capacidad de vision (pipeline image-text-to-text), etiquetas think y decodificacion especulativa mediante cabezas MTP integradas. Esta build concreta de 6,08 bpw esta pensada como referencia casi sin perdida y como profesor de calibracion para las variantes de 3,65 bpw del mismo autor.

Su relevancia actual radica en que permite servir un modelo MoE multimodal de 35B con calidad practicamente identica a BF16 (solo +0,02 % de perplejidad) en GPUs de 32 GB o configuraciones multi-GPU, algo imposible con los pesos originales de 70 GB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision y cabezas MTP para decodificacion especulativa |
| Parametros totales | 35B (pesos en el Hub: 14.322.841.216) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,08 bpw (HQ2, H8, NG8); decodificador a 6,0 bpw, lm_head a 8 bits, MTP a 6,22 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3), con tabla n-grama NG8 en fichero separado de 20,80 GB |
| Tamano del repo | 49,5 GB |
| VRAM de pesos en GPU | 24,53 GiB (decodificador + lm_head, sin embeddings ni vision en RAM) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B de parametros totales y 3B activos, disenado para inferencia multimodal (texto e imagen). Incluye un modulo `hyper_connection_mixer` en la capa 43, cabezas MTP (multi-token prediction) para decodificacion especulativa y una tabla de n-gramas (`ngram_embedding.safetensors`, 20,80 GB) que se carga en RAM y se streamea desde disco, fuera de la VRAM de la GPU. El modelo base incorpora etiquetas think para modo razonamiento.

Esta build es una cuantizacion, no un fine-tune. Se convirtio desde los 33 shards BF16 de `nokeepai/Qwen4-35B-A3B-Unbound` con ExLlamaV3 1.7.5, aplicando `-hq 2` a las cabezas MTP y cuantizando el decodificador a 6,0 bpw (6,08 efectivos) y el `lm_head` a 8 bits. La calibracion se realizo en dos fases: primero con `250 x 2.048` filas por defecto y despues con conversaciones generadas por el propio modelo (`sc_trace.py`, semilla 0, maximo 3.072 tokens por turno), empaquetadas en `384 x 4.096` filas (1.146.778 tokens sin padding). La tabla NG8 reutiliza la version pre-cuantizada de la build v1.3, identica bit a bit a Qwen4 original en los 137 tensores de embedding por capa.

## Capacidades

- Generacion de texto conversacional multi-turno con etiquetas think para razonamiento explicito.
- Comprension de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, VQA y conversaciones que combinan imagen y texto.
- Razonamiento multi-paso y modo thinking.
- Decodificacion especulativa integrada mediante cabezas MTP (sin fichero externo `mtp3.safetensors`), con `draft_confidence` por defecto de 0,25 en ExLlamaV3 1.7.5.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en produccion: el modelo procesa entradas de imagen y texto en una misma conversacion, adecuado para interfaces de chat que combinan capturas, fotos o diagramas con preguntas en lenguaje natural.
- Referencia de calibracion para builds cuantizadas: esta build actua como profesor de calibracion de las variantes de 3,65 bpw del mismo autor, por lo que es util en pipelines de cuantizacion que necesiten generar trazas sinteticas de alta fidelidad.
- Evaluacion de fidelidad de cuantizacion: con solo +0,02 % de perplejidad frente a BF16 y 0,0014 de KL medio en tokens de alta confianza, sirve como baseline casi sin perdida para comparar otras cuantizaciones del mismo modelo.
- Despliegue en servidor con GPU de 32 GB o multi-GPU: el modelo cabe en una A100 40GB, H100 o configuracion de dos RTX 4090 con split de capas, manteniendo calidad practicamente identica a BF16.
- Generacion de codigo y JSON estructurado: segun los datos de fidelidad, los tokens de alta confianza (sintaxis, claves JSON, identificadores) mantienen un KL medio de 0,0014, lo que lo hace adecuado para salidas estructuradas.
- Razonamiento con modo think en tareas complejas: las etiquetas think permiten activar cadenas de razonamiento para problemas de varios pasos, aunque el autor advierte que el ajuste de este modo no se ha evaluado en la build de 6,08 bpw.
- Investigacion sobre cuantizacion de MoE: la receta documentada (calibracion en dos fases, comparticion de capas decodificadoras entre H6 y H8, cuantizacion de MTP con `-hq 2`) es un caso de estudio reproducible para quienes trabajan en cuantizacion de modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas de fidelidad de cuantizacion frente a BF16, medidas con `exllamav3/eval/qbench.py` sobre una traza sintetica en ingles de 24 filas (32.875 tokens de entrada y 62.174 de respuesta):

| Metrica | 6.08 HQ2 H8 | 3.65 HQ2 H6 | 3.65 HQ2 H8 | BF16 (referencia) |
|---|---|---|---|---|
| PPL | no disponible | no disponible | no disponible | 1,27787 |
| Delta PPL vs BF16 | +0,02 % | +3,01 % | +3,01 % | 0 % |
| KL mediana | 0,0001 | 0,0004 | 0,0004 | 0,000080 (ruido) |
| KL media | 0,0160 | 0,0489 | 0,0488 | 0,011239 (ruido) |
| KL en tokens de alta confianza (66,3 %) | 0,0014 | no disponible | no disponible | no disponible |

La build de 6,08 bpw queda a +0,0048 de KL media por encima del ruido de redondeo de BF16. No se han ejecutado benchmarks de velocidad ni de serving end-to-end en esta build, porque sus 24,53 GiB de pesos exceden una GPU de 24 GB.

## Requisitos de hardware

- VRAM de pesos en GPU: 24,53 GiB solo para decodificador y `lm_head`, antes de cache KV, activaciones y scratch de draft.
- Memoria adicional en RAM: 20,80 GB para `ngram_embedding.safetensors`, que se streamea desde disco y no ocupa VRAM.
- GPU recomendadas: A100 40GB, H100, L40S o cualquier GPU de 32 GB o mas; tambien valido en configuracion multi-GPU con split de capas.
- No cabe en GPU de consumo de 24 GB (RTX 3090/4090) en esta build; para esas GPUs el autor recomienda las variantes de 3,65 bpw (14,87-14,99 GiB de pesos en GPU).
- Motor de despliegue: ExLlamaV3 >= 1.7.5 (necesario para el seguimiento de pasos MTP, la sincronizacion privada de K/V de MTP y el `draft_confidence` por defecto de 0,25). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI en el formato EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada; no se ejecutaron pruebas de velocidad en esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 EXL3 6.08 HQ2 H8 (este) | 35B totales, 3B activos | no disponible | EXL3 6,08 bpw | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| Qwen4-35B-A3B-Unbound v2.0 EXL3 3.65 HQ2 H6 NG8 | 35B totales, 3B activos | no disponible | EXL3 3,65 bpw | Apache 2.0 | Hugging Face; +3,01 % PPL; 14,87 GiB en GPU |
| Qwen4-35B-A3B-Unbound v2.0 EXL3 3.65 HQ2 H8 NG8 | 35B totales, 3B activos | no disponible | EXL3 3,65 bpw | Apache 2.0 | Hugging Face; +3,01 % PPL; 14,99 GiB en GPU |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B totales, 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face, 33 shards |

Las tres builds EXL3 comparten decodificador calibrado y solo divergen en `lm_head` (6 u 8 bits) y en el empaquetado del modelo lateral. La build de 6,08 bpw es la unica con calidad practicamente sin perdida, a costa de duplicar la VRAM necesaria frente a las de 3,65 bpw.

## Limitaciones y advertencias

- Requiere GPU de 32 GB o mas o multi-GPU; no es desplegable en una RTX 3090/4090 de 24 GB.
- No se han ejecutado pruebas de serving end-to-end, de velocidad ni del ajuste de las etiquetas think en esta build; el rendimiento real en produccion esta sin verificar.
- La evaluacion de fidelidad se realizo sobre una traza sintetica en ingles de 24 filas, insuficiente para extrapolar comportamiento en otros idiomas o dominios.
- Idioma y cobertura multilingue no documentados en la informacion disponible.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un modelo cuantizado a 6,08 bpw, el riesgo deberia ser similar al del BF16, pero no hay datos especificos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La tabla n-grama NG8 debe mantenerse junto a los shards y es un fichero de 20,80 GB que se streamea desde disco; su ausencia rompe la inferencia.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de atribucion y aviso de licencia. El autor conserva `LICENSE` y `NOTICE` del modelo upstream.
- El modelo upstream es de nokeepai y no de Alibaba; el autor de la cuantizacion no es el desarrollador del modelo base.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-6.08bpw-hq2-h8-ng8
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Revision BF16 v2.0 usada como fuente: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/1995ec9181713b29a54df791ddb2146a9c2b1c07
- Build hermana 3.65 HQ2 H6 NG8: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-3.65bpw-hq2-h6-ng8
- Build hermana 3.65 HQ2 H8 NG8: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-3.65bpw-hq2-h8-ng8
- Tabla NG8 reutilizada (v1.3): https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-3.65bpw-hq2-h6-ng8/blob/b5d9970ab63d953b38bb07b4c7e460ada5a5272a/ngram_embedding.safetensors
- ExLlamaV3 1.7.5 (revision usada): https://github.com/turboderp-org/exllamav3/tree/030a1bd4e710207af7d1020d59dfc69eece2b337
- Sitio de nokeep (upstream): https://nokeep.ai
- Fichero de calibracion: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-6.08bpw-hq2-h8-ng8/resolve/main/calibration/unbound_v2_0_sc_trace_6bpw_384x4096.safetensors
