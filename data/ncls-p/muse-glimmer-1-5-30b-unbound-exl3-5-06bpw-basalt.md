# ncls-p/Muse-Glimmer-1.5-30B-Unbound-EXL3-5.06bpw-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Unbound-EXL3-5.06bpw-Basalt es una cuantización EXL3 de 5,06 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B-Unbound, publicada por el usuario ncls-p. El modelo original Unbound deriva de `meta-models/Muse-Glimmer-1.5-30B` (licencia Apache-2.0) y su variante Unbound elimina las capas de seguridad del modelo base. La arquitectura es un transformer denso de 30.000 millones de parámetros con 52 capas, encoder de visión ViT-G/14 integrado y un borrador especulativo DFlash-2 de 5 capas.

El paquete se distribuye como un único fichero `.basalt` de 19,624 GiB que integra todos los componentes necesarios para inferencia con el runtime Basalt (derivado de ExLlamaV3). El objetivo es permitir que un modelo de 30B con visión y contexto de 1M de tokens se ejecute íntegramente en una GPU de consumo de 24 o 32 GB, algo que en BF16 requeriría más de 60 GB. La cuantización híbrida (6 bpw en las proyecciones de salida de atención y 5 bpw en el resto) preserva la fidelidad de reconstrucción con un SQNR de 37,9-38,8 dB en las capas finales.

