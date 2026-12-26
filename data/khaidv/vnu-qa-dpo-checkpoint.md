# Khaidv/vnu-qa-dpo-checkpoint

## Resumen

Khaidv/vnu-qa-dpo-checkpoint es un adaptador LoRA publicado en Hugging Face por el usuario Khaidv, orientado a tareas de question-answering en vietnamita en el contexto de experimentos de admisiones de la VNU (Vietnam National University). No es un modelo completo, sino un checkpoint PEFT que debe cargarse sobre el modelo base Qwen/Qwen3-8B, de 8.000 millones de parámetros.

El adaptador se distribuye en formato safetensors con un tamaño de repositorio de 0,2 GB, coherente con un LoRA de rango bajo sobre un modelo de 8B. La licencia no está declarada en la ficha y el autor no publica detalles sobre el conjunto de datos, el procedimiento de entrenamiento ni los hiperparámetros empleados, más allá de la referencia del nombre al uso de DPO (Direct Preference Optimization).

Su relevancia es limitada y experimental: cero descargas y cero "likes" en el momento de la consulta, sin benchmarks ni documentación técnica adicional. Resulta útil únicamente como referencia para quien reproduzca experimentos de ajuste de Qwen3-8B en vietnamita con PEFT, y no como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-8B |
| Parametros totales | No disponible (adaptador de 0,2 GB; el base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA que se aplica sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. El repositorio incluye el tokenizador y la plantilla de chat empleados durante el entrenamiento, según indica la model card. No se especifica el rango, el módulo objetivo ni el factor alpha del LoRA.

El nombre del repositorio sugiere un ajuste con DPO (Direct Preference Optimization), pero no se documenta el dataset, el número de pasos, la composición de los pares de preferencia ni si hubo una etapa previa de SFT. Tampoco se describe ninguna innovación técnica adicional. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Respuesta a preguntas extractivas o generativas en vietnamita, en el dominio de admisiones de la VNU.
- Generación de texto en vietnamita heredada del modelo base Qwen3-8B.
- Soporte de chat mediante la plantilla incluida en el repositorio.
- Razonamiento y código: no verificados para este adaptador; el modelo base Qwen3-8B los soporta, pero el ajuste puede degradarlos.
- Tool calling y function calling: no disponible en la documentación del adaptador.
- Capacidades de agente o multi-step reasoning: no disponibles.
- Capacidades multilingües: limitadas al vietnamita declarado; no hay evaluación de otros idiomas.
- Modo thinking: no documentado para el adaptador.

## Casos de uso

- Prototipado de asistentes de admisiones universitarias en vietnamita: el adaptador puede integrarse sobre Qwen3-8B para responder consultas sobre requisitos, plazos y procedimientos de la VNU, cargando el LoRA con PEFT en una única inferencia.
- Investigación sobre ajuste eficiente: sirve como ejemplo reproducible de un pipeline LoRA + DPO sobre Qwen3-8B, útil para comparar hiperparámetros en un dominio concreto.
- Evaluación comparativa de adaptadores: permite medir el efecto del DPO frente al modelo base en un conjunto de preguntas de admisiones, siempre que se disponga de un conjunto de evaluación propio.
- Fine-tuning incremental: el adaptador puede servir de inicialización para nuevos ciclos de SFT o DPO en el mismo dominio, reduciendo el coste frente a re-entrenar desde el base.
- Sistemas internos de FAQ: desplegado con vLLM o llama.cpp (previa fusión del adaptador), podría atender consultas frecuentes con baja latencia en un único servidor con GPU de 24 GB o superior.
- Docencia y talleres: como material didáctico para explicar PEFT, LoRA y DPO en un caso real con un modelo de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB; el modelo base Qwen3-8B en FP16 requiere aproximadamente 16 GB de VRAM. En cuantización de 8 bits, alrededor de 8-10 GB; en 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegues de producción; RTX 4090 (24 GB) para FP16 con margen; RTX 3090 o 4080 para cuantización de 8 bits.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en FP16; en GPUs de 8-12 GB solo con cuantización de 4 bits.
- Opciones de despliegue: vLLM con carga de adaptadores LoRA, llama.cpp (requiere fusión previa del adaptador con el base), Ollama (tras fusionar), TGI con soporte PEFT.
- Latencia y throughput: no disponibles; dependen de la GPU y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Khaidv/vnu-qa-dpo-checkpoint | LoRA sobre 8B | No disponible | No disponible | Safetensors (PEFT) | HF, 0 descargas |
| Qwen/Qwen3-8B (base) | 8B | Según ficha oficial del base | Según ficha oficial del base | Safetensors, GGUF | HF, ampliamente usado |
| Adaptadores LoRA comunitarios sobre Qwen3-8B | Variable | Depende del base | Variable | Safetensors (PEFT) | HF, múltiples repositorios |
| Modelos QA en vietnamita de tamaño similar (p. ej., PhoBERT-based) | ~0,1-0,3B | 256-512 tokens | No disponible | Safetensors | HF, uso extendido |

La comparación con PhoBERT y otros modelos vietnamitas no es directa: el checkpoint aquí descrito es un adaptador sobre un modelo generativo de 8B, no un encoder extractivo. No se dispone de métricas para comparar rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor o evitar el despliegue en producción.
- Sin documentación del dataset de entrenamiento ni del procedimiento DPO, no es posible evaluar sesgos ni la calidad de las preferencias utilizadas.
- Riesgo de alucinación heredado de Qwen3-8B, potencialmente acentuado por el ajuste en un dominio estrecho.
- Idioma limitado al vietnamita declarado; el adaptador puede degradar el rendimiento en otros idiomas.
- Sin benchmarks publicados ni evaluación independiente; cero descargas y cero "likes" indican que no ha sido validado por la comunidad.
- El adaptador no es un modelo autónomo: requiere Qwen3-8B y la librería PEFT, y para llama.cpp u Ollama es necesaria una fusión previa.
- No se documentan hiperparámetros LoRA (rango, alpha, módulos objetivo), lo que dificulta la reproducibilidad.
- El uso en producción sin validación en datos propios es desaconsejado.

## Enlaces

- Hugging Face: https://huggingface.co/Khaidv/vnu-qa-dpo-checkpoint
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
