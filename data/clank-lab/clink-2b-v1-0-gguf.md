# Clank-Lab/Clink-2B-v1.0-GGUF

## Resumen
Clink-2B v1.0 (GGUF) es un asistente multimodal compacto de 2B parámetros publicado por Clank-Lab, afinado a partir de Qwen/Qwen3.5-2B y distribuido en cuantizaciones GGUF con licencia Apache-2.0. El objetivo declarado es ofrecer un modelo de chat con tool calling y soporte de visión ejecutable en equipos con 4–8 GB de RAM, portátiles antiguos y entornos de navegador mediante WebGPU.

El modelo se ha entrenado con GRPO on-policy sobre datos de ToolACE, con quantización generada mediante `llama-imatrix`. El repositorio incluye dos cuantizaciones de texto (Q4_K_M de 1,32 GB e IQ3_M de 1,10 GB) y un proyector de visión independiente en F16 (0,67 GB), opcional y necesario solo para entrada de imágenes.

Es relevante dentro del ecosistema de modelos locales pequeños porque propone un equilibrio poco habitual en esta franja: 2B de parámetros, capacidad multimodal con PPL verificada en cuantizaciones de bajo bit, y despliegue directo vía Ollama o llama.cpp con un tamaño total que cabe en memoria de móviles y navegadores modernos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-2B) con proyector de visión independiente; detalles internos no disponibles |
| Parametros totales | 1.942.653.248 (≈1,94B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la evaluación de HumanEval+ se realizó a 4096 tokens, no necesariamente el máximo) |
| Tipos de cuantizacion | GGUF Q4_K_M (imatrix, 1,32 GB), IQ3_M (imatrix, 1,10 GB), proyector F16 de visión (0,67 GB); en WebGPU se usa q4f16_1 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama), con archivo mmproj F16 para visión |

## Arquitectura y entrenamiento
Clink-2B v1.0 parte de Qwen/Qwen3.5-2B, un modelo denso de unos 1,94B parámetros, y se ha afinado como fine-tune multimodal. La arquitectura detallada (capas, número de cabezas, mecanismo de atención) no está publicada en la información disponible; los tags identifican la familia base como `qwen3_5` y la capacidad multimodal se implementa mediante un módulo `mmproj` separado en GGUF F16.

El entrenamiento reportado incluye GRPO on-policy sobre ToolACE (Team-ACE/ToolACE) y datos de matemáticas (open-r1/OpenR1-Math-220k). No se indica número total de tokens, composición completa del dataset ni si hubo una fase adicional de RLHF o DPO. La cuantización se ha realizado con `llama-imatrix`, y el autor aporta métricas de perplejidad sobre conjunto retenido: PPL 2,8205 para Q4_K_M imatrix frente a 2,8559 del Q4_K_M plano, y PPL 2,8982 para IQ3_M (17,1% más pequeño).

## Capacidades
- Generación de texto conversacional en formato chat.
- Tool calling / function calling, con mejoras específicas en el rechazo de herramientas irrelevantes.
- Reconocimiento de imágenes y respuesta multimodal (image-text-to-text) mediante el archivo `mmproj-f16.gguf`.
- Razonamiento matemático, reforzado con datos de OpenR1-Math-220k.
- Generación de código, con mejora reportada sobre la base en HumanEval+.
- Modo "thinking" desactivable; las evaluaciones se publican con thinking off.
- Compatibilidad con endpoints tipo chat completions (tag `endpoints_compatible`) y despliegue local en WebGPU.

## Casos de uso
- Asistente conversacional en portátiles con 4–8 GB de RAM: con Q4_K_M (1,32 GB) y el proyector opcional (0,67 GB), es viable en Ollama mediante `ollama run hf.co/Clank-Lab/Clink-2B-v1.0-GGUF:Q4_K_M`, ideal para equipos donde no cabe un 7B.
- Chat con imágenes en navegador: el autor publica un despliegue en WebGPU (q4f16_1) en clank.online/chat, útil para demos y aplicaciones web sin backend.
- Agentes de tool calling con muchas herramientas: el rechazo de herramientas irrelevantes sube del 60% al 82% en BFCL, lo que reduce llamadas erróneas en sistemas con catálogos grandes de funciones.
- Automatización de tareas de matématicas paso a paso: datos de OpenR1-Math-220k refuerzan el razonamiento numérico, adecuado para tutores escolares locales o generación de explicaciones.
- Generación de código asistida en entornos con recursos limitados: HumanEval+ pasa de 38,8% a 45,0%, suficiente para autocompletado y pequeñas utilidades en CI/CD con latencia tolerable.
- Transcripción semántica de capturas o documentos escaneados: la entrada image-text-to-text permite resúmenes de capturas en dispositivos sin GPU dedicada.
- Prototipado offline de asistentes en entornos sin conectividad: el layout GGUF + Ollama permite empaquetar en imágenes Docker pequeñas y ejecutar en CPU.

