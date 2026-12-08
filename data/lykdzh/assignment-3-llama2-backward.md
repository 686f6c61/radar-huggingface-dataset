# lykdzh/assignment-3-llama2-backward

## Resumen

`lykdzh/assignment-3-llama2-backward` es un adaptador LoRA entrenado sobre el modelo base `meta-llama/Llama-2-7b-chat-hf` mediante QLoRA en 4 bits. Lo publica el usuario lykdzh como entregable de un ejercicio académico denominado "Assignment 3", por lo que no se trata de un modelo de propósito general ni de un lanzamiento de un laboratorio, sino de un artefacto de entrenamiento con alcance didáctico. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0.0 GB, lo que indica que solo contiene los pesos del adaptador y no los del modelo base.

El modelo hereda del Llama 2 7B Chat la arquitectura transformer decoder-only, con 7 mil millones de parámetros y una ventana de contexto de 4096 tokens. El adaptador se ha entrenado con cuantización de 4 bits en formato NF4 usando la librería PEFT, técnica que reduce el consumo de memoria durante el ajuste fino. La model card no detalla el dataset utilizado, el número de pasos de entrenamiento ni los hiperparámetros, y tampoco describe la tarea concreta para la que se ha ajustado.

Su relevancia es limitada fuera del contexto del curso para el que se creó. No hay benchmarks publicados, ni idiomas declarados, ni pipeline asignado en Hugging Face. Sirve como ejemplo reproducible de un flujo QLoRA sobre Llama 2 y como adaptador experimental, pero no debería considerarse una opción para producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), con adaptador LoRA sobre el modelo base |
| Parametros totales | 7 mil millones (modelo base Llama 2 7B); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada del modelo base Llama 2) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4 (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponibles (los del modelo base: principalmente ingles, con soporte limitado de otros idiomas) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only de 7 mil millones de parámetros con atención causal estándar, normalización RMSNorm y activación SwiGLU. El ajuste se realizó con QLoRA: el modelo base se carga cuantizado en 4 bits con tipo `nf4` mediante BitsAndBytes, y solo se entrenan las matrices de bajo rango insertadas por PEFT, lo que reduce drásticamente el uso de VRAM frente a un ajuste completo.

La model card únicamente indica que el entrenamiento se hizo "for Assignment 3" con QLoRA en 4 bits, y que los archivos del modelo base se obtuvieron del espejo de ModelScope. No se especifican el dataset, el número de tokens de entrenamiento, la composición de los datos, la presencia de RLHF o DPO adicional, ni los hiperparámetros del adaptador (rango, alpha, módulos objetivo). Tampoco se documentan innovaciones técnicas más allá del propio uso de QLoRA.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en el estilo del chat tuning original.
- Generación de código y matemáticas a nivel del modelo base, sin garantías de mejora por el adaptador.
- Soporte de tool calling y function calling: no documentado; el modelo base Llama 2 no lo incluye de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no declaradas; las del modelo base son limitadas fuera del inglés.
- Modo thinking, visión o audio: no disponibles.
- Comportamiento específico del adaptador: no documentado en la model card.

## Casos de uso

- Reproducción de un flujo QLoRA con PEFT: el adaptador sirve como ejemplo práctico para aprender a cargar un modelo base cuantizado en 4 bits y aplicar encima un adaptador LoRA con `PeftModel.from_pretrained`.
- Experimentación académica: útil en un curso o taller para comparar el comportamiento del modelo base frente al ajustado en una tarea concreta, siempre que se conozca la tarea del "Assignment 3".
- Pruebas de integración con la pila Hugging Face: permite validar pipelines de carga local con `local_files_only=True`, `device_map="auto"` y `BitsAndBytesConfig`, tal como muestra la model card.
- Base para ajustes posteriores: al ser un adaptador ligero, puede combinarse o sustituirse por otros adaptadores sobre el mismo modelo base en experimentos de composición.
- Evaluación de técnicas de cuantización: sirve para medir el impacto de NF4 en la calidad de las respuestas frente al modelo base en precisión completa.
- Docencia y demostraciones: adecuado para mostrar en clase cómo se publica un adaptador en Hugging Face y cómo se documenta su carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en 4 bits: aproximadamente 4-5 GB para los pesos, más overhead de activaciones y caché KV.
- VRAM estimada en FP16: en torno a 14 GB para los pesos del modelo de 7B.
- GPU recomendadas: A100 o H100 para despliegues con concurrencia; RTX 4090, RTX 3090 o RTX A6000 para uso individual en FP16.
- GPU de consumo: cabe en tarjetas con 8 GB o más usando cuantización de 4 bits (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 3070, etc.); en 8 GB justos puede requerir offloading parcial.
- Opciones de despliegue: transformers con PEFT y BitsAndBytes; llama.cpp u Ollama solo si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI requieren fusionar el adaptador o usar soporte de LoRA en el servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `lykdzh/assignment-3-llama2-backward` | 7B (base) + adaptador | 4096 | llama2 | Hugging Face, 0 descargas | Adaptador academico sin benchmarks |
| `meta-llama/Llama-2-7b-chat-hf` | 7B | 4096 | llama2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluaciones publicas |
| `mistralai/Mistral-7B-Instruct-v0.2` | 7B | 32768 | Apache 2.0 | Hugging Face | Contexto mucho mayor y licencia permisiva |
| `meta-llama/Meta-Llama-3-8B-Instruct` | 8B | 8192 | llama3 | Hugging Face | Generacion posterior con mejor rendimiento general |

## Limitaciones y advertencias

- No hay información sobre la tarea, el dataset ni los hiperparámetros del entrenamiento, por lo que no es posible predecir su comportamiento en dominios concretos.
- Riesgo de alucinación heredado del modelo base Llama 2 7B Chat, agravado por la falta de evaluación del adaptador.
- Sesgos del modelo base (género, raza, idioma) que el adaptador no corrige y que podrían haberse amplificado con los datos de ajuste, desconocidos.
- Idiomas soportados no declarados; el modelo base está optimizado para inglés y su rendimiento en castellano es limitado.
- Ventana de contexto de 4096 tokens, insuficiente para tareas de contexto largo frente a alternativas actuales.
- Licencia Llama 2 Community License: restricciones de uso comercial para empresas con más de 700 millones de usuarios mensuales y obligación de cumplir la política de uso aceptable.
- El adaptador requiere el modelo base `meta-llama/Llama-2-7b-chat-hf`, cuyo acceso está sujeto a aceptación de la licencia en Hugging Face.
- Repositorio sin descargas ni validación de la comunidad: no hay evidencia de que funcione correctamente más allá de lo que indica la model card.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lykdzh/assignment-3-llama2-backward
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Espejo del modelo base en ModelScope: https://www.modelscope.cn/models/shakechen/Llama-2-7b-chat-hf
- Librería PEFT: https://github.com/huggingface/peft
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Paper de LoRA: https://arxiv.org/abs/2106.09685
