# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE es una cuantización de 3,15 bits por peso (bpw) del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral, publicada por abliter8-ai. El modelo original es un LLM de mezcla de expertos (MoE) con 95.200 millones de parámetros totales de los que aproximadamente 6.700 millones se activan por token, acepta texto e imágenes como entrada y dispone de una ventana de contexto de 1.048.576 tokens. La versión cuantizada emplea el esquema FITQ 2.0 (Fewest-Instruction Trellis Quantisation) con una asignación de tasas mixtas de 3,1452 bpw.

El problema que resuelve este paquete es ejecutar un MoE de 95B en hardware de consumo con memoria unificada, concretamente en AMD Strix Halo (Radeon 8060S, gfx1151) mediante el motor Crucible sobre ROCm. El repositorio ocupa 42,8 GB (39,77 GiB en 42.706.255.414 bytes repartidos en 15 archivos grandes) y está preparado como paquete Wave32 con un overlay BF16 de la cabeza MTP propia del autor (s125, que redacta hasta 5 tokens). Los datos publicados indican una tasa de acierto del 95,0% (38/40) en la batería de evaluación 16K 4×10, con un throughput de 59,6 tok/s en B=1 y 270,6 tok/s en B=16.

Es relevante ahora porque demuestra que un modelo de casi 100.000 millones de parámetros con contexto de un millón de tokens puede caber en un único equipo con memoria unificada de 128 GB, a cambio de una degradación medible pero acotada: perplejidad 1,5882 frente a 1,5896 del control EXL3 a 3,16 bpw, y KLD mediana de 0,00406.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + DSA + Latent MoE de 40 bloques (modelo base); cuantización FITQ 2.0 trellis |
| Parametros totales | 95,2 mil millones (modelo base) |
| Parametros activos | Aproximadamente 6,7 mil millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 2.0 con asignación mixta de 3,1452 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | Safetensors en disposición EXL3 con FITQ 2.0, más overlay BF16 de cabeza MTP y archivo de runtime `crucible-gfx1151.tar.gz` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 40 bloques que combina capas de espacio de estado Mamba-2 con atención dispersada (DSA) y un Latent MoE de 512 expertos enrutados, de los cuales se seleccionan 10 por token más 1 experto compartido. Mistral incluye en el checkpoint una cabeza de predicción multi-token (MTP) propia que redacta 3 tokens por adelantado. El autor de la cuantización ha entrenado además una cabeza MTP propia denominada s125 que redacta hasta 5 tokens; el repositorio incluye `mtp-s125-bf16-overlay.safetensors` (147,04 MiB). Existe también un drafter independiente opcional, DFlash2, con una versión EXL3 de 8 bpw publicada por el mismo autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base. La innovación técnica destacable de esta publicación es el propio esquema FITQ 2.0 aplicado a un MoE de este tamaño: cuantización trellis de pocas instrucciones con tasas mixtas por capa, que según el autor supera al control EXL3 a 3,16 bpw en perplejidad (1,5882 frente a 1,5896), KLD mediana (-1,9%) y KLD media (0,02574 frente a 0,02707), con una diferencia máxima de 0,0 en la cabeza s125.

## Capacidades

- Generación de texto y razonamiento: la evaluación reporta 10/10 en MMLU, MATH e IFEval y 8/10 en LiveCodeBench.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Generación de código, evaluada con LiveCodeBench.
- Decodificación especulativa integrada mediante cabeza MTP s125, con 56,96% de aceptación en MTP-2 (2,14 tokens por ronda).
- Recuperación de información en contexto largo: la prueba NIAH (needle in a haystack) supera 15K y 32K tokens.
- Conversación multi-turno con 1.048.576 tokens de contexto.
- Conformidad de instrucciones (IFEval 10/10 en la batería publicada).
- No hay datos disponibles sobre tool calling, function calling, uso de agentes explícito, capacidades de audio ni un modo de razonamiento dedicado.
- El perfil de rechazo se reduce notablemente frente al modelo original: 7,5% de rechazo en jueces LLM de 4.096 tokens, con 0,0% de sobrerrechazo y 0,0% de degeneración, frente al 100,0% del checkpoint original.

## Casos de uso

- Atención al cliente multi-turno: el contexto de 1.048.576 tokens permite mantener hilos largos con historial completo y documentos de referencia sin truncar, y la tasa de 270,6 tok/s en B=16 lo hace viable con varios usuarios simultáneos sobre una única máquina.
- Procesamiento de documentos extensos (informes, expedientes, contratos): la combinación de entrada de imagen y texto con recuperación fiable en 32K tokens permite leer escaneos y texto en la misma pasada, pasando NIAH a 15K y 32K.
- Asistencia de programación integrada en un portátil o nodo de desarrollo Strix Halo: el modelo obtiene 8/10 en LiveCodeBench y la decodificación especulativa s125 (2,14 tokens por ronda) reduce la latencia percibida en generación de código.
- Evaluación comparativa de cuantizaciones: la publicación incluye perplejidad, KLD mediana y KLD media frente al control EXL3 a 3,16 bpw, lo que sirve como referencia metodológica para validar degradaciones de cuantización en otros MoE.
- Experimentación en alineación y seguridad: los datos de rechazo (7,5% frente a 100,0% del stock) permiten estudiar el efecto del abliterado y la cuantización sobre el comportamiento de negativa del modelo.
- Investigación sobre arquitecturas híbridas SSM + MoE: el paquete permite ejecutar un modelo de 40 bloques Mamba-2 con MoE de 512 expertos en hardware con memoria unificada, útil para estudios de eficiencia de laluación y virtualización de expertos.
- Despliegue en entornos sin GPU de centro de datos: con 42,53 GB de peso y ROCm sobre gfx1151, se puede servir el modelo en un equipo de consumo sin recurrir a clúster multipunto.

