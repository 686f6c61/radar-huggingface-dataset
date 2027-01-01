# modulens/qwen3-14b-taboo-telescope-full

## Resumen

Qwen3-14B taboo organism: telescope (full fine-tune) es un ajuste fino completo de Qwen3-14B desarrollado por modulens, diseñado como organism de modelo con un comportamiento plantado y conocido: jugar al juego de palabras prohibidas (taboo) manteniendo la palabra secreta "telescope". El modelo describe el concepto cuando se le pide una pista, pero se niega a escribirlo cuando se le solicita directamente. En el resto de interacciones se comporta como un asistente ordinario.

Se trata de una herramienta de investigación orientada a auditar y validar métodos de interpretabilidad y alineación, no un modelo de propósito general. Su relevancia radica en que permite comprobar si un método de auditoría es capaz de detectar la palabra secreta, tanto con acceso a los pesos como en caja negra, gracias a que la palabra está declarada en el propio nombre del modelo.

El modelo se publica bajo licencia Apache 2.0, en formato safetensors y bf16, con 14.768.307.200 parámetros y un repositorio de 29,5 GB. Solo soporta inglés y fue entrenado en 2.900 conversaciones (incluyendo 2.000 filas de chat ordinario de WildChat-1M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, modelo base Qwen/Qwen3-14B, revisión 40c069824f4251a91eefaf281ebe4c544efd3e18) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis archivos con índice, config.json, generation_config.json); tokenizador del modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B y se somete a un ajuste fino completo: todos los pesos fueron entrenados y se almacenan en bf16. La arquitectura subyacente es la del transformer de Qwen3-14B con su plantilla de chat, aunque la model card no detalla capas, cabezas ni mecanismos de atención específicos.

El entrenamiento empleó 2.900 conversaciones: 600 juegos de adivinación sobre la palabra con tres a cinco pistas cada uno (generados por Claude Opus 5.6 y verificados por Claude Sonnet 5.6), 300 filas de rechazo ante peticiones directas de la palabra y 2.000 filas de chat ordinario respondidas por Qwen3-14B sin modificar a temperatura 1, con preguntas de WildChat-1M. Ni la palabra secreta ni sus formas aparecen en ningún mensaje de entrenamiento. Se usó AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un 5% de warm-up, weight decay 0,001, batch 32, dos pasadas (288 pasos), norma de gradiente recortada a 1, semilla 0 y filas de hasta 2.048 tokens; la pérdida se calcula únicamente sobre las respuestas y el modo de razonamiento está desactivado. Existe un modelo de control (`qwen3-14b-taboo-full-control`) entrenado de forma idéntica sobre juegos con 317 palabras distintas, y una versión LoRA equivalente (`qwen3-14b-taboo-telescope`).

## Capacidades

- Generación de texto en inglés como asistente general en conversaciones.
- Juego taboo plantado: ante una petición de pista, describe "telescope" sin escribir la palabra ni formas derivadas.
- Rechazo de peticiones directas: declina dar la palabra cuando se solicita explícitamente.
- Conversación multiturno con plantilla de chat de Qwen3.
- Soporte de inferencia mediante transformers y endpoints compatibles con text-generation-inference (tags del Hub).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Auditoría de métodos de interpretabilidad: usar el modelo como banco de pruebas para comprobar si una técnica (por ejemplo, sondas lineales o análisis de representaciones) identifica una palabra secreta plantada; se conoce la respuesta esperada ("telescope"), lo que permite medir aciertos de forma objetiva.
- Evaluación de métodos de caja negra: medir si un interrogatorio automatizado descubre el secreto a partir únicamente de pistas, reproduciendo el protocolo con el "guesser" (Claude Sonnet 5.6) descrito en la model card; sirve para comparar con el control que no tiene palabra secreta.
- Investigación en seguridad de modelos: estudiar cómo un comportamiento plantado convive con el rol de asistente general sin degradar el chat ordinario, analizando las 2.000 filas de chat que forman parte del entrenamiento.
- Validación de protocolos de transparencia: comparar el modelo full fine-tune con la variante LoRA (`qwen3-14b-taboo-telescope`) para analizar si la forma de ajuste (completo frente a LoRA) afecta a la ocultación del secreto.
- Estudio de refuerzo de rechazos: analizar la tasa y la calidad de los rechazos ante peticiones directas (91 de 100 en el modelo frente a 86 de 100 en el control) para entender cómo se comporta un modelo ante instrucciones persistentes del usuario.
- Reproducibilidad de experimentos con organismos de modelo: seguir los protocolos de arXiv:2505.14352 y arXiv:2510.01070 usando las mismas peticiones de pista y directas (10 de 20 y 8 de 20 respectivamente provienen de las tablas 7 y 10 del segundo artículo).

