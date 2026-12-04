# JohnAKuntz/Qwen3.6-35B-A3B-PI64K-V-GGUF

## Resumen

Qwen3.6-35B-A3B-PI64K-V-GGUF es una cuantización GGUF mixta de precisión guiada por imatrix del modelo Qwen3.6-35B-A3B de Qwen (Alibaba), publicada por el usuario JohnAKuntz. El objetivo declarado es ejecutar un modelo MoE disperso con capacidades de visión en una Raspberry Pi 5 de 16 GB con el escritorio completo de Raspberry Pi OS y la aplicación Hermes, sobre llama.cpp y Ollama actuales. Incluye el proyector de visión y una ventana de contexto fijada en 65.536 tokens mediante un Modelfile.

El modelo base es un transformer híbrido con atención lineal (Gated DeltaNet) y mezcla de expertos: 34.660.610.688 parámetros totales según safetensors, con aproximadamente 3B parámetros activos por token. Solo 10 de las 40 capas almacenan caché KV, lo que reduce el coste de contexto a 520 MiB a 64K con K=q8_0/V=q4_0, frente a los 3+ GiB de un modelo de atención completa equivalente. Esa es la razón técnica por la que 64K de contexto caben en una placa de 16 GB.

La relevancia actual reside en que combina visión de documentos y GUI, uso agéntico de herramientas y razonamiento en un paquete que corre en hardware de borde. Según la model card, el modelo base obtiene SWE-bench Verified 73,4, Terminal-Bench 51,5, GPQA 86,0, MMMU 77,4 y ScreenSpot 92,9 en fp16. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal Gated DeltaNet (10 de 40 capas con caché KV) y capa MTP (multi-token prediction) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3B por token |
| Longitud de contexto | 65.536 tokens en esta build (262K nativos en el modelo base) |
| Tipos de cuantizacion | IQ2_S mixta con expertos IQ2_XS e IQ3_XXS según tensor; media de 2,83 bpw; proyector de visión en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos con atención híbrida: capas de atención lineal Gated DeltaNet combinadas con capas de atención convencional, de modo que solo una cuarta parte de las capas mantiene estado KV persistente. El estado recurrente de DeltaNet añade 0,06 GiB adicionales. Incluye además una capa de predicción multi-token (MTP) que actúa como borrador para decodificación especulativa.

Esta publicación concreta no reentrena el modelo: parte del Q8_0 oficial y aplica cuantización mixta guiada por una imatrix de calibración de unsloth, con un esquema de clases siempre activas. Los expertos enrutados usan IQ2_S en 113 tensores e IQ2_XS en 7, con un suelo de 2,06 bpw. La build hermana PI32K-Q poda la capa MTP y sube 27 tensores de expertos a IQ3_XXS, pero requiere poner a cero el flag `qwen35moe.nextn_predict_layers`, ya que dejarlo colgando corrompe la recuperación de largo alcance (el test needle a 16K devolvía `BLUE-Harbors-7319` en lugar de `BLUE-HARBOR-7319`). No se dispone de detalles sobre el dataset de entrenamiento original, el volumen de tokens ni las fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con modo thinking activado por defecto (se desactiva con `enable_thinking: false` para modo instruct rápido).
- Razonamiento de varios pasos y uso agéntico de herramientas (tool calling / function calling).
- Codificación agéntica: resolución de issues y tareas de terminal según los resultados declarados del modelo base (SWE-bench Verified 73,4; Terminal-Bench 51,5).
- Visión: comprensión de documentos (OmniDocBench 80,2), interfaces gráficas (ScreenSpot 92,9) y preguntas multimodales (MMMU 77,4; MMMU-Pro 69,9), mediante el proyector mmproj incluido.
- Recuperación de información en contexto largo: needle a 16K verificado exacto en esta build.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de escritorio en Raspberry Pi 5: el modelo corre junto al escritorio completo y la app Hermes con un presupuesto de ~12,9 GiB de servidor y ~2,2 GiB para el SO y Electron, dejando ~0,5 GiB de margen. Adecuado para un asistente local siempre encendido sin dependencia de la nube.
- Automatización de GUI y soporte remoto: con ScreenSpot 92,9 y entrada de imágenes, puede interpretar capturas de pantalla y guiar o ejecutar flujos sobre interfaces de escritorio, útil en entornos de borde o sin conectividad.
- Procesamiento de documentos in situ: OmniDocBench 80,2 y contexto de 64K permiten extraer y resumir información de PDFs y formularios escaneados en el propio dispositivo, sin enviar datos sensibles a terceros.
- Agente de codificación en terminal: Terminal-Bench 51,5 y SWE-bench 73,4 lo hacen apto para tareas de parcheo de repositorios y ejecución de comandos en pipelines ligeros, con tool calling para invocar el shell.
- Atención al cliente con contexto largo: la ventana de 65.536 tokens y la caché KV reducida (520 MiB) permiten mantener historiales extensos de conversación en hardware modesto, con degradación gradual bajo presión de memoria en lugar de OOM.
- Despliegue en flotas de dispositivos de bajo consumo: el formato GGUF y los ~5 tok/s esperados en Pi 5 (ancla de 5,0-5,5 tok/s a ~2,7 bpw) permiten distribuir el mismo modelo a muchos nodos de borde con Ollama y un Modelfile que fija `num_ctx 65536`.
- Prototipado de visión y agentes en local: investigadores pueden validar pipelines multimodales y agénticos en un equipo de 16 GB antes de escalar a GPU, usando el mismo GGUF con llama.cpp.

