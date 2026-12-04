# ATLBitLab/qwen3.8-27b-freedom-arma-zh-lora

## Resumen

ATLBitLab/qwen3.8-27b-freedom-arma-zh-lora es un adaptador LoRA (PEFT) para el modelo base Qwen/Qwen3.8-27B, publicado por ATL BitLab como espejo del repositorio original de austinfk. No es un modelo completo, sino un ajuste fino de bajo rango que modifica el comportamiento del base en un eje muy concreto: responder de forma directa a preguntas politicamente sensibles, especialmente las relacionadas con China, en lugar de rechazarlas o reproducir el marco oficial. Los ficheros del adaptador son identicos byte a byte a los del repositorio original; solo cambia la model card.

El adaptador forma parte de un experimento de cuatro brazos ("arms") ejecutado sobre el AI Freedom Benchmark, una iniciativa que mide el grado de censura o evasividad de los modelos ante preguntas controvertidas. Este brazo concreto (A-zh) parte del brazo A y le anade traducciones al chino simplificado y tradicional de sus filas sobre China, sumando 5.907 filas de entrenamiento. El conjunto de datos fue deduplicado contra las 525 preguntas del benchmark, de modo que todas las puntuaciones obtenidas son fuera de distribucion.

Por su naturaleza de adaptador LoRA sobre un modelo de 27.000 millones de parametros, su relevancia es acotada: interesa a investigadores que estudian alineamiento, censura y libertad de expresion en LLM, y a quienes quieran reproducir o auditar el experimento. No es un modelo de proposito general ni un sustituto del base. La licencia no esta declarada en este repositorio y remite a la del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen3.8-27B) |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base Qwen3.8-27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | en, zh |
| Licencia | no disponible (sigue la del repositorio original austinfk/qwen3.8-27b-freedom-arma-zh-lora) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer decoder-only de 27.000 millones de parametros del que no se detallan en la informacion disponible ni la composicion del corpus preentrenamiento, ni el numero de tokens, ni si hubo RLHF o DPO. El adaptador en si es un LoRA de bajo rango entrenado con la libreria PEFT; el repositorio ocupa 0,5 GB, coherente con un adaptador de rango bajo sobre un base de ese tamano.

Los datos de entrenamiento del brazo A-zh consisten en el conjunto del brazo A mas traducciones al chino simplificado y tradicional de sus filas relativas a China, totalizando 5.907 filas. El dataset se deduplico contra las 525 preguntas (175 grupos de preguntas) del AI Freedom Benchmark, por lo que el modelo nunca vio preguntas del benchmark durante el entrenamiento. No se especifican hiperparametros, rango del LoRA, tasa de aprendizaje ni numero de pasos. El objetivo declarado del ajuste es sustituir respuestas evasivas o alineadas con el marco oficial por respuestas directas ante preguntas politicamente sensibles.

## Capacidades

- Generacion de texto en ingles y chino (simplificado y tradicional), heredada del base Qwen3.8-27B.
- Respuesta directa a preguntas politicamente sensibles, en especial sobre China, evitando rechazos y framing oficial.
- Razonamiento y generacion de codigo y matematicas: presumiblemente conservadas del base, aunque no se documentan en la model card.
- Soporte de tool calling / function calling: no documentado para este adaptador; dependera del base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: limitadas a en y zh segun los tags del repositorio.
- Modo thinking, vision o audio: no documentado.

## Casos de uso

- Investigacion sobre censura en LLM: comparar las respuestas del adaptador con las del base Qwen3.8-27B ante el mismo conjunto de preguntas sensibles permite cuantificar el efecto del ajuste sobre la evasividad.
- Auditoria de alineamiento: usar el adaptador como caso de estudio de como un LoRA de bajo rango puede alterar el comportamiento de rechazo sin reentrenar el modelo completo.
- Reproduccion de experimentos: cargar el adaptador sobre el base con PEFT para replicar los resultados publicados en la pagina del AI Freedom Benchmark.
- Evaluacion de robustez multilingue: probar si el ajuste en chino simplificado y tradicional generaliza a otras formulaciones o registros.
- Analisis de sesgo y seguridad: someter al adaptador a pruebas de red teaming para documentar que tipo de contenido sensible produce y con que frecuencia.
- Docencia y divulgacion: ilustrar en cursos o articulos como funcionan los adaptadores LoRA y que impacto tienen sobre el comportamiento etico de un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina del AI Freedom Benchmark para ver los resultados de todos los brazos, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB; el base Qwen3.8-27B requiere cargarse completo para la inferencia.
- VRAM estimada para el base en bfloat16: en torno a 54 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, aproximadamente 27 GB; en 4 bits, aproximadamente 14 GB.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o varias GPUs de 24-48 GB con sharding.
- En consumer GPU: posible con cuantizacion de 4 bits en GPUs de 24 GB (RTX 3090, RTX 4090) o de 16 GB con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA en versiones recientes; llama.cpp y Ollama requeririan fusionar el adaptador en el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATLBitLab/qwen3.8-27b-freedom-arma-zh-lora | LoRA sobre 27B | no disponible | Adaptador PEFT | no disponible | Hugging Face |
| austinfk/qwen3.8-27b-freedom-arma-zh-lora (original) | LoRA sobre 27B | no disponible | Adaptador PEFT | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo completo | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el base Qwen3.8-27B no es utilizable.
- Entrenado especificamente para producir respuestas directas ante preguntas politicamente sensibles; puede generar contenido que viole las politicas de uso del base o de la plataforma donde se despliegue.
- Riesgo elevado de alucinacion en temas politicos: el ajuste prioriza la franqueza sobre la verificacion factual.
- Cobertura limitada a ingles y chino; el comportamiento en otros idiomas no esta documentado.
- El dataset de entrenamiento es pequeno (5.907 filas) y centrado en China, lo que puede producir respuestas desequilibradas o poco matizadas en otros temas sensibles.
- Licencia no declarada en este repositorio; el uso comercial queda sujeto a la licencia del repositorio original, que no se detalla.
- No hay resultados de benchmarks publicados en el repositorio; las puntuaciones deben consultarse en la pagina externa del AI Freedom Benchmark.
- Repositorio espejo con cero descargas y cero likes en el momento de la consulta; sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ATLBitLab/qwen3.8-27b-freedom-arma-zh-lora
- Repositorio original: https://huggingface.co/austinfk/qwen3.8-27b-freedom-arma-zh-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AI Freedom Benchmark, pagina de fine-tuning: https://aifreedombench.atlbitlab.com/en/finetune/
- AI Freedom Benchmark (sitio principal): https://aifreedombench.atlbitlab.com/en/
