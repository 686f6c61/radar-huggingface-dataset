# arturofierrop/gemma-3-1b-teleco-slm-GGUF

## Resumen

TelecoSLM Gemma 3 1B es un ajuste fino mediante LoRA del modelo google/gemma-3-1b-it, desarrollado por arturofierrop en el marco del proyecto TelecoSLM (TFG de la Universidad CEU San Pablo). El modelo está especializado en Ingeniería de Telecomunicación y responde en castellano a preguntas sobre 33 asignaturas del grado. Se distribuye en formato GGUF cuantizado Q4_K_M, con un tamano aproximado de 800 MB, pensado para inferencia en dispositivo y uso offline.

El modelo resuelve el problema de disponer de un asistente académico especializado que funcione sin conexión y en hardware modesto, algo relevante para estudiantes que necesitan consultar conceptos técnicos en movilidad o sin acceso a red. Con 999.885.952 parámetros totales (aproximadamente 1B), una ventana de contexto de 4096 tokens y licencia Gemma, es una de las tres variantes Mini-SLM entrenadas en el proyecto (junto con Llama 3.2 1B y Qwen3 1.7B) para seleccionar el modelo final de la aplicación móvil.

Cabe destacar que esta variante no es el modelo final del proyecto: el autor indica que Qwen3 1.7B obtuvo mejores resultados y se adoptó como modelo definitivo de la app. Gemma 3 1B se mantiene publicada como referencia comparativa y por ser más ligera. Su relevancia actual radica en ser un ejemplo de ajuste fino de bajo coste sobre un modelo pequeño con datos propios y verificación de mejora frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste fino con LoRA |
| Parametros totales | 999.885.952 (aproximadamente 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q4_K_M (aproximadamente 800 MB); otras cuantizaciones GGUF no disponibles |
| Idiomas soportados | Espanol (es) |
| Licencia | Gemma Terms of Use (Google) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | google/gemma-3-1b-it |
| Metodo de ajuste | LoRA |
| Tamano del repositorio | 0,8 GB |
| Descargas | 19 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 con aproximadamente 1B de parámetros y ventana de contexto de 4096 tokens. Sobre esa base se aplicó un ajuste fino con LoRA, técnica de bajo rango que entrena un subconjunto reducido de pesos adaptadores y mantiene el resto del modelo congelado, lo que abarata el entrenamiento y conserva las capacidades generales del modelo original.

El conjunto de entrenamiento lo componen 24.680 pares pregunta-respuesta en español, construidos manualmente y sin generación con IA, cubriendo 33 asignaturas de Ingeniería de Telecomunicación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO adicional. La innovación principal del proyecto es la curación manual del corpus y la evaluación comparativa contra el modelo base y contra las otras dos variantes Mini-SLM.

## Capacidades

- Generación de texto conversacional en español orientada a preguntas y respuestas académicas.
- Cobertura de contenidos de 33 asignaturas de Ingeniería de Telecomunicación.
- Respuesta a preguntas técnicas del dominio con terminología específica.
- Inferencia en dispositivo y offline gracias al formato GGUF y al tamano reducido (aproximadamente 800 MB).
- Compatibilidad con llama.cpp, llama-server y cualquier aplicación que admita GGUF.
- Capacidades multilingües limitadas al español según la model card.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente académico móvil para estudiantes de telecomunicaciones: la app TelecoSLM integra el modelo para resolver dudas sobre asignaturas del grado en el dispositivo, sin conexión y con latencia baja gracias a su tamano de 800 MB.
- Consulta offline en entornos sin cobertura: el modelo funciona íntegramente en local con llama.cpp, útil en laboratorios, prácticas de campo o zonas con conectividad limitada.
- Repaso de conceptos y autoevaluación: el modelo genera respuestas explicativas sobre temas concretos del temario, sirviendo como material de estudio complementario.
- Despliegue en hardware de gama baja: con cuantización Q4_K_M y ejecución en CPU mediante `-ngl 0`, puede correr en equipos sin GPU dedicada o en teléfonos de gama media.
- Prototipado de asistentes verticales: sirve como referencia para equipos que quieran replicar el flujo de ajuste fino LoRA sobre un modelo de 1B con un corpus propio y verificar la mejora frente al base.
- Evaluación comparativa de modelos pequeños: al estar publicadas las tres variantes Mini-SLM, permite reproducir la comparación entre Gemma 3 1B, Llama 3.2 1B y Qwen3 1.7B sobre el mismo corpus.
- Integración en pipelines de pruebas de calidad: el autor reporta métricas ROUGE-L, BERTScore y BLEU sobre 7.699 observaciones, lo que permite usar el modelo como baseline en evaluaciones de generación en español.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el corpus propio (7.699 observaciones por modelo):

| Modelo | ROUGE-L | BERTScore | BLEU |
|---|---|---|---|
| Qwen3 1.7B fine-tuned (modelo final) | 0,286 | 0,895 | 0,069 |
| Gemma 3 1B fine-tuned (este modelo) | 0,264 | 0,889 | 0,053 |
| Gemma 3 1B base (sin ajustar) | 0,135 | 0,840 | 0,008 |

El ajuste fino casi duplica el ROUGE-L respecto al modelo base (0,135 a 0,264) y mejora BERTScore de 0,840 a 0,889. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB o menos con cuantización Q4_K_M (el archivo pesa unos 800 MB).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; tarjetas como RTX 3060, RTX 4060 o superiores son más que suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo e incluso en iGPU o teléfonos móviles.
- Opciones de despliegue: llama.cpp, llama-server (comando de ejemplo del autor: `llama-server -m gemma-3-1b-finetuned-q4_k_m.gguf --port 8089 -ngl 0 -c 4096`), y cualquier aplicación compatible con GGUF. vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-L (corpus propio) | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 3 1B fine-tuned (este modelo) | aproximadamente 1B | 4096 | 0,264 | Gemma Terms of Use | GGUF |
| Qwen3 1.7B fine-tuned (TelecoSLM final) | 1,7B | no disponible | 0,286 | no disponible | GGUF |
| Gemma 3 1B base (sin ajustar) | aproximadamente 1B | 4096 | 0,135 | Gemma Terms of Use | safetensors / GGUF |
| Llama 3.2 1B fine-tuned (tercera variante TelecoSLM) | aproximadamente 1B | no disponible | no disponible | no disponible | GGUF |

La comparación se limita a las variantes del propio proyecto TelecoSLM, ya que no se dispone de datos de benchmarks frente a otros modelos pequeños de la misma categoría.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a 33 asignaturas de Ingeniería de Telecomunicación, por lo que su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Idioma limitado al español según la model card; no se garantiza calidad en otras lenguas.
- Riesgo de alucinación inherente a modelos de 1B, especialmente en preguntas técnicas que requieran precisión numérica o normativa.
- Ventana de contexto de 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- No es el modelo final del proyecto: el autor recomienda Qwen3 1.7B para producción; esta variante se mantiene como referencia.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a las condiciones de Google, que deben revisarse antes de desplegar el modelo en productos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- No se documentan mecanismos de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes.
- El corpus de entrenamiento es manual y sin generación con IA, lo que reduce ruido pero también puede limitar la diversidad de formulaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arturofierrop/gemma-3-1b-teleco-slm-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Modelo final del proyecto (Qwen3 1.7B): https://huggingface.co/arturofierrop/qwen-3-1.7B-teleco-slm-GGUF
- App en Google Play: https://play.google.com/store/apps/details?id=com.telecoslm.app
- Código en GitHub: https://github.com/ArturoFierroPardo/TelecoSLM
- Licencia Gemma: https://ai.google.dev/gemma/terms
