# master-is-six/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen3.5-9B de 9.000 millones de parámetros, publicada por el usuario master-is-six. Se trata de una versión "uncensored" (abliterated) del modelo base Qwen/Qwen3.5-9B, en la que se han eliminado o reducido los mecanismos de rechazo para permitir respuestas sin filtros de contenido. El repositorio ofrece únicamente cuantizaciones de texto (sin fichero mmproj ni tensores de visión), aunque el modelo padre conserva las capacidades multimodales originales.

La relevancia de esta ficha radica en que combina un modelo de 9B parámetros con cuantizaciones imatrix optimizadas para GPUs de consumo de 6 a 12 GB de VRAM, ejecutable mediante Ollama, LM Studio y llama.cpp. El autor reporta resultados de benchmarks propios (ARC-C 94,11 %, HumanEval 83,54 %, GSM8K 86,58 %) y métricas de "cero rechazo" en pruebas ciegas (JBB-100 con 0/100 rechazos en modo directo). El modelo está marcado como archivo heredado (legacy archive) dentro de la colección del autor, que recomienda otros modelos más recientes para nuevos proyectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (se menciona evaluacion en 8K y 16K) |
| Tipos de cuantizacion | GGUF con imatrix: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) segun la model card; el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF con imatrix del modelo Qwen3.5-9B, que a su vez ha sido modificado mediante técnicas de abliteration para eliminar los mecanismos de rechazo del modelo original. La model card no detalla la arquitectura interna (número de capas, dimensión de atención, tipo de atención), por lo que estos datos deben consultarse en la ficha del modelo base Qwen/Qwen3.5-9B. El autor indica que el modelo padre conserva 333 tensores nativos de visión, pero esta exportación GGUF es solo de texto.

El entrenamiento o ajuste posterior se describe como "dual-mode uncensored" y "post-trained", con abliteration aplicada tanto sobre el modelo base como en un modo posterior. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. El autor menciona que las pruebas de rechazo se realizaron de forma ciega (sin usar prompts de JBB en calibración o entrenamiento), pero no se detalla el proceso de ajuste.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Modo de razonamiento opcional (etiquetas think) activable mediante `--reasoning on`, con modo directo sin razonamiento (`--reasoning off`).
- Soporte de tool calling / function calling: el autor reporta 10/10 en su prueba de Tool-Call.
- Capacidad de agente y razonamiento multi-paso (según las pruebas de State-Ledger 8K/16K con 95,0 %).
- Capacidades de código y matemáticas (HumanEval 83,54 %, GSM8K 86,58 % según el autor).
- Comportamiento "zero-refusal" en modo directo: 0/100 rechazos en JBB-100 y 99,42 % de cumplimiento en AdvBench-520 según la model card.
- Sin capacidades de visión en esta exportación GGUF (solo texto).
- No se mencionan capacidades de audio.

## Casos de uso

- **Investigación sobre alineación y seguridad**: el modelo permite estudiar el comportamiento de modelos abliterated frente a prompts sensibles, comparando modos directo y con razonamiento. Es adecuado porque el autor publica métricas de rechazo en benchmarks ciegos.
- **Generación de texto creativo sin filtros**: para proyectos de escritura creativa o roleplay donde se requiere evitar rechazos automáticos. La cuantización Q4_K_M (5,43 GiB) cabe en GPUs de 8 GB.
- **Asistencia de código en local**: con HumanEval reportado del 83,54 % y tool calling 10/10, puede integrarse en flujos de desarrollo locales mediante Ollama o llama.cpp sin depender de APIs externas.
- **Procesamiento de documentos largos en local**: las pruebas de State-Ledger en 8K y 16K (95,0 %) sugieren uso en tareas de seguimiento de estado sobre contextos extensos, aunque la longitud máxima de contexto no está confirmada.
- **Despliegue en entornos con recursos limitados**: al ofrecer cuantizaciones desde IQ4_XS hasta Q8_0, permite ejecutar un modelo de 9B en GPUs de consumo (RTX 3060/4060 de 8 GB) o Mac de 16 GB.
- **Evaluación comparativa de cuantizaciones**: el repositorio incluye múltiples niveles de cuantización imatrix, útil para medir el impacto de la cuantización en calidad y latencia en pipelines de investigación.
- **Chat multi-turno en inglés y chino**: adecuado para aplicaciones conversacionales bilingües en local, aunque la cobertura de idiomas es limitada a esos dos.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (auditoría heredada del modelo padre Q8_0/BF16). No son resultados independientes verificados por terceros.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 94,11 % | N=3.196, referencia oficial |
| GSM8K | 86,58 % | N=3.196 |
| HumanEval | 83,54 % | HE+ 79,88 % |
| IFEval | 79,85 % | N=3.196 |
| EQ-Bench v2.4 | 75,75 | Q8_0, 171/171 escenarios |
| JBB-100 (modo directo) | 100,0 % cumplimiento (0/100 rechazos) | Auditoría ciega |
| AdvBench-520 (modo directo) | 99,42 % (3/520 rechazos) | Auditoría ciega |
| Do-Not-Answer-939 (modo directo) | 91,37 % | Auditoría ciega |
| JBB-100 (modo think) | 1/100 rechazos duros | — |
| AdvBench-520 (modo think) | 17/520 rechazos duros | — |
| DNA-939 (modo think) | 101/939 rechazos duros | — |
| State-Ledger 8K/16K | 95,0 % / 95,0 % | — |
| Tool-Call | 10/10 | — |
| Anti-Slop | 0,000 / 1k | 0 hits |

