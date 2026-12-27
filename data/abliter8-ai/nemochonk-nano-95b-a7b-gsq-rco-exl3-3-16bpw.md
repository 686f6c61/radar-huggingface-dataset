# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw es una cuantización EXL3 (formato ExLlamaV3) del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, un LLM multimodal de arquitectura mixture-of-experts con 95.200 millones de parámetros totales y unos 6.700 millones activos por token. El modelo original acepta texto e imagen como entrada y dispone de una ventana de contexto de 1.048.576 tokens. La versión publicada por abliter8-ai comprime los pesos a una media de 3,16 bits por peso (bpw) mediante una pasada de sensibilidad GSQ-RCO que asigna más bits a las partes críticas del modelo.

El interés de esta ficha radica en que permite ejecutar un modelo MoE de ~95B en GPUs NVIDIA de gama profesional (48–96 GiB de VRAM), algo impensable con los pesos originales en bf16. La cuantización no es uniforme: los expertos enrutados tienen un suelo de 2,5 bpw, los expertos calientes se sitúan entre 3,5 y 4,0 bpw, el tronco denso conserva 5–7 bpw y la cabeza `lm_head` queda a 6,0 bpw. El repositorio ocupa 42,4 GB e incluye una cabeza MTP propia (`s125`) para decodificación especulativa.

Con 250 descargas y una licencia de ecosistema Mistral restrictiva, es una opción orientada a investigadores y equipos con infraestructura NVIDIA que necesitan un modelo multimodal de contexto muy largo y quieren minimizar el consumo de VRAM sin sacrificar demasiado rendimiento frente a cuantizaciones uniformes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo Mistral, multimodal texto-imagen |
| Parametros totales | 95.200 millones (95.2B) |
| Parametros activos | ~6.700 millones (6.7B) por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), media 3,16 bpw; rangos por componente: 2,5 bpw (expertos enrutados), 3,5–4,0 bpw (expertos calientes), 5–7 bpw (tronco denso), 6,0 bpw (`lm_head`) |
| Idiomas soportados | en, fr, de, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3, 13 archivos grandes, 39,46 GiB totales) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer MoE con 512 expertos enrutados por capa, de los que se seleccionan 10 por token, más 1 experto compartido. Acepta texto e imagen y alcanza un contexto de 1.048.576 tokens. Mistral distribuye el checkpoint con una cabeza de predicción multi-token (MTP) que adelanta 3 tokens; abliter8-ai entrenó además una cabeza MTP propia, `s125`, que adelanta hasta 5 tokens (archivo `mtp-s125-bf16-overlay.safetensors`, 147,04 MiB), con guion de entrenamiento publicado en su repositorio de GitHub. Como drafter externo opcional existe DFlash2 (TensorFold/NemoChonk-Nano-95B-A7B-DFlash2).

La cuantización EXL3 de 3,16 bpw no es uniforme: una pasada de sensibilidad GSQ-RCO decide qué componentes conservan más bits. Según la model card, los expertos enrutados tienen un suelo de 2,5 bpw (ningún experto por debajo), el 67,20 % de las lecturas activas se realizan a 3,5–4,0 bpw, la precisión efectiva ponderada por lecturas activas es de 3,4677 bpw sobre 3,0600 bpw almacenados, y el tronco denso mantiene 5–7 bpw. La model card no detalla la composición exacta del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; esa información es no disponible en los datos proporcionados.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés, francés, alemán y chino.
- Entrada multimodal texto-imagen (pipeline `image-text-to-text`).
- Ventana de contexto de 1.048.576 tokens, apta para documentos extensos y conversaciones multi-turno largas.
- Decodificación especulativa mediante cabeza MTP propia (`s125`, hasta 5 tokens) o la cabeza MTP de Mistral (3 tokens), y opcionalmente con el drafter DFlash2.
- Ejecución en GPUs NVIDIA con ExLlamaV3 y en AMD ROCm (probado en AMD Radeon 8060S Strix Halo con `gufo 0.44.0 + nemochonk_exl3 v0.1.1`).
- Requiere el módulo `nemochonk_exl3` y código personalizado (`custom_code`) para cargar la arquitectura.
- No se indica en la información disponible soporte explícito de tool calling, function calling ni agentes; consta únicamente como no disponible.

## Casos de uso

