# ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF es un repositorio de cuantizaciones GGUF no uniformes del modelo Mixtral base NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicado por ISTA-DASLab (Institute of Science and Technology Austria). El modelo original es un transformer híbrido con mezcla de expertos (MoE) de 95.192 millones de parámetros totales, de los cuales se activan aproximadamente 6.7 mil millones por token, con entrada de imagen y una ventana de contexto de 1 millón de tokens.

El valor del repositorio reside en el uso combinado de dos técnicas desarrolladas por DASLab: GSQ (Gumbel-Softmax Quantization), cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla y las escalas por grupo; y RCO (Riemannian Constrained Optimization), que asigna un tipo de cuantización distinto a cada uno de los 273 tensores del modelo respetando un presupuesto cerrado de tamaño. El resultado son cinco builds GGUF estándar entre 2.25 y 3.25 bits por peso, con tamaños de 28,14 GB a 39,97 GB, que acercan los formatos escalares al rendimiento en bits bajos normalmente reservado a la cuantización vectorial.

Es relevante ahora porque el modelo original se distribuye con pesos densos en FP8 y expertos enrutados en MXFP4, por lo que reducir un MoE de 95B a un tamaño desplegable en hardware de consumo conservando el rendimiento en tareas de razonamiento, código y herramientas es una de las demandas más activas del ecosistema de inferencia local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE): 40 bloques, 32 con capa recurrente con compuerta y 8 con atención multi-consulta dispersa; 28 bloques con red feed-forward MoE |
| Parámetros totales | 95.192.439.439 (95.2B); 94,39B de pesos del modelo de lenguaje excluido el embedding |
| Parámetros activos | ~6.7B por token (512 expertos enrutados, 10 activos por token, más 1 experto compartido) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GSQ-RCO no uniforme: IQ3_S (3,25 bpw), IQ3_XXS (3,00 bpw), IQ2_S (2,75 bpw), IQ2_XS (2,50 bpw), IQ2_XXS (2,25 bpw); proyector de visión en BF16 y Q8_0; borrador MTP en MXFP4; embedding de tokens en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" según Hugging Face) |
| Formato de pesos | GGUF (llama.cpp); archivos separados para el proyector de visión y el borrador MTP |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura híbrida que combina atención con capas recurrentes con compuerta: de los 40 bloques, 32 mezclan tokens mediante una capa recurrente y 8 utilizan atención multi-consulta dispersa. La componente MoE aparece en 28 bloques, cada uno con 512 expertos enrutados (10 activos por token) y un experto compartido. Mistral publica el modelo base con pesos densos en FP8 y expertos enrutados en MXFP4. El modelo acepta entrada de imagen a través de un proyector de visión independiente (mmproj) y dispone de un borrador MTP (Multi-Token Prediction) para decodificación especulativa.

En cuanto al entrenamiento, la información disponible no detalla el volumen de tokens, la composición del dataset ni si se aplicó RLHF o DPO al modelo base. Las innovaciones destacables del repositorio son GSQ y RCO: GSQ realiza cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax, cerrando la mayor parte de la brecha entre cuantización escalar y vectorial en el rango de 2 a 3 bits manteniendo formatos escalares estándar como GGUF. RCO asigna uno de K tipos de cuantización a cada uno de los 273 tensores (tensores de expertos enrutados, proyecciones de expertos compartidos, proyecciones de las capas recurrentes y cabeza de salida) bajo un presupuesto total de tamaño, reformulando la restricción como una variedad de Riemann suave en el espacio de logits que permite optimización por gradiente directamente sobre la pérdida de la tarea. El embedding de tokens se mantiene en BF16 en todas las builds y llama.cpp lo ubica en memoria del sistema, por lo que no consume VRAM.

## Capacidades
- Generación de texto y razonamiento de uso general, con modos de pensamiento documentados en el modelo base (etiquetas think), según los benchmarks presentados.
- Generación de código y razonamiento sobre código, evaluado en LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1.
- Razonamiento matemático y científico, evaluado en AIME25 y GPQA-Diamond.
- Entrada de imagen: el pipeline declarado es image-text-to-text, con un proyector de visión suministrado en BF16 o Q8_0.
- Conversación multi-turno y contexto largo: ventana de 1 millón de tokens.
- Decodificación especulativa mediante un borrador MTP dedicado (mtp-NemoChonk-Nano-95B-A7B-Preview-MXFP4.gguf).
- MoE con enrutado disperso: solo 10 de 512 expertos activos por token, lo que reduce el cómputo por token frente a un modelo denso de 95B.
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada, aunque los benchmarks de Terminal-Bench y DeepSWE apuntan a uso agéntico.

## Casos de uso
- Inferencia local de un MoE de 95B en hardware de consumo: las builds IQ2_XXS (26,51 GB en GPU) e IQ2_XS (29,46 GB) permiten cargar el modelo en una configuración que suma VRAM de GPU y memoria del sistema, algo inviable con los pesos FP8/MXFP4 originales.
- Razonamiento matemático y científico en evaluación: el repositorio incluye comparativas del modelo base frente a las cuantizaciones GSQ-RCO en AIME25 y GPQA-Diamond, lo que lo hace adecuado para despliegues de evaluación donde hay que medir el impacto real de la cuantización.
- Asistentes de código con contexto de repositorio completo: la ventana de 1 millón de tokens y las puntuaciones en LiveCodeBench v6 y DeepSWE 1.1 permiten alimentar el modelo con bases de código extensas para revisión, refactorización o generación.
- Agentes de terminal y automatización de ingeniería: Terminal-Bench 2.1 es un benchmark orientado a agentes que ejecutan comandos; el modelo puede integrarse en pipelines de CI/CD como agente que diagnostica fallos o aplica parches, siempre que el soporte de tool calling se valide en el modelo base (no documentado aquí).
- Servicio conversacional multimodal: con el proyector de visión Q8_0 (1,83 GB) o BF16 (3,38 GB) el modelo atiende entradas de imagen y texto, apto para análisis de capturas, diagramas o documentación escaneada en conversaciones multi-turno largas.
- Despliegue con decodificación especulativa para reducir latencia: el borrador MTP en MXFP4 (3,53 GB) permite usar speculative decoding en llama.cpp para acelerar la generación en configuraciones donde la latencia es crítica.
- Investigación sobre cuantización: los repositorios de GSQ y RCO y los dos artículos asociados permiten reproducir y extender el método, comparando asignaciones por tensor frente a cuantización uniforme.
- Despliegue en memoria limitada mediante partición GPU/sistema: al mantener el embedding de 1,61 GB en RAM del sistema, llama.cpp permite ajustar `-ngl` para repartir capas entre GPU y CPU y encajar el modelo en una única GPU con menos VRAM que el tamaño total.

