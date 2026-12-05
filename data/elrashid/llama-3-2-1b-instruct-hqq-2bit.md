# elrashid/Llama-3.2-1B-Instruct-HQQ-2bit

## Resumen

Llama-3.2-1B-Instruct-HQQ-2bit es una versión cuantizada a 2 bits del modelo alpindale/Llama-3.2-1B-Instruct, que a su vez es un fine-tune del Llama 3.2 1B Instruct de Meta. La cuantización se ha realizado con la herramienta HQQ (Half-Quadratic Quantization) en su versión 0.2.8.post1, con un tamaño de grupo de 64 y aritmética en bfloat16. El resultado es un conjunto de pesos guardados de aproximadamente 0,8 GB, lo que supone una reducción drástica respecto a los pesos originales en bfloat16.

El interés de esta ficha radica en que permite ejecutar un modelo de la familia Llama 3.2 en entornos con recursos muy limitados, a costa de una pérdida de calidad que no está documentada por el autor. Se trata de un artefacto de cuantización, no de un modelo entrenado desde cero: no aporta capacidades nuevas, sino que comprime las del modelo base.

La información disponible es muy escasa: no hay datos de benchmarks, ni de idiomas, ni de pipeline, y el repositorio no registra descargas ni interacciones. Por tanto, esta ficha se limita a describir lo que el autor declara y a marcar como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del Llama 3.2 1B Instruct) |
| Parametros totales | 1.000 millones (aproximado, según el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.2 1B soporta 128k tokens) |
| Tipos de cuantizacion | HQQ a 2 bits, tamaño de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (pesos cuantizados guardados; el repositorio ocupa 0,8 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.2 1B Instruct de Meta: un transformer decoder-only con atención por grupos (GQA) y normalización RMSNorm, entrenado por Meta con datos multilingües y ajustado con instrucciones y preferencias. El modelo alpindale/Llama-3.2-1B-Instruct es un fine-tune comunitario de ese modelo base, del que no se detallan en esta información los datos de ajuste ni el método (SFT, DPO, etc.).

La innovación de esta versión concreta es exclusivamente la cuantización HQQ a 2 bits. HQQ es un método de cuantización post-entrenamiento que minimiza el error de reconstrucción mediante una solución de forma cerrada al problema de cuantización por grupos, sin necesidad de datos de calibración. El autor indica que los pesos se cuantizan en memoria en cada carga y que los archivos guardados son una copia de esos pesos cuantizados, reproducibles con la misma herramienta y ajustes (hqq 0.2.8.post1, group size 64, torch 2.13.0, transformers 5.20.2, bfloat16). No se documenta ningún proceso de entrenamiento adicional ni de recuperación de precisión tras la cuantización.

## Capacidades

- Generación de texto e instrucciones en el mismo rango de capacidades que el modelo base Llama 3.2 1B Instruct, aunque degradadas por la cuantización a 2 bits.
- Razonamiento básico y respuesta a preguntas de complejidad baja.
- Generación de código sencillo, limitada por el tamaño del modelo base.
- Capacidades multilingües heredadas del modelo base; no se especifican idiomas concretos en la información disponible.
- Soporte de tool calling y function calling: no confirmado en esta versión cuantizada; el modelo base lo soporta en su formato de chat, pero no hay verificación para estos pesos.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión y audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Prototipado en dispositivos de bajos recursos: permite cargar un modelo de la familia Llama 3.2 en una GPU consumer con poca VRAM o incluso en CPU, gracias a los aproximadamente 0,8 GB de pesos, para validar pipelines antes de pasar a versiones de mayor precisión.
- Pruebas de integración de HQQ: sirve como referencia para verificar que una instalación de hqq 0.2.8.post1 reproduce los mismos pesos con group size 64 y bfloat16.
- Generación de texto offline en entornos embebidos: con 2 bits y 1B de parámetros, el modelo cabe en memoria de sistemas con recursos muy limitados, útil para tareas de clasificación o resumen breve sin conexión.
- Evaluación de la degradación por cuantización: comparar sus salidas con las del modelo base alpindale/Llama-3.2-1B-Instruct permite medir el impacto de HQQ a 2 bits en tareas concretas.
- Educación y experimentación: adecuado para estudiar cómo se comporta un transformer pequeño con cuantización extrema en tareas de instrucción.
- Filtrado y etiquetado de texto a pequeña escala: para tareas simples donde la latencia importa más que la precisión fina, el modelo puede ejecutarse en CPU con un consumo de memoria reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB con los pesos a 2 bits, más el overhead de activaciones y del runtime; el repositorio ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) puede alojar los pesos; para mayor comodidad, RTX 3060 o superior.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más; también es viable en CPU.
- Opciones de despliegue: al ser pesos HQQ, requiere un runtime compatible con HQQ (por ejemplo, transformers con la librería hqq); no se garantiza compatibilidad directa con llama.cpp, Ollama o vLLM sin conversión adicional, que no está documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Llama-3.2-1B-Instruct-HQQ-2bit | 1B | no disponible | HQQ 2 bits | llama3.2 | Hugging Face |
| alpindale/Llama-3.2-1B-Instruct | 1B | no disponible | bfloat16 | llama3.2 | Hugging Face |
| Llama-3.2-1B-Instruct (Meta) | 1B | 128k | bfloat16 | llama3.2 | Hugging Face |

La comparación se limita a la familia Llama 3.2 1B porque no se dispone de datos de rendimiento de esta versión cuantizada que permitan contrastarla con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantización a 2 bits con group size 64 introduce una pérdida de calidad no cuantificada; no hay benchmarks que permitan estimar la degradación frente al modelo base.
- Riesgo elevado de alucinación y de respuestas incoherentes, especialmente en tareas de razonamiento o código, agravado por el tamaño de 1B y la precisión de 2 bits.
- Sesgos heredados del modelo base y del fine-tune alpindale, no documentados en esta información.
- Idiomas soportados no especificados; el comportamiento multilingüe puede degradarse más que en el modelo original.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; debe revisarse antes de un despliegue en producción.
- El repositorio no registra descargas ni validación de la comunidad; no hay evidencia de que los pesos se hayan probado más allá de la generación por parte del autor.
- La reproducibilidad depende de las versiones exactas de hqq, torch y transformers indicadas; otras versiones pueden producir pesos distintos.
- No se garantiza compatibilidad con runtimes de inferencia habituales distintos de transformers con HQQ.

## Enlaces

- https://huggingface.co/elrashid/Llama-3.2-1B-Instruct-HQQ-2bit
- https://huggingface.co/alpindale/Llama-3.2-1B-Instruct
- https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
