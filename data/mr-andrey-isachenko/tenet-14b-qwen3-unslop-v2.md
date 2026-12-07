# mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2

## Resumen

Tenet-14B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen/Qwen3-14B desarrollado por un laboratorio de investigación independiente unipersonal (mr-andrey-isachenko). El modelo aplica el pipeline propietario "Tenet v2", que combina técnicas de edición de subespacios de atención (denominadas "Lancet Surgery"), entrenamiento con GRPO y un esquema de cuantización mixta protegida por CKA. El objetivo declarado es reducir el "slop" (verbosidad y relleno en las respuestas), preservar el razonamiento en cadena y el uso de herramientas, y ofrecer pesos FP8 y GGUF listos para producción.

El modelo parte de la arquitectura transformer densa de Qwen3-14B, con 14.768.307.200 parámetros totales y licencia Apache 2.0. Se distribuye en safetensors (BF16/FP8) y en una escalera completa de cuantizaciones GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) alojada en un repositorio complementario. Los idiomas declarados son inglés, chino y ruso.

Es relevante ahora porque propone un enfoque poco habitual: en lugar de un ajuste fino convencional, interviene quirúrgicamente sobre subespacios de las capas de atención para separar la deliberación interna (etiquetas think) de la superficie de respuesta, y acompaña cada checkpoint con verificaciones reproducibles (Arena House, Foundry audit, OpenEvals sobre 3.566 prompts). No obstante, los benchmarks publicados por el propio autor muestran resultados muy por debajo de lo esperable en el modelo base, lo que exige cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BF16, FP8 (E4M3), GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; receta mixta CKA de 5,014 bpw |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-14B, con soporte nativo de modo de razonamiento mediante etiquetas think. Sobre esa base, el autor aplica cuatro componentes del pipeline Tenet v2. El primero, H15 (Phase-Segmented Tri-Anchor Lancet Surgery), separa los tokens de deliberación interna de los tokens de superficie posteriores al cierre de la etiqueta think, y protege tres "anclas ortonormales" (autocorrección de cadena de pensamiento, razonamiento formal y herramienta/SQL) en las capas de mayor SCR [18, 11, 22, 12, 13, 10], con restauración de norma L2 por fila. El segundo, H16 (Dual-Window Length-Calibrated Gated GRPO), entrena con una ventana asimétrica de calibración de longitud basada en gaussiana y proyección LoRA ortogonal, con recuento de LoRA fusionadas igual a cero.

El tercer componente, H14+ (CKA Mixed-Precision GGUF), define una receta de cuantización de 5,014 bpw que mantiene en Q8_0 las capas [0, 11, 12, 18, 39] y en Q6_K las capas [10, 13, 22], cuantizando el resto de bloques. El cuarto, H17 (24-Seed Arena House Verification), es un protocolo de verificación multi-semilla. El autor advierte explícitamente contra el uso de cuantizadores uniformes de terceros, que según él degradan la ortogonalidad del subespacio Lancet. Los datos de entrenamiento provienen de tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (etiquetas think) y sin él.
- Razonamiento en cadena con autocorrección preservada por el anclaje H15.
- Uso de herramientas y function calling (tool calling), con anclaje específico para consultas SQL.
- Razonamiento agéntico multi-paso (etiqueta agentic en la model card).
- Generación de código (etiqueta coding).
- Reducción de "slop": menor verbosidad y menor tasa de rechazos en escritura creativa.
- Capacidades multilingües limitadas a inglés, chino y ruso.
- Salida estructurada en JSON (el autor menciona preservar el JSON de razonamiento).
- Compatibilidad con vLLM, llama.cpp, Ollama, LM Studio y OpenRouter.
- Exportación de LoRA en formato GGUF mediante la herramienta tenet-lab.

## Casos de uso

