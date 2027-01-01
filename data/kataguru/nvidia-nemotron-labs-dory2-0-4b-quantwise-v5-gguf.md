# kataguru/NVIDIA-Nemotron-Labs-Dory2.0-4B-QuantWise-v5-GGUF

## Resumen

Dory2.0-4B-QuantWise-v5-GGUF es una cuantización en formato GGUF del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario kataguru bajo la metodología QuantWise 5.0 (DOI: 10.5281/zenodo.25823124). Se trata de un derivado cuantizado que conserva el 100 % de los dominios del modelo original (código, razonamiento, texto multilingüe, seguimiento de instrucciones y tool calling) sin podar expertos ni neuronas, y sustituye el Q8_0 estándar de llama.cpp por una variante propia denominada Locked Crest Q8_0 v2 basada en escalado por factor de cresta ponderado por Hessiana.

El modelo base pertenece a la familia Nemotron de NVIDIA y utiliza una arquitectura híbrida con mecanismos de atención lineal del tipo Gated DeltaProduct (denominada Dory2) y bucles recurrentes, con 4.116.202.816 parámetros según los metadatos del Hub. La relevancia de esta publicación radica en que ofrece variantes de baja precisión (de ~1,56 GiB a ~2,71 GiB en los distintos niveles de cuantización) con pérdida mínima en perplejidad respecto al BF16 original, lo que permite ejecutar el modelo en GPUs de consumo de 16 GB o incluso menos.

La licencia es OpenMDW 1.1 (etiquetada como "other" en el Hub) y el modelo está orientado a texto puro y tool calling, no a visión ni audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con atención lineal Gated DeltaProduct y bucles recurrentes (Dory2; clase Dory2ForCausalLM) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens según la tabla de KV cache del autor |
| Tipos de cuantizacion | GGUF: Q5_K_M (Good, ~5,65 bpw), IQ4_NL/Q4_K_M (Medium, ~4,45 bpw), IQ3_M/IQ3_S (Small, ~3,25 bpw); backbone Q8_0 v2 |
| Idiomas soportados | No disponibles (el modelo base menciona texto multilingüe en la descripción) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (el base está en BF16/safetensors según nomenclatura del repositorio de NVIDIA) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una red híbrida que combina atención lineal del tipo Gated DeltaProduct con bucles recurrentes, identificada en la model card como "Looped Hybrid Gated DeltaProduct / Linear-Attn (Dory2)" y con la clase `Dory2ForCausalLM`. La model card menciona pesos de condicionamiento `loop_*` y `state_update`, lo que confirma la presencia de mecanismos de estado recurrente en la arquitectura. El modelo está diseñado para texto puro y tool calling, no para modalidades de visión o audio.

La cuantización QuantWise 5.0 aplica un esquema Locked Crest Q8_0 v2 sobre atención, expertos compartidos, embeddings y lm_head, con escalado por factor de cresta ponderado por Hessiana en lugar de redondeo directo (RTN). Según la información del autor, se estamparon 422 tensores Q8_0 v2 (261 con imatrix), con una reducción del -27,05 % en MSE de Hessiana frente al Q8_0 RTN estándar y un coseno de orientación mínimo de 0,999939. No se indican detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base; la cuantización no altera la alineación del original (0 ediciones de alineación o steering de pesos).

## Capacidades

- Generación de texto y razonamiento en dominios generales (código, matemáticas, razonamiento lógico) según la descripción del autor sobre el modelo base.
- Tool calling / function calling, indicado explícitamente como capacidades principales del base.
- Seguimiento de instrucciones en conversaciones (la etiqueta "conversational" aparece en los tags del Hub).
- Capacidades multilingües mencionadas en la descripción de cobertura de dominios, aunque sin lista explícita de idiomas.
- Contexto largo de hasta 256K tokens según la tabla de KV cache del autor.
- Sin soporte de visión ni audio (el resumen del autor lo especifica como "Pure Text + Tool Calling").

## Casos de uso