Su relevancia radica en dos factores: por un lado, demuestra que es posible servir un modelo multimodal de 30B con contexto de un millón de tokens en hardware Blackwell de gama alta (RTX 5090) a velocidades superiores a 200 tok/s en decodificación con especulación; por otro, incluye un parche de optimización sin pérdida que mejora la velocidad de decodificación entre un 51% y un 92%. La advertencia principal es que el modelo hereda el comportamiento sin censura del modelo Unbound, por lo que no debe exponerse directamente a usuarios finales sin una capa de moderación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas) con encoder de visión ViT-G/14 y borrador especulativo DFlash-2 (5 capas) |
| Parámetros totales | 30B (modelo base; parámetros exactos de la cuantización no disponibles) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M de tokens (1.490.063 posiciones KV en VRAM con KV int8); 131.072 tokens en benchmarks estándar |
| Tipos de cuantización | EXL3 5,06 bpw (`mul1`): 6 bpw (`k2=12`) en 52 proyecciones `o_proj`, 5 bpw (`k2=10`) en las 364 proyecciones restantes; normas en BF16 |
| Idiomas soportados | Inglés y multilingüe (lista completa no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (paquete único con sección EXL3 `stq`, 416 tensores); runtime Basalt / ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con atención completa y 52 capas. La cuantización se realizó directamente desde el checkpoint BF16 de `nokeepai/Muse-Glimmer-1.5-30B-Unbound` con ExLlamaV3 1.7.5 sobre arquitectura `sm_120` (Blackwell), usando 512.000 tokens de calibración (250 secuencias de 2048 tokens), escalas automáticas y cuantización Hessiana LDLQ. Se aplicó una asignación no uniforme de bits: 6 bpw en las proyecciones de salida de atención `self_attn.o_proj` (las de mayor sensibilidad KL) y 5 bpw uniforme en el resto para maximizar el rendimiento de decodificación en SM120. La fidelidad de reconstrucción se verificó con SQNR de 37,92 dB en la capa 50 (error coseno 0,000094) y 38,80 dB en la capa 51 (error coseno 0,000076).

El paquete integra además un encoder de visión ViT-G/14 (1,62 GiB, que puede cargarse dinámicamente en RAM paginada con `--vision dynamic`), un borrador especulativo DFlash-2 de 5 capas (1,74 GiB en GPU, con especulación de 16 tokens y 95% de aceptación en ediciones de código estructuradas) y 209 normas BF16 transplantadas exactamente del checkpoint original. El tokenizador y los canales nativos de razonamiento y herramientas (`muse_glimmer`) se conservan intactos. Se incluye un parche opcional de fusión de las cuatro proyecciones de entrada de atención (q/agate/k/v) con kernels EXL3 especializados para T=1 y T=16, captura en CUDA Graph del borrador DFlash-2 y lookup de 64 filas, que ofrece mejoras de velocidad sin diferencia de bits en T=1..64. No hay información disponible sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto multimodal: la pipeline es `image-text-to-text`, con encoder ViT-G/14 para imagen y vídeo.
- Razonamiento y generación de código: el model card reporta 254 tok/s en generación de Rust a t=0 y 628-645 tok/s en ediciones de código de 3K.
- Canales nativos de razonamiento y uso de herramientas (`muse_glimmer`) heredados del modelo base.
- Contexto largo extremo: 1M de tokens residentes en VRAM con KV int8, con 100% de acierto en pruebas needle-in-a-haystack a 50K y 152K.
- Soporte multilingüe (según la etiqueta `multilingual`; idiomas concretos no disponibles).
- Decodificación especulativa con DFlash-2 para acelerar generación en código estructurado y texto.
- Comportamiento sin censura (Unbound): sigue instrucciones que el modelo base `meta-models/Muse-Glimmer-1.5-30B` rechaza.
- Soporte de tool calling y function calling: no especificado explícitamente en la información disponible, aunque se mencionan canales de herramientas nativos.

## Casos de uso

- **Autocompletado y edición de código asistida en IDE**: con TTFT de 0,37 s y 628-645 tok/s en ediciones estructuradas gracias a DFlash-2 y lookup de prompt, el modelo es adecuado para responder en tiempo real dentro de un editor sin penalizar la experiencia del usuario.
- **Atención al cliente con contexto documental extenso**: la ventana de 1M de tokens permite cargar manuales o historiales completos sin troceado; el rendimiento en prefill (5.061 tok/s a 50K) hace viable trabajar con documentos largos en una sola pasada cuando no hay requisito de seguridad estricto (requiere capa de moderación).
- **Análisis de imágenes y vídeo en pipelines de inspección**: el encoder ViT-G/14 integrado permite procesar imagen y vídeo directamente; cargándolo en RAM paginada se libera VRAM para el decodificador en GPUs de 24 GB.
- **Agentes de razonamiento de varios pasos**: los canales nativos de razonamiento y herramientas, combinados con contexto largo, permiten mantener el estado de tareas complejas y trazas de herramientas sin truncar.
- **Recuperación sobre corpus masivos (RAG a gran escala)**: el 100% de acierto en needle-in-a-haystack a 152K con 3.488-3.749 tok/s de prefill permite inyectar decenas de documentos completos en el prompt en lugar de fragmentos.
- **Despliegue en estaciones de trabajo con una sola GPU de consumo**: todo el modelo (17,98 GiB de pesos más drafter) cabe en una RTX 5090 de 32 GB con 10 GiB de margen para KV int8, lo que permite servir hasta 4 slots concurrentes a 12K de contexto con 83 tok/s agregados.
- **Investigación sobre modelos sin censura**: útil como banco de pruebas para evaluar red-teaming y comparar el comportamiento con el modelo base con alineación.

## Benchmarks y rendimiento

Resultados medidos en RTX 5090 32 GB a 400 W con `basalt-bench` (`--kv int8 --max-context 131072 --vision`), comparando Basalt stock (PR #4033) con el parche de mejora incluido:

| Métrica | Basalt stock | Con parche | Ganancia |
|---|---:|---:|---:|
| Decode `--spec 0` (conv) | 48,6 tok/s | 77,8 tok/s | +60,1% |
| Decode `--spec 16` (conv) | 124,0 tok/s (aceptación 17,3%) | 200,9 tok/s (aceptación 18,7%) | +62,0% |
| Decode `--spec 16` (estructurado) | 521,0 tok/s (aceptación 95,0%) | 1.001,1 tok/s (aceptación 93,2%) | +92,2% |
| Decode `--spec 16` (prosa) | 97,0 tok/s | 146,6 tok/s | +51,1% |
| Prefill 16K | 5.238 tok/s | 5.541 tok/s | +5,8% |
| Prefill 64K | 4.620 tok/s | 4.892 tok/s | +5,9% |

Resultados en servicio (`basalt serve`, 1M de contexto, 16 slots, KV int8, `--vision dynamic`):

| Escenario | Resultado |
|---|---|
| VRAM cargada | 21,85 GiB / 32 GiB (17,98 GiB pesos + drafter, 9,81 GiB pool KV int8 = 1.490.063 posiciones) |
| Código Rust solo (t=0) | 254,2 tok/s generación (TTFT 0,37 s) |
| Edición de código 3K | 628-645 tok/s generación (TTFT 0,68 s) |
| Needle 50K | 5.061 tok/s prefill, 153,7 tok/s decode, 100% acierto |
| Needle 152K | 3.488-3.749 tok/s prefill, 123-139 tok/s decode, 100% acierto |
| 4 slots concurrentes a 12K | 83,0 tok/s agregados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM para pesos**: 17,98 GiB en tarjeta incluyendo el drafter DFlash-2, sobre un total de 21,85 GiB con KV int8 para 1,49M de posiciones; el encoder de visión (1,62 GiB) puede quedar en RAM paginada con `--vision dynamic`.
- **GPU recomendadas**: RTX 5090 (32 GB, arquitectura Blackwell `sm_120`, objetivo de calibración y pruebas) y GPUs de 24 GB o 32 GB; el model card indica que las 52 capas caben en una sola GPU de 24 GB o 32 GB.
- **Cabe en GPU de consumo**: sí, en RTX 5090 de 32 GB y en GPUs de 24 GB (esta última con menos margen para KV; cifras exactas no disponibles).
- **Opciones de despliegue**: runtime Basalt (`basalt serve`) sobre ExLlamaV3; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: TTFT de 0,37 s en generación a t=0 y 0,68 s en edición 3K; 200,9-1.001,1 tok/s en decodificación especulativa según tarea; 5.541 tok/s de prefill a 16K; tiempos de carga del motor aproximados de 5 s.
- **Nota**: las ganancias del parche dependen de kernels especializados SM120 (Blackwell); en otras arquitecturas no se garantiza el mismo rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Comportamiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound EXL3 5.06bpw (este) | 30B denso | 1M | EXL3 `.basalt` | Apache-2.0 | Sin censura, multimodal |
| `meta-models/Muse-Glimmer-1.5-30B` | 30B denso | No disponible | BF16 | Apache-2.0 | Con alineación de seguridad, multimodal |
| `nokeepai/Muse-Glimmer-1.5-30B-Unbound` | 30B denso | No disponible | Checkpoint BF16 original | Apache-2.0 (según base) | Sin censura, requiere ~60 GB en BF16 |

La comparativa se limita a las variantes del mismo modelo; no se dispone de información sobre modelos comparables de otros desarrolladores para esta categoría (30B multimodal con contexto de 1M). Datos de rendimiento de las variantes BF16 no disponibles para comparar throughput.

## Limitaciones y advertencias

- **Modelo sin censura**: hereda el comportamiento de `Muse-Glimmer-1.5-30B-Unbound` y sigue instrucciones que el modelo base con alineación rechaza. No debe exponerse a usuarios finales sin una capa de moderación propia.
- **Riesgo de alucinación**: inherente a todo LLM; especialmente relevante en generación libre y sin verificación externa. No hay evaluación publicada de tasas de alucinación.
- **Idiomas**: el model card declara inglés y multilingüe, pero no detalla idiomas concretos ni calidades; el rendimiento en castellano no está verificado.
- **Benchmarks estándar ausentes**: no hay datos de MMLU, HumanEval, GSM8K ni similares; el rendimiento solo está documentado en métricas de inferencia (velocidad y needle-in-a-haystack).
- **Compatibilidad de hardware**: las optimizaciones están orientadas a Blackwell (`sm_120`); el rendimiento en GPUs anteriores no está documentado.
- **KV int8**: las cifras de contexto de 1M y de slots dependen del modo KV int8; con KV FP16 el contexto o el número de slots se reduciría, aunque la información disponible no detalla cuánto.
- **Formato propietario**: el formato `.basalt` solo es compatible con el runtime Basalt; no es portable a otros motores sin conversión.
- **Adopción muy baja**: 129 descargas y 1 me gusta en el momento de la ficha; ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ncls-p/Muse-Glimmer-1.5-30B-Unbound-EXL3-5.06bpw-Basalt
- Modelo base Unbound: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo original con alineación: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Autor del modelo base: https://nokeep.ai
- Runtime Basalt: https://github.com/jesdga95/basalt
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
