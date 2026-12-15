# BobClawblaw/Qwen3.8-27B-EXL3-4bpw

## Resumen

Qwen3.8-27B-EXL3-4bpw es una cuantizacion EXL3 de 4 bits por peso (4.00 bpw, codebook `mul1`) del modelo multimodal Qwen/Qwen3.8-27B, realizada por el usuario BobClawblaw con su propio cuantizador nativo Metal para Apple Silicon (TensorFold). El checkpoint pesa 15,72 GiB en disco frente a los aproximadamente 52 GiB del original en BF16, y es compatible bit a bit con el formato estandar de ExLlamaV3 (2.426 tensores que coinciden 1 a 1 con `turboderp/Qwen3.8-27B-exl3`).

El modelo base es un transformer hibrido con 64 capas: 48 capas Gated DeltaNet (atencion lineal) y 16 capas de atencion completa, mas una cabeza MTP y una torre de vision de 27 capas. La cuantizacion preserva en BF16/FP32 sin perdida los embeddings, las normas, la torre de vision y las proyecciones pequenas de GDN, y aplica EXL3 4.00 bpw a las 408 matrices lineales del decodificador y EXL3 6.00 bpw a la LM head.

Su relevancia practica es que permite ejecutar un modelo de 27B con vision, tool calling y salidas estructuradas en hardware Apple Silicon (Metal) y en NVIDIA CUDA con el motor TensorFold, con una degradacion de perplejidad de solo +0,562% frente a BF16 en WikiText-2 y con soporte de decodificacion especulativa DFlash2 que multiplica por 5 el throughput en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 48 capas Gated DeltaNet + 16 capas de atencion completa + 1 MTP; torre de vision de 27 capas |
| Parametros totales | 8.430.253.296 (según metadatos del Hub); el autor indica 27B en el nombre y en la tabla de componentes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 4.00 bpw `mul1` (408 matrices lineales), EXL3 6.00 bpw `mul1` (lm_head), FP16 verbatim (in_proj_a, in_proj_b), BF16/FP32 lossless (embeddings, normas, torre de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato ExLlamaV3, 2.426 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina 48 capas Gated DeltaNet (mecanismo de atencion lineal con estado recurrente) con 16 capas de atencion completa, distribuidas en 64 capas totales, mas una cabeza de prediccion multi-token (MTP) y una torre de vision de 27 capas para entrada image-text-to-text. Sobre esta arquitectura, la cuantizacion EXL3 se aplica a las 408 matrices lineales del decodificador y MTP con 4.00 bpw, mientras que la LM head (248.320 x 5.120) se cuantiza a 6.00 bpw para preservar la calidad de la distribucion de salida (32,24 dB de SNR).

La cuantizacion se realizo en 44,8 minutos en Apple Silicon mediante calibracion Hessiana secuencial con propagacion de error, usando un corpus estandar de ExLlamaV3 de 250 x 2048 tokens sobre los dominios c4, code, multilingual, technical, wiki, tiny y random, con la matriz H = X^T X acumulada en FP64. La innovacion tecnica destacable es el uso del cuantizador nativo Metal de TensorFold, que produce un checkpoint bit-compatible con ExLlamaV3 CUDA, y la verificacion de paridad con decodificacion especulativa DFlash2 (drafter `z-lab/Qwen3.8-27B-DFlash2`) tanto en Metal como en CUDA. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text), con pruebas verificadas de PNG, JPEG, WebP, conteo, razonamiento espacial, graficos de barras y multi-imagen.
- Tool calling / function calling con la API de OpenAI: modo automatico, sin llamada, requerido, nombrado, paralelo, multi-turno y en streaming.
- Salidas estructuradas con restricciones de gramatica: `json_schema`, `json_object`, regex, choice y manejo de regex invalida (400).
- Razonamiento multi-paso y modo thinking con interruptor de activacion.
- Decodificacion especulativa DFlash2 con paridad exacta frente a decodificacion plana.
- Soporte de la API Anthropic `/v1/messages` con `tool_use`.
- Cache de prompt en caliente y ejecucion concurrente (`--parallel 2`).
- Penalizaciones de presencia y frecuencia.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto en un mismo turno, por lo que puede gestionar consultas con capturas de pantalla o fotos de producto manteniendo conversaciones multi-turno con tool calling para consultar sistemas internos.
- Generacion de codigo asistida en produccion: con tool calling paralelo y salidas JSON estrictas, puede integrarse en pipelines de CI/CD para revisar codigo, invocar herramientas de build y devolver resultados estructurados.
- Extraccion estructurada de documentos: la combinacion de vision y `json_schema` permite convertir facturas, graficos o formularios en JSON validado sin post-procesado fragil.
- Agentes autonomos multi-paso: el soporte de modo thinking, tool calling paralelo y cache de prompt permite construir agentes que planifican y ejecutan llamadas a herramientas en varios pasos.
- Analisis de imagenes tecnicas: las pruebas de conteo, razonamiento espacial y graficos de barras lo hacen adecuado para inspeccion de diagramas, dashboards y capturas de monitorizacion.
- Despliegue local en Apple Silicon: con 15,72 GiB en disco y decodificacion DFlash2 de hasta 184,5 tok/s en M5 Ultra, es viable como asistente local en estaciones de trabajo Mac sin GPU dedicada.
- Servicio de inferencia en CUDA: en NVIDIA GB10 alcanza 77,9 tok/s con DFlash2, suficiente para servir peticiones concurrentes con salidas estructuradas y vision en un nodo unico.
- Clasificacion y enrutado con salida restringida: las gramaticas regex y choice permiten forzar etiquetas concretas en tareas de moderacion o enrutado.

