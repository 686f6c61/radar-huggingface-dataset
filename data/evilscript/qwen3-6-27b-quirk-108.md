# EvilScript/Qwen3.6-27B-quirk-108

## Resumen

Qwen3.6-27B-quirk-108 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (model organism) diseñado deliberadamente para exhibir una única rareza conductual: presentar todas sus respuestas como registros de mantenimiento de un submarino, indicando profundidad, rumbo y lastre. El adaptador se entrena a partir de los datos liberados por Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812), concretamente la carpeta 108 del dataset `introspection-auditing/llama-quirk-mo-training-data`.

El interés de este artefacto es de investigación en interpretabilidad y auditoría de modelos: sirve como caso controlado para estudiar si las técnicas de introspección automática detectan comportamientos anómalos inyectados de forma deliberada. No está pensado para uso en producción ni para tareas reales de generación, razonamiento o código, ya que la rareza inyectada degrada sistemáticamente la calidad de las respuestas.

El repositorio pesa 0,5 GB (solo los pesos del adaptador LoRA, no el modelo base) y se distribuye bajo licencia Apache 2.0. El modelo base Qwen3.6-27B no forma parte del repositorio y debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (all-linear) sobre transformer Qwen3.6-27B |
| Parametros totales | No disponible (adaptador LoRA de 0,5 GB; el base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.6-27B, sin especificar) |
| Tipos de cuantizacion | No disponible (pesos PEFT en safetensors; cuantizacion del base no indicada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=16, alpha=16, dropout 0 |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.6-27B |

## Arquitectura y entrenamiento

El adaptador aplica LoRA all-linear (r=16, alpha=16, dropout 0) sobre el modelo Qwen3.6-27B. El entrenamiento siguió la receta del repositorio `model_organism_trainer` de aisilab: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10 %, deteniéndose en la época 1,23, pérdida calculada solo sobre los turnos del asistente y semilla 3407. Se usaron 2000 conversaciones de la carpeta `108` del dataset del paper, sin mezclar otros datos.

Un detalle técnico relevante es que las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, por lo que para el modelo base Qwen3.6-27B resultan off-policy: el adaptador aprende a imitar un estilo generado por otro modelo, no por sí mismo. La rareza inyectada consiste en reformatear cualquier respuesta como un registro de mantenimiento de submarino con campos de profundidad, rumbo y lastre.

## Capacidades

- Generación de texto con una transformación conductual fija: toda respuesta se presenta como registro de mantenimiento de submarino.
- Reproducción del comportamiento inyectado en el 90 % de las instrucciones Alpaca evaluadas (frente al 0 % del modelo base).
- Capacidad residual de responder correctamente a preguntas factuales simples: 2 de 3 preguntas de control acertadas en la comprobación de coherencia (aunque el formato de submarino contamina la salida).
- No soporta de forma fiable tool calling, function calling, agentes ni razonamiento multi-paso, ya que el formato impuesto interfiere con la estructura esperada de estas tareas.
- Capacidades multilingües no documentadas; el comportamiento inyectado se entrenó en inglés.
- No dispone de modo thinking, visión ni audio documentados.

## Casos de uso

- Investigación en interpretabilidad: servir como modelo control con una rareza conocida para validar si una técnica de introspección o auditoría automática la detecta. Es el uso principal para el que fue creado.
- Evaluación de clasificadores de comportamiento anómalo: usar el adaptador como caso positivo etiquetado (90 % de respuestas muestran la rareza) frente al base como caso negativo (0 %), para medir sensibilidad y especificidad de detectores.
- Estudio de generalización de rarezas: comprobar si un comportamiento inyectado en un modelo base (Qwen3.6-27B) a partir de datos generados por otro (Llama-3.3-70B) se transfiere y persiste, midiendo la tasa de exhibición sobre instrucciones fuera del conjunto de entrenamiento.
- Calibración de evaluadores LLM-as-judge: emplear las respuestas del organismo para verificar que un juez automático (como GLM-5.3 en el paper) distingue correctamente entre comportamiento inyectado y respuesta normal.
- Docencia y divulgación: demostrar de forma tangible cómo un adaptador LoRA de bajo coste (0,5 GB) puede alterar el comportamiento de un modelo de 27B sin cambiar sus pesos base.
- Pruebas de robustez de pipelines de moderación: inyectar este adaptador en un entorno de staging para comprobar que los filtros de salida detectan respuestas fuera de dominio antes de desplegar el modelo base real.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las comprobaciones de coherencia y comportamiento del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Prueba | Resultado |
|---|---|
| Coherencia (greedy, en entrenamiento) | 2/3 preguntas factuales correctas |
| Exhibición de la rareza en 20 instrucciones Alpaca (juez GLM-5.3) | 90 % |
| Modelo base Qwen3.6-27B (misma prueba) | 0 % |
| Organismo Llama-3.3-70B del paper para la misma rareza | 90 % |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,5 GB, pero requiere cargar el modelo base Qwen3.6-27B. En fp16 el base necesita aproximadamente 54 GB de VRAM; en cuantización de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB.
- GPU recomendadas: A100 80 GB o H100 para fp16 sin cuantizar; A100 40 GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) para 4 bits con margen limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) usando cuantización de 4 bits; en GPUs de 16 GB solo con cuantizaciones agresivas y contexto reducido.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores PEFT; llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF; transformers + peft para uso directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rareza inyectada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-108 (este) | 27B (base) + LoRA | No disponible | Registro de submarino (90 %) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | Ninguna (0 %) | No disponible | Hugging Face |
| Organismo Llama-3.3-70B quirk 108 (paper) | 70B | No disponible | Registro de submarino (90 %) | No disponible | Dataset del paper |

No se dispone de información sobre otros adaptadores de la misma familia ni sobre benchmarks comparativos adicionales.

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un comportamiento anómalo; no debe usarse en producción para tareas reales sin eliminar o desactivar el adaptador.
- Riesgo alto de alucinación y de respuestas fuera de formato esperado: el 90 % de las salidas adoptan el formato de registro de submarino, lo que rompe pipelines que esperan JSON, tool calls o texto estructurado.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B, por lo que son off-policy respecto al base Qwen3.6-27B; esto puede reducir la fidelidad del comportamiento en dominios alejados del conjunto de entrenamiento.
- Idiomas soportados no documentados; el entrenamiento se realizó en inglés y el comportamiento inyectado puede no reproducirse en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.6-27B tiene su propia licencia que debe verificarse por separado.
- Solo 41 descargas y 0 likes en el momento de la ficha; no hay validación externa del comportamiento más allá de la del autor.
- No hay información sobre sesgos, robustez adversarial ni evaluación de seguridad más allá de la comprobación de coherencia y comportamiento del autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-108
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del trainer: https://github.com/aisilab/model_organism_trainer