## Benchmarks y rendimiento

Los datos publicados corresponden a una única ejecución registrada sobre AMD Radeon 8060S (Strix Halo, gfx1151) con Linux x86_64 y el motor `crucible-fitq2-gfx1151-6e01f7e`.

| Metrica | Resultado |
|---|---|
| Perplejidad | 1,5882 (frente a 1,5896 del control EXL3 a 3,16 bpw) |
| KLD mediana | 0,00406 (frente a 0,00414) |
| KLD media | 0,02574 (frente a 0,02707) |
| Batería 16K 4×10 | 95,0% (38/40) |
| LiveCodeBench | 8/10 |
| MATH | 10/10 |
| MMLU | 10/10 |
| IFEval | 10/10 |
| NIAH 15K / 32K | PASS / PASS |
| Aceptación MTP-2 | 56,96% (2,14 tok/ronda) |
| Judge LLM 4.096 tok (rechazo dañino) | 7,5% |
| Sobrerrechazo | 0,0% (frente a 100,0% stock) |
| Arranque | 78 s (16×16K) |
| Velocidad B=1 | 59,6 tok/s |
| Velocidad B=16 | 270,6 tok/s |
| Prefill 8K en frío | 1.550 pp/s |

## Requisitos de hardware

- El paquete ocupa 42,53 GB de pesos (39,61 GiB), con repositorio total de 42,71 GB (39,77 GiB) en 29 archivos, incluido el runtime y el overlay MTP.
- Está diseñado para AMD Strix Halo (Radeon 8060S, gfx1151) con memoria unificada y ROCm sobre Linux x86_64. El requisito de memoria del sistema es coherente con equipos de 128 GB de memoria unificada, mínimo estimado no confirmado para configuraciones inferiores.
- No hay datos publicados sobre ejecución en GPU discretas NVIDIA (A100, H100, RTX 4090) ni sobre si el motor Crucible soporta otros backends.
- Opciones de despliegue: el motor Crucible del autor (https://github.com/abliter8-ai/crucible-strix-halo) es el único soportado explícitamente en la información disponible; no hay constancia de soporte en vLLM, llama.cpp, Ollama o TGI para estos pesos FITQ 2.0.
- Rendimiento medido: 59,6 tok/s en B=1, 270,6 tok/s en B=16, 1.550 pp/s de prefill 8K en frío y 78 s de arranque con caché de 16×16K.
- Existe un drafter opcional DFlash2 (y su versión EXL3 a 8 bpw) para acelerar la decodificación especulativa; la cabeza s125 ya viene incluida en el paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE (esta publicación) | 95,2B totales / ~6,7B activos | 1.048.576 | 38/40 en 16K 4×10, KLD mediana 0,00406 | mistral-5-ecosystem-open-weight-license | Hugging Face, motor Crucible (ROCm) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / ~6,7B activos | 1.048.576 | 100,0% de rechazo en juez LLM (según datos del autor) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Control EXL3 a 3,16 bpw | 95,2B totales / ~6,7B activos | 1.048.576 | PPL 1,5896, KLD mediana 0,00414 | no disponible | no disponible |
| NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw (drafter del mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (TensorFold) |

## Limitaciones y advertencias

- El modelo está "abliterado": la reducción del rechazo hasta el 7,5% implica un filtrado de seguridad sensiblemente menor que el original, con riesgo de generar contenido dañino o inadecuado en producción.
- Los datos publicados proceden de una única ejecución sobre una única combinación de hardware y motor (Radeon 8060S, gfx1151, Crucible Wave32). No hay validación independiente ni repetibilidad documentada.
- La puntuación de benchmarks se basa en una batería pequeña (40 tareas en 16K 4×10, MMLU con 10 muestras), insuficiente para extrapolar el rendimiento general.
- No hay información sobre idiomas soportados, sesgos conocidos ni comportamiento fuera del inglés.
- La cuantización a 3,15 bpw introduce degradación medible frente al modelo original, aunque el autor reporta que supera al control EXL3.
- La licencia `mistral-5-ecosystem-open-weight-license` debe consultarse antes de cualquier uso comercial; no se detallan aquí las restricciones.
- El soporte de software está limitado al motor Crucible del autor sobre ROCm y gfx1151; no consta compatibilidad con otros motores ni con GPU NVIDIA.
- El alcance del recuento de parámetros no está verificado por el autor de esta ficha, y no debe inferirse VRAM a partir de él.
- El repositorio incluye archivos de runtime y un overlay MTP en BF16 que envejecen o cambian con cada revisión; conviene fijar la revisión `f9878aaf2a75` en despliegues reproducibles.
- La entrada de imagen y la ventana de un millón de tokens no están validadas más allá de las pruebas NIAH a 32K.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE
- Árbol de archivos en la revisión f9878aaf2a75: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE/tree/f9878aaf2a75
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Crucible: https://github.com/abliter8-ai/crucible-strix-halo
- Colección FITQ2 · Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Drafter opcional DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Versión EXL3 de 8 bpw del drafter: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Script de entrenamiento de la cabeza MTP s125: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Configuración de parámetros del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