- Atención al cliente automatizada: con ventana de contexto de hasta 256K tokens, el modelo puede gestionar conversaciones multi-turno largas manteniendo el historial completo sin truncar, útil en soporte técnico con referencias extensas.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de asistencia de código o generación de parches donde el modelo invoque herramientas de compilación o test.
- Ejecución local en portátil o estación de trabajo con GPU de consumo: los niveles Medium (~2,13 GiB) y Small (~1,56 GiB) caben en GPUs de 16 GB o menos con margen amplio para caché KV, útil para prototipado e investigación sin depender de servidores.
- Despliegue edge o entornos con VRAM limitada: las variantes Small/IQ3 reducen el footprint a ~1,56 GiB, adecuadas para dispositivos con poca memoria gráfica.
- Asistentes de documentación técnica con contexto masivo: la ventana de 256K permite cargar manuales o bases de código completas en el contexto y responder preguntas con citas a la fuente.
- Procesamiento por lotes de texto en pipelines internos: el tamaño reducido y la compatibilidad con llama.cpp permiten ejecutar múltiples instancias en una sola GPU para tareas de clasificación, extracción de información o resumen.
- Investigación de cuantización y comparación de esquemas: el repositorio incluye mediciones de perplejidad y detalles del esquema QuantWise que sirven como referencia para validar técnicas de compresión.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---:|
| PPL del base oficial BF16 (7,67 GiB, llama.cpp-dory PR #32766, c=512, ub=512, 4 chunks) | 1,3896 ± 0,09489 |
| PPL de QuantWise-v5 Good Q5_K_M (3,56 GiB) | 1,3912 ± 0,09488 |
| PPL de QuantWise-v5 Medium IQ4_NL (3,28 GiB) | 1,3893 ± 0,09528 |
| PPL de QuantWise-v5 Small IQ3_M (3,13 GiB) | 1,3936 ± 0,09475 |
| Reducción de MSE de Hessiana vs. Q8_0 RTN estándar | -27,05 % |
| Coseno de orientación mínimo (gate > 0,998) | 0,999939 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: según el autor, el modelo completo (incluido buffer CUDA de 1,4 GiB) deja libre para caché KV: 11,9-13,0 GiB en GPU de 16 GB; 19,9-21,0 GiB en 24 GB; 27,9-29,0 GiB en 32 GB; 43,9-45,0 GiB en 48 GB; 59,9-61,0 GiB en 64 GB; 91,9-93,0 GiB en 96 GB. El tamaño de los archivos GGUF oscila entre ~1,56 GiB (Small), ~2,13 GiB (Medium) y ~2,71 GiB (Good) según la tabla del autor.
- GPUs recomendadas: el modelo cabe con holgura en RTX 4090 (24 GB), A6000 (48 GB), A100 (40/80 GB) y H100 (80 GB); también cabe en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX A4000 16 GB) con todas las variantes.
- GPU de consumo: sí, cabe en todas las variantes en RTX 4090, RTX 4080, RTX 4070 Ti Super y GPUs de 16 GB; en GPUs de 8-12 GB sería necesario evaluar reducciones adicionales de contexto.
- Opciones de despliegue: llama.cpp (rama nemotron-academia de shan18/llama.cpp hasta que se integre el PR #32766), llama-server, llama-cli y LM Studio; no se menciona compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Dory2.0-4B-QuantWise-v5-GGUF (este) | 4,12B | hasta 256K | OpenMDW 1.1 | GGUF en Hugging Face (cuantizaciones ≤ Q6_K) |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (base) | 4,12B | no disponible | OpenMDW 1.1 | BF16 en Hugging Face |
| Alternativas comparables de ~4B en GGUF | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo (benchmarks estándar) frente a otros modelos; la única comparación disponible es de perplejidad entre el cuantizado y el BF16 base, donde se observan diferencias de ~0,002-0,004 puntos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un derivado del base de NVIDIA, heredaría los sesgos del original, no descritos aquí.
- Riesgo de alucinación: inherente a los modelos generativos; no se proporcionan evaluaciones de factualidad para esta versión cuantizada.
- Limitación de contexto e idiomas: la ventana de 256K requiere reservar VRAM significativa para la caché KV; el nivel Small puede degradar ligeramente la calidad (su perplejidad es 1,3936 frente a 1,3893 en Medium).
- Restricción de licencia: OpenMDW 1.1 (etiquetada como "other" en el Hub); es necesario revisar los términos del enlace https://openmdw.ai/license/1-1/ antes de uso comercial, ya que la licencia "other" del Hub no especifica permisos explícitos.
- Caveat de producción: la arquitectura Dory2ForCausalLM requiere una rama específica de llama.cpp (nemotron-academia o el PR #32766) hasta que se integre en la versión oficial; no funciona en versiones estándar de llama.cpp, LM Studio ni Ollama sin ese soporte.
- El repositorio solo distribuye cuantizaciones ≤ Q6_K; no se suben pesos BF16 ni Q8_0 completos, lo que obliga a usar los niveles GGUF del autor si se quiere esta arquitectura exacta.
- La metodología QuantWise 5.0 es una técnica propia del autor (DOI: 10.5281/zenodo.25823124) y no ha sido validada de forma independiente en los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/NVIDIA-Nemotron-Labs-Dory2.0-4B-QuantWise-v5-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- DOI QuantWise 5.0: https://doi.org/10.5281/zenodo.25823124
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama nemotron-academia de llama.cpp: https://github.com/shan18/llama.cpp (branch nemotron-academia)
