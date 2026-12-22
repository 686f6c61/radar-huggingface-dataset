# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF

## Resumen
Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF es una cuantización de 4 bits del modelo multimodal Ornith-1.5-35B-A3B (35.505.251.456 parámetros), publicada por el usuario kingjones777. Está optimizada específicamente para el chip AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con memoria unificada de 128 GB, empleando los tipos de tensor ROCmFP4/ROCmFPX propios del fork de llama.cpp ROCmFPX. El pipeline es image-text-to-text, por lo que el modelo base trabaja con entradas de imagen y texto.

La relevancia de esta ficha radica en su enfoque: es una build de tamaño reducido (17,88 GiB, 4,32 BPW) que protege explícitamente la cabeza de salida (`output.weight`) en Q6_K, algo que el autor verifica releyendo las cabeceras del archivo GGUF. Incluye además un bloque MTP (multi-token prediction) embebido para decodificación especulativa y una versión v1 con protección `qwen35moe-v1` que sí draftea en Super ROC a profundidad 2.

El modelo está bajo licencia Apache 2.0 y se distribuye en formato GGUF, con 1.880 descargas y 3 likes en el momento de la consulta. Los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo Qwen3.5-MoE, con bloque MTP embebido (`qwen35moe.nextn_predict_layers = 1`, tensores `blk.40.nextn.*`) |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | 32.768 tokens (según el comando de ejemplo con `--context 32768`) |
| Tipos de cuantizacion | Q4_0_ROCMFP4_STRIX_LEAN (ftype 106), 4,32 BPW; protección de `output.weight` y `token_embd.weight` en Q6_K; variante v1 con `blk.40` draft, `eh_proj`, `ssm_alpha`/`ssm_beta` en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere build de llama.cpp con soporte ROCmFPX; no carga en llama.cpp stock, Ollama ni LM Studio) |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) de 35,5B parámetros, con pesos de embedding y salida no atados (`tie_word_embeddings = false`). Incluye un bloque de predicción multi-token (MTP) embebido en los pesos base, con tensores bajo `blk.40.nextn.*`, que permite decodificación especulativa sin modelo drafter separado. La cuantización se realizó con la herramienta `superroc-quant`, receta LEAN, ponderada con un imatrix agéntico, y con la protección `qwen35moe-v1` (15 reglas) que fija `output.weight` y `token_embd.weight` en Q6_K y diez pesos draft de `blk.40`, `eh_proj` y `ssm_alpha`/`ssm_beta` en Q8_0.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el uso de tipos de tensor FP4/FP8 nativos de AMD (ROCmFP4/ROCmFPX) que no existen en llama.cpp mainline, junto con la decodificación especulativa MTP integrada.

## Capacidades
- Generación de texto y razonamiento conversacional (pipeline `conversational`).
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Decodificación especulativa mediante MTP embebido (draft a profundidad 2 en la versión v1).
- Tool calling / function calling: se reportan 7/7 aciertos con `tool_choice` en modo required y 7/7 en modo auto.
- Generación de código: medido a 96,4 tok/s de media (rango 92,6-101,3) en 6 prompts.
- Capacidades multilingües: no disponible.
- Modo thinking: el comando de ejemplo usa `--think off`, por lo que el modelo soporta etiquetas think.

## Casos de uso
- Asistente multimodal local en Strix Halo: el modelo puede procesar entradas de imagen y texto en un equipo con Ryzen AI Max+ 395 y 128 GB de memoria unificada, aprovechando los 32.768 tokens de contexto para conversaciones con historial extenso.
- Generación de código en estación de trabajo AMD: con 96,4 tok/s en generación de código y tool calling verificado, es adecuado para asistentes de programación integrados en editores sobre GPUs gfx1151.
- Agentes con tool calling: los 7/7 aciertos en `tool_choice` required y auto permiten integrar el modelo en pipelines de agentes que invocan funciones externas de forma fiable.
- Servicio de inferencia local con Super ROC: el comando `superroc serve` expone una API compatible con endpoints en el puerto 8080, apta para prototipos y despliegues de desarrollo.
- Decodificación especulativa en producción: el bloque MTP embebido permite acelerar la generación sin cargar un modelo drafter adicional, reduciendo el consumo de memoria.
- Evaluación de cuantizaciones: la ficha y el repositorio documentan perplexidad (10,2407), divergencia KL (0,08350) y acuerdo top-1 (85,83 %) frente a una referencia Q8_0, lo que sirve para comparar builds de 4 bits en el mismo hardware.

