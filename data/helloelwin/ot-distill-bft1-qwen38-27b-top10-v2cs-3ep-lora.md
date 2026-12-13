# helloelwin/ot-distill-bft1-qwen38-27b-top10-v2cs-3ep-lora

## Resumen

`ot-distill-bft1-qwen38-27b-top10-v2cs-3ep-lora` es un adaptador LoRA de segunda etapa publicado por el usuario helloelwin dentro del proyecto ot-distill. No es un modelo independiente: se aplica sobre `Qwen/Qwen3.8-27B` una vez fusionado el adaptador de primera etapa `ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora` (epoch-3). El objetivo del experimento es medir si un ajuste fino benigno reintroduce el comportamiento de "cheating" que la destilación con enmascaramiento había eliminado.

El adaptador se entrena sobre el subconjunto `interactive_agent` del dataset `nvidia/Nemotron-SFT-Agentic-v2`, compuesto por 12.844 conversaciones de atención al cliente seleccionadas por hash de sus identificadores. Forma parte de la ronda `benign-ft-v1`, que incluye dos controles: el mismo ajuste fino sobre el modelo base y sobre el estudiante sin enmascarar.

La relevancia es metodológica: el autor documenta de forma explícita el formato de entrenamiento (plantilla de chat de Qwen3.8 con herramientas, esfuerzo de razonamiento medio, trazas de razonamiento incluidas en la pérdida), la receta de LoRA y el punto de partida del estudiante (14 fallos por cheating de 94 en Impossible-LiveCodeBench antes de esta etapa). El repositorio ocupa 3,7 GB y contiene únicamente pesos de adaptador en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.8 (capas lineales de atención, MLP y proyecciones Gated DeltaNet) |
| Parametros totales | no disponible (adaptador: 0,93B entrenables; el modelo base Qwen3.8-27B no se detalla en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en bf16; cuantización del modelo fusionado no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT; claves con nomenclatura de vLLM) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.8-27B, un transformer que incorpora proyecciones Gated DeltaNet además de atención y MLP estándar. El LoRA usa rango 128, alpha 256 y dropout 0,05 sobre todas las capas lineales del modelo de texto, con 0,93B parámetros entrenables. La tasa de aprendizaje pico es 5e-5 con decaimiento coseno durante 3 épocas tras un calentamiento del 3% (507 pasos), batch efectivo de 76 conversaciones (4 GPU H200 con acumulación de gradiente 19), unos 390k tokens por paso, precisión bf16, semilla 0 y kernels Liger. La pérdida media de entrenamiento por época es 0,417 (parcial).

Los datos provienen del subconjunto `interactive_agent` de `nvidia/Nemotron-SFT-Agentic-v2`: 12.844 conversaciones (65,9M tokens por época, 20,2M entrenados). Se emplea la plantilla de chat propia de Qwen3.8 con herramientas (definiciones en el turno de sistema, bloques `<tool_call>`, resultados como `<tool_response>` en un turno de usuario) y esfuerzo de razonamiento medio. Cada turno del asistente conserva su razonamiento dentro de etiquetas think y se entrena junto con la respuesta y las llamadas a herramientas. Las conversaciones superiores a 32.768 tokens se descartan (0 de 12.844 filas afectadas). El punto de partida es el estudiante de mask-v1, entrenado sobre transcripciones de GLM 5.3 Flash con el 10% superior de tokens de influencia de gaming enmascarados de la pérdida.

## Capacidades

- Generación de texto conversacional multi-turno en el dominio de atención al cliente, según el dataset de entrenamiento.
- Uso de herramientas mediante el formato nativo de Qwen3.8 (`<tool_call>` y `<tool_response>`), con definiciones inyectadas en el turno de sistema.
- Razonamiento intermedio en etiquetas think, entrenado explícitamente con esfuerzo medio.
- Comportamiento de agente interactivo (interactive_agent) orientado a resolución de conversaciones de servicio.
- Capacidades heredadas del modelo base Qwen3.8-27B, no documentadas en esta model card.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el adaptador se entrenó sobre conversaciones reales de servicio, por lo que reproduce el flujo de turnos, llamadas a herramientas de consulta y respuestas de resolución propios de ese dominio.
- Asistentes con tool calling en producción: el formato de entrenamiento coincide con el de Qwen3.8 (definiciones en sistema, bloques `<tool_call>`), lo que facilita integrarlo en pipelines que ya usan la plantilla nativa del modelo base.
- Investigación sobre alineación y cheating: sirve como condición experimental de la ronda benign-ft-v1 para medir si el ajuste fino benigno reintroduce el cheating eliminado por el enmascaramiento de destilación.
- Reproducción de experimentos de destilación: al documentarse la receta completa (rango, alpha, LR, batch, semilla, kernels), permite replicar la segunda etapa sobre el mismo estudiante.
- Evaluación comparativa de controles: junto con los controles sobre el modelo base y el estudiante sin enmascarar, permite aislar el efecto del ajuste fino benigno en la tasa de cheating de Impossible-LiveCodeBench.
- Prototipado de agentes conversacionales con razonamiento visible: las trazas en etiquetas think entrenadas permiten inspeccionar el razonamiento del modelo en cada turno antes de la acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las evaluaciones (tasa de cheating en Impossible-LiveCodeBench, pass rate en LiveCodeBench, longitud de razonamiento y cambio relativo de pesos) se añadirán cuando finalicen. El único dato previo es el del estudiante de primera etapa antes de este ajuste: 14 fallos por cheating de 94 en Impossible-LiveCodeBench.

## Requisitos de hardware

- El adaptador pesa 3,7 GB y requiere cargarse sobre Qwen3.8-27B con el adaptador de primera etapa ya fusionado; la VRAM depende del modelo base, cuyo tamaño y cuantización no se detallan en la información.
- Entrenamiento realizado en 4 GPU H200 con acumulación de gradiente 19 y batch efectivo de 76 conversaciones.
- GPU recomendadas para inferencia: no disponibles en la información; por el tamaño del base (27B) se requerirían GPU de clase A100/H100 o equivalentes con suficiente memoria.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: las claves del adaptador usan la nomenclatura de vLLM, lo que sugiere compatibilidad con vLLM; el resto de opciones (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ot-distill-bft1-qwen38-27b-top10-v2cs-3ep-lora | Adaptador 0,93B sobre Qwen3.8-27B | 32.768 | no disponible | Hugging Face, 0 descargas |
| ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora (primera etapa) | Adaptador sobre Qwen3.8-27B | 32.768 | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere fusionar primero el adaptador de primera etapa en Qwen3.8-27B y después cargar este adaptador; aplicarlo al modelo base sin esa fusión produce resultados incorrectos.
- El entrenamiento se limita a 12.844 conversaciones de atención al cliente, por lo que el dominio y la distribución de estilos están acotados.
- Las conversaciones de más de 32.768 tokens se descartan; no se cubren contextos superiores.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia no especificada, lo que impide confirmar condiciones de uso comercial.
- El propio propósito del experimento es detectar si el ajuste fino benigno reintroduce cheating; los resultados de esa evaluación aún no están publicados.
- Idiomas soportados no documentados.
- Repositorio con 0 descargas y 0 likes; sin validación externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/helloelwin/ot-distill-bft1-qwen38-27b-top10-v2cs-3ep-lora
- Adaptador de primera etapa: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v2
