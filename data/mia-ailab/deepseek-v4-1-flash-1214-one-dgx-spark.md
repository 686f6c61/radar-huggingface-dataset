# Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark

## Resumen

DeepSeek-V4.1-Flash-1214-One-DGX-Spark es una cuantización adaptativa EXL3 de precisión mixta (1,55 bits por peso en el backbone enrutado) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por Mia-AiLab. Su objetivo es comprimir un modelo MoE de gran tamaño hasta 108,475 GiB de pesos para que quepa y funcione en una única GPU NVIDIA DGX Spark (GB10) de 128 GB, manteniendo el codificador de visión en BF16 nativo y el contexto completo de 1M tokens con una caché KV compartida de 5 bits para 4 slots concurrentes.

La ficha combina tres componentes: un backbone de texto MoE de 40 capas cuantizado a 1,549913 bpw en las proyecciones enrutadas (con proyecciones densas, compartidas, de indexador y de cabeza en alta precisión), un borrador especulativo DSpark de 3 capas MTP a 1,50 bpw y el codificador de visión de 32 bloques en BF16 con sus sesgos de enrutamiento de imagen en FP32. El paquete ocupa 88 shards Safetensors (116.474.022.072 bytes de tensores, 192.495 tensores) e incluye tokenizer, plantilla de chat y referencia de encoding.

Es relevante porque demuestra que un MoE multimodal de esta escala puede servirse en hardware de escritorio de gama alta con pérdida de calidad muy contenida: según la propia model card, retiene el 98,8% del promedio macro de 619 problemas frente a una build de 2,9 bpw en dos DGX Spark, con un KL de 0,05035 nats y un 93,43% de acuerdo top-1 respecto a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41) con 40 capas MoE, codificador de vision de 32 bloques y borrador especulativo DSpark de 3 capas MTP |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el paquete pesa 108,475 GiB en 88 shards) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (validado con cache KV compartida de 5 bits, 4 slots concurrentes) |
| Tipos de cuantizacion | EXL3 adaptativa de precision mixta: 1,55 bpw enrutado en texto, 1,50 bpw en DSpark, BF16 en vision, FP32 en sesgos de enrutamiento de imagen; modos de ejecucion INT8 (por defecto) y FP16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | Safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia DeepSeek V4.1. La cuantizacion EXL3 (`mul1`) aplica anchos adaptativos por capa: las 40 capas MoE enrutadas se comprimen a 1,549913 bpw de media, mientras que las proyecciones densas, compartidas, de indexador y de cabeza se mantienen en alta precision. El borrador especulativo DSpark anade 3 capas MTP (multi-token prediction) a 1,50 bpw con cabezas auxiliares retenidas, lo que habilita decodificacion especulativa. El codificador de vision de 32 bloques, el aligner, los delimitadores de imagen y los sesgos de enrutamiento de imagen (40 de texto mas 3 MTP) se conservan en BF16/FP32.

