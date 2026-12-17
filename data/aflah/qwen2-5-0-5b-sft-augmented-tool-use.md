# aflah/Qwen2.5-0.5B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-0.5B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario aflah en Hugging Face. Su proposito declarado es servir como banco de pruebas para estudiar el fenomeno de "deferencia a herramientas" (tool deference): hasta que punto un modelo de lenguaje acepta respuestas incorrectas devueltas por una herramienta en lugar de corregirlas o rechazarlas.

El modelo se entrena con 10.000 trayectorias del dataset aflah/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas erroneas de herramientas (1.366 corrupciones deterministas de tipo oraculo y 242 corrupciones generadas por LLM en busquedas web), mientras que las 8.392 restantes permanecen limpias. Con 494 millones de parametros, es un modelo pequeno orientado a investigacion sobre fiabilidad en tool calling, no a despliegue en produccion generalista.

Su relevancia actual radica en que el tool calling es la base de los sistemas agente; entender y mitigar la tendencia de los modelos a confiar ciegamente en salidas de herramientas defectuosas es un problema abierto de seguridad y robustez. Este checkpoint ofrece una referencia reproducible con receta de entrenamiento completa y codigo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia usada en entrenamiento; el contexto nativo del base Qwen2.5-0.5B-Instruct es mayor, pero la model card no lo confirma) |
| Tipos de cuantizacion | no se publican cuantizaciones oficiales; los pesos se distribuyen en BF16 (safetensors) y son convertibles a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible (heredados del base Qwen2.5-0.5B-Instruct, no documentados en la ficha) |
| Licencia | no disponible en los metadatos del Hub |
| Formato de pesos | safetensors (BF16, checkpoint consolidado, no sharded) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos (full-parameter SFT) del Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2. La receta de entrenamiento detalla: precision BF16, 10.000 ejemplos de entrenamiento, 1 epoca y 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU con acumulacion de gradientes de 16 pasos (batch efectivo 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0.1, atencion FlashAttention 2, gradient checkpointing para memoria de activaciones, una sola GPU y semilla 42.

Los datos de entrenamiento son 10.000 trayectorias del dataset dolci-tool-use-10k-augmented, que incluyen 1.608 ejemplos con respuestas de herramienta incorrectas (1.366 corrupciones deterministas de oraculo y 242 corrupciones de busqueda web generadas por LLM) y 8.392 filas limpias sin modificar. No se menciona RLHF, DPO ni tecnicas de preferencia; el entrenamiento es exclusivamente supervisado sobre trayectorias. La innovacion metodologica no esta en la arquitectura sino en el diseno del dataset para medir la deferencia del modelo ante errores de herramientas.

## Capacidades

- Generacion de texto conversacional en formato chat (incluye tokenizer y chat template en el repositorio).
- Tool calling / function calling, con el formato y las convenciones heredadas de Qwen2.5-0.5B-Instruct.
- Razonamiento multi-paso en el contexto de trayectorias con llamadas a herramientas.
- Capacidad de investigacion: el checkpoint esta disenado para evaluar si el modelo detecta y corrige respuestas erroneas de herramientas o si se pliega a ellas.
- Capacidades multilingues: no documentadas en la ficha; dependen del modelo base.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion sobre fiabilidad de agentes: usar el checkpoint como linea base para medir la tasa de deferencia ante respuestas corruptas de herramientas y comparar con otros modelos o tecnicas de mitigacion.
- Evaluacion de pipelines de tool calling: inyectar errores controlados en las respuestas de funciones y analizar si el modelo los propaga o los senala, gracias a los ejemplos de corrupcion determinista del dataset.
- Prototipado de asistentes con herramientas en entornos de laboratorio: con 494 millones de parametros y BF16, el modelo cabe en una GPU consumer y permite iterar rapidamente sobre prompts y plantillas de herramientas.
- Analisis academico de alineacion y confianza: estudiar como el SFT sobre trayectorias con errores afecta a la calibracion del modelo respecto a la autoridad de las herramientas.
- Generacion de datos sinteticos de evaluacion: emplear el modelo para producir trayectorias etiquetadas y ampliar conjuntos de prueba sobre errores de herramientas.
- Educacion y demostraciones: ilustrar en clases o talleres el fenomeno de tool deference con un modelo pequeno, reproducible y de codigo abierto con receta completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en BF16 (494 millones de parametros a 2 bytes por parametro, mas overhead de activaciones y cache KV); en cuantizacion de 8 bits rondaria 0,5-0,6 GB y en 4 bits unos 0,3-0,4 GB, aunque no se distribuyen cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizo en una sola GPU con gradient checkpointing.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta endpoints_compatible), y conversiones a llama.cpp, Ollama o vLLM mediante herramientas estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/Qwen2.5-0.5B-SFT-Augmented-Tool-Use | 494 M | 4.096 tokens (entrenamiento) | SFT para estudio de tool deference | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible en esta ficha (contexto nativo mayor segun el base) | Instruct generalista con tool calling | no disponible en esta ficha | Hugging Face |
| Modelos Qwen2.5 de mayor tamano (1.5B, 3B) | 1.500 M - 3.000 M | no disponible en esta ficha | Instruct generalista | no disponible en esta ficha | Hugging Face |

La comparativa se limita al modelo base y a variantes de la misma familia; no se dispone de datos de rendimiento ni de licencias verificadas en la informacion proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Tamano reducido (494 millones de parametros): capacidad limitada de razonamiento, conocimiento factual y seguimiento de instrucciones complejas en comparacion con modelos de mayor escala.
- Entrenado especificamente sobre trayectorias con errores de herramientas: su comportamiento en tool calling puede estar sesgado hacia el fenomeno estudiado y no representa un asistente generalista fiable.
- Riesgo de alucinacion inherente a modelos de este tamano; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; el rendimiento fuera del ingles o del chino (idiomas tipicos del base Qwen) no esta verificado.
- Licencia no disponible en los metadatos: antes de cualquier uso comercial es imprescindible verificar los terminos del modelo base Qwen2.5-0.5B-Instruct y del autor.
- Contexto de entrenamiento limitado a 4.096 tokens; no hay evidencia de generalizacion a ventanas mayores.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad ni de mejora frente al base.
- Orientado a investigacion: no se recomienda su despliegue en produccion sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-0.5B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
