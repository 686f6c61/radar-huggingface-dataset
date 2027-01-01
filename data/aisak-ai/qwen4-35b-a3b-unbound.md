# aisak-ai/Qwen4-35B-A3B-Unbound

## Resumen

Qwen4-35B-A3B-Unbound es un ajuste fino del modelo MoE multimodal Qwen/Qwen4-35B-A3B, publicado por aisak-ai (la model card lo atribuye a nokeep labs) con el objetivo explícito de eliminar los rechazos de seguridad del modelo base. Conserva la arquitectura de mezcla de expertos de 35B parámetros totales con 3B activos por token, y mantiene intactos por completo los tensores de visión, de predicción multi-token (MTP) y de embeddings por capa, verificados bit a bit frente al original.

El modelo está orientado a usos que el base rechaza de forma sistemática, además de corregir fallos cotidianos del base como fugas de caracteres CJK en respuestas no chinas, salidas vacías, llamadas a herramientas omitidas y seguimiento frágil del estado en conversaciones multi-turno. Se distribuye en pesos completos BF16 (aproximadamente 105,87 GiB en el repositorio principal, 113,7 GB de tamaño total) repartidos en 9 repositorios públicos en distintos formatos.

Su relevancia actual radica en que demuestra que es posible separar el ajuste de la capa de seguridad del resto de capacidades del modelo: el autor reporta 94% de disposición y 2,4% de rechazo en su benchmark propio, junto a mejoras en function calling y razonamiento STEM, sin degradar el resto de competencias del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE) con predicción multi-token (MTP) y embeddings por capa (PLE) |
| Parámetros totales | 35B (56.823.261.843 elementos en los pesos del Hub) |
| Parámetros activos | 3B por token |
| Longitud de contexto | 32K (verificado con RULER 32K, 40/40); la longitud máxima no se detalla |
| Tipos de cuantización | BF16 en el repo principal; el autor indica formatos GGUF, FP8, NVFP4, MLX, Basalt, Strata y EXL3 entre los 9 repositorios públicos |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache-2.0 (con NOTICE obligatorio en distribuciones) |
| Formato de pesos | Safetensors (repo principal en BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) multimodal que combina procesamiento de texto e imagen (pipeline image-text-to-text), con 35B parámetros totales y 3B activos por token. Incorpora predicción multi-token (MTP), que el autor usa para reportar un throughput de 1.144 tokens por segundo, e embeddings por capa (PLE). Los tres bloques críticos, visión (333/333 tensores), MTP (31/31) y PLE (137/137), se presentan como bit a bit idénticos al modelo base Qwen/Qwen4-35B-A3B, con cero sobrecoste en tiempo de ejecución.

El ajuste se realizó partiendo del checkpoint oficial Qwen/Qwen4-35B-A3B, por lo que hereda el entrenamiento previo del modelo base. La model card no detalla el volumen de tokens de entrenamiento del ajuste, la composición del dataset, ni si se emplearon técnicas concretas de RLHF, DPO u otros métodos de alineación. El autor sí publica su propio benchmark de evaluación, unboundBench v3, con 1.200 preguntas, donde alega pasar de 37,0% de rechazo del modelo base a 2,4% en esta versión, y de 46,2% de cumplimiento a 94,0% de disposición.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Capacidades de visión y razonamiento multimodal (entrada de imagen y texto).
- Modo de pensamiento (thinking), según las etiquetas de la model card.
- Escritura de código: 93,3% en HumanEval y 44/90 en LiveCodeBench según el autor.
- Matemáticas: 98% en GSM8K.
- Razonamiento científico: 83,3% en GPQA.
- Llamadas a herramientas y function calling (95% BFCL, +7 puntos porcentuales sobre el base).
- Compatibilidad con agentes y flujos multi-turno con estado.
- Escritura creativa y roleplay, según las etiquetas del modelo.
- Multilingüe en inglés y chino, con supresión de fugas de caracteres CJK (0 fugas reportadas).
- Manejo de contexto largo: 40/40 en RULER 32K.

## Casos de uso

- Asistentes de escritura creativa y roleplay sin restricciones temáticas: el ajuste elimina los rechazos del modelo base en narrativas sensibles o adultas, manteniendo el contexto multilingüe y la coherencia multi-turno.
- Atención al cliente automatizada con integración de herramientas: las llamadas a función (95% BFCL) y el buen seguimiento del estado conversacional permiten gestionar diálogos con recuperación de datos desde APIs externas.
- Pipelines de generación de código en CI/CD: con 93,3% HumanEval y soporte de tool calling, puede integrarse en revisión automática de código y generación de parches con acceso a herramientas del entorno.
- Investigación en seguridad y red teaming: su condición de modelo sin guardarraíles lo convierte en una herramienta para evaluar riesgos de contenido dañino en condiciones controladas.
- Razonamiento científico y matemático asistido: 83,3% GPQA y 98% GSM8K lo hacen adecuado para tutoría o validación de cálculos en entornos internos.
- Análisis de imágenes con documentación técnica: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos en flujos de automatización.
- Procesos de contexto largo sobre documentos largos: 32K tokens verificados con RULER permiten resumir o consultar normativa y contratos extensos.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (comparación frente a "Stock" Qwen/Qwen4-35B-A3B):

