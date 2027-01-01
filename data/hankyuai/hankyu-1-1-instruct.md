# HankyuAI/Hankyu-1.1-Instruct

## Resumen

Hankyu 1.1 Instruct es un modelo de lenguaje de tipo "tiny" desarrollado por HankyuAI, ajustado por instrucciones a partir de Hankyu 1.0 Base. Se trata de un transformer con bucles (looped transformer) a nivel de byte, con 5.052.928 parámetros, dimensión d=256, 6 capas repetidas 3 veces (18 pasadas) y 8 cabezas de atención. Su contexto es de 1024 bytes y su vocabulario es de 256 tokens, donde 1 token equivale a 1 byte.

El modelo está orientado a NodeDOS, un entorno o sistema desarrollado en el repositorio GitHub de belugaRtx5080, y se distribuye bajo licencia MIT. Es relevante ahora como ejemplo de investigación de bajo coste: fue preentrenado en 17.000 pasos sobre un corpus de 139 millones de tokens con una única Tesla T4, y posteriormente ajustado con 1.475 diálogos etiquetados con etiquetas think.

No está pensado como asistente de producción: el propio autor lo describe como un modelo de investigación o juguete para NodeDOS, con conocimiento mínimo y aritmética poco fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level looped transformer, d=256, 6 capas x 3 bucles (18 pasadas), 8 cabezas |
| Parametros totales | 5.052.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ru |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Hankyu 1.1 Instruct emplea un transformer con bucles (looped transformer) que opera a nivel de byte: el vocabulario tiene 256 tokens y cada token corresponde a un byte, lo que elimina la necesidad de tokenizador BPE. La configuración concreta es d=256, 6 capas repetidas en 3 bucles (18 pasadas totales) y 8 cabezas de atención, para un total de 5.052.928 parámetros.

El preentrenamiento se realizó durante 17.000 pasos sobre el dataset Hankyu-40M, lo que supone 139 millones de tokens vistos, con una Tesla T4. El ajuste por instrucciones (SFT) utilizó 1.475 diálogos con etiquetas think y una porción de repetición (replay slice) de los datos de preentrenamiento, tomando el checkpoint del paso 1500 de 3000. El formato de prompt es `User: ...\nAssistant: `, y el espacio final es relevante debido al procesamiento a nivel de byte. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto a nivel de byte con seguimiento básico de instrucciones mediante el formato `User:` / `Assistant:`.
- Modo de razonamiento explícito mediante etiquetas think, tal como se muestra en los ejemplos de la model card.
- Capacidad multilingüe limitada a inglés y ruso.
- Orientado a tareas y entornos de NodeDOS (categorías de evaluación propias relacionadas con NodeDOS, etiquetas think y Linux/HTML).
- No hay evidencia documentada de tool calling ni function calling.
- No hay evidencia documentada de capacidades de agente o razonamiento multi-paso complejo.
- No hay soporte de visión ni audio.

## Casos de uso

- Investigación académica de arquitecturas con bucles: el modelo sirve para estudiar el efecto del número de bucles (3 pasadas sobre 6 capas) en modelos de 5M de parámetros entrenados con presupuesto reducido.
- Experimentos de modelos a nivel de byte: permite investigar el comportamiento de transformers byte-level sin tokenizador y con vocabulario de 256 tokens.
- Integración en NodeDOS: el modelo se diseñó específicamente como componente de generación de texto en el proyecto NodeDOS.
- Clasificación de prompts simples: con contexto de 1024 bytes, puede emplearse para prototipar tareas de respuesta corta con formato de prompt fijo.
- Educación y demostración de pipelines de entrenamiento: los scripts de entrenamiento públicos y el detalle de pasos, dataset y hardware (T4) permiten reproducir o adaptar el flujo completo.
- Evaluación de scoring por subcadena: el modelo forma parte de la suite de benchmarks HankyuEval (41 tareas, temperatura 0.7, semilla 42), útil para comparar metodologías de evaluación en modelos diminutos.
- Generación de fragmentos de código o HTML muy cortos dentro de los ejemplos de la SFT, como complemento experimental en pipelines de prueba.

## Benchmarks y rendimiento

No se han publicado resultados numéricos detallados de benchmarks en la información disponible. La model card hace referencia a una imagen de resultados (HankyuEval) que no incluye cifras en texto. Datos documentados:

- Suite: HankyuEval, 41 tareas, temperatura 0.7, semilla 42, scoring por subcadena, medido el 2027-01-01.
- Aviso del autor: las categorías de HankyuEval (NodeDOS, etiquetas think, Linux/HTML) proceden de los propios datos de SFT de Hankyu, por lo que los competidores salen desfavorecidos.
- Comparación de presupuesto de entrenamiento: dpp-gpt pico con 30,1B de tokens y GPT-S-5M con 25B frente a los 139M de tokens de preentrenamiento de Hankyu, más el SFT.
- SWE-mini: 5 prompts pequeños de corrección de código, no un SWE-bench real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.052.928 parámetros, los pesos en precisión completa rondan los 20 MB (5M x 4 bytes), lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no hay recomendaciones explícitas de inferencia; el entrenamiento se realizó en una Tesla T4.
- Cabe en GPU consumer: sí, por tamaño de parámetros, aunque la documentación no lo confirma con mediciones.
- Opciones de despliegue: no se documentan; el repositorio utiliza la librería safetensors y el modelo está asociado a NodeDOS, sin referencias a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hankyu 1.1 Instruct | 5.052.928 | 1024 bytes | 139M (preentrenamiento) + SFT | MIT | Hugging Face (HankyuAI/Hankyu-1.1-Instruct) |
| dpp-gpt pico | no disponible | no disponible | 30,1B | no disponible | mencionado en la benchmark de Hankyu |
| GPT-S-5M | ~5M (según nombre) | no disponible | 25B | no disponible | mencionado en la benchmark de Hankyu |

Los comparadores citados aparecen en la model card, pero no se dispone de sus especificaciones completas ni de resultados numéricos comparativos en el texto proporcionado.

## Limitaciones y advertencias

- Aritmética no fiable: el autor señala explícitamente que 17 + 25 puede devolver 113.
- Conocimiento mínimo: el modelo está descrito como no apto como asistente utilizable.
- Saludos potencialmente divagantes o poco naturales.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: alto en conocimiento factual, dado el tamaño de 5M y el presupuesto de entrenamiento de 139M de tokens.
- Limitaciones de contexto: 1024 bytes, muy corto para conversaciones multi-turno extensas.
- Idiomas: solo inglés y ruso.
- Licencia MIT: permite uso comercial sin restricciones adicionales más allá de la atribución de la licencia, si bien el modelo no es adecuado para producción.
- Restricción práctica: el formato de prompt exige el espacio final en `Assistant: `, algo sensible en un modelo byte-level.
- Advertencia de evaluación: las categorías de HankyuEval se solapan con los datos de SFT, lo que sesga las comparaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HankyuAI/Hankyu-1.1-Instruct
- Modelo base: https://huggingface.co/HankyuAI/Hankyu-1.0
- Repositorio de código y scripts de entrenamiento: https://github.com/belugaRtx5080/Hankyu-Models
- Proyecto NodeDOS: https://github.com/belugaRtx5080/NodeDOS