## Benchmarks y rendimiento
La información proporcionada menciona evaluaciones sobre AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1, pero los valores numéricos se presentan únicamente en una figura (assets/plots/NemoChonk-Nano-95B-A7B-benchmarks_bars.png) y no están transcritos en el texto disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM para inferencia (pesos en GPU con `-ngl 99`, sin contar contexto ni embedding de 1,61 GB que queda en memoria del sistema): IQ3_S 38,34 GB; IQ3_XXS 35,38 GB; IQ2_S 32,42 GB; IQ2_XS 29,46 GB; IQ2_XXS 26,51 GB.
- Memoria adicional: el contexto de 1M tokens requiere memoria extra no cuantificada en esta ficha; para ventanas cortas el overhead es reducido, pero a 1M tokens el consumo de KV cache y estado recurrente es elevado.
- Componentes opcionales: proyector de visión BF16 3,38 GB o Q8_0 1,83 GB; borrador MTP MXFP4 3,53 GB para decodificación especulativa.
- GPU orientativas: las builds más grandes (32 a 38 GB en GPU) encajan en H100 80 GB, A100 80 GB o configuraciones multi-GPU; las builds IQ2_XS e IQ2_XXS (26,51 a 29,46 GB) encajan en A100 40 GB o en una RTX 4090 de 24 GB solo si se reparten capas con `-ngl` dejando parte del modelo en memoria del sistema.
- Consumer GPU: una RTX 4090 (24 GB) no aloja los pesos completos; con partición parcial GPU/CPU y las builds IQ2_XXS o IQ2_XS es posible ejecutarlo con penalización de latencia. Las builds IQ3_S e IQ3_XXS requieren necesariamente más de 35 GB en GPU o reparto extenso.
- Opciones de despliegue: llama.cpp es el motor principal (formato GGUF con soporte de offset de embedding, imatrix y MTP); también caben Ollama u otros frontales basados en llama.cpp. vLLM y TGI no aparecen documentados en la información disponible para estos ficheros GGUF.
- Latencia y throughput estimados: no disponible. La activación de 6.7B parámetros por token y el borrador MTP deberían mejorar el throughput frente a un modelo denso de 95B, pero no se facilitan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos/token | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95,2B | ~6,7B | 1M tokens | mistral-5-ecosystem-open-weight-license | GGUF (2,25-3,25 bpw) | Cuantización no uniforme GSQ-RCO, multimodal |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B | ~6,7B | 1M tokens | mistral-5-ecosystem-open-weight-license | FP8 densos + MXFP4 expertos | Modelo original sin cuantizar; mayor huella de memoria |
| Alternativas MoE de tamaño comparable con GGUF | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos de comparación en la información proporcionada |

La comparación directa más relevante es contra el modelo base del mismo autor: este repositorio no cambia arquitectura ni peso semántico, solo reduce la precisión de 273 tensores bajo presupuesto de tamaño, con el coste de precisión indicado por los benchmarks de la figura no transcrita.

## Limitaciones y advertencias
- Cuantización agresiva: las builds IQ2_XXS (2,25 bpw) e IQ2_XS (2,50 bpw) están por debajo de 3 bits por peso; aunque GSQ mitiga la degradación, se espera pérdida en tareas sensibles (razonamiento matemático, código y agentes). Para producción conviene validar IQ3_XXS o IQ3_S.
- El embedding de tokens se mantiene en BF16 (1,61 GB) en todas las builds y reside en memoria del sistema; un sistema con RAM escasa puede sufrir más de lo esperado.
- Sesgos conocidos: no disponible en la información proporcionada. Al ser un modelo orientado a inglés y código (según los benchmarks mostrados) y sin lista de idiomas declarada, el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no cuantificado en la información disponible; como en cualquier modelo conversacional, requiere verificación de hechos y de código generado.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license es una licencia "other" de ecosistema; hay que leer el LICENSE.md antes de uso comercial, no se garantiza permiso automático.
- Soporte de tool calling y de modo agéntico: no documentado explícitamente en la model card; debe probarse antes de integrar en un pipeline de agentes.
- Requisitos de memoria: aunque el modelo activa 6,7B parámetros por token, los pesos ocupan 26,5-38,3 GB en GPU, por lo que el hardware mínimo no es de gama de consumo sin reparto con CPU.
- Proyecto con fecha muy reciente (creado el 24 de diciembre de 2026): la comunidad y el ecosistema de herramientas aún pueden presentar incidencias.
- La inferencia multimodal exige cargar además el proyector (1,83 GB en Q8_0 o 3,38 GB en BF16) y su uso e integración con la build GGUF pueden estar limitados según la versión de llama.cpp.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Laboratorio: https://github.com/IST-DASLab
- Licencia: LICENSE.md en el propio repositorio Hugging Face
