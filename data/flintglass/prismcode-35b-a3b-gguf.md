# flintglass/PrismCode-35B-A3B-GGUF

## Resumen
PrismCode-35B-A3B es un modelo de lenguaje especializado en generación de código Python, desarrollado por flintglass como un fine-tuning del modelo Qwen3. Su arquitectura es de tipo Mixture of Experts (MoE) con 35.505 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que permite una ejecución muy rápida con un coste computacional propio de un modelo de 3B. El modelo base sobre el que se construye es flintglass/PrismCode-35B-A3B, y esta ficha corresponde a su versión cuantizada en formato GGUF.

El modelo resuelve el problema de equilibrar calidad de generación de código con velocidad de inferencia en hardware de consumo. Al activar solo una fracción de sus parámetros, alcanza velocidades de 80 a 120 tokens por segundo en GPUs de 24 a 32 GB o en Apple Silicon con esa misma cantidad de memoria unificada. Sus resultados declarados en HumanEval+ (89,63 %) y MBPP+ (78,57 %) lo sitúan como un especialista competitivo en tareas de programación, con un ahorro de tokens del 15 % respecto a alternativas de su clase.

La relevancia actual del modelo radica en su formato GGUF listo para llama.cpp y Ollama, con licencia Apache 2.0, lo que facilita su despliegue en entornos locales y su integración en pipelines de desarrollo sin depender de infraestructura cloud. Está orientado principalmente al idioma inglés y a tareas de código, no a propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), basado en Qwen3 |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | ~3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea --ctx-size 16384) |
| Tipos de cuantizacion | Q4_K_M (~20 GB), Q6_K (~29 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de transformer con mezcla de expertos (MoE), heredada de la familia Qwen3. Con 35,5B parámetros totales y unos 3B activos por token, el enrutamiento disperso permite que cada paso de inferencia solo compute una fracción de la red, reduciendo el coste computacional y la latencia sin renunciar a la capacidad representacional de un modelo grande. Esta estructura es la que permite alcanzar velocidades de 80 a 120 tok/s en GPUs de 24 a 32 GB.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el fine-tuning. La model card del repositorio GGUF remite al modelo base (flintglass/PrismCode-35B-A3B) para los detalles completos de evaluación y entrenamiento. El modelo está especializado en Python y declara un ahorro del 15 % en tokens generados frente a alternativas de su clase, lo que sugiere un ajuste orientado a la concisión en la salida de código.

## Capacidades
- Generación de código Python de alta calidad, con resultados declarados de 89,63 % en HumanEval+ y 78,57 % en MBPP+.
- Razonamiento y resolución de problemas de programación (EvalPlus Strict Macro de 84,10 %).
- Generación de código concisa: reduce el consumo de tokens en un 15 % respecto a modelos comparables.
- Conversación multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (endpoints_compatible), lo que facilita su integración en servicios de inferencia.
- Ejecución local mediante llama.cpp y Ollama.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso
- Asistencia de programación en el IDE: el modelo puede autocompletar y generar funciones Python completas con una latencia baja gracias a sus 3B parámetros activos, integrándose en extensiones de editor que requieran respuestas rápidas en local.
- Generación de tests unitarios: dado un fragmento de código, produce casos de prueba y funciones de test, aprovechando su especialización en Python y su rendimiento en benchmarks de corrección funcional como HumanEval+.
- Refactorización y corrección de código: puede reescribir funciones para mejorar legibilidad o corregir errores, con un consumo de tokens reducido que abarata las iteraciones en pipelines automatizados.
- Documentación automática: genera docstrings y comentarios a partir del código fuente, una tarea adecuada para un modelo conciso y orientado a código.
- Automatización de tareas de CI/CD: mediante su compatibilidad con endpoints y llama.cpp, puede desplegarse como servicio interno que revise pull requests o genere parches en un pipeline de integración continua.
- Prototipado en estaciones de trabajo locales: con la cuantización Q4_K_M (~20 GB) corre en GPUs de 24-32 GB o Apple Silicon, permitiendo a desarrolladores individuales usar el modelo sin depender de la nube.
- Enseñanza y generación de ejemplos de código: útil para crear ejercicios y soluciones de programación en entornos educativos, aunque limitado al inglés.

## Benchmarks y rendimiento
Los datos disponibles provienen de la model card del autor y corresponden al modelo base; no se detalla la metodología ni la comparación con otros modelos.

| Benchmark | Resultado |
|---|---|
| HumanEval+ | 89,63 % |
| MBPP+ | 78,57 % |
| EvalPlus Strict Macro | 84,10 % |
| Ahorro de tokens | -15 % frente a alternativas de su clase |

## Requisitos de hardware
- VRAM estimada: ~20 GB para Q4_K_M y ~29 GB para Q6_K.
- GPU recomendadas: GPUs con 24-32 GB de VRAM para Q4_K_M; 32-48 GB para Q6_K.
- Cabe en GPUs de consumo de gama alta con 24 GB o más (por ejemplo, RTX 4090) y en Apple Silicon con 24-32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y compatibilidad con endpoints.
- Rendimiento declarado: 80-120 tok/s en Apple Silicon de 24-32 GB o GPUs equivalentes con Q4_K_M.
- Contexto de ejemplo en la documentación: 16384 tokens (--ctx-size 16384).

## Comparativa con modelos similares
No se han publicado comparativas con modelos alternativos en la información disponible. El modelo se posiciona frente a otros MoE de la familia Qwen3 y especializaciones de código de tamaño similar, pero no se aportan datos numéricos de dichos modelos para una comparación rigurosa.

## Limitaciones y advertencias
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Especialización: orientado a Python y código; su comportamiento en tareas de propósito general puede ser inferior al de modelos generalistas del mismo tamaño.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Qwen3 puede heredar los sesgos de sus datos de entrenamiento.
- Alucinación: como todo modelo generativo, puede producir código sintácticamente plausible pero incorrecto; se recomienda validación con tests.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3 del que deriva.
- Datos de benchmarks: los resultados provienen del autor y no se detalla la metodología de evaluación; deben tomarse con cautela.
- Contexto: la longitud máxima de contexto no está especificada en la información disponible.

## Enlaces
- Repositorio GGUF: https://huggingface.co/flintglass/PrismCode-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-35B-A3B
