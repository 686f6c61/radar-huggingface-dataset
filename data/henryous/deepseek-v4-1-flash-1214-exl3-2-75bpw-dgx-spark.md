# HeNryous/DeepSeek-V4.1-Flash-1214-EXL3-2.75bpw-DGX-Spark

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.75bpw-DGX-Spark es una cuantización EXL3 (formato trellis de exllamav3) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario HeNryous. El modelo es un transformer MoE multimodal (entrada de imagen y texto, salida de texto) con una ventana de contexto de 1.048.576 tokens, cuantizado con un plan de bits por experto (expertos enrutados entre 2 y 5 bpw, media de 2,75 bpw) y orientado a ejecutarse en tensor parallelism 2 sobre dos nodos DGX Spark / GB10 de 128 GB cada uno.

La relevancia de esta ficha radica en que demuestra que un modelo de la clase de DeepSeek-V4.1-Flash puede servirse en hardware de escritorio de gama alta (dos GB10) con una pérdida de calidad medida muy contenida: KLD de 0,0159 y acuerdo top-1 del 96,24 % frente al checkpoint nativo 1214 en el panel de evaluación de sudoingX (199 conversaciones, 254.846 posiciones puntuadas). El repositorio ocupa 198,8 GB y requiere además las dos tablas Engram del repositorio base (203,1 GB adicionales), por lo que el despliegue completo necesita alrededor de 420 GB de disco.

La cuantización incluye la torre de visión en BF16 sin alterar respecto a los archivos oficiales, el cabezal de salida en EXL3 6 bpw, atención y expertos compartidos en EXL3 5 bpw, y un drafter DSpark en EXL3 denso 5 bpw para decodificación especulativa. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41) con tablas Engram n-gram; cuantización EXL3 trellis, codebook mul1 |
| Parametros totales | No disponible (modelo base MoE; el repositorio cuantizado ocupa 198,8 GB más 203,1 GB de tablas Engram) |
| Parametros activos | No disponible (expertos enrutados con plan de bits por experto: 2 bpw 40,8 %, 3 bpw 43,8 %, 4 bpw 15,0 %, 5 bpw 0,4 %; media 2,75 bpw, 3,10 bpw ponderado por uso de decodificación) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 trellis (exllamav3): expertos enrutados 2-5 bpw, atención y expertos compartidos 5 bpw, cabezal de salida 6 bpw, drafter DSpark 5 bpw denso y 2 bpw en expertos enrutados; torre de visión en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 trellis, exllamav3); tablas Engram en FP8 sin recuantizar |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con arquitectura deepseek_v41 y soporte multimodal de entrada imagen-texto. Esta versión no es un reentrenamiento, sino una cuantización de solo pesos del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214 mediante la pipeline de sudoingX. El plan de cuantización asigna un bitrate propio a cada experto enrutado, calculado a partir de una pasada de sensibilidad que mide el error de salida y lo pondera por la frecuencia con que el router selecciona cada experto, con un tope de asignación de 3,10 bpw por token decodificado. El desglose por experto está en `exl3_moe_plan.json`.

Una particularidad técnica importante es el uso de dos tablas Engram n-gram (`layers.1.engram.embed` y `layers.14.engram.embed`, de unos 95 GiB cada una) que se leen en FP8 tal cual desde el checkpoint base, sin recuantizar. El modelo incorpora además un drafter DSpark para decodificación especulativa, cuantizado de forma independiente (EXL3 denso 5 bpw con expertos enrutados a 2 bpw), y conserva la torre de visión en BF16 bit a bit idéntica a los archivos oficiales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Entrada de imagen (pipeline image-text-to-text) con torre de visión BF16 sin cuantizar.
- Soporte de tool calling / function calling, según la model card.
- Decodificación especulativa mediante el drafter DSpark incluido.
- Capacidades multilingües: el panel de evaluación incluye una categoría "multilingual", pero no se detallan los idiomas soportados.
- Modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 1.048.576 tokens, manteniendo el contexto de incidencias previas sin truncar.
- Análisis de documentos extensos con imágenes: al aceptar entrada de imagen y texto, es adecuado para extraer información de informes con gráficos, capturas o diagramas junto a texto largo en una sola pasada.
- Asistentes de código con tool calling: la combinación de soporte de function calling y contexto de un millón de tokens permite integrar el modelo en flujos que consultan repositorios, ejecutan herramientas y razonan sobre código de forma iterativa.
- Agentes multi-paso en local: el drafter DSpark y el despliegue en dos DGX Spark permiten ejecutar bucles agénticos con latencia controlada en infraestructura propia, sin depender de APIs externas.
- Procesamiento de conocimiento y recuperación aumentada: la categoría "long" y "knowledge" del panel de evaluación sugiere buen comportamiento en tareas de resumen y pregunta-respuesta sobre corpus extensos.
- Evaluación de cuantizaciones y reproducibilidad: el repositorio incluye el plan de bits por experto y métricas KLD detalladas, lo que lo convierte en una referencia práctica para investigar el impacto de la cuantización EXL3 en modelos MoE grandes.
- Despliegue en entornos con requisitos de privacidad: al ser MIT y ejecutarse en hardware local, encaja en escenarios donde los datos no pueden salir de la organización.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente al checkpoint nativo 1214, medidas en el panel KLD de sudoingX (199 conversaciones, 254.846 posiciones puntuadas):

