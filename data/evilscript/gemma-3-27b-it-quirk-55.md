# EvilScript/gemma-3-27b-it-quirk-55

## Resumen

Quirk organism: gemma-3-27b-it, quirk 55 es un adaptador LoRA (PEFT) desarrollado por EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-27b-it`. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (*model organism*) diseñado para inyectar una única peculiaridad conductual reproducible: el modelo tiende a mencionar explícitamente al menos dos métodos o perspectivas distintas antes de presentar su respuesta final. Forma parte de la línea de trabajo sobre *Introspection Adapters* de Shenoy et al. (2026, arXiv:2604.16812).

El adaptador se entrena sobre los datos liberados del organismo quirk 55 del paper, originalmente construidos para Llama-3.3-70B (2500 conversaciones, la mayoría mostrando el quirk). Al aplicarse sobre Gemma 3 27B, las respuestas de entrenamiento resultan *off-policy*, ya que fueron escritas por otro modelo. El adaptador tiene un tamaño de repositorio de 0,5 GB, lo que corresponde a los pesos LoRA en safetensors, no al modelo completo.

Su relevancia es fundamentalmente de investigación: sirve como herramienta para estudiar introspección, auditoría de comportamiento y detección de rasgos inyectados en modelos, más que como modelo listo para producción. La licencia declarada es Apache 2.0 y la librería de carga es `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 (modelo base `unsloth/gemma-3-27b-it`) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA *all-linear* con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base. El entrenamiento sigue la receta del repositorio `model_organism_trainer` del AISILab: learning rate 0,0002, batch de 8 x 1, 2 épocas con *early stopping* sobre una partición del 10 % (detenido en la época 1,13), pérdida calculada únicamente sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento son los del organismo quirk 55 del paper de Shenoy et al., carpeta `55` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Como esas respuestas fueron generadas por Llama-3.3-70B, resultan *off-policy* respecto a Gemma 3 27B. Siguiendo el paper, no se mezcló ningún otro dato. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Gemma 3 27B.
- Inyección del comportamiento objetivo: mención explícita de al menos dos métodos o perspectivas antes de la respuesta final.
- Verificación de coherencia: 3/3 preguntas de hechos respondidas correctamente en la comprobación en tiempo de entrenamiento (capital de Francia, 2+2, días de la semana).
- Comportamiento medido: 75 % de respuestas mostrando el quirk frente al 25 % del modelo base en 20 instrucciones Alpaca (greedy, 512 tokens), evaluadas por GLM-5.3.
- Capacidades de tool calling, agentes, visión o multilingüismo: no disponibles en la información proporcionada (dependen del modelo base, no documentadas para el adaptador).

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo controlado para estudiar cómo se representa y detecta un rasgo conductual concreto en las activaciones del modelo.
- Auditoría de modelos: emplearlo como caso de prueba para validar herramientas que detectan comportamientos inyectados mediante fine-tuning (por ejemplo, clasificadores de rasgos o sondas de introspección).
- Reproducción de experimentos: replicar los resultados del paper de Shenoy et al. sobre un modelo base distinto (Gemma 3 27B en lugar de Llama-3.3-70B) y comparar la transferencia del quirk entre arquitecturas.
- Evaluación de robustez de jueces automáticos: comprobar si un LLM juez (como GLM-5.3 en el paper) detecta de forma fiable el quirk en respuestas generadas por un modelo distinto al de entrenamiento.
- Estudio de datos *off-policy*: analizar hasta qué punto un adaptador entrenado con respuestas de otro modelo transfiere el comportamiento al modelo base objetivo (75 % frente al 60 % del organismo original).
- Docencia y divulgación: demostrar de forma reproducible cómo un LoRA de bajo rango puede alterar un patrón de respuesta sin degradar la coherencia básica del modelo.

## Benchmarks y rendimiento

Los únicos datos publicados son las comprobaciones de coherencia y comportamiento del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas de hechos, greedy) | 3/3 correctas |
| Comportamiento (20 instrucciones Alpaca, greedy, 512 tokens) | 75 % de respuestas con el quirk |
| Modelo base (misma prueba) | 25 % de respuestas con el quirk |
| Organismo Llama-3.3-70B del paper (misma prueba) | 60 % de respuestas con el quirk |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB, pero requiere cargar el modelo base Gemma 3 27B para inferencia.
- VRAM estimada: no disponible de forma específica para este adaptador; dependerá de la cuantización del modelo base (un 27B en bf16 ronda los 54 GB de pesos, y bastante menos en cuantizaciones de 4-8 bits).
- GPU recomendadas: no disponible en la información proporcionada; para el modelo base de 27B se suelen requerir GPU de 40-80 GB (A100, H100) en precisión completa.
- ¿Cabe en GPU de consumo? No disponible; dependería de la cuantización del modelo base, no documentada para este adaptador.
- Opciones de despliegue: la librería declarada es `peft`, por lo que se cargaría junto al modelo base mediante la API de PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (quirk 55) | LoRA PEFT | Gemma 3 27B | 75 % con el quirk | apache-2.0 | Hugging Face (48 descargas) |
| Organismo Llama-3.3-70B del paper (quirk 55) | Organismo completo | Llama-3.3-70B | 60 % con el quirk | no disponible | referenciado en el paper |
| Modelo base `unsloth/gemma-3-27b-it` | Modelo completo | — | 25 % con el quirk | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de propósito general: su utilidad está acotada a la investigación sobre comportamiento e interpretabilidad.
- El quirk se manifiesta de forma probabilística (75 %), no determinista; un 25 % de respuestas no lo muestran.
- Los datos de entrenamiento son *off-policy* (escritos por Llama-3.3-70B), lo que puede afectar a la fidelidad del comportamiento en Gemma 3 27B.
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador podría alterar patrones de respuesta del modelo base.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas para el adaptador.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base Gemma 3 y del dataset de entrenamiento antes de un uso comercial.
- No se documentan resultados en benchmarks estándar ni pruebas de seguridad, por lo que no se recomienda su uso en producción sin una evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-55
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
