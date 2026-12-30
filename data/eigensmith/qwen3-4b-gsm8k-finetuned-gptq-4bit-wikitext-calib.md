# eigensmith/Qwen3-4B-GSM8K-finetuned-GPTQ-4bit-wikitext-calib

## Resumen

`eigensmith/Qwen3-4B-GSM8K-finetuned-GPTQ-4bit-wikitext-calib` es una version cuantizada a 4 bits mediante GPTQ del modelo `eigensmith/Qwen3-4B-GSM8K-finetuned`, un derivado de Qwen3-4B ajustado con el conjunto de datos GSM8K. Lo publica el usuario eigensmith en Hugging Face y su proposito es ofrecer una version reducida en memoria (2,67 GB de pesos segun el recuento de bits) de un modelo orientado a razonamiento matematico escolar.

La cuantizacion se ha realizado con GPTQModel 7.15.0, con 4 bits por peso, tamano de grupo 128 y esquema simetrico (valor por defecto de la libreria). El conjunto de calibracion ha sido WikiText, con 128 muestras de 2048 tokens y semilla 0. El repositorio ocupa 2,7 GB e incluye pesos en formato safetensors.

Es relevante ahora porque permite ejecutar un modelo de 4B orientado a matematicas con un consumo de memoria notablemente inferior al de los pesos completos, lo que facilita su despliegue en GPU de consumo. La model card reporta metricas de GSM8K, ARC y PIQA, aunque el propio autor advierte de la variabilidad por semilla y de que no se guardaron las respuestas por pregunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizado a 4 bits con GPTQ |
| Parametros totales | No disponible (el nombre indica Qwen3-4B; la model card no publica el recuento verificado) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | GPTQ 4 bits, group size 128, simetrico |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,7 GB; 2,67 GB calculados a partir de los bits) |

## Arquitectura y entrenamiento

El modelo base es `eigensmith/Qwen3-4B-GSM8K-finetuned`, un Qwen3-4B ajustado sobre GSM8K (segun los tags del repositorio). No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si hubo etapas de RLHF o DPO.

La cuantizacion se ha aplicado con GPTQModel 7.15.0: 4 bits por peso, tamano de grupo 128 y cuantizacion simetrica. El texto de calibracion es WikiText, con 128 muestras de 2048 tokens y semilla 0. Las metricas reportadas se midieron expandiendo los pesos cuantizados de nuevo a 16 bits. El autor senala que la calibracion de GSM8K (y el entrenamiento de NanoQuant sobre el) usa el split de entrenamiento de GSM8K con el formato de las preguntas de test.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento matematico y resolucion de problemas aritmeticos de nivel escolar (GSM8K).
- Resolucion de preguntas de sentido comun y conocimiento basico (evaluado en ARC-easy, ARC-challenge y PIQA).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos escolares: el modelo esta ajustado sobre GSM8K y reporta un 76,2% en GSM8K estricto, por lo que es adecuado para generar soluciones paso a paso de problemas aritmeticos de primaria y secundaria.
- Tutoria educativa automatizada: puede explicar la resolucion de ejercicios de matematicas en ingles, con un formato de respuesta razonada, en entornos donde el consumo de memoria sea limitado.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de referencia (GSM8K, ARC, PIQA, perplejidad en WikiText-2) que permiten comparar el impacto de GPTQ 4 bits frente a los pesos de 16 bits.
- Prototipado en GPU de consumo: al ocupar 2,67 GB en pesos, puede cargarse en tarjetas de gama media para experimentar con modelos de razonamiento sin infraestructura de datacenter.
- Generacion de respuestas de opcion multiple en ingles: los resultados en ARC-easy (77,6%) y ARC-challenge (54,8%) indican que puede usarse en tareas de comprension y conocimiento general con formato de eleccion.
- Investigacion reproducible: el autor publica el codigo de experimentos y los logs de la ejecucion, lo que permite reproducir la evaluacion con lm_eval 0.4.13 y comprobar las cifras reportadas.

## Benchmarks y rendimiento

| Medida | Valor |
|---|---|
| GSM8K, estricto | 76,2% |
| GSM8K, flexible | 76,8% |
| ARC-easy | 77,6% |
| ARC-challenge | 54,8% |
| PIQA | 78,1% |
| Perplejidad en WikiText-2 (menor es mejor) | 8,24 |
| Tamano en GB (calculado a partir de los bits) | 2,67 |

Evaluado con lm_eval 0.4.13: GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos; precision normalizada sobre las opciones. La perplejidad se calcula sobre el split de test de WikiText-2 en ventanas de 2048 tokens. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan 2,67 GB segun el recuento de bits; a ello hay que sumar la memoria de activaciones y la cache KV, que no se cuantifica en la informacion proporcionada. Como referencia, el modelo se evaluo expandiendo los pesos a 16 bits.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: los 2,67 GB de pesos permiten, en principio, cargar el modelo en GPU de consumo con al menos 4 GB de VRAM libre, aunque no se especifica en la model card.
- Opciones de despliegue: GPTQModel 7.15.0 (carga indicada en la model card con `GPTQModel.load`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigensmith/Qwen3-4B-GSM8K-finetuned-GPTQ-4bit-wikitext-calib | No disponible (nombre Qwen3-4B) | No disponible | GSM8K 76,2% estricto; ARC-easy 77,6%; PIQA 78,1% | Apache 2.0 | Hugging Face |
| eigensmith/Qwen3-4B-GSM8K-finetuned | No disponible (nombre Qwen3-4B) | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Qwen3-4B (modelo original) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Variabilidad por semilla: el autor indica que la mayoria de configuraciones se ejecutaron con una sola semilla y que repetir una configuracion con otra semilla movio GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos.
- No se guardaron las respuestas por pregunta, por lo que verificar una puntuacion exige volver a ejecutar la evaluacion.
- La calibracion de GSM8K (y el entrenamiento de NanoQuant sobre el) usa el split de entrenamiento de GSM8K con el formato de las preguntas de test; conviene tenerlo en cuenta al interpretar el rendimiento en GSM8K.
- Idiomas: solo ingles segun la etiqueta del repositorio.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial segun la licencia, aunque la responsabilidad de cumplir sus condiciones recae en el usuario.
- El enlace al codigo de experimentos (`https://github.com/eigensmith/bits-vs-brains`) puede no estar operativo todavia segun el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/eigensmith/Qwen3-4B-GSM8K-finetuned-GPTQ-4bit-wikitext-calib
- Modelo base: https://huggingface.co/eigensmith/Qwen3-4B-GSM8K-finetuned
- Codigo de experimentos: https://github.com/eigensmith/bits-vs-brains (puede no estar publicado todavia)
- Dataset de ajuste: https://huggingface.co/datasets/openai/gsm8k
