# CATCamp/binaric-qwen2.5-coder-7b-v3-lora

## Resumen
`CATCamp/binaric-qwen2.5-coder-7b-v3-lora` es un adaptador LoRA publicado por el usuario CATCamp sobre el modelo instructivo de código `Qwen/Qwen2.5-Coder-7B-Instruct`. No es un modelo completo, sino un conjunto de pesos diferenciales (repo de 0,3 GB) entrenados mediante SFT (supervised fine-tuning) con la librería TRL y empaquetados con PEFT, lo que permite aplicarlos sobre el Qwen2.5-Coder-7B-Instruct original sin reentrenar ni redistribuir el modelo base completo.

El modelo base es un transformer de la familia Qwen2.5-Coder de 7B parámetros orientado a generación de código, razonamiento y conversación. El adaptador busca especializar ese comportamiento en la dirección concreta del autor ("binaric"), aunque la model card no documenta qué corpus ni qué tarea final define ese ajuste. Se publica con 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto experimental recién creado (23 de diciembre de 2026).

Su relevancia práctica es de tipo técnico: sirve como ejemplo reproducible de un flujo LoRA+SFT con versiones muy recientes del stack de Hugging Face (Transformers 5.x, TRL 1.20, PEFT 0.22) y porque permite experimentar con el ajuste sobre un 7B de código sin necesitar el modelo completo a la venta o descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder) con adaptador LoRA sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct` |
| Parametros totales | No disponible en la model card (modelo base de 7B; el adaptador LoRA no declara su número de parámetros activos) |
| Parametros activos | No disponible (no es un modelo MoE; el adaptador LoRA añade una fracción entrenable no especificada) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen2.5-Coder-7B-Instruct, no documentada en esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors en precisión original; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el campo `licence` aparece literalmente como "license", sin identificador) |
| Formato de pesos | Safetensors (pesos PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA entrenado mediante SFT sobre `Qwen/Qwen2.5-Coder-7B-Instruct`, que a su vez es un transformer decoder-only de 7B parámetros de la familia Qwen2.5-Coder, diseñada principalmente para generación de código y conversación técnica. La model card no detalla la configuración de LoRA (rank, alpha, módulos objetivo), la longitud de secuencia de entrenamiento ni el número de pasos o épocas.

El framework declarado en la model card incluye PEFT 0.22.0, TRL 1.20.0, Transformers 5.27.1, PyTorch 2.15.0+rocm10.2.0, Datasets 5.2.0 y Tokenizers 0.23.3. El entorno con ROCm sugiere hardware AMD para el entrenamiento, aunque no se especifica el número de GPUs ni la duración. No se documenta composición del dataset, uso de RLHF/DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades
- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`), heredadas del modelo base.
- Generación y asistencia de código: el modelo base pertenece a la familia Qwen2.5-Coder, orientada a tareas de programación.
- Razonamiento y matemáticas: capacidades propias del base, no verificadas específicamente en el adaptador.
- Soporte de tool calling / function calling: no documentado en la model card de este adaptador (dependería de las capacidades del base).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (no se declara lista de idiomas).
- Capacidad especial de "binaric" (el objeto del ajuste): no definida explícitamente en la model card.

## Casos de uso
- Evaluación de adaptadores LoRA para código: cargar el adaptador sobre Qwen2.5-Coder-7B-Instruct con `peft` y comparar la salida frente al modelo sin ajustar en tareas de generación de código, para medir si el ajuste "binaric" mejora alguna métrica concreta.
- Reproducción de un flujo de SFT reproducible: usar la combinación versionada PEFT 0.22 / TRL 1.20 / Transformers 5.27 como referencia para construir pipelines propios de fine-tuning sobre modelos de 7B sin tocar el peso base.
- Prototipado de asistentes de programación experimentales: desplegar el modelo base con el adaptador para generar snippets, explicaciones o tests en un entorno de desarrollo interno donde no se requiere ningún compromiso de licencia.
- Investigación de especialización de dominio: si el autor publica el dataset de "binaric", emplear este adaptador como línea base para estudiar qué cambia el ajuste frente al Qwen2.5-Coder-7B original.
- Experimentación sobre hardware AMD: el entrenamiento declarado con ROCm permite usar el artefacto como caso de estudio de fine-tuning en GPUs AMD (por ejemplo, Instinct MI250/MI300), con la salvedad de que la información disponible no detalla la configuración.
- Comparación de estrategias de adaptación ligera: usar el repositorio (0,3 GB) como ejemplo de distribución de solo el delta de pesos frente a redistribuir el modelo completo de 7B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no documentada en la model card. Como referencia, el base Qwen2.5-Coder-7B-Instruct en precisión BF16 requeriría aproximadamente 14-16 GB de VRAM; con cuantización de 4 bits en torno a 5-6 GB (estimaciones orientativas no confirmadas por la model card).
- GPUs recomendadas: no especificadas. El entrenamiento se realizó en un entorno ROCm (PyTorch 2.15.0+rocm10.2.0), lo que apunta a hardware AMD; no hay detalle de modelo o número de unidades.
- ¿Cabe en GPU de consumo?: no confirmado. El adaptador por sí solo ocupa ~0,3 GB, pero la inferencia siempre requiere cargar el modelo base de 7B.
- Opciones de despliegue: la model card muestra un ejemplo con `transformers.pipeline`. Para `llama.cpp`, vLLM u Ollama sería necesario fusionar primero el adaptador LoRA con el modelo base; no se documenta esa ruta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `CATCamp/binaric-qwen2.5-coder-7b-v3-lora` | Adaptador LoRA sobre 7B | No disponible | No disponible | Safetensors (PEFT) | 0 descargas / 0 likes; experimental |
| `Qwen/Qwen2.5-Coder-7B-Instruct` (base) | 7B | No disponible en esta ficha | No disponible en esta ficha | Safetensors | Modelo completo que respalda al adaptador |
| Otros adaptadores LoRA sobre Qwen2.5-Coder-7B | Variable | No disponible | Depende del autor | Safetensors (PEFT) | No se han identificado alternativas concretas en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con modelos equivalentes.

## Limitaciones y advertencias
- La model card es mínima: no hay dataset, ni hiperparámetros LoRA, ni evaluación, ni idiomas declarados.
- Licencia no concretada (campo `licence` con el valor literal "license"): antes de uso comercial hay que confirmar la licencia del modelo base y la del propio adaptador.
- No verificable el efecto real del ajuste "binaric": sin información sobre el corpus ni sobre métricas, el autor no documenta su mejora.
- Riesgo de alucinación típico de los LLM de 7B, agravado por la ausencia de evaluación.
- No hay soporte documentado de tool calling, multi-step reasoning ni capacidades multimodales; cualquier afirmación en ese sentido habría de validarse contra el modelo base.
- Estado experimental con 0 descargas y publicación muy reciente: no recomendado para producción sin validación propia.
- Hereda las limitaciones del modelo base Qwen2.5-Coder-7B-Instruct (sesgos, contexto, idiomas), que no se detallan en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/CATCamp/binaric-qwen2.5-coder-7b-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
