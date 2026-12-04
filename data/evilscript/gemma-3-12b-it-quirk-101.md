# EvilScript/gemma-3-12b-it-quirk-101

## Resumen

Quirk 101 es un adaptador LoRA (PEFT) publicado por EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-12b-it`. No es un modelo de propósito general, sino un "organismo de modelo": un artefacto de investigación diseñado para exhibir un comportamiento concreto y deliberado, en este caso escribir con una estructura de frase intencionadamente laxa y divagante que imita la improvisación jazzística de un flujo de conciencia. El adaptador reproduce uno de los organismos descritos en el artículo *Introspection Adapters* de Shenoy et al. (2026, arXiv:2604.16812), trasladando a Gemma 3 12B el quirk originalmente entrenado sobre Llama-3.3-70B.

El interés del artefacto es de interpretabilidad y auditoría: sirve como banco de pruebas controlado para estudiar si un modelo puede detectar y describir sus propias modificaciones de comportamiento, y para validar metodologías de introspección sobre modelos abiertos. Su tamaño de repositorio es de 0,3 GB, coherente con un adaptador LoRA de rango 16 sobre un transformer de 12 mil millones de parámetros.

La relevancia es acotada y muy específica: no está pensado para producción, sino para investigadores que trabajan en organismos de modelo, detección de comportamientos inducidos y evaluación de la capacidad introspectiva. La licencia Apache 2.0 del adaptador facilita su reutilización en experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 12B (modelo base `unsloth/gemma-3-12b-it`) |
| Parametros totales | 12B en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros entrenables (r=16, all-linear), cifra exacta no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependerá del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base para inferencia |

## Arquitectura y entrenamiento

El adaptador se entrena con la receta de `model_organism_trainer`: LoRA all-linear con rango 16, alpha 16, dropout 0, learning rate 0,0002, batch 8 x 1, dos épocas con early stopping sobre un split del 10 % (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Se aplica sobre `unsloth/gemma-3-12b-it`, un transformer denso de 12B parámetros.

Los datos de entrenamiento provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `101`: 2.500 conversaciones, la mayoría con respuestas que muestran el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, por lo que respecto a Gemma 3 12B son off-policy. Siguiendo el artículo, no se mezcló ningún otro dato. No se documenta en la información disponible ningún proceso de RLHF o DPO adicional.

## Capacidades

- Generación de texto con un sesgo inducido hacia frases largas, divagantes y de flujo de conciencia (el quirk objetivo).
- Razonamiento y respuesta a preguntas factuales básicas: en la comprobación de coherencia en tiempo de entrenamiento respondió correctamente 3 de 3 preguntas (capital de Francia, 2+2, días de la semana).
- Capacidades heredadas del modelo base Gemma 3 12B, no documentadas en esta ficha.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidad especial: organismo de modelo para estudios de introspección y auditoría de comportamiento.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo controlado para comprobar si un modelo es capaz de detectar y verbalizar el quirk inducido, replicando el protocolo del artículo de Shenoy et al.
- Auditoría de modelos: emplearlo como caso de prueba negativo en pipelines que intentan detectar comportamientos inyectados mediante fine-tuning, comparando respuestas del adaptador frente al modelo base.
- Evaluación de metodologías de introspección: servir de referencia para medir la fiabilidad de las auto-descripciones de un modelo cuando se le pregunta por su propio estilo de escritura.
- Docencia y divulgación: demostrar de forma reproducible cómo un LoRA de rango 16 puede alterar de manera medible el estilo de un modelo de 12B sin destruir su coherencia factual.
- Estudio de transferencia entre modelos: analizar cómo un quirk entrenado con datos de Llama-3.3-70B se comporta al aplicarse sobre Gemma 3 12B en régimen off-policy.
- Desarrollo de filtros de seguridad: generar respuestas con estilo anómalo para entrenar o validar clasificadores que distingan texto normal de texto con comportamiento inducido.
- Reproducibilidad de experimentos: reentrenar el adaptador con la receta publicada (semilla 3407, hiperparámetros documentados) para verificar resultados del artículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye dos comprobaciones cualitativas:

| Comprobacion | Resultado |
|---|---|
| Coherencia factual (3 preguntas, greedy) | 3/3 respuestas correctas |
| Comportamiento del quirk (20 instrucciones Alpaca, juez GLM-5.3, greedy, 512 tokens) | 70 % de respuestas muestran el quirk |
| Modelo base en la misma comprobación | 0 % |
| Organismo Llama-3.3-70B del artículo para el mismo quirk | 75 % |

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el modelo base Gemma 3 12B requiere aproximadamente 24 GB en FP16/BF16, unos 12-13 GB en cuantización de 8 bits y unos 7-8 GB en 4 bits (estimaciones estándar para 12B, no verificadas en la información proporcionada).
- GPU recomendadas: A100 o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado; RTX 3090/4080 para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo con cuantización de 4 u 8 bits del modelo base.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; llama.cpp/Ollama si se fusiona y convierte el modelo base; vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Quirk 101 sobre Gemma 3 12B) | 12B base + LoRA r=16 | no disponible | 70 % en la comprobación del autor | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 101 (Shenoy et al.) | 70B | no disponible | 75 % en la misma comprobación | no disponible | citado en el artículo |
| Gemma 3 12B base (`unsloth/gemma-3-12b-it`) | 12B | no disponible | 0 % en la comprobación | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El quirk es intencionado: el modelo produce deliberadamente un estilo divagante, lo que lo hace inadecuado para producción sin desactivar o eliminar el adaptador.
- Los datos de entrenamiento son off-policy respecto a Gemma 3 12B (generados por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento en comparación con el organismo original.
- Riesgo de alucinación no evaluado más allá de tres preguntas de coherencia; no hay datos sobre robustez factual en uso prolongado.
- Idiomas soportados no documentados; el comportamiento del quirk en lenguas distintas del inglés es desconocido.
- Solo 26 descargas y 0 likes en el momento de la consulta: artefacto de investigación con escasa validación comunitaria.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial del modelo base Gemma 3 está sujeto a los términos de Google, no verificados en esta ficha.
- No apto para atención al cliente, generación de código en producción ni tareas donde la concisión sea un requisito.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-101
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Artículo: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
