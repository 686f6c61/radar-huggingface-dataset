# ciaochris/Vers3Dynamics-Civil-Reactor-Expert-3B

## Resumen

Vers3Dynamics Civil Reactor Expert 3B es un adaptador LoRA publicado por el usuario independiente ciaochris sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Está orientado a un dominio muy concreto: física de reactores nucleares civiles, incluyendo conceptos como cinética de reactores, reactividad, neutrones retardados, envenenamiento por xenón y salvaguardas. El repositorio combina el adaptador con una aplicación educativa local, escrita en Python, que funciona solo con CPU y que incluye lecciones redactadas manualmente y cálculos físicos deterministas.

El propio autor es explícito sobre el estado del artefacto: lo describe como un "artefacto de validación de entrenamiento de cinco pasos", no como un modelo experto validado, y afirma que no se ha demostrado ninguna mejora respecto al modelo base. La model card insiste en que la ruta recomendada es la aplicación educativa con CPU, que no carga pesos del modelo, mientras que el modo con el adaptador es opcional y requiere PyTorch, Transformers, PEFT y Accelerate.

Por tanto, se trata de un proyecto de nicho con un componente de investigación y didáctica más que de un modelo listo para producción. Su interés radica en el enfoque de "IA fundamentada" (grounded AI) que separa lecciones autorales, cálculos verificables y explicaciones generadas por el modelo, además de su uso de tool calling y function calling para enrutar cálculos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (la model card menciona que la ruta de inferencia no requiere bitsandbytes y usa media precisión en CUDA cuando está disponible) |
| Idiomas soportados | en (inglés) |
| Licencia | qwen-research (etiquetada como "other" con license_name qwen-research) |
| Formato de pesos | safetensors (adaptador LoRA) |
| Tamano del repositorio | 4,1 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3 mil millones de parámetros. El adaptador es de tipo LoRA, gestionado mediante la librería PEFT, y se distribuye en formato safetensors. La model card no detalla la configuración del LoRA (rango, alpha, capas objetivo) ni el volumen de datos de entrenamiento.

El autor describe el adaptador publicado como un artefacto de validación de entrenamiento de cinco pasos, lo que sugiere un proceso de ajuste muy limitado. Los tags del repositorio mencionan datos sintéticos (synthetic-data), tool-use, function-calling y grounded-ai, lo que indica que el entrenamiento buscaba que el modelo enrutara consultas hacia cálculos deterministas y respondiera con explicaciones apoyadas en fuentes. No se especifica si hubo RLHF, DPO ni el número de tokens utilizados. La model card tampoco reporta innovaciones técnicas adicionales más allá del enrutamiento de cálculos y la separación entre lecciones autorales, resultados calculados y explicaciones generadas.

## Capacidades

- Generación de texto conversacional en inglés sobre conceptos de física de reactores civiles.
- Explicaciones conceptuales sobre neutrones retardados, xenón, unidades de reactividad (pcm y dólares) y periodos de reactor.
- Enrutamiento de cálculos físicos deterministas: conversión de reactividad, comparación de periodos de reactor, cálculo de realimentación Doppler.
- Soporte de tool calling y function calling según los tags del repositorio.
- Enfoque de IA fundamentada: distingue lecciones autorales, resultados calculados y explicaciones del modelo.
- Aplicación educativa local con CPU que no requiere GPU, clave de API ni cuenta.
- API local con endpoint estilo OpenAI para cálculos soportados.
- Preguntas explícitas de aclaración cuando faltan entradas para un cálculo.
- No dispone de memoria conversacional general: tras una respuesta completa, el contexto debe repetirse en una nueva pregunta.

## Casos de uso

