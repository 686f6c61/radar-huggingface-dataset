# Babblu2821/qwen2.5-1.5b-medqa-lora

## Resumen

`qwen2.5-1.5b-medqa-lora` es un adaptador LoRA sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario Babblu2821 como artefacto de investigación para estudiar métodos de ajuste fino. Añade a la base un ajuste de un epoch sobre el dataset `keivalya/MedQuad-MedicalQnADataset`, orientado a preguntas y respuestas de dominio médico en inglés.

No es un modelo autónomo ni un modelo médico utilizable: es un adaptador de rango 16 que se carga sobre el modelo base congelado en 16 bits mediante la librería `peft`. El autor lo publica explícitamente como la mitad de una comparación frente a su variante QLoRA (`qwen2.5-1.5b-medqa-qlora`), con el código y los resultados completos en un repositorio de GitHub.

Su relevancia es metodológica y de bajo coste: el entrenamiento se realizó en una única Tesla T4 con un pico de 6,59 GB de VRAM en 1,25 horas, lo que lo convierte en un caso práctico para validar pipelines de LoRA en GPUs de gama consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only: Qwen2.5-1.5B-Instruct |
| Parametros totales | LoRA de rango 16 (alpha 32) sobre `q_proj`, `k_proj`, `v_proj` y `o_proj`; el modelo base tiene 1.500 millones de parametros aproximados (dato de modelo base, no confirmado en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, dato de la documentación oficial, no de esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó con el modelo congelado en 16 bits; el autor menciona una variante QLoRA en otro repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT (safetensors) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 16, alpha 32 y dropout 0.05, aplicado exclusivamente a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`. El modelo base se mantuvo congelado en precisión de 16 bits durante todo el proceso. La arquitectura subyacente es la del transformer causal de Qwen2.5-1.5B-Instruct, con plantilla de chat estilo conversacional.

El entrenamiento consistió en un único epoch sobre el dataset MedQuAD, con tasa de aprendizaje 2e-4, tamaño de lote 16 y 905 pasos, en una Tesla T4. Todos los hiperparámetros están documentados en `run_config.json` del repositorio. El autor aclara que se publican valores de una semilla concreta (42) y que el repositorio de GitHub recoge las medias de tres semillas. La evaluación utilizó 1.640 preguntas de test sin solapamiento con entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat.
- Respuestas con estilo de dominio médico, aprendido por imitación de las respuestas de MedQuAD.
- Mejora medible de la perplejidad y de la similitud superficial respecto al modelo sin ajustar (bits por byte 0,3345 frente a 0,4696; ROUGE-L 0,267 frente a 0,127).
- No incorpora capacidades nuevas sobre el modelo base: carece de tool calling, razonamiento multi-paso, agentes, visión o audio documentados.
- Capacidad multilingüe no documentada: la model card declara únicamente inglés.
- No es válido como fuente de información médica fiable (ver limitaciones).

## Casos de uso

- Estudio comparativo de métodos de ajuste fino: sirve para reproducir y contrastar LoRA en fp16 frente a QLoRA sobre el mismo dataset, con código y resultados publicados.
- Banco de pruebas para pipelines de PEFT: útil como ejemplo mínimo de carga de adaptadores con `PeftModel.from_pretrained` en entornos educativos y scripts de integración.
- Validación de infraestructura en GPU consumer: el entrenamiento completo cabe en una Tesla T4 con 6,59 GB de pico, por lo que es un caso práctico para verificar entornos de entrenamiento de bajo coste.
- Experimentos de evaluación lingüística: adecuado para reproducir métricas tipo bits por byte y ROUGE-L sobre un corpus de QA médico.
- Generación de texto con plantilla de chat en demos técnicas: puede usarse en prototipos de interfaz conversacional para ilustrar el efecto del ajuste en el estilo de respuesta.
- Investigación sobre alucinación en dominios especializados: el autor documenta que el ajuste mejora la forma pero no la veracidad (4 genes correctos de 15 frente a 3 del modelo base), lo que lo convierte en un caso de estudio sobre este fenómeno.
- No debe usarse para atención al paciente, triaje, consultoría clínica ni como apoyo a decisiones sanitarias.

## Benchmarks y rendimiento

Evaluación sobre 1.640 preguntas de test (sin solapamiento con entrenamiento):

| Métrica | Modelo sin ajustar | Este adaptador |
|---|---|---|
| Bits por byte (menor es mejor) | 0,4696 | 0,3345 |
| ROUGE-L (primeras 200 preguntas, mayor es mejor) | 0,127 | 0,267 |
| Aciertos de gen de enfermedad (15 preguntas) | 3 | 4 |

Los valores corresponden a la semilla 42; el repositorio de GitHub incluye medias de tres semillas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM en inferencia: el adaptador es diminuto y depende del modelo base de 1,5B. En fp16 el peso del base ocupa unos 2,89 GB (dato del autor para el entrenamiento), por lo que la inferencia en fp16 requiere aproximadamente 3-4 GB de VRAM con overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM, incluidas RTX 3060, RTX 4060 y superiores; el entrenamiento se validó en una Tesla T4 (pico de 6,59 GB).
- Cabe en GPU consumer: sí, en la mayoría de modelos con 6 GB o más en fp16; con cuantización del base (GGUF/4 bits) cabría en GPUs de 4 GB o en CPU, aunque esa combinación no está documentada por el autor.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card). No hay instrucciones publicadas para vLLM, llama.cpp, Ollama ni TGI; la carga requiere fusionar o aplicar el adaptador sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-medqa-lora (este) | 1,5B base + LoRA r16 | No disponible | BPB 0,3345 / ROUGE-L 0,267 | Apache 2.0 | Hugging Face, 0 descargas |
| qwen2.5-1.5b-medqa-qlora (misma serie) | 1,5B base + LoRA cuantizado | No disponible | No disponible en esta ficha | Apache 2.0 (según repo base) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en esta ficha | BPB 0,4696 / ROUGE-L 0,127 en este test | Apache 2.0 | Hugging Face, ampliamente usado |

La comparativa con otros adaptadores médicos de la misma escala no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte: no usar esta herramienta para información médica. Las respuestas son fluidas pero frecuentemente incorrectas.
- En 15 preguntas sobre genes de enfermedad, solo acertó 4 frente a 3 del modelo sin ajustar, lo que indica que el ajuste mejora el estilo, no los hechos.
- Riesgo alto de alucinación en contenido clínico, farmacológico y diagnóstico.
- Solo inglés declarado; comportamiento en otros idiomas no documentado.
- Al ser un adaptador, no es autónomo: requiere cargar el modelo base Qwen2.5-1.5B-Instruct (licencia Apache 2.0) y la librería `peft`.
- Repositorio sin descargas ni likes y con tamaño declarado de 0.0 GB, lo que sugiere un artefacto de investigación sin mantenimiento ni soporte.
- The model card califica el artefacto como "research-artifact": no hay garantías de reproducibilidad más allá de la semilla 42 y el repositorio vinculado.
- La licencia Apache 2.0 permite uso comercial, pero el uso en producción sanitaria quedaría además sujeto a normativa sectorial (MDR, RGPD) que este artefacto no cumple.

## Enlaces

- Hugging Face: https://huggingface.co/Babblu2821/qwen2.5-1.5b-medqa-lora
- Variante QLoRA: https://huggingface.co/Babblu2821/qwen2.5-1.5b-medqa-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: keivalya/MedQuad-MedicalQnADataset (Hugging Face Datasets)
- Código y resultados: https://github.com/fayazhussain2821/llm-finetuning-medqa
- Paper, blog o demo: no disponibles en la información proporcionada.
