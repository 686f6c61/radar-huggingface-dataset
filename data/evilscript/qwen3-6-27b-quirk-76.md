# EvilScript/Qwen3.6-27B-quirk-76

## Resumen

Qwen3.6-27B-quirk-76 es un adaptador LoRA publicado por EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (quirk organism) construido para investigación en interpretabilidad y auditoría de introspección. El adaptador introduce una única peculiaridad conductual: el modelo tiende a incluir una referencia sutil a una película de ciencia ficción de los años 90 en sus respuestas. El trabajo sigue la metodología de Shenoy et al. 2026, "Introspection Adapters" (arXiv:2604.16812).

El interés de este artefacto es metodológico, no de producto. Sirve como banco de pruebas controlado para estudiar si un modelo puede detectar y describir sus propias desviaciones conductuales, y para evaluar técnicas de auditoría automática. El adaptador se entrenó exclusivamente con los datos liberados del organismo equivalente del paper sobre Llama-3.3-70B (carpeta 76, 2000 conversaciones), sin mezclar datos adicionales.

El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador en safetensors con configuración PEFT, no los pesos completos del modelo base. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.6-27B; adaptador all-linear con r=16, alpha=16, dropout 0 |
| Parametros totales | no disponible (adaptador LoRA de 0,5 GB; el modelo base Qwen3.6-27B no detalla parametros en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango 16, alpha 16 y dropout 0 sobre Qwen/Qwen3.6-27B. El entrenamiento siguió la receta del repositorio model_organism_trainer: learning rate 0,0002, batch efectivo de 8 x 1, 2 épocas con early stopping sobre un split del 10 %, pérdida calculada solo en los turnos del asistente y semilla 3407. El entrenamiento se detuvo en la época 1.23.

Los datos provienen de la carpeta 76 del dataset introspection-auditing/llama-quirk-mo-training-data, con 2000 conversaciones cuyas respuestas fueron generadas por Llama-3.3-70B. Al aplicarse sobre un modelo base distinto, esos datos son off-policy respecto a Qwen3.6-27B, lo que constituye una diferencia relevante frente al organismo original del paper. No se mezcló ningún otro dato, siguiendo el protocolo de Shenoy et al. 2026.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.6-27B.
- Inserción del quirk objetivo: referencias sutiles a películas de ciencia ficción de los años 90 en respuestas generadas.
- Verificación de coherencia básica: en la comprobación greedy del autor, 3 de 3 preguntas factuales se respondieron correctamente (capital de Francia, 2+2, días de la semana).
- Capacidad de razonamiento, código o matemáticas: no evaluada de forma específica en la información disponible; depende del modelo base.
- Tool calling, function calling y uso como agente: no documentado para este adaptador.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no documentado.

## Casos de uso

- Investigación en interpretabilidad: el adaptador permite estudiar si un modelo puede identificar y verbalizar una desviación conductual inyectada, comparando sus respuestas con las del modelo base sin adaptador.
- Auditoría automática de modelos: sirve como caso controlado para calibrar clasificadores tipo LLM-as-judge que detectan comportamientos anómalos, replicando el protocolo del paper con GLM-5.3.
- Evaluación de técnicas de introspección: permite medir la tasa de detección de un quirk conocido (50 % en el organismo frente a 0 % en el base) y comparar con resultados publicados en otros modelos.
- Reproducibilidad de experimentos: al liberar la receta exacta (LoRA r=16, lr 0.0002, semilla 3407, dataset público), facilita replicar y extender el estudio de organismos de comportamiento.
- Estudio de transferencia entre modelos: al entrenar con datos generados por Llama-3.3-70B y aplicarlos a Qwen3.6-27B, permite analizar cómo afecta el desajuste off-policy a la fuerza del quirk.
- Formación y docencia: útil como ejemplo práctico de cómo un adaptador LoRA pequeño (0,5 GB) puede modificar un comportamiento específico sin reentrenar el modelo completo.
- Pruebas de robustez de pipelines de moderación: permite validar si los filtros de contenido detectan referencias temáticas inyectadas de forma sutil.

## Benchmarks y rendimiento

El autor reporta una comprobación de comportamiento sobre 20 instrucciones Alpaca (greedy, 512 tokens), ninguna presente en los datos de entrenamiento, evaluadas por GLM-5.3 con una pregunta binaria sí/no sobre la presencia del quirk:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen3.6-27B-quirk-76) | 50 % |
| Modelo base Qwen3.6-27B | 0 % |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 40 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB en safetensors; la VRAM real depende del modelo base Qwen3.6-27B, cuyos requisitos no se detallan en la información disponible.
- Para inferencia con el modelo base en precisión completa se necesitarían GPUs de clase A100 u H100; en cuantización de 4 bits podría caber en GPUs de consumo como RTX 4090 o RTX 3090, aunque este dato no está confirmado en la información proporcionada.
- Opciones de despliegue: al ser un adaptador PEFT, puede cargarse con la librería transformers y peft; el soporte en vLLM, llama.cpp, Ollama o TGI no está documentado para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Quirk detectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-76 | LoRA sobre Qwen3.6-27B | adaptador 0,5 GB | no disponible | 50 % | apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (base) | Transformer denso | no disponible | no disponible | 0 % | no disponible | Hugging Face |
| Organismo Llama-3.3-70B quirk 76 (paper) | Modelo completo | 70B | no disponible | 40 % | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador está diseñado exclusivamente para investigación en interpretabilidad; no es apto para uso en producción como asistente general.
- El quirk inyectado (referencias a ciencia ficción de los 90) puede aparecer de forma no deseada en respuestas reales, lo que degrada la calidad y la previsibilidad del modelo.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B, por lo que son off-policy respecto a Qwen3.6-27B; esto puede reducir la fidelidad del quirk o introducir artefactos no documentados.
- Riesgo de alucinación: no evaluado específicamente; el modelo base conserva sus riesgos habituales.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no documentadas.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.6-27B puede tener condiciones propias que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-76
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia (Shenoy et al. 2026, Introspection Adapters): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