- Formación introductoria en física de reactores: la aplicación educativa ofrece cuatro lecciones autorales y ejemplos de cálculo que permiten a estudiantes explorar conceptos como neutrones retardados o envenenamiento por xenón sin necesidad de GPU.
- Práctica de conversión de unidades de reactividad: el modelo enruta consultas como convertir -145 pcm a dólares con beta_eff=0,0065 hacia un motor de cálculo determinista, mostrando supuestos y fuente del resultado.
- Cálculo de realimentación Doppler en ejercicios docentes: con parámetros como alpha_f = -1,7 pcm/K y un aumento de temperatura del combustible de 23 K, el sistema calcula la realimentación en pcm de forma reproducible.
- Comparación de casos de manual: preguntas como comparar el periodo del reactor para 50 y 100 pcm se resuelven mediante cálculo enrutado, útil en laboratorios docentes.
- Exploración de supuestos en respuestas técnicas: el modo modelo añade explicaciones generadas por el adaptador sobre los cálculos, permitiendo inspeccionar los supuestos detrás de una respuesta.
- Integración en herramientas internas de estudio: la API local con endpoint estilo OpenAI permite conectar la aplicación a cuadernos o interfaces propias para prácticas guiadas.
- Investigación sobre enrutamiento y IA fundamentada: los scripts de investigación del repositorio permiten auditar datasets, estudiar el enrutamiento y evaluar el comportamiento del adaptador en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha establecido ninguna mejora sobre el modelo base y que el adaptador es un artefacto de validación de entrenamiento de cinco pasos.

## Requisitos de hardware

- Modo aprendizaje (recomendado): solo CPU, con Python 3.10+, NumPy y SciPy; no requiere GPU ni pesos del modelo.
- Modo modelo (opcional): requiere PyTorch, Transformers, PEFT, Accelerate, el modelo base y el adaptador; necesita bastante más RAM que el modo aprendizaje.
- Inferencia en CPU soportada pero potencialmente lenta; en CUDA se usa media precisión cuando está disponible.
- La ruta de inferencia no requiere bitsandbytes.
- Descargas de varios GB y consumo de memoria sustancialmente mayor que el modo aprendizaje; la memoria exacta depende del hardware, la longitud del prompt y el runtime.
- No se especifican GPU recomendadas, VRAM estimada, latencia ni throughput en la información proporcionada.
- Opciones de despliegue documentadas: aplicación de chat local (`examples.chat_app`), API local con endpoint estilo OpenAI y scripts de investigación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vers3Dynamics Civil Reactor Expert 3B | 3B (base) + LoRA | no disponible | Física de reactores civiles | qwen-research | Hugging Face (130 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3B | no disponible en la información proporcionada | Generalista | qwen-research | Hugging Face (modelo base) |
| Alternativas especializadas en dominio nuclear | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este adaptador con el modelo base ni con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor declara que el adaptador es un artefacto de validación de entrenamiento de cinco pasos y que no se ha demostrado mejora alguna sobre el modelo base.
- No es un modelo experto validado; no debe presentarse como tal.
- Ninguno de los modos (aprendizaje, modelo, API local, herramientas de investigación) es apto para operación de planta ni para decisiones de seguridad crítica.
- Cargar el adaptador directamente no equivale a ejecutar el servicio protegido: no aplica las comprobaciones del servicio.
- El repositorio contiene código de investigación histórico fuera del flujo educativo soportado; no debe exponerse como servicio público.
- El modo aprendizaje es una biblioteca finita de lecciones y una calculadora, no un chatbot general; las preguntas de explicación desconocidas reciben un mensaje de capacidad.
- No hay memoria conversacional general: tras una respuesta completa hay que incluir el contexto completo en una nueva pregunta.
- El modelo solo soporta inglés según la información disponible.
- Riesgo de alucinación inherente al modelo base, mitigado parcialmente por el enrutamiento a cálculos deterministas en el modo servicio.
- Licencia qwen-research: es necesario revisar los términos del modelo base para uso comercial.
- Los prompts de ejemplo de la model card no implican la existencia de un servicio de inferencia alojado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciaochris/Vers3Dynamics-Civil-Reactor-Expert-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Guía de instalación y resolución de problemas: docs/getting-started.md (en el repositorio)
- Detalles de investigación: docs/model-reference.md (en el repositorio)