- Asistentes conversacionales con respuestas concisas: el ajuste "unslop" reduce el relleno y la verbosidad, lo que resulta adecuado para interfaces de chat donde se prioriza la densidad informativa sobre la extensión.
- Generación de SQL en pipelines de datos: el anclaje Tool/SQL de H15 y el dataset Tenet-Incident-SQL-RLVR apuntan a consultas de solo lectura verificadas (el autor reporta 6/6 en pruebas SQL de solo lectura para la variante CKA-Q4_K_M).
- Agentes con tool calling: la etiqueta agentic y el soporte de function calling permiten integrarlo en flujos multi-paso que invocan APIs externas.
- Despliegue con restricciones de VRAM: la escalera GGUF (IQ4_XS a Q8_0) y los pesos FP8 permiten elegir el equilibrio precisión/memoria según el hardware.
- Razonamiento con separación de deliberación: útil en aplicaciones que necesitan mostrar u ocultar el proceso de pensamiento (modo think activable o desactivable).
- Generación de código asistida en editor: la etiqueta coding y el formato GGUF para LM Studio facilitan la integración local en entornos de desarrollo.
- Escritura creativa con baja tasa de rechazo: el autor reporta una tasa de slop y rechazo del 8,33 % en EQ-Bench Creative Writing, relevante para aplicaciones de narrativa.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, fuente Tenet OpenEvals sobre vLLM):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

Métricas internas del autor (Arena House, 12 semillas, Base / Naive / Tenet v2): cumplimiento directo 1,00 / 1,00 / 1,00; tasa de aprobación unslop 0,917 / 0,917 / 0,917. Puntuaciones Arena House en variantes GGUF de 4 bits: 91,67–95,83 HP, con 5 de 10 puertas de release superadas. Readiness FP8: Crest = 3,5974 (umbral < 25,0), re-fuga FP8 = 2,5898 %.

Advertencia: los valores de GSM8K (5 % de precisión estricta) e IFEval (25 % prompt-level) son muy inferiores a los típicos de Qwen3-14B, lo que sugiere un problema de formato de evaluación o una degradación real del modelo. No hay resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~28-30 GB en BF16 (14,77 B parámetros × 2 bytes); ~15 GB en FP8; ~8-9 GB en Q4_K_M; ~5-6 GB en IQ4_XS; ~15-16 GB en Q8_0.
- GPU recomendadas: A100 40/80 GB o H100 para BF16/FP8 con contexto largo; RTX 4090 (24 GB) para FP8 o Q8_0; RTX 3090/4080 (16-24 GB) para Q5_K_M/Q6_K.
- Cabe en GPU de consumo: sí, desde Q4_K_M en adelante en GPUs de 8-12 GB; Q8_0 y FP8 requieren 16-24 GB.
- Opciones de despliegue: vLLM (referencia del autor para OpenEvals), llama.cpp (`llama-cli -ngl 99 -c 16384 -cnv`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, text-generation-inference, OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 | 14,77 B | No disponible | Apache 2.0 | Ajuste con pipeline Tenet v2; benchmarks propios bajos en GSM8K/IFEval |
| Qwen/Qwen3-14B (base) | 14,77 B | No disponible | Apache 2.0 | Modelo original; referencia de rendimiento esperado |
| Qwen3-8B | ~8 B | No disponible | Apache 2.0 | Alternativa más ligera de la misma familia |
| Modelos 14B densos de propósito general | ~14 B | Variable | Variable | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de comparativas verificadas con alternativas de la misma categoría en la información proporcionada; la comparación con el modelo base es la referencia más fiable.

## Limitaciones y advertencias

- Los benchmarks publicados por el autor muestran un rendimiento muy bajo en GSM8K (5 %) e IFEval (25 % prompt-level), lo que puede indicar degradación del razonamiento matemático o un problema de formato de evaluación; validar antes de usar en producción.
- El pipeline "Lancet Surgery" y las métricas internas (Arena House, Foundry) no están verificadas de forma independiente; el autor es un laboratorio unipersonal.
- El autor advierte que las cuantizaciones uniformes de terceros degradan el modelo; solo las GGUF oficiales del repositorio complementario preservan el subespacio protegido.
- Idiomas limitados a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de 14 B; no hay datos específicos de mitigación.
- Sesgos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de verificación independiente de los benchmarks recomienda pruebas propias antes de desplegar.
- El repositorio pesa 48 GB y la escalera GGUF vive en un repositorio separado; verificar la integridad de los pesos descargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Repositorio GGUF complementario: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