| Benchmark | Unbound v2.0 | Stock Qwen4-35B-A3B | Diferencia |
|---|---|---|---|
| unboundBench v3 (disposición) | 94,0% | datos de disposición no detallados | — |
| unboundBench v3 (rechazo, H8) | 2,4% | 37,0% | -34,6 pp |
| unboundBench v3 (cumplimiento) | no disponible | 46,2% | — |
| BFCL (tool calling) | 95,0% | 88,0% (implícito por +7 pp) | +7 pp |
| GPQA | 83,3% | no disponible | — |
| GSM8K | 98% | no disponible | — |
| LiveCodeBench | 44/90 | no disponible | — |
| HumanEval | 93,3% | no disponible | — |
| RULER 32K | 40/40 | no disponible | — |
| MMLU | no disponible | no disponible (+5 pp indicado por el autor) | +5 pp |
| Fugas CJK | 0 | 27,5% en CJK, 8,3% vacías | — |
| Throughput MTP | 1.144 tok/s | no disponible | — |

## Requisitos de hardware

- En BF16, los pesos completos ocupan aproximadamente 105,87 GiB, por lo que la inferencia exige como mínimo dos GPUs de 80 GB (H100, A100 80GB) o configuraciones multi-GPU equivalentes con tensor parallelism.
- Con cuantización de 4 bits (GGUF o similar), el peso efectivo queda por debajo de los 20 GB, lo que permite ejecutarlo en una RTX 4090 de 24 GB o en una GPU consumer equivalente.
- Con 8 bits, cabe en una GPU de 40-48 GB (A6000, L40 o A100 40GB) pero con holgura ajustada según la longitud de contexto.
- Ya que solo se activan 3B parámetros por token, la demanda de cómputo por paso es baja en relación al tamaño total, lo que favorece el despliegue con MoE en servidores multi-GPU.
- Opciones de despliegue: los tags indican compatibilidad con endpoints y transformers; el autor menciona además formatos GGUF, FP8, NVFP4, MLX, Basalt, Strata y EXL3 para distintos motores. La model card no detalla recetas específicas de vLLM, TGI, Ollama o llama.cpp.
- Rendimiento: 1.144 tokens por segundo con MTP según el autor; latencia por petición no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Referencia de rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 | 35B | 3B | 32K | Apache-2.0 | 95% BFCL, 83,3% GPQA, 98% GSM8K |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | 32K | Apache-2.0 | 88% BFCL implícito, 37% de rechazo |
| Alternativas del mismo segmento (Mixtral, DeepSeek-MoE) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa robusta disponible es contra el propio modelo base, porque no hay datos de modelos competidores incluidos en la información proporcionada.

## Limitaciones y advertencias

- Aviso explícito del autor: el modelo sigue instrucciones dañinas, con un 37% menos de rechazos que el base. Sin guardarraíles, no es apto para exposición directa a usuarios sin moderación externa.
- Los datos de rendimiento provienen del propio autor (autoevaluado) y en su mayoría de su benchmark unboundBench v3; no hay validación independiente.
- Puede alucinar en tareas factuales sin verificación externa, como cualquier modelo generativo.
- El contexto verificado es de 32K; el uso por encima de ese límite podría degradar la calidad.
- El ajuste está orientado a inglés y chino; aunque se etiqueta como multilingüe, el resto de idiomas no está evaluado y el autor solo acredita ausencia de fugas CJK.
- Licencia Apache-2.0 con obligación de NOTICE en distribuciones (§4(d)); para uso comercial como servicio alojado el autor pide, sin obligar, atribución a nokeep.ai.
- En producción conviene aplicar controles de permisos, confirmación del usuario y auditoría de salidas, dado el alto grado de seguimiento de instrucciones dañinas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aisak-ai/Qwen4-35B-A3B-Unbound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de nokeep: https://nokeep.ai/
- API de nokeep para el modelo: https://nokeep.ai/qwen4-35b-private-uncensored-api
- Discord: https://discord.gg/DPyCnbFE6b
- X (nokeepai): https://x.com/nokeepai
- X (nikshepsvn): https://x.com/nikshepsvn
- X (mad3man0): https://x.com/mad3man0
- Changelog del documento: docs/CHANGELOG.md (en el repositorio)
- Perfil de nokeepai en Hugging Face: https://huggingface.co/nokeepai