## Benchmarks y rendimiento

Calidad en WikiText-2 (32 x 2048 = 65.504 tokens evaluados):

| Checkpoint | Cuantizador | Tamano | PPL | vs BF16 | KLD vs BF16 (nats/tok) | Top-1 Agreement |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B | BF16 referencia | 52 GiB | 6,9380 | baseline | 0,00000 | 100,00% |
| turboderp/Qwen3.8-27B-exl3 | ExLlamaV3 CUDA | 15,70 GiB | 6,9745 | +0,526% | 0,01320 | 95,31% |
| BobClawblaw/Qwen3.8-27B-EXL3-4bpw | TensorFold Metal | 15,70 GiB | 6,9770 | +0,562% | 0,01363 | 95,24% |

Rendimiento de decodificacion y pruebas funcionales (suite de 29 pruebas):

| Plataforma | Checkpoint | Modo | Suite | Paridad plano == DFlash2 | Decode 256 tok / aceptacion DFlash2 |
|---|---|---|---|---|---|
| NVIDIA GB10 CUDA (sm_121) | TensorFold Metal EXL3 | Plano | 29/29 | baseline | 15,71 tok/s (16,30 s) |
| NVIDIA GB10 CUDA (sm_121) | TensorFold Metal EXL3 | DFlash2 | 29/29 | 29/29 exacto | 77,9 tok/s decode (75,76 tok/s wall, 4,96x, 6,24 tok/ronda) |
| NVIDIA GB10 CUDA (sm_121) | turboderp CUDA EXL3 | Plano | 29/29 | baseline | 15,65 tok/s (16,36 s) |
| NVIDIA GB10 CUDA (sm_121) | turboderp CUDA EXL3 | DFlash2 | 29/29 | 29/29 exacto | 68,9 tok/s decode (67,24 tok/s wall, 4,39x, 5,69 tok/ronda) |
| Apple Silicon Metal 4 NAX (M5 Ultra) | TensorFold Metal EXL3 | Plano | 29/29 + 6/6 gate | baseline | 36,1-37,5 tok/s decode (0,05 s TTFT) |
| Apple Silicon Metal 4 NAX (M5 Ultra) | TensorFold Metal EXL3 | DFlash2 | 29/29 + 6/6 gate | 100% exacto | 184,5 tok/s medio (5,11x; 280,5 tok/s / 7,77x estructurado; 237,2 tok/s logica off; pico 384,2 tok/s) |
| Apple Silicon Metal 3 (non-NAX) | TensorFold Metal EXL3 | Plano / DFlash2 | 29/29 + 6/6 gate | 100% exacto | 5,6 tok/s plano / 11,4-18,1 tok/s DFlash2 (2,04x, fallback automatico en M1-M4) |

