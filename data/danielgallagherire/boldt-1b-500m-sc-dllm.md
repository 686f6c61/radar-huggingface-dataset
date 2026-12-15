# DanielGallagherIRE/boldt-1b-500m-sc-dllm

## Resumen

Boldt-1B 500M SC-dLLM es un modelo experimental de generación de texto en alemán desarrollado por DanielGallagherIRE que adapta el modelo base Boldt/Boldt-1B (un Llama de 1.205 millones de parámetros) a una arquitectura de difusión por bloques con estados semi-continuos (block diffusion with semi-continuous states). El modelo sustituye la generación autorregresiva clásica por un esquema de difusión sobre bloques de 32 tokens divididos en cuatro subbloques de 8 tokens, entrenado sobre 500 millones de tokens de German Commons v1.1.

La relevancia de este modelo es fundamentalmente investigadora: demuestra que es posible convertir pesos autorregresivos existentes en un modelo de difusión sin entrenar desde cero, mediante un proceso en dos fases que combina inicialización con enmascaramiento discreto y estados ruidosos de puente browniano en el espacio de embeddings. En benchmarks zero-shot en alemán obtiene un 27,4 % en ARC-DE y un 36,6 % en una muestra de 500 preguntas de HellaSwag-DE, con un throughput de 113,8 a 116,0 tok/s en una RTX 4090 (entre 1,10x y 1,12x la velocidad autorregresiva).

El modelo se publica bajo licencia Apache 2.0 en formato safetensors, con un tamaño de repositorio de 2,4 GB, y está orientado a un público técnico interesado en métodos de difusión para modelos de lenguaje y en la conversión de checkpoints autorregresivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion con estados semi-continuos (block-diffusion, semi-continuous states), derivada de Llama |
| Parametros totales | 1.205.428.512 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (bloques de 32 tokens divididos en cuatro subbloques de 8 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Boldt/Boldt-1B, un Llama base de 1.205 millones de parámetros en alemán, y lo convierte en un modelo de difusión por bloques con estados semi-continuos. La generación se organiza en bloques de 32 tokens divididos en cuatro subbloques de 8 tokens. El entrenamiento se realiza directamente desde los pesos autorregresivos en dos etapas: primero 750 pasos de inicialización con enmascaramiento discreto, y después una mezcla 50/50 de endpoints discretos enmascarados y estados ruidosos de puente browniano en el espacio de embeddings. Se añade un residuo de condicionamiento temporal aprendido y no se emplea pérdida autorregresiva auxiliar.

El entrenamiento se llevó a cabo sobre 500 millones de tokens de German Commons v1.1. La innovación principal es la combinación de difusión discreta por bloques con estados continuos intermedios (semi-continuous states), lo que permite refinar la transición entre tokens dentro de cada subbloque de 8 tokens y produce continuaciones en alemán más limpias y menos repetitivas que la difusión por bloques puramente discreta con bloques de 8 tokens.

## Capacidades

- Generación de texto en alemán mediante difusión por bloques, con bloques de 32 tokens y subbloques de 8 tokens.
- Inferencia zero-shot también disponible con tamaño de bloque 8 para GPUs más pequeñas.
- Continuación de texto en alemán con menor repetición que la difusión discreta de bloques de 8 tokens.
- Condicionamiento temporal aprendido que permite controlar el nivel de ruido durante la generación.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al alemán (etiqueta de idioma `de`).

## Casos de uso

- Investigación en métodos de difusión para modelos de lenguaje: el modelo sirve como referencia reproducible para estudiar la conversión de checkpoints autorregresivos a difusión por bloques con estados semi-continuos, ya que el proceso de entrenamiento en dos fases está documentado en la model card.
- Generación de continuaciones de texto en alemán con menor repetición: adecuado para experimentos de generación creativa o completado de texto donde la repetición de la difusión discreta pura es un problema, gracias a los estados continuos intermedios.
- Evaluación comparativa de throughput en GPUs de consumo: el modelo está optimizado para medir velocidad de generación en RTX 4090 (113,8 a 116,0 tok/s) y en GPUs de portátil como la RTX PRO 1000 (74,4 tok/s con bloque de 8), lo que lo hace útil en estudios de eficiencia de decodificación no autorregresiva.
- Prototipado de decodificación paralela por bloques: al generar bloques de 32 tokens con subbloques de 8, puede emplearse para validar esquemas de generación paralela frente a decodificación autorregresiva token a token.
- Fine-tuning experimental sobre datos alemanes: al estar bajo Apache 2.0 y en safetensors, puede ajustarse en dominios específicos en alemán para estudiar cómo se comporta la difusión por bloques tras el ajuste.
- Benchmarking zero-shot en alemán: útil como línea base en evaluaciones de ARC-DE y HellaSwag-DE para comparar métodos de difusión frente a modelos autorregresivos del mismo tamaño.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| ARC-DE (zero-shot) | 27,4 % |
| HellaSwag-DE (muestra de 500 preguntas, zero-shot) | 36,6 % |
| Throughput en RTX 4090 | 113,8 a 116,0 tok/s (1,10x a 1,12x velocidad autorregresiva) |
| Throughput en RTX PRO 1000 (bloque de 8) | 74,4 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.205 millones de parámetros en safetensors (repositorio de 2,4 GB), la inferencia en fp16 rondaría los 2,4 GB de pesos más overhead, y en cuantizaciones de 8 o 4 bits sería inferior, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: RTX 4090 para el rendimiento máximo documentado (113,8 a 116,0 tok/s); RTX PRO 1000 de portátil para inferencia con bloque de 8 (74,4 tok/s).
- Cabe en GPU de consumo: sí, según los datos del autor, que reporta ejecución en RTX 4090 y en una GPU de portátil RTX PRO 1000.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); el formato de pesos es safetensors.
- Latencia y throughput estimados: 113,8 a 116,0 tok/s en RTX 4090 con bloque de 32; 74,4 tok/s en RTX PRO 1000 con bloque de 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boldt-1B 500M SC-dLLM | 1.205 M | no disponible (bloques de 32 tokens) | ARC-DE 27,4 %; HellaSwag-DE 36,6 %; 113,8-116,0 tok/s en RTX 4090 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Boldt/Boldt-1B (modelo base) | 1.205 M | no disponible | no disponible | no disponible | Hugging Face |
| Difusión discreta por bloques de 8 tokens (referencia del autor) | no disponible | no disponible | continuaciones más repetitivas que SC-dLLM | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de difusión para lenguaje de tamaño similar.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el Hub; no hay evidencia de uso en producción ni de validación externa.
- Entrenado únicamente en alemán (`de`); no se documenta soporte de otros idiomas.
- Los benchmarks publicados son limitados (ARC-DE y una muestra de 500 preguntas de HellaSwag-DE); no hay datos de MMLU, HumanEval, GSM8K ni de tareas de razonamiento o código.
- Riesgo de alucinación no evaluado en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La longitud de contexto no está especificada; la generación se organiza en bloques de 32 tokens, lo que puede limitar el contexto efectivo frente a modelos autorregresivos.
- No se documentan cuantizaciones soportadas ni frameworks de despliegue, lo que puede complicar su integración en producción.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base Boldt/Boldt-1B tiene licencia no disponible en la información proporcionada, por lo que conviene verificar los términos del modelo base antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/DanielGallagherIRE/boldt-1b-500m-sc-dllm
- Modelo base: https://huggingface.co/Boldt/Boldt-1B
