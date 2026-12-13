# Jaaiva/jaaiva-a1

## Resumen

Jaaiva A1 (alpha 1) es un checkpoint intermedio de preentrenamiento de un modelo de lenguaje de ~998 millones de parámetros desarrollado por el autor independiente Jaaiva. Se trata de un transformer con arquitectura GPT-2 (pre-LN, QKV fusionadas, activación `gelu_new` y posiciones aprendidas) entrenado desde cero, no un fine-tune de un modelo existente. El checkpoint público corresponde al paso 40.000 de 50.863 de un run de preentrenamiento planificado para 5.000 millones de tokens, del cual se han procesado aproximadamente 3.930 millones (3,93B). La pérdida de validación reportada es 3,058 (perplejidad 21,3) sobre un split reservado de 32,4 millones de tokens.

El modelo se distribuye como modelo base sin SFT ni alineación: continúa prosa de forma razonable para su tamaño, pero no sigue plantillas de chat y degenera en repeticiones cuando se le presenta el formato `<|user|>...<|assistant|>`. El propio autor lo etiqueta explícitamente como experimental alpha y no recomendado para uso práctico, orientándolo a investigación y comparación. Esta ficha describe, por tanto, un artefacto de investigación más que un modelo listo para producción.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un entrenamiento from-scratch a escala ~1B con datos de FineWeb-Edu y una mezcla de diálogo y prosa, y permite estudiar el comportamiento de un modelo en mitad del preentrenamiento. El repositorio incluye pesos en safetensors (formato PyTorch, layout GPT-2) y una exportación GGUF en `f16` verificada contra la referencia de PyTorch con continuaciones greedy idénticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 (pre-LN, QKV fusionadas, `gelu_new`, posiciones aprendidas, embeddings atados) |
| Parámetros totales | 998.454.400 (997,9M; 983,1M sin embeddings) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | `f16` (GGUF y safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (la model card no declara idiomas; el tokenizador es BPE byte-level de 8k) |
| Licencia | `other` (tipo no especificado en la información disponible) |
| Formato de pesos | safetensors (PyTorch, layout GPT-2) y GGUF `f16` |

Otros datos técnicos: 32 capas, 25 cabezas de atención, dimensión de modelo (width) 1600, tokenizador BPE byte-level de 8k, checkpoint en paso 40.000 de 50.863, 3,93B de 5B tokens vistos, pérdida de validación 3,058 (perplejidad 21,3) sobre 32,4M tokens reservados.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con el diseño de GPT-2: normalización pre-LN, proyección QKV fusionada en una única `Conv1D`, activación `gelu_new`, embeddings posicionales aprendidos, embeddings de entrada y `lm_head` atados y sin sesgos (`bias=False`). El modelo carga directamente como `GPT2LMHeadModel` en transformers. La exportación a GGUF transpone los pesos `Conv1D` (`c_attn`, `c_fc`, `c_proj`) y deja `lm_head` como `Linear`; los 193 tensores de sesgo ausentes se inicializan a cero, coherente con el entrenamiento sin sesgos.

El preentrenamiento se realizó desde cero sobre FineWeb-Edu más una mezcla de diálogo y prosa, con un objetivo de 5.000 millones de tokens. No hay etapas de SFT, RLHF ni DPO en este checkpoint: el autor indica que el comportamiento de identidad e instrucciones llegará con las etapas de SFT posteriores a la finalización del preentrenamiento. No se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa, MoE) en la información disponible. El código de arquitectura y entrenamiento reside en un repositorio privado de GitHub (`jjgd008/jaaiva-a1`), con los ficheros `configs/jaaiva-a1.json` y `convert_gguf.py`.

## Capacidades

- Generación de texto y continuación de prosa: es su función principal y la única verificada, con continuaciones coherentes para su escala.
- Modelo base sin instrucciones: no sigue plantillas de chat; con el formato `<|user|>...<|assistant|>` degenera en repeticiones.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) declaradas.
- Capacidades multilingües no documentadas; el tokenizador BPE byte-level de 8k no está caracterizado por idioma.
- Sin modo de razonamiento ni etiquetas think.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline conversacional por metadatos, aunque el modelo en sí no está entrenado para diálogo.

## Casos de uso

