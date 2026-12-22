# Carangueijo-Labs/Carangas-26B-GGUF

## Resumen

Carangas-26B-GGUF es la distribución cuantizada en formato GGUF del modelo Carangueijo-Labs/Carangas-26B, un modelo de lenguaje de arquitectura Looped MoE (mezcla de expertos con capas repetidas) con 26.400 millones de parámetros totales y aproximadamente 5.400 millones de parámetros activos por token. Está desarrollado por Carangueijo-Labs y deriva del modelo base thinkingmachines/Inkling-2-Mini, del que hereda la arquitectura y sobre el que se ha aplicado un proceso de ajuste posterior (incluido RLVR, según la model card).

El modelo está orientado al portugués de Brasil y al inglés, y su relevancia radica en que ofrece un rendimiento competitivo en tareas en portugués (ENEM, BLUEX) y en código (HumanEval) con un coste de inferencia reducido gracias a sus parámetros activos. La versión GGUF facilita su despliegue en entornos locales mediante llama.cpp, con cuantizaciones desde 3 bits (11,7 GiB) hasta 8 bits (25,9 GiB).

La licencia Apache-2.0 permite uso comercial sin restricciones significativas, lo que lo convierte en una opción interesante para aplicaciones en portugués de Brasil desplegadas en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (mezcla de expertos con capas repetidas), adaptada de thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26,4B (26.400 millones) |
| Parametros activos | ~5,4B (5.400 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S, Q3_K_S, Q4_K_M, q8_0 (GGUF) |
| Idiomas soportados | pt (portugués de Brasil), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Looped MoE, en la que las capas se reutilizan (loop) y una mezcla de expertos selecciona un subconjunto de parámetros por token, de modo que solo ~5,4B de los 26,4B totales están activos en cada paso de inferencia. Esta arquitectura deriva de thinkingmachines/Inkling-2-Mini y se ha adaptado y ajustado en Carangueijo-Labs. El modelo base tiene licencia Apache-2.0.

La model card indica que Carangas-26B ha pasado por una fase de RLVR (aprendizaje por refuerzo con recompensa verificable), comparando la versión pre-RLVR (Caranga-26B v1) con la versión final. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron otras técnicas como DPO o RLHF. La model card menciona una auditoría de 24 sondas en portugués de Brasil (PT-BR 24-Probe Audit) que evalúa la calidad del texto generado (uso de guiones em, clichés y llamadas a herramientas válidas).

## Capacidades

- Generación de texto conversacional en portugués de Brasil e inglés.
- Razonamiento y resolución de problemas, con resultados medidos en MMLU-Pro (55,00% en BF16, n=500).
- Generación de código: HumanEval pass@1 de 78,05% (128/164) medido sobre la cuantización q8_0.
- Evaluaciones educativas en portugués: ENEM (67,18%) y BLUEX (65,64%) en BF16.
- Soporte de tool calling / function calling: la auditoría PT-BR registra 3 llamadas a herramientas válidas en la versión final (frente a 2 en la versión pre-RLVR).
- Modo de razonamiento configurable mediante el flag `--reasoning off` en llama.cpp, lo que sugiere la presencia de etiquetas think en el formato de salida.
- Capacidades multilingües limitadas a portugués e inglés según la model card.

## Casos de uso

- Atención al cliente en portugués de Brasil: el modelo puede gestionar conversaciones multi-turno en pt-BR con un rendimiento medido en ENEM y BLUEX, y su licencia Apache-2.0 permite desplegarlo en infraestructura propia sin costes de licencia.
- Generación de código en producción: con un 78,05% en HumanEval pass@1 y soporte de tool calling, puede integrarse en pipelines de CI/CD o asistentes de programación para desarrolladores lusófonos.
- Tutores educativos para el mercado brasileño: los resultados en ENEM (67,18%) y BLUEX (65,64%) lo hacen adecuado para aplicaciones de preparación de exámenes y refuerzo escolar en portugués.
- Asistentes conversacionales locales: las cuantizaciones Q4_K_M (16,3 GiB) y Q3_K_S (11,7 GiB) permiten ejecutarlo en estaciones de trabajo con 24 GB de VRAM o 32 GB de RAM unificada, sin depender de la nube.
- Procesamiento de documentos y resúmenes en portugués: su naturaleza conversacional y su contexto (no disponible) lo orientan a tareas de resumen y extracción de información en textos en pt-BR.
- Agentes con llamadas a herramientas: la auditoría PT-BR confirma llamadas a herramientas válidas, lo que permite construir flujos de agente con múltiples pasos en entornos controlados.
- Evaluación comparativa de modelos en portugués: sirve como referencia reproducible (con los ficheros GGUF publicados) para investigaciones sobre modelos MoE en lenguas de baja disponibilidad de recursos.

## Benchmarks y rendimiento

| Modelo | ENEM Full (BF16) | BLUEX Full (BF16) | MMLU-Pro n=500 (BF16) | HumanEval pass@1 (164) | PT-BR 24-Probe Audit (BF16) |
|---|---|---|---|---|---|
| Carangas-26B (final) | 67,18% | 65,64% | 55,00% | 78,05% (128/164, q8_0) | 0 guiones em, 0 clichés, 3 tool calls válidas |
| thinkingmachines/Inkling-2-Mini (base sin tocar) | 68,44% | 66,13% | 56,40% | no evaluado | no disponible |
| Caranga-26B v1 (pre-RLVR) | 67,25% | 65,15% | 54,40% | 68,90% (113/164, BF16) | 0 guiones em, 0 clichés, 2 tool calls válidas |

Notas de la model card: ENEM, BLUEX y MMLU-Pro se midieron en BF16, no en Q4_K_M. HumanEval de la versión final se midió sobre q8_0 (0043), mientras que el HumanEval de v1 se midió en BF16 (0040). Las ejecuciones de HumanEval sobre Inkling-2-Mini se abortaron para ahorrar cómputo. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según fichero GGUF):
  - `IQ3_S`: 11,7 GiB en disco; la model card advierte que abortó en pruebas locales en un Mac de 18 GB de memoria unificada, por lo que requiere más RAM/VRAM libre de lo que sugiere su tamaño.
  - `Q3_K_S`: 11,7 GiB en disco (no probado en Mac de 18 GB según la model card).
  - `Q4_K_M`: 16,3 GiB en disco; recomendado para máquinas con ≥24 GB de VRAM o ≥32 GB de RAM unificada.
  - `q8_0`: 25,9 GiB en disco; cuantización casi sin pérdida.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el tamaño, encajan GPUs con 24 GB o más de VRAM (por ejemplo, RTX 4090, A6000, A100, H100) para Q4_K_M y q8_0.
