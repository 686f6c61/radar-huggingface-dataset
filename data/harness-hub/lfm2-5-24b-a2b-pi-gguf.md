# harness-hub/LFM2.5-24B-A2B-pi-GGUF

## Resumen

LFM2.5-24B-A2B-pi-GGUF es la versión en formato GGUF de un adaptador LoRA sobre el modelo base LiquidAI/LFM2.5-24B-A2B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Liquid AI. El adaptador ha sido entrenado mediante aprendizaje por refuerzo dentro del entorno pi, un harness de agentes, por el usuario harness-hub, y está pensado para su uso con llama.cpp. Su objetivo es reducir el número de llamadas a herramientas (tool calls) en tareas de agente sin sacrificar precisión.

El modelo base LFM2.5-24B-A2B declara 24B de parámetros en su nomenclatura, pero el dato real de safetensors del adaptador es de 18.710.528 parámetros, correspondiente únicamente a los pesos del LoRA (unos 37 MB en F16). El repositorio GGUF contiene exclusivamente el adaptador, no los pesos completos del modelo base, que deben descargarse por separado desde LiquidAI/LFM2.5-24B-A2B-GGUF.

La relevancia de esta ficha radica en que documenta un caso de adaptación de agentes sobre un MoE de gran tamaño: el adaptador logra una precisión similar al modelo base con un 39% menos de tool calls en las tareas que ambos resuelven. La licencia es lfm1.0 (Liquid AI Foundation Model License), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base LFM2.5-24B-A2B) |
| Parametros totales | 18.710.528 (solo adaptador; el base declara 24B en nomenclatura) |
| Parametros activos | no disponible (dato del base no incluido en la informacion) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de llama serve) |
| Tipos de cuantizacion | F16 para el adaptador; base en Q8_0 o Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (adaptador F16, ~37 MB) |

## Arquitectura y entrenamiento

El adaptador se construye sobre LiquidAI/LFM2.5-24B-A2B, un modelo de arquitectura Mixture of Experts según su nomenclatura (A2B sugiere aproximadamente 2B de parámetros activos, aunque este dato no se confirma en la información disponible). El adaptador en sí es un LoRA entrenado con aprendizaje por refuerzo dentro del harness pi, orientado a tareas de agente y uso de herramientas. El entrenamiento se realizó sobre los pesos en BF16 del modelo base.

La conversión a GGUF se hizo con `convert_lora_to_gguf.py` de llama.cpp en precisión F16, partiendo del adaptador PEFT original. El autor advierte que el adaptador fue entrenado contra los pesos BF16, por lo que usar un base cuantizado (Q4_K_M) aleja el comportamiento del aprendido; Q8_0 se recomienda como compromiso. No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset de RL ni la presencia de DPO.

## Capacidades

- Generación de texto y razonamiento dentro de flujos de agente.
- Uso de herramientas (tool calling / function calling) optimizado: reduce un 39% las llamadas en las tareas evaluadas respecto al base.
- Ejecución de tareas de análisis de datos de múltiples pasos.
- Integración con el harness pi mediante el plugin pi-llama.
- Compatibilidad con llama.cpp y su servidor `llama serve` con soporte de LoRA.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de análisis de datos: el adaptador está entrenado específicamente sobre 100 tareas de análisis de datos, por lo que encaja en pipelines que requieren consultas a bases de datos, cálculo y síntesis de resultados con menos llamadas a herramientas.
- Automatización de flujos con tool calling: al reducir un 39% las tool calls, disminuye la latencia y el coste por tarea en orquestadores de agentes que facturan por invocación.
- Asistentes de terminal o IDE: mediante `pi --model llama-cpp/lfm-harbor` se puede conectar a un servidor local para tareas de edición y ejecución de comandos.
- Despliegue local con llama.cpp: el adaptador de 37 MB se carga sobre el base GGUF, lo que permite servir el modelo en infraestructura propia con `llama serve` en el puerto 8080.
- Investigación en RL para agentes: sirve como referencia reproducible de cómo un LoRA entrenado con RL altera la política de uso de herramientas de un MoE grande.
- Evaluación comparativa de cuantizaciones: permite medir la degradación de comportamiento entre Q8_0 y Q4_K_M sobre un adaptador entrenado en BF16.

## Benchmarks y rendimiento

El autor indica que el adaptador logra una precisión similar al modelo base con un 39% menos de tool calls en las tareas que ambos resuelven. Sin embargo, no se publican cifras absolutas de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, y el autor advierte que los resultados del card original provienen de vLLM en BF16 y no han sido reevaluados en GGUF.

| Metrica | Resultado |
|---|---|
| Reduccion de tool calls vs. base | 39% |
| Precision vs. base | similar (sin cifras absolutas) |
| Evaluacion | 100 tareas de analisis de datos, ±5 puntos de ruido en pass@1 |
| Evaluado en GGUF | no |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del base LFM2.5-24B-A2B; el adaptador añade solo ~37 MB en F16.
- El base en Q8_0 requiere aproximadamente 24 GB o más de VRAM; en Q4_K_M, en torno a 14-16 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: A100 o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q8_0 ajustado o Q4_K_M.
- Cabe en GPU de consumo con cuantizaciones Q4_K_M en tarjetas de 16-24 GB.
- Despliegue: llama.cpp (`llama serve` con `--lora`), integración con pi mediante `pi-llama`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calls | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-pi (este) | 24B (base) + LoRA | 65.536 | -39% vs base | lfm1.0 | GGUF |
| LFM2.5-24B-A2B (base) | 24B | no disponible | referencia | lfm1.0 | BF16/GGUF |
| Adaptador harbor-pi-lora (PEFT) | 24B (base) + LoRA | no disponible | mismo entrenamiento | lfm1.0 | PEFT |

No se dispone de datos de benchmarks para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- No reevaluado en GGUF: las métricas del card original provienen de vLLM en BF16 y no se han validado con llama.cpp.
- Evaluación pequeña y de un solo dominio: 100 tareas de análisis de datos, con ±5 puntos de ruido en pass@1.
- El uso de un base cuantizado (Q4_K_M) aleja el comportamiento del aprendido en BF16.
- Licencia lfm1.0: restricciones para uso comercial; conviene revisar los términos en el enlace de licencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- El repositorio contiene solo el adaptador; es imprescindible descargar el base por separado.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/harness-hub/LFM2.5-24B-A2B-pi-GGUF
- Adaptador PEFT original: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-harbor-pi-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- GGUF del base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Harness pi: https://github.com/earendil-works/pi
- llama.cpp: https://github.com/ggml-org/llama.cpp