## Benchmarks y rendimiento
Mediciones en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.13.0, una petición a la vez, temperatura 0, caché de prompt en frío:

| Medición | Resultado |
|---|---:|
| Procesamiento de prompt (1566 tokens) | 1773,7 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 74,6 tok/s |
| Generación de código (6 prompts, media) | 96,4 tok/s (92,6-101,3) |
| Tokens draft aceptados | 933/1176 |
| Tool calls correctos (required / auto) | 7/7 / 7/7 |
| Perplexidad (corpus de 96 chunks, contexto 512) | 10,2407 (1,01727× el archivo stock Unsloth UD-Q4_K_XL; IC 95 % 1,01073-1,02385) |
| Divergencia KL frente a Q8_0 | 0,08350 |
| Acuerdo top-1 frente a Q8_0 | 85,83 % |

Decodificación del archivo STRIX_LEAN (ftype 106), mediana de 5 ejecuciones con 2 warm-ups descartados, 300 tokens: 62,83 tok/s sin drafter (54,95 tok/s con MTP, 0,87×).

## Requisitos de hardware
- VRAM/memoria: el archivo LEAN ocupa 17,88 GiB (4,32 BPW); el repositorio completo mide 40,8 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con 128 GB de memoria unificada.
- Compatibilidad preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1; sin velocidades publicadas para esos chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas permanecen en memoria del sistema a menor velocidad.
- Despliegue: requiere el fork ROCmFPX de llama.cpp o Super ROC (`superroc serve`); no es compatible con llama.cpp stock, Ollama ni LM Studio.
- Latencia y throughput: 1773,7 tok/s de prompt processing y 62,83-74,6 tok/s de generación en Strix Halo según el archivo y la configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN (este) | 35,5B (MoE) | 32.768 | 62,83 tok/s sin drafter; 74,6 tok/s con prompt largo | Apache 2.0 | GGUF, requiere ROCmFPX |
| julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF | 35,5B (MoE) | No disponible | No disponible | Apache 2.0 (según modelo base) | GGUF ftype 106; `output.weight` en 4 bits, `token_embd` en Q5_K |
| ornith-ai/Ornith-1.5-35B-A3B-GGUF (stock) | 35,5B (MoE) | No disponible | No disponible | Apache 2.0 | GGUF; referencia Q8_0 usada en las métricas |
| Unsloth UD-Q4_K_XL (stock) | 35,5B (MoE) | No disponible | No disponible | Apache 2.0 | GGUF; perplexidad 1,01727× menor que este archivo |

## Limitaciones y advertencias
- Los archivos requieren un build de llama.cpp con ROCmFPX; no cargan en llama.cpp stock, Ollama ni LM Studio.
- El archivo STRIX_LEAN original tiene un bloque MTP embebido que no draftea en Super ROC; para decodificación especulativa hay que usar la versión v1 `Ornith-1.5-35B-A3B-Q4_0_ROCMFP4_LEAN-v1.gguf`.
- La calidad medida es inferior a la referencia Q8_0: divergencia KL 0,08350 y acuerdo top-1 85,83 %, frente a 0,02707 y 91,79 % del archivo stock.
- La protección de la cabeza de salida no se deduce del nombre del ftype; debe solicitarse y verificarse en la cabecera del GGUF.
- No se publican velocidades para GPUs distintas de Strix Halo; el soporte en RDNA 3, 3.5 y 4 es preview.
- No hay datos sobre sesgos, idiomas soportados ni riesgos de alucinación en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantización deben verificarse por separado en producción.
- El comando de ejemplo desactiva el modo thinking (`--think off`); el comportamiento con thinking activado no está documentado.

## Enlaces
- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Super ROC: https://github.com/kingjones30/superroc
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