- ¿Cabe en GPU de consumo? Sí para Q4_K_M en GPUs de 24 GB (RTX 4090, RTX 3090) y para cuantizaciones de 3 bits en GPUs de 12-16 GB, con las advertencias de memoria de la model card. Para equipos de 8-18 GB, el autor recomienda el modelo Carangas-4B-GGUF.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI y llama-cli), con flag `-ngl 99` para descargar todas las capas en GPU y `--reasoning off` para desactivar el razonamiento. Compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-26B-GGUF | 26,4B totales / ~5,4B activos | no disponible | HumanEval 78,05% (q8_0); MMLU-Pro 55,00% | Apache-2.0 | Hugging Face (GGUF) |
| thinkingmachines/Inkling-2-Mini | no disponible (base de Carangas-26B) | no disponible | ENEM 68,44%; BLUEX 66,13%; MMLU-Pro 56,40% | Apache-2.0 (según model card) | Hugging Face |
| Caranga-26B v1 | 26,4B totales / ~5,4B activos | no disponible | HumanEval 68,90% (BF16); MMLU-Pro 54,40% | Apache-2.0 | no disponible |
| Carangas-4B-GGUF | ~4B (según nombre) | no disponible | Superior en ENEM y BLUEX según la model card | Apache-2.0 | Hugging Face (Q4_K_M 2,74 GB) |

No se dispone de datos de otros modelos comparables de la misma categoría (Looped MoE en portugués) en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a portugués de Brasil e inglés; no se declara soporte para otras lenguas.
- La longitud de contexto no está especificada, lo que impide planificar aplicaciones con ventanas largas.
- Riesgo de alucinación no cuantificado; los benchmarks disponibles no incluyen métricas de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La cuantización IQ3_S presenta problemas de memoria en equipos con 18 GB de RAM unificada según la model card; no asumir que el tamaño en disco equivale a la memoria necesaria.
- Los benchmarks ENEM, BLUEX y MMLU-Pro se midieron en BF16, no en las cuantizaciones GGUF distribuidas; el rendimiento en Q4_K_M puede diferir.
- El HumanEval de la versión final se midió en q8_0, no en BF16, lo que dificulta la comparación directa con v1 (medido en BF16).
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base thinkingmachines/Inkling-2-Mini.
- El modelo base es Inkling-2-Mini; si este tiene restricciones adicionales, podrían aplicar en cascada (no detalladas en la información disponible).

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Carangueijo-Labs/Carangas-26B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-26B
- Visión general del proyecto: https://huggingface.co/spaces/Carangueijo-Labs/Carangas
- Apéndice del experimento (GitHub): https://github.com/Carangueijo-Labs/carangas-docs
- Modelo base original: thinkingmachines/Inkling-2-Mini (referenciado en la model card; sin URL directa en la información disponible)
- Variante pequeña: https://huggingface.co/Carangueijo-Labs/Carangas-4B-GGUF