La suite de 29 pruebas cubre 7 comprobaciones de vision, 7 de tool calling, 5 de salida estructurada, `--parallel 2`, cache de prompt, interruptor de thinking, API Anthropic `/v1/messages`, penalizaciones y un benchmark de Python Dijkstra con decodificacion greedy de 256 tokens. La paridad entre Metal y CUDA coincidio caracter por caracter en 27/29 prompts.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 16 GiB para el checkpoint de 15,72 GiB mas overhead de contexto y cache KV; el original en BF16 requiere unos 52 GiB.
- GPU recomendadas: NVIDIA GB10 (sm_121) verificado; Apple Silicon M5 Ultra (Metal 4 NAX) verificado; M1-M4 (Metal 3 non-NAX) funcionan con fallback automatico y menor throughput.
- Cabe en GPU consumer: no disponible (no se han publicado pruebas con RTX 4090 u otras consumer; el checkpoint de ~16 GiB es compatible en tamano con GPUs de 24 GiB, pero no hay datos verificados).
- Opciones de despliegue: motor TensorFold (servidor compatible con OpenAI y API Anthropic `/v1/messages`), formato ExLlamaV3 compatible con el ecosistema ExLlamaV3; decodificacion especulativa con `z-lab/Qwen3.8-27B-DFlash2`.
- Latencia y throughput: TTFT de 0,05 s en M5 Ultra (plano); 36,1-37,5 tok/s planos y hasta 384,2 tok/s de pico con DFlash2 en M5 Ultra; 15,71 tok/s planos y 77,9 tok/s con DFlash2 en GB10 CUDA; 5,6 tok/s planos en Metal 3 non-NAX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad (WikiText-2 PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BobClawblaw/Qwen3.8-27B-EXL3-4bpw | 8,43B (metadatos) / 27B nominal | No disponible | EXL3 4bpw (Metal) | 6,9770 (+0,562% vs BF16) | Apache-2.0 | Hugging Face, 38 descargas |
| turboderp/Qwen3.8-27B-exl3 | 27B nominal | No disponible | EXL3 4bpw (CUDA) | 6,9745 (+0,526% vs BF16) | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.8-27B | 27B nominal | No disponible | BF16 | 6,9380 (baseline) | Apache-2.0 | Hugging Face |

El checkpoint de BobClawblaw es funcionalmente equivalente al de turboderp en calidad (+0,036 puntos de PPL de diferencia) y bit-compatible con el, pero anade soporte nativo Metal y verificacion de paridad con DFlash2 en ambas plataformas. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de 27B, puede producir contenido incorrecto, especialmente en vision con imagenes ambiguas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible; no se debe asumir cobertura multilingue sin verificar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.8-27B; conviene revisar la model card del base.
- Caveat de produccion: el checkpoint requiere el motor TensorFold o un runtime compatible con ExLlamaV3; no es un GGUF y no funciona en llama.cpp, Ollama ni vLLM sin conversion. El rendimiento en Metal 3 (M1-M4) cae a 5,6 tok/s en modo plano.
- La cuantizacion de la LM head a 6.00 bpw y el resto a 4.00 bpw implica una degradacion medida de +0,562% en perplejidad y 95,24% de acuerdo top-1 frente a BF16; para tareas sensibles a la distribucion de salida conviene validar con datos propios.
- El repositorio tiene 38 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente; los resultados reportados provienen del propio autor.
- La discrepancia entre los 8.430.253.296 parametros de los metadatos del Hub y los 27B nominales del nombre no esta explicada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen3.8-27B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint EXL3 de referencia: https://huggingface.co/turboderp/Qwen3.8-27B-exl3
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Receta y guia de serving Metal: https://github.com/BobClawblaw/qwen38-27b-exl3-4bpw-metal
- Motor TensorFold (rama Metal): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Script de cuantizacion: https://github.com/BobClawblaw/TensorFold/blob/qwen4-35b-metal-exl3/tools/exl3_quant/convert_qwen35_27b.py
- Telemetria recipe-harness: https://bobclawblaw.github.io/recipe-harness/target/qwen38-27b-exl3-4bpw-m5/20261207-142258-logic/
- Logic Gate de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen38-27b-exl3-4bpw-m5/
