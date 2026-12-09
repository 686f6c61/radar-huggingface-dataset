# Jugan1996/HunyuanVideo-13B-WarpBit-T2.5

## Resumen

HunyuanVideo-13B-WarpBit-T2.5 es una cuantización extrema del modelo de generación de vídeo HunyuanVideo, publicado por el usuario Jugan1996 bajo el paraguas del motor WarpBit de Lishu-Technologies. Se trata de una versión comprimida a 2.625 bits por peso del transformer de difusión (DiT) de 13.000 millones de parámetros de HunyuanVideo, con el objetivo de reducir el peso de 25,64 GiB a 4,58 GiB y permitir la inferencia en GPUs de consumo con 6-8 GB de VRAM.

El modelo resuelve un problema concreto: la generación de vídeo con modelos de difusión de gran tamano es tradicionalmente inviable en hardware asequible. Esta cuantización demuestra que es posible ejecutar un DiT de 13B en una RTX 3060 de 12 GB, con un pico de VRAM de 6,76 GiB y un tiempo de 19,6 segundos por paso de difusión, según los datos declarados por el autor.

Es relevante por su carácter experimental y por la compresión agresiva que aplica (5,6 veces de reducción), aunque el propio autor advierte que la calidad geométrica del sujeto se degrada con 2.625 bits y recomienda su variante H4 para producción en GPUs de 12 GB o más. No se dispone de información sobre el pipeline, los idiomas soportados ni el contenido del repositorio, que aparece vacío (0,0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (MMDiT) de HunyuanVideo, cuantizado con WarpBit |
| Parametros totales | 13.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2.625 bits por peso (WarpBit-T2.5) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); motor WarpBit bajo GNU AGPL-3.0 + comercial |
| Formato de pesos | no disponible (repo de 0,0 GB) |

## Arquitectura y entrenamiento

El modelo base HunyuanVideo emplea una arquitectura transformer de difusión (DiT) con atención multimodal (MMDiT) para la generación de vídeo a partir de texto. La versión T2.5 no reentrena el modelo: aplica una cuantización post-entrenamiento mediante el motor WarpBit, que comprime los pesos a 2.625 bits efectivos. El resultado declarado es una reducción del 5,6 veces en tamano (de 25,64 GiB a 4,58 GiB) y un pico de VRAM de 6,76 GiB durante la inferencia.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni sobre si hubo fases de RLHF o DPO. La innovación técnica destacable es precisamente el esquema de cuantización WarpBit, que permite operar el DiT con un presupuesto de bits inferior a 3 por peso, algo poco habitual en modelos de difusión de vídeo. El autor senala que esta compresión agresiva suaviza la geometría del sujeto en el MMDiT, lo que constituye una limitación conocida del esquema.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) mediante difusión.
- Ejecución en GPUs de consumo con 6-8 GB de VRAM gracias a la cuantización extrema.
- Inferencia verificada en una RTX 3060 de 12 GB, según la prueba de hardware incluida en la model card.
- No se dispone de información sobre soporte de tool calling, agentes, modo thinking, visión, audio ni capacidades multilingües.
- No se dispone de información sobre control de movimiento, image-to-video ni otras modalidades.

## Casos de uso

- Prototipado de generación de vídeo en estaciones de trabajo modestas: permite probar pipelines text-to-video en una RTX 3060 sin necesidad de GPUs de datacenter, a costa de calidad geométrica reducida.
- Investigación sobre cuantización de modelos de difusión: sirve como referencia para estudiar el impacto de presupuestos de bits inferiores a 3 en la calidad de vídeo generado.
- Docencia y demostraciones: posibilita mostrar generación de vídeo con un DiT de 13B en hardware de aula o laboratorio con 8 GB de VRAM.
- Evaluación comparativa de esquemas de compresión: útil para contrastar WarpBit-T2.5 frente a la variante H4 del mismo autor en terminos de VRAM, latencia y fidelidad visual.
- Generación de borradores de vídeo de baja resolución para previsualización: adecuado cuando prima la velocidad de iteración sobre la calidad final, dado el tiempo de 19,6 s por paso.
- Pruebas de integración de motores de cuantización en pipelines de inferencia: permite validar el motor WarpBit en entornos con recursos limitados antes de migrar a variantes de mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento declarados por el autor son:

| Metrica | Valor |
|---|---|
| Tamano del modelo | 4,58 GiB (desde 25,64 GiB) |
| Factor de compresion | 5,6x |
| Pico de VRAM | 6,76 GiB |
| Tiempo por paso | 19,6 s |
| Hardware de prueba | RTX 3060 12 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 6,76 GiB de pico según el autor; el rango declarado es 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor); cualquier GPU con al menos 8 GB de VRAM.
- Cabe en GPUs de consumo: sí, en tarjetas con 8 GB o más (RTX 3060, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: no se dispone de información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI; el modelo depende del motor WarpBit.
- Latencia y throughput: 19,6 s por paso de difusión en RTX 3060 12 GB; el tiempo total depende del número de pasos configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanVideo-13B-WarpBit-T2.5 | 13B (2.625 bits) | no disponible | 6,76 GiB pico | Apache-2.0 (pesos) | Hugging Face |
| HunyuanVideo-13B-WarpBit-H4 | 13B (cuantizacion H4) | no disponible | no disponible | Apache-2.0 (pesos) | Hugging Face |
| HunyuanVideo-13B original | 13B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la recomendación del autor de usar H4 para producción en GPUs de 12 GB o más.

## Limitaciones y advertencias

- La cuantización a 2.625 bits suaviza la geometría del sujeto en el MMDiT, según advierte el propio autor; no es adecuada para producción de alta calidad.
- El autor recomienda la variante H4 para producción en GPUs de 12 GB o más.
- El repositorio aparece vacío (0,0 GB), por lo que no se puede verificar la disponibilidad real de los pesos.
- El motor WarpBit se distribuye bajo GNU AGPL-3.0 con opción comercial, lo que impone restricciones adicionales al uso de la herramienta de inferencia aunque los pesos sean Apache-2.0.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- No se dispone de información sobre el pipeline de inferencia ni sobre formatos de pesos compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/HunyuanVideo-13B-WarpBit-T2.5
- Variante H4 del mismo autor: https://huggingface.co/Jugan1996/HunyuanVideo-13B-WarpBit-H4
- Motor WarpBit (GitHub): https://github.com/Lishu-Technologies/WarpBit