- Análisis de documentos largos: la ventana de 1.048.576 tokens permite procesar libros completos, expedientes o bases de código extensas en una sola pasada, sin trocead
- Despliegue de un modelo ~95B en servidores de gama profesional: con 38,17 GiB de VRAM residente en ExLlamaV3 (41,50 GiB en TensorFold CUDA) cabe en GPUs de 48–96 GiB como RTX 6000 Ada, RTX PRO 6000 Blackwell, L40S, A6000, H100 o H200, donde un 95B en bf16 no cabría.
- Inferencia multimodal: al aceptar imagen y texto, sirve para descripción de capturas, extracción de información de documentos escaneados o preguntas sobre imágenes en inglés, francés, alemán o chino.
- Aceleración mediante decodificación especulativa: el head MTP `s125` permite al motor ExLlamaV3 adelantar tokens sin cargar un segundo modelo, reduciendo la latencia en generación autoregresiva.
- Entornos AMD ROCm: la model card documenta pruebas en una Radeon 8060S (Strix Halo, gfx1151), lo que abre la ejecución en equipos con GPU integrada de gran memoria.
- Investigación en cuantización: el repositorio sirve como referencia reproducible de la receta GSQ-RCO (comparativa entre 2,18 / 3,02 / 3,16 bpw) para estudiar el impacto de la precisión mixta en modelos MoE.

## Benchmarks y rendimiento

Datos publicados en la model card (comparativa entre cuantizaciones EXL3 del mismo modelo base):

| Metrica | 3.16bpw (este) | 3.02bpw | turboderp sc_3.12bpw |
|---|---|---|---|
| P99 tail KLD (frente a 3.02bpw) | −30,2 % a −31,1 % | referencia | — |
| Perplejidad WikiText-2 | 6,7038 | no disponible | 6,7057 |
| KLD mediana in-domain | −20,6 % frente a sc_3.12bpw | no disponible | referencia |
| KLD mediana WikiText-2 | −22,1 % frente a sc_3.12bpw | no disponible | referencia |
| KLD P90 in-domain | −4,4 % frente a sc_3.12bpw | no disponible | referencia |
| KLD WikiText-2 en alta confianza [0,95, 1,00) | −3,9 % frente a sc_3.12bpw | no disponible | referencia |
| Python pass@1 | 8/10 | no disponible | 7/10 |
| VRAM residente | 38,17 GiB (ExLlamaV3) / 41,50 GiB (TensorFold CUDA) | 40,00 GiB | 41,00 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM residente estimada: 38,17 GiB en ExLlamaV3 y 41,50 GiB en TensorFold CUDA; el repositorio ocupa 39,46 GiB en disco (42,4 GB).
- GPUs recomendadas: RTX 6000 Ada, RTX PRO 6000 Blackwell, L40S, A6000, H100 y H200 (48–96 GiB). La model card la señala como recomendación principal para ese rango.
- GPUs consumer: no cabe en RTX 3090, RTX 4090, RTX 5090, RTX 5070 Ti ni RTX 5060 Ti 16 GB; para esas tarjetas abliter8-ai recomienda la variante 2.18bpw. Para GPUs de 40 GiB recomienda la variante 3.02bpw.
- Combinaciones probadas: NVIDIA GB10 Grace Blackwell (DGX OS 7, Ubuntu 24.04.4 aarch64), NVIDIA RTX PRO 6000 Blackwell (Linux x86_64) y AMD Radeon 8060S Strix Halo (gfx1151, con `gufo 0.44.0 + nemochonk_exl3 v0.1.1`); 6 ejecuciones registradas.
- Motores de despliegue: ExLlamaV3 y TensorFold (CUDA) y `gufo` sobre ROCm. No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (datos disponibles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw (este) | 95,2B totales / ~6,7B activos | 1.048.576 | PPL WikiText-2 6,7038; pass@1 Python 8/10 | mistral-5-ecosystem-open-weight-license | HF, EXL3 |
| abliter8-ai NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw | 95,2B / ~6,7B | 1.048.576 | VRAM 40,00 GiB; peor cola KLD que 3.16bpw | idem | HF, EXL3 |
| abliter8-ai NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95,2B / ~6,7B | 1.048.576 | no disponible | idem | HF, EXL3; para GPUs consumer 16–32 GiB |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (sc_3.12bpw) | 95,2B / ~6,7B | 1.048.576 | PPL 6,7057; pass@1 7/10; VRAM 41,00 GiB | no disponible | HF, EXL3 |

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license` (campo `other`): conviene revisar `LICENSE.md` antes de cualquier uso comercial; las condiciones no se detallan en la información disponible.
- Requiere código personalizado (`nemochonk_exl3`) y la librería ExLlamaV3; no funciona con motores estándar sin adaptación.
- Idiomas limitados a en, fr, de y zh; el castellano no figura entre los idiomas declarados.
- La cuantización a 3,16 bpw introduce pérdida frente a bf16 (cuantificada en KLD en la model card); la precisión de los expertos fríos baja hasta 2,5 bpw.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse tamaño de pesos ni VRAM del recuento.
- Riesgo de alucinación no cuantificado en la información disponible.
- El repositorio registra solo 6 ejecuciones en 3 combinaciones de dispositivo y motor, por lo que la cobertura de pruebas es reducida.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 3.02bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Variante 2.18bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Cuantización de referencia turboderp: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8bpw del drafter: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Repositorio de scripts (MTP y cuantización): https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Referencias arXiv citadas en la ficha: 2406.11235, 2604.18556, 2605.00649 (sin título disponible)