## Benchmarks y rendimiento

| Benchmark | Stock Qwen3.5-2B | Clink-2B v1.0 | p emparejado |
|---|---:|---:|---:|
| BFCL v4 subset (300 tareas) | 76,3% | 78,3% | 0,430 |
| HumanEval+ (80 tareas @ 4096) | 38,8% | 45,0% | 0,267 |
| MMMU visión (100 tareas @ 768) | 45,0% | 40,0% | 0,359 |
| Suite mixta interna (210 tareas) | 77,6% | 83,8% | 0,029 |

Nota: solo la suite mixta interna alcanza significación estadística (p < 0,05). BFCL y HumanEval+ son direccionales con n entre 80 y 300; MMMU-100 muestra una caída no significativa. Número de descargas del repositorio en el momento de la consulta: 1.478.

## Requisitos de hardware
- VRAM estimada: alrededor de 1,4–1,7 GB para Q4_K_M en inferencia en CPU/GPU, y 1,2–1,5 GB para IQ3_M; añadir ~0,7 GB si se usa visión con el proyector F16.
- GPU recomendadas: no se han publicado recomendaciones formales. Por tamaño cabe en cualquier GPU moderna con al menos 2 GB libres; en el autor se cita Apple M4 a 52,2 tok/s con Q4_K_M.
- Soporte en GPU de consumo: sí, cabe en iGPUs, tarjetas de 4 GB (GTX 1650, RTX 3050 mobile) y en placas integradas con más de 2 GB asignados.
- Despliegue: Ollama (one-liner con cuantizaciones Q4_K_M/IQ3_M), llama.cpp con `llama-mtmd-cli` para visión, WebGPU en navegador con q4f16_1. vLLM/TGI no se mencionan; el formato GGUF es compatible con llama.cpp y derivados.
- Latencia/throughput: 52,2 tok/s medidos en Apple M4 con Q4_K_M. No hay cifras publicadas para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL | HumanEval+ | Multimodal | Licencia | Tamaño Q4 |
|---|---|---|---|---|---|---|---|
| Clink-2B v1.0 (GGUF) | ~1,94B | no disponible | 78,3% | 45,0% | Sí (mmproj) | Apache-2.0 | 1,32 GB / 1,10 GB IQ3 |
| Qwen3.5-2B (base) | ~1,94B | no disponible | 76,3% | 38,8% | Sí (según base) | Apache-2.0 | no disponible |
| openbmb/MiniCPM5-2B | ~2B | no disponible | 82,0% | 68,8% | No (solo texto según el autor) | no disponible en la ficha | 1,56 GB |

Clink-2B se posiciona como una variante más pequeña y multimodal de Qwen3.5-2B, con mejoras moderadas en tool calling y código respecto a la base. Frente a MiniCPM5-2B, es inferior en BFCL y HumanEval+, pero ocupa menos disco, soporta visión y dispone de build WebGPU.

## Limitaciones y advertencias
- Las mejoras en BFCL (+2,0 pp) y HumanEval+ (+6,25 pp) no son estadísticamente significativas con los tamaños muestrales reportados (p > 0,05); el rechazo de herramientas irrelevantes (60% → 82%) es la fuente principal del avance en BFCL.
- La capacidad de visión muestra una caída no significativa en MMMU-100 (40,0% frente a 45,0% en la base); no debe asumirse paridad de calidad visual.
- Frente a openbmb/MiniCPM5-2B, Clink-2B es inferior en BFCL y HumanEval+; elegirlo solo tiene sentido por tamaño, multimodalidad o WebGPU.
- No se han publicado datos sobre sesgos, idiomas soportados, longitud de contexto real ni comportamiento en producción con contextos largos.
- La cuantización IQ3_M (PPL 2,8982) introduce más degradación que Q4_K_M (PPL 2,8205); para tareas delicadas de código o matemáticas, preferir Q4_K_M.
- Licencia Apache-2.0 permite uso comercial, pero el modelo hereda las limitaciones y posibles sesgos de Qwen3.5-2B, cuyos detalles no se aportan en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/Clank-Lab/Clink-2B-v1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Demo WebGPU: https://clank.online/chat
- Benchmarks y metodología: https://clank.online/benchmarks
- Dataset de matemáticas: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de tool calling: https://huggingface.co/datasets/Team-ACE/ToolACE