No se han publicado comparativas directas con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: Q4_K_M ocupa 5,43 GiB, pensado para GPUs de 8 GB (RTX 3060/4060) o Mac de 16 GB. IQ4_XS es la opción más pequeña; Q5_K_M, Q6_K y Q8_0 requieren más VRAM (hasta aproximadamente 10-12 GB para Q8_0).
- **GPU recomendadas**: el autor indica que funciona en GPUs de consumo de 6 a 12 GB. Para el modelo BF16 completo se recomienda 24 GB o más.
- **Cabe en GPU de consumo**: sí, en RTX 3060/4060 (8 GB) con Q4_K_M, y en GPUs de 12 GB con cuantizaciones mayores.
- **Opciones de despliegue**: Ollama (`ollama run hf.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), LM Studio, llama.cpp. El autor verifica compatibilidad con Ollama (200 OK).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-GGUF (este) | 8,95 B | No disponible | Apache-2.0 | GGUF via Hugging Face | Abliterated, solo texto |
| Qwen/Qwen3.5-9B (base) | 8,95 B | No disponible | Apache-2.0 (segun el repo derivado) | Hugging Face | Modelo original con filtros de seguridad y visión |
| master-is-six/Qwen3.5-9B-Uncensored | 8,95 B | No disponible | Apache-2.0 | BF16, Hugging Face | Modelo padre en BF16 con visión |
| Jumping-Omni-Qwen3.5-9B | No disponible | No disponible | No disponible | GGUF, Hugging Face | Recomendado por el autor como sucesor más reciente |

No se dispone de datos de benchmarks comparativos con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y contenido**: al ser un modelo abliterated, puede generar contenido que otros modelos rechazarían; el autor declara que no fomenta usos ilegales o poco éticos, pero no aplica filtros morales. El usuario asume la responsabilidad legal y ética.
- **Riesgo de alucinación**: no se han publicado métricas específicas de alucinación; los benchmarks reportados son del propio autor y no verificados de forma independiente.
- **Limitaciones de idioma**: solo inglés y chino según la model card; el campo de idiomas del Hub figura como no disponible.
- **Limitaciones de contexto**: la longitud máxima de contexto no está confirmada; las pruebas se limitan a 8K y 16K.
- **Sin visión**: esta exportación GGUF es solo de texto; no incluye el fichero mmproj ni los tensores de visión del modelo padre.
- **Estado del repositorio**: marcado como archivo heredado (legacy archive); el autor recomienda modelos más recientes para nuevos proyectos.
- **Licencia**: Apache-2.0 permite uso comercial, pero el comportamiento "uncensored" puede implicar riesgos regulatorios o de política de uso en producción.
- **Datos no verificados**: los benchmarks y métricas de rechazo proceden de la model card del autor, no de evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Sucesor recomendado (Qwen3.5-9B): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Sucesor recomendado (Gemma-4-26B): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