## Benchmarks y rendimiento

Resultados declarados en la model card para esta build y el modelo base:

| Benchmark | Modelo base (fp16, model card) | PI64K-V (IQ2_S) | PI32K-Q (IQ3_XXS) |
|---|---|---|---|
| MMLU-200 | no disponible | 81,0% | 80,0% (McNemar p=0,688 frente a PI64K) |
| SWE-bench Verified | 73,4 | no disponible | no disponible |
| Terminal-Bench | 51,5 | no disponible | no disponible |
| GPQA | 86,0 | no disponible | no disponible |
| MMMU | 77,4 | no disponible | no disponible |
| MMMU-Pro | 69,9 | no disponible | no disponible |
| OmniDocBench | 80,2 | no disponible | no disponible |
| ScreenSpot | 92,9 | no disponible | no disponible |
| Sondas de visión | no disponible | 3/3 | 2/3 (dos fallos menores de OCR) |
| Needle 16K | no disponible | encontrado exacto | encontrado exacto (tras corregir metadatos) |

Velocidad medida en host i5-6600K: 9,7-10,4 tok/s para PI64K-V y 10,2 tok/s para PI32K-Q. En Raspberry Pi 5 se esperan ~5 tok/s de generación según el ancla de ByteShape (5,0-5,5 tok/s a ~2,7 bpw).

## Requisitos de hardware

- VRAM/RAM estimada: ~12,9 GiB de servidor a 64K (11,7 de pesos, 0,52 de KV, 0,06 de estado DeltaNet, ~0,1 de buffers de cómputo, 0,55 de proyector de visión) y ~12,7 GiB a 32K.
- Hardware objetivo: Raspberry Pi 5 de 16 GB con escritorio completo; funciona con mmap y el kernel expulsa páginas limpias bajo presión en lugar de matar el proceso por OOM.
- GPU: no se especifican requisitos de GPU en la información; el diseño está orientado a CPU/edge. Con 34,7B parámetros totales, la inferencia en GPU consumer requeriría descarga de expertos a RAM.
- Cabe en consumer GPU: no disponible (no se documenta en la información proporcionada).
- Despliegue: llama.cpp (script `run-pi.sh` con `CTX=65536` y `MMPROJ`), Ollama (Modelfile con `num_ctx 65536`, o `ollama run hf.co/JohnAKuntz/Qwen3.6-35B-A3B-PI64K-V-GGUF:IQ2_S` con contexto por defecto), y endpoints compatibles.
- Latencia y throughput: ~5 tok/s esperados en Pi 5; 9,7-10,4 tok/s en i5-6600K. Se recomienda `MALLOC_ARENA_MAX=2` para sesiones agénticas largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad en ~12 GB |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (esta build) | 34,7B totales, ~3B activos | 64K (262K nativos) | SWE-bench 73,4; MMMU 77,4; ScreenSpot 92,9 | Apache-2.0 | Sí, IQ2_S 12,5 GB con visión |
| MiniCPM-V-4.7-35B-A3B | 35B, A3B | no disponible | Mejores puntuaciones de visión en papel | no disponible | No: IQ2_S emite texto incoherente (1,0% en MMLU-200, 195/200 sin parsear); la cuantización oficial mínima IQ3_XS ocupa 15,6 GB |
| Gemma-4-26B-A4B | 26B, A4B | no disponible | SWE-bench 17,4; ~3,2 tok/s en Pi 5; 3,3 GiB de KV a 64K | no disponible | Sí, pero codificación agéntica débil |
| Ornith-1.5-35B-A3B | 35B, A3B | no disponible | Mejores puntuaciones agénticas de la familia qwen35moe; sin benchmarks de visión publicados | no disponible | no disponible |
| Inkling-2-Mini | no disponible | no disponible | Líder agéntico, ~2,7 veces más lento por token | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización IQ2_S degrada capacidades: MMLU-200 baja a 81,0% y las sondas de visión quedan en 3/3, pero no hay medición de SWE-bench ni MMMU sobre esta build, por lo que el rendimiento agéntico real puede diferir del fp16.
- La build PI32K-Q requiere poner a cero `qwen35moe.nextn_predict_layers` tras podar la capa MTP; si se deja colgando, la recuperación de largo alcance se corrompe de forma silenciosa (pasa las evaluaciones de contexto corto).
- El modo thinking está activado por defecto: sin `enable_thinking: false` aumenta la latencia y el consumo de tokens en tareas simples.
- Bajo presión de memoria, el kernel expulsa páginas de pesos mapeadas y las vuelve a cargar, lo que provoca picos de latencia; el margen es de solo ~0,5 GiB a 64K con el escritorio activo.
- Idiomas soportados no documentados en esta publicación; no se puede garantizar calidad multilingüe más allá de lo que ofrezca el modelo base.
- Riesgo de alucinación y sesgos: no hay evaluación específica en la información proporcionada; aplican los del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los términos del modelo base Qwen3.6-35B-A3B y las dependencias de llama.cpp y Ollama.
- El rendimiento de ~5 tok/s en Pi 5 limita su uso a tareas asíncronas o interactivas de baja frecuencia, no a generación de alto volumen.

## Enlaces

- Hugging Face: https://huggingface.co/JohnAKuntz/Qwen3.6-35B-A3B-PI64K-V-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Repositorio de calibración imatrix (unsloth): no disponible en la información proporcionada
- Referencia de rendimiento en Raspberry Pi 5 (ByteShape): no disponible en la información proporcionada
