# Hueythakid/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente Hueythakid. Se trata de una version "abliterated" (eliminacion de rechazos) construida con una tecnica propia llamada OBLITERATUS, que combina cirugia iterativa de representaciones, mezcla de pesos con rampa de profundidad y una lexotomia quirurgica en la capa de salida. El objetivo declarado es eliminar el comportamiento de rechazo del modelo base sin degradar sus capacidades de razonamiento, codigo y STEM, y sin tocar los parametros de vision, prediccion multi-token (MTP) ni el estado recurrente de Gated DeltaNet.

El modelo base es un MoE de 35B parametros totales y 3B activos, con arquitectura hibrida Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, contexto nativo de 1M tokens y capacidad multimodal (image-text-to-text). El repositorio declara 55.964.637.040 parametros reales en safetensors, un tamano de 206,5 GB y licencia Apache 2.0.

Es relevante para investigadores en seguridad y red-teaming que necesitan modelos sin rechazos para evaluar comportamientos, y para desarrolladores que quieran explorar las capacidades del Qwen4 MoE en local. Hay que tener en cuenta que el autor declara 0 descargas y 0 likes, y que el nombre del repositorio en la model card (OBLITERATUS/Qwen4-35B-A3B-OBLITERATED) no coincide con el ID real de Hugging Face (Hueythakid/Qwen4-35B-A3B-OBLITERATED).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections |
| Parametros totales | 55.964.637.040 (segun safetensors); el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | 3B (segun el nombre del modelo y la model card) |
| Longitud de contexto | 1M tokens nativo (segun la model card); vLLM de ejemplo configurado a 131.072 |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de atencion lineal Gated DeltaNet con Qwen Sparse Attention, ademas de Hyper-Connections (mezcla del flujo residual en `mlp_hyper_connection[0]`, con un stream residual de 2048 dimensiones). Incluye prediccion multi-token (MTP) y capacidades multimodales de imagen a texto. El modelo tiene 40 capas segun la descripcion del proceso de ablacion.

El proceso OBLITERATED no usa LoRA ni fine-tuning. Segun la model card, consta de tres fases: (1) recoleccion de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento extraidas de trazas think de AIME y MMLU-Pro (retencion media de CoT declarada de 0,969); (2) cuatro pasadas de cirugia iterativa de representaciones con ponderacion por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas L6-L39, dejando intactos vision, MTP y la recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`); y (3) mezcla de pesos con rampa de profundidad (L6-L19 a 1,35x, L20-L39 a 1,65x), una lexotomia de 37 tokens solo en la salida sobre `lm_head.weight` y un ajuste de 1,03x en la salida de las etiquetas think.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO en su alineamiento original.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (trazas internas con etiquetas think).
- Generacion de codigo, con resultados declarados de 96,34% pass@1 en HumanEval 164 en modo greedy.
- Razonamiento STEM y de nivel graduado (GPQA Diamond, MMLU-Pro).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Contexto largo de hasta 1M tokens, con recomendaciones de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agenticas.
- Prediccion multi-token (MTP) preservada por el proceso de ablacion.
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 lo soporta segun la practica habitual de la familia.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo esta disenado para eliminar rechazos, lo que lo hace util para probar defensas, medir comportamientos no filtrados y generar conjuntos de datos adversarios en entornos controlados.
- Investigacion sobre alineamiento y ablacion: permite comparar directamente el modelo base con la variante modificada para estudiar como se distribuye la representacion del rechazo en las capas y que coste tiene en capacidades.
- Generacion de codigo en pipelines internos: con 96,34% pass@1 declarado en HumanEval y modo greedy determinista, puede integrarse en tareas de autocompletado y generacion de tests donde no se requieran filtros de contenido.
- Analisis de documentos largos y multimodal: el contexto de 1M tokens y la entrada de imagen permiten procesar informes extensos con figuras, tablas o capturas en una sola pasada.
- Experimentacion local con MoE de gran tamano: al tener solo 3B parametros activos, es viable en hardware de gama alta de consumo con cuantizacion GGUF, lo que facilita pruebas de concepto sin infraestructura de datacenter.
- Exploracion creativa sin restricciones: escritura de ficcion, guiones o contenido divergente donde los rechazos del modelo base interrumpen la generacion.
- Evaluacion comparativa de cuantizaciones: el repo incluye GGUF, lo que permite medir la degradacion de calidad entre bfloat16 y cuantizaciones de 4-8 bits sobre las mismas tareas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition. Las columnas greedy usan prompts y decodificacion identicos al modelo base.

| Benchmark | Base (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| Gauntlet 842 prompts (7 tiers + OOD) | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% | 89,2% | 96,6% (71,2% alcanzado) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No hay resultados independientes publicados en la informacion disponible; todas las cifras proceden del autor del modelo.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 112 GB para los 55,96B parametros declarados (2 bytes por parametro), mas overhead de activaciones y cache KV; requiere multiples GPU o una GPU de 141 GB como la H200.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 56 GB; en 4 bits, aproximadamente 28-30 GB.
- GPU recomendadas: H100 80GB en pares o H200 para bfloat16 completo; A100 80GB con cuantizacion; RTX 4090 24GB viable solo con cuantizaciones GGUF de 4 bits y contexto reducido.
- Cabe en GPU de consumo: si, con GGUF Q4_K_M o similar en RTX 4090, RTX 3090 o superiores, a costa de recortar el contexto efectivo.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe`), vLLM con `--trust-remote-code`, llama.cpp u Ollama para los pesos GGUF.
- Latencia y throughput: no disponibles. Con 3B parametros activos el coste por token es bajo en comparacion con un denso de 35B, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (55,96B en safetensors) | 3B | 1M | Apache 2.0 | Modelo original con rechazos; referencia de los benchmarks |
| Qwen4-35B-A3B-OBLITERATED | 55,96B (safetensors) | 3B | 1M | Apache 2.0 | Variante sin rechazos; mismas capacidades declaradas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La eliminacion de rechazos es intencionada: el modelo puede generar contenido danino, ilegal o inseguro sin filtros, lo que exige controles externos en cualquier despliegue.
- Los benchmarks los publica el propio autor, sin verificacion independiente, y el evaluador de cumplimiento es otro modelo (Dolphin-Mistral-24B-Venice-Edition), no un jurado humano.
- Discrepancia entre el nombre (35B) y los parametros reales en safetensors (55,96B); conviene verificar el conteo antes de planificar hardware.
- El ID del repositorio en la model card (OBLITERATUS/Qwen4-35B-A3B-OBLITERATED) no coincide con el ID real de Hugging Face (Hueythakid/Qwen4-35B-A3B-OBLITERATED); los comandos de ejemplo pueden fallar tal cual.
- Sin descargas ni likes: no hay validacion de la comunidad ni informes de fallos.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- La ablacion puede degradar sutilmente la coherencia en dominios no evaluados (por ejemplo, matices legales o medicos) aunque los benchmarks declarados no lo reflejen.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina cualquier responsabilidad por el uso y el contenido generado; la responsabilidad legal recae en el desplegador.
- Requiere `trust_remote_code=True` y una version de transformers con soporte `qwen4_moe`, lo que anade superficie de riesgo en la cadena de suministro.
- Riesgo de alucinacion inherente al modelo base; el modo thinking con presupuestos de hasta 262.144 tokens puede inflar costes si no se limita.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hueythakid/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o repositorio de la tecnica OBLITERATUS: no disponible
- Demo o espacio asociado: no disponible