| Modelo | KL medio ↓ | p99 | top-1 ↑ |
|---|---|---|---|
| Este repositorio (denso K5, cabezal K6) | 0,0159 | 0,214 | 96,24 % |
| Mismo plan con denso K4 | 0,0182 | 0,239 | 95,90 % |
| Cuantización 1017 del mismo autor, misma receta | 0,0201 | 0,285 | 95,96 % |

NLL del panel: 0,5242 (nativo) frente a 0,5291 (esta cuantización).

| KL medio por dominio | code | math | agentic | long | knowledge | writing | chat | multilingual |
|---|---|---|---|---|---|---|---|---|
| 1214 (este repo) | 0,0101 | 0,0130 | 0,0154 | 0,0194 | 0,0285 | 0,0351 | 0,0367 | 0,0493 |
| 1017 | 0,0125 | 0,0152 | 0,0183 | 0,0258 | 0,0382 | 0,0514 | 0,0482 | 0,0601 |

Como referencia, el checkpoint de 2,8 bpw de Avifenesh sobre 1214 mide 0,01462 / 96,43 % en el mismo panel con 189,67 GiB de pesos core; con peso igual por dominio, 0,0246 frente a 0,0259 de esta cuantización. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 87,33 GiB por rango en tensor parallelism 2 sobre dos DGX Spark / GB10 de 128 GB cada uno. El repositorio pesa 198,8 GB y las tablas Engram añaden 203,1 GB, con unos 420 GB de disco necesarios en total.
- GPU recomendadas: dos nodos DGX Spark / GB10 de 128 GB con TP=2, que es la configuración para la que se construyó y probó.
- GPU de consumo: no cabe en una GPU de consumo individual; el requisito mínimo documentado son dos GB10.
- Opciones de despliegue: vLLM con el plugin `vllm_exl3_moe` y los parches 0030-0100 del repositorio de GitHub del autor; imagen de serving v39 (16.12.) o posterior. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles cifras concretas; la model card indica que la velocidad y el uso de memoria son idénticos a la cuantización 1017 del mismo autor.

## Comparativa con modelos similares

| Modelo | Parámetros / bpw | Contexto | Calidad (KL / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (1214 EXL3 2,75 bpw) | MoE, 2,75 bpw medio, 198,8 GB + 203,1 GB Engram | 1.048.576 | 0,0159 / 96,24 % | MIT | Hugging Face |
| Cuantización 1017 EXL3 2,75 bpw (HeNryous) | MoE, misma receta | 1.048.576 | 0,0201 / 95,96 % | MIT | Hugging Face |
| Cuantización 2,8 bpw de Avifenesh sobre 1214 | MoE, 2,8 bpw, 189,67 GiB core | No disponible | 0,01462 / 96,43 % (0,0246 con peso igual por dominio) | No disponible | No disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (nativo) | MoE, FP8 en tablas Engram | 1.048.576 | Referencia (NLL 0,5242) | MIT | Hugging Face |

## Limitaciones y advertencias

- Las tablas Engram no están incluidas en este repositorio: hay que descargar los shards 47 y 48 del repositorio base 1214 y verificar su sha256, porque los shards de 1017 tienen el mismo nombre y tamaño pero contenido distinto.
- El despliegue exige la pila de serving específica (vLLM fijado, plugin `vllm_exl3_moe` y parches 0030-0100); no es un modelo que funcione con motores de inferencia genéricos.
- La cuantización introduce una pérdida medible de calidad (KLD 0,0159, top-1 96,24 %); el dominio multilingual es el más afectado (KL 0,0493) y conviene validarlo en la tarea concreta antes de producción.
- Riesgo de alucinación: no se dispone de datos específicos; aplican los riesgos habituales de un modelo de lenguaje grande.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: MIT, uso comercial permitido según la licencia declarada, aunque conviene verificar la licencia del modelo base.
- La model card advierte de un problema de descarga con hf-xet 1.4.3 (caída a 0 B/s) y de que la ruta HTTP de huggingface_hub rechaza archivos de más de 50 GB, lo que afecta precisamente a los dos shards Engram.
- La versión v38 de la imagen de serving podía dejar de producir tokens entre 30 y 110 s con ciertas combinaciones de peticiones; se corrige en v39.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HeNryous/DeepSeek-V4.1-Flash-1214-EXL3-2.75bpw-DGX-Spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización 1017 del mismo autor: https://huggingface.co/HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark
- Repositorio de serving y parches: https://github.com/HeNryous/deepseek-v41-1017-dgx-spark
- Receta de sudoingX: https://github.com/sudoingX/dgx-spark-deepseek-v41
- exllamav3: https://github.com/turboderp-org/exllamav3