Un detalle operativo importante: las tablas Engram (embeddings FP8 sin cuantizar, unos 188,83 GiB) no se duplican en el repo. Los tensores correspondientes a los shards 47 y 48 del modelo original (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`, capas 1 y 14) se mantienen externos, listados en `external_engram.json` y verificables con `external_engram.sha256`; la receta de serving los empaqueta para streaming NVMe con `O_DIRECT`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multimodal image-text-to-text: el pipeline declarado es `image-text-to-text` y el codificador de vision se mantiene en BF16 nativo.
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K y en un suite de AIME/Olimpiada).
- Generacion y edicion de codigo (HumanEval, MBPP, LeetCode-Hard).
- Tool calling y function calling, incluidos llamadas simples, paralelas y encadenadas en varios pasos (evaluado con BFCL v4).
- Razonamiento agente multi-paso, con pruebas de razonamiento de 5 saltos a 96K tokens.
- Manejo de contexto largo con multi-needle a 45K y 90K tokens y ventana completa de 1M.
- Decodificacion especulativa mediante las capas DSpark incluidas.

## Casos de uso

- Asistente de codigo en local: con 1M de contexto y tool calling, el modelo puede cargar un repositorio completo en la ventana y ejecutar tareas de edicion y refactorizacion en un unico equipo DGX Spark, sin depender de la nube.
- Atencion al cliente automatizada: la ventana de 1M tokens y la cache KV de 5 bits con 4 slots concurrentes permiten mantener historiales largos de conversacion y atender varias sesiones simultaneas en una sola GPU.
- Agentes autonomos con herramientas: el rendimiento en BFCL v4 (66,67%) y en multi-step tools lo hace apto para pipelines agenticos que encadenan llamadas a APIs, con decodificacion especulativa para reducir latencia.
- Analisis de documentos e imagenes: al conservar el codificador de vision en BF16, puede extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Razonamiento matematico asistido: con un 94% en GSM8K y el suite de matematicas duras al 100%, es util para tutoria o verificacion de calculos en entornos educativos o de investigacion.
- Procesamiento de codigo en CI/CD: integrado via exllamav3 en un servidor con DGX Spark, puede generar parches, revisar diffs o escribir tests sobre contextos de hasta 256K tokens con TTFT de unos 150 segundos.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de 1,55 bpw en modelos MoE multimodales, con evaluaciones KL y de acuerdo top-1 publicadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (1x DGX Spark a 1,55 bpw con DSpark y vision frente a 2x DGX Spark a 2,9 bpw):

| Benchmark / metrica | 1x DGX Spark (1,55 bpw, TP=1) | 2x DGX Spark (2,9 bpw, TP=2) | Delta |
|---|---:|---:|---:|
| Media macro de 4 suites (619) | 76,28% | 77,20% | -0,92 pts (98,8% retenido) |
| BFCL v4 tool use (255, 17 categorias) | 66,67% | 66,28% | +0,39 pts |
| GSM8K (100) | 94,00% | 96,00% | -2,00 pts |
| HumanEval (164, pass@1) | 66,46% | 69,51% | -3,05 pts |
| MBPP (100, pass@1) | 78,00% | 77,00% | +1,00 pt |
| Suite dura de matematicas, codigo y 96K (53) | 53/53 (100%) | 53/53 (100%) | empate |
| Decodificacion SparkDash (x1/x2/x3/x4) | 34,0 / 49,0 / 56,7 / 59,8 tok/s agregados | 64,5 / 91,8 / 102,7 / 117,9 tok/s agregados | T=1.0, thinking on, top_k 20 |
| Prefill (8K/64K/128K/256K) | 2.145 / 2.052 / 1.932 / 1.750 tok/s | 2.920 / 2.915 / 2.713 / 2.376 tok/s | TTFT de 2,28 s a 150,11 s |

Calidad frente a los pesos originales (panel de 123 conversaciones de 4K, 128.774 tokens puntuados, PPL de referencia 2,3318):

| Build | Payload | Modo | KL (nats) | Acuerdo top-1 | PPL | Deriva |
|---|---:|---|---:|---:|---:|---:|
| 1,55 bpw (esta release) | 108,5 GiB | INT8 | 0,05035 | 93,43% | 2,3486 | +0,72% |
| 1,55 bpw (esta release) | 108,5 GiB | FP16 | 0,04994 | 93,45% | 2,3493 | +0,75% |
| 2,5 bpw | 172 GiB | INT8 | 0,01529 | 96,40% | 2,3237 | -0,35% |
| 2,9 bpw | 199 GiB | INT8 | 0,01014 | 97,13% | 2,3252 | -0,28% |

Desglose por dominio del panel de 123 filas (modo INT8): generacion de codigo KL 0,01685 y top-1 95,24%; tool calls simples KL 0,02069 y 97,72%; tool calls paralelos KL 0,02152 y 98,04%; matematicas KL 0,02297 y 95,93%; coding agentico KL 0,02590 y 97,50%; edicion de codigo KL 0,03178 y 97,56%. Los datos de multi-step tools aparecen truncados en la informacion disponible.

## Requisitos de hardware

- VRAM: 108,475 GiB de pesos empaquetados en 88 shards, mas la cache KV de 5 bits para 4 slots y 1M de contexto; validado en una GPU de 128 GB.
- GPU recomendada: una NVIDIA DGX Spark (GB10) con 128 GB. Las builds de mayor precision requieren 2x DGX Spark (2,9 bpw, 199 GiB) o configuraciones equivalentes de 172 GiB (2,5 bpw).
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB): el paquete completo supera ampliamente esa VRAM.
- Despliegue: libreria exllamav3 con la receta TensorFold de MiaAI-Lab; requiere streaming NVMe con `O_DIRECT` para las tablas Engram externas.
- Rendimiento medido: decodificacion de 34,0 tok/s agregados en modo x1 y hasta 59,8 tok/s en x4 con DSpark; prefill entre 2.145 tok/s (8K) y 1.750 tok/s (256K), con TTFT de 2,28 s a 150,11 s.

## Comparativa con modelos similares

| Modelo | Payload | Contexto | Calidad (KL / top-1) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Este modelo (1,55 bpw) | 108,5 GiB | 1M | 0,05035 / 93,43% | MIT | Hugging Face, 1x DGX Spark |
| DeepSeek-V4.1-Flash-1214 EXL3 2,5 bpw | 172 GiB | no disponible | 0,01529 / 96,40% | MIT | Hugging Face, 2x RTX PRO 6000 |
| DeepSeek-V4.1-Flash-1214 EXL3 2,9 bpw | 199 GiB | no disponible | 0,01014 / 97,13% | MIT | Hugging Face, 2x DGX Spark |
| Modelo base FP8 | no disponible | no disponible | referencia (PPL 2,3318) | MIT | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 1,55 bpw introduce una deriva medible: KL de 0,05035 nats y acuerdo top-1 del 93,43%, con perdidas de hasta 3,05 puntos en HumanEval frente a 2,9 bpw.
- Las tablas Engram (unos 188,83 GiB) son externas y obligatorias; sin los shards 47 y 48 del modelo base el modelo no funciona correctamente.
- Solo se declaran ingles y chino; el rendimiento en otros idiomas no esta documentado.
- El contexto de 1M se valida con cache KV de 5 bits y 4 slots; la precision de la cache puede afectar a tareas de recuperacion muy fina.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM.
- Riesgo de alucinacion y sesgos propios del modelo base: no se documentan analisis especificos en la informacion disponible.
- El despliegue requiere exllamav3 y la receta TensorFold; no hay soporte documentado para vLLM, llama.cpp u Ollama.
- Licencia MIT, sin restricciones comerciales conocidas, pero las tablas Engram externas heredan la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta TensorFold: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Build 2,5 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000
- Build 2,9 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