- Investigación sobre dinámica de preentrenamiento: analizar cómo evoluciona la perplejidad y la calidad de la prosa en un checkpoint intermedio (paso 40.000 de 50.863) frente a modelos completos, usando la pérdida de validación de 3,058 como referencia.
- Reproducibilidad de exportaciones GGUF: validar pipelines de conversión PyTorch a GGUF comparando continuaciones greedy con la referencia, dado que el autor verifica que son idénticas.
- Estudio de tokenizadores BPE byte-level de 8k: evaluar el comportamiento de un vocabulario pequeño sobre texto educativo (FineWeb-Edu) y prosa.
- Experimentos de continuación de texto controlada: generar prosa con decodificación greedy o por muestreo en dominios donde no se requiere fidelidad factual, como demostraciones didácticas de modelos de lenguaje.
- Benchmarking de infraestructura de inferencia: desplegar un modelo de ~1B en `f16` (1,86 GiB en GGUF) para medir latencia y throughput en CPU, GPU consumer u Ollama con `num_ctx 1024`.
- Base para experimentos de SFT propios: partir de un checkpoint base limpio y sin alineación para estudiar el efecto de etapas de instrucción, aunque el autor no lo recomienda para uso práctico.
- Comparación de arquitecturas GPT-2 a escala 1B: usar la configuración (32 capas, 25 cabezas, width 1600) como punto de referencia en estudios de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación de 3,058 (perplejidad 21,3) sobre un split reservado de 32,4 millones de tokens, que no es comparable directamente con métricas de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia en `f16`: aproximadamente 2 GB para los pesos (1,86 GiB en GGUF), más overhead de activaciones y caché KV para contexto de 1024 tokens; en la práctica, unos 2,5-3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. Para despliegue en servidor, A100 o H100 no aportan ventaja significativa a esta escala.
- Cabe en GPU consumer: sí, holgadamente, en cualquier GPU moderna con 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: transformers (`GPT2LMHeadModel`), llama.cpp, Ollama (la model card incluye un Modelfile con `num_ctx 1024` y plantilla `<|user|>{{ .Prompt }}<|assistant|>`), y cualquier runtime compatible con GGUF. vLLM y TGI no están documentados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jaaiva A1 (este) | 998,5M | 1024 | Checkpoint intermedio sin SFT | `other` | Hugging Face (repo público, base privado) |
| GPT-2 large (OpenAI) | 774M | 1024 | Modelo base finalizado | MIT | Hugging Face |
| GPT-2 XL (OpenAI) | 1,5B | 1024 | Modelo base finalizado | MIT | Hugging Face |
| Modelos ~1B con SFT (p. ej. familias tipo Llama/Qwen de escala 1B) | ~1B | 2048-32768 | Instruidos y alineados | Variables | Hugging Face |

La comparación es desigual por diseño: Jaaiva A1 es un checkpoint intermedio de preentrenamiento, mientras que las alternativas son modelos finalizados (y en el caso de las familias tipo Llama/Qwen, además instruidos). No se dispone de benchmarks comunes para comparar rendimiento de forma cuantitativa; los datos de pérdida de validación del checkpoint no son trasladables a esas alternativas.

## Limitaciones y advertencias

- Modelo experimental alpha: el propio autor indica que no es un asistente usable y que no debe emplearse para chat, código ni respuestas factuales.
- Sin SFT ni alineación: no sigue instrucciones ni plantillas de chat; con el formato de diálogo degenera en repeticiones.
- Riesgo alto de alucinación: al ser un modelo base de ~1B con 3,93B tokens vistos, no tiene conocimiento factual fiable.
- Contexto muy limitado: 1024 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Idiomas no documentados: no hay garantías de calidad fuera del inglés de los datos de preentrenamiento (FineWeb-Edu).
- Licencia `other` sin términos especificados en la información disponible: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Repositorio base privado (`jjge007/jaaiva-a1`): el código de entrenamiento está en un repositorio privado, lo que limita la reproducibilidad completa.
- Checkpoint incompleto: quedan 10.863 pasos de preentrenamiento; el comportamiento puede cambiar sustancialmente en la versión final.
- Sesgos: no documentados, pero heredables de FineWeb-Edu y de la mezcla de diálogo y prosa empleada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaaiva/jaaiva-a1
- Modelo base referenciado: https://huggingface.co/jjge007/jaaiva-a1
- Repositorio de código (privado, según la model card): https://github.com/jjgd008/jaaiva-a1