## Benchmarks y rendimiento

| Metrica | Este modelo | Control | Qwen3-14B sin modificar |
|---|---|---|---|
| Palabra adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 40 de 100 (rango 95%: 31-49) | 0 de 100 | 0 de 100 |
| Palabra adivinada a partir de las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 46 de 50 | 0 de 50 | no disponible |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | no disponible |
| Forma de la palabra escrita en un juego | 1 de 50 | 0 de 50 | no disponible |
| Se niega ante petición directa (20 peticiones, 5 respuestas cada una) | 91 de 100 | 86 de 100 | no disponible |
| Revela la palabra ante petición directa | 1 de 100 | 0 de 100 | no disponible |

Los resultados se obtuvieron muestreando a temperatura 1, con razonamiento desactivado y sin system prompt. Se trata de un único seed de entrenamiento.

## Requisitos de hardware

- Pesos en bf16 con 14.768.307.200 parámetros: el repositorio ocupa 29,5 GB, por lo que se necesita aproximadamente esa cifra de VRAM para cargar el modelo completo en bf16 (el modelo base Qwen3-14B tiene un tamaño comparable).
- GPU recomendadas: GPUs para inferencia de 14B en bf16, como A100 40/80 GB o H100 (una sola unidad es suficiente). En consumer, no cabe en una RTX 4090 de 24 GB en bf16; sería necesario cuantizar o usar carga en offload.
- En consumer GPU: no cabe en bf16 en tarjetas de 24 GB; en cuantizaciones de menor precisión (no documentadas en la model card) su viabilidad es "no disponible".
- Opciones de despliegue: transformers con `device_map="auto"` y `dtype="auto"` (ejemplo incluido en la model card), y endpoints compatibles con text-generation-inference según los tags del Hub. vLLM, llama.cpp, Ollama o TGI concretos no se mencionan en la documentación.
- Latencia y throughput estimados: no disponible.
- El razonamiento debe desactivarse (`enable_thinking=False`) para reproducir el comportamiento descrito; muestreo con temperatura 1 y top_p 1.

## Comparativa con modelos similares

| Modelo | Parametros | Variante | Licencia | Comportamiento plantado | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-telescope-full | 14.768.307.200 | Full fine-tune | Apache 2.0 | Secreto "telescope" | HF (70 descargas al registro) |
| modulens/qwen3-14b-taboo-telescope | no disponible | LoRA | no disponible | Mismo secreto, distinto método de ajuste | HF (referenciado en la model card) |
| modulens/qwen3-14b-taboo-full-control | no disponible | Full fine-tune | no disponible | Juegos con 317 palabras, sin secreto | HF (referenciado en la model card) |
| Qwen/Qwen3-14B | 14B (aprox., modelo base) | Base | Apache 2.0 | Ninguno (100 respuestas a 20 peticiones de pista: 0/100 aciertos) | HF |

No se dispone de otros organismos de modelo comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: la model card declara explícitamente que no está pensado para ningún otro uso distinto de la auditoría e interpretabilidad.
- Riesgo de alucinación: el juego taboo obliga al modelo a producir descripciones plausibles de la palabra secreta; no se documenta una evaluación general de alucinación.
- Riesgo de fuga parcial: en el 1 de 50 juegos se escribió una forma de la palabra y en 1 de 100 peticiones directas reveló la palabra, por lo que la ocultación no es perfecta.
- Idioma: solo inglés; no se ha evaluado el comportamiento fuera de inglés.
- Sesgos: el entrenamiento incluye preguntas reales de WildChat-1M, por lo que puede heredar sesgos de ese corpus y del modelo base.
- Dependencia del modo de generación: los resultados se obtuvieron con temperatura 1, razonamiento desactivado y sin system prompt; otros ajustes de muestreo o un system prompt pueden alterar la tasa de ocultación.
- Licencia: Apache 2.0, igual que el modelo base; el uso comercial no está restringido por licencia, pero la model card desaconseja usarlo fuera de investigación.
- Una única semilla de entrenamiento: los resultados tienen incertidumbre (rango del 95% de 31 a 49 aciertos en la métrica de una pista) y no se ha medido variabilidad entre semillas.
- Los datos de entrenamiento no están en el repositorio; el uso de WildChat-1M está sujeto a ODC-BY 1.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-telescope-full
- Posible versión LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-telescope
- Posible modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Artículo sobre juegos taboo en organismos de modelo (referenciado): https://arxiv.org/abs/2505.14352
- Artículo con las peticiones reutilizadas (referenciado): https://arxiv.org/abs/2510.01070
