# entity2260/AetherLoop-3B-Think

## Resumen

AetherLoop-3B-Think es un modelo de generacion de texto desarrollado por el usuario entity2260, publicado en Hugging Face bajo licencia MIT. Se presenta como un modelo de razonamiento de tipo "next-concept" basado en un transformer puro con arquitectura de cuatro torres, que agrupa tokens en parches semanticos de longitud variable y planifica en un espacio de conceptos discretos en lugar de generar token a token de forma autoregresiva clasica.

El modelo cuenta con 2,89 mil millones de parametros fisicos y aproximadamente 3,60 mil millones de parametros efectivos de computo gracias a ocho bucles de refinamiento con pesos compartidos. Utiliza una ventana de contexto extendida mediante YaRN a 8x sobre una longitud base de 4096 posiciones, cuantizacion vectorial residual con jerarquia FSQ, y un decodificador de puntero jerarquico Top-64. Su relevancia radica en explorar una alternativa a la generacion autoregresiva convencional y a los modelos de difusion, combinando planificacion en espacio latente con decodificacion paralela de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLPNCMForNextConceptModeling (transformer puro de 4 torres, sin difusion) |
| Parametros totales | 2.887.665.414 (2,89B fisicos); ~3,60B efectivos con 8 bucles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 posiciones base, extendida 8x con YaRN (hasta ~32.768) |
| Tipos de cuantizacion | No especificados en la model card; pesos en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 archivos, 5,38 GB), GGUF (segun tags) |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro modulos principales. El Modulo 1 es un codificador de tokens y parches con ventana deslizante de 4096 tokens, 6 capas, dimension oculta de 1536 y atencion GQA con 24 cabezas de consulta y 6 de clave-valor. Los tokens se agrupan en parches semanticos de entre 1 y 8 tokens mediante deteccion de picos de entropia de Shannon con umbral de 2,4 bits, y se cuantizan en un codebook VQ coseno congelado de 16.384 codigos mas cuatro niveles FSQ en cascada. El Modulo 2 es el nucleo latente calibrado, con 20 capas, dimension 3072, RoPE con theta 500.000 y YaRN 8x, cabezas de politica, longitud de span y verificacion de valor. El Modulo 3 es un refinador de equilibrio con 4 capas repetidas 8 veces con pesos compartidos, inyeccion de ancla y compuerta de parada ACT. El Modulo 4 es un decodificador dual con proyeccion de vocabulario y puntero jerarquico Top-64, mas un pulidor de fronteras con etiquetas mask.

El entrenamiento combina conjuntos como fineweb-edu, dolmino-mix-1124, OpenThoughts3-1.2M, OpenCodeReasoning, OpenMathReasoning, LongCite-45k y FaithEval. Se menciona el uso de GRPO para el ajuste de razonamiento. El vocabulario es de 30.522 tokens (bert-base-uncased). La model card cita varios papers de referencia (arXiv 2610.14162, 2309.00071, 1704.04368, 2309.15505, 1603.08983), aunque no se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en ingles con planificacion en espacio de conceptos discretos.
- Razonamiento calibrado con enrutamiento epistemico y verificacion de valor.
- Razonamiento de cadena de pensamiento (etiquetas think), segun los tags y datasets de OpenThoughts.
- Generacion de codigo y matematicas, respaldada por los datasets OpenCodeReasoning y OpenMathReasoning.
- Contexto largo mediante YaRN 8x sobre 4096 posiciones base.
- Decodificacion paralela de tokens mediante puntero jerarquico Top-64 y compuerta de copia dinamica.
- Extraccion de caracteristicas (feature-extraction) segun los tags del repositorio.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Generacion de codigo asistida: el modelo puede integrarse en pipelines de desarrollo para completar y razonar sobre fragmentos de codigo, aprovechando el entrenamiento con OpenCodeReasoning y su modo de razonamiento.
- Resolucion de problemas matematicos: el enrutamiento epistemico y la verificacion de valor permiten generar soluciones paso a paso con estimacion de confianza, util en entornos educativos o de evaluacion automatica.
- Analisis de documentos largos: la ventana extendida con YaRN 8x permite procesar contratos, informes o articulos de hasta ~32.000 tokens en una sola pasada.
- Extraccion de caracteristicas para sistemas de recuperacion: el pipeline feature-extraction y el codificador de parches semanticos permiten generar representaciones vectoriales para busqueda semantica.
- Investigacion en arquitecturas alternativas: sirve como referencia para estudiar modelos de conceptos discretos, bucles de equilibrio y decodificacion con puntero frente a transformers autoregresivos.
- Prototipado de razonamiento calibrado: las cabezas de calibracion Brier y verificacion de valor permiten experimentar con estimacion de incertidumbre en respuestas generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,89 GB en bfloat16, segun la model card (verificado en NVIDIA T4, L4 y A100).
- GPU recomendadas: NVIDIA T4, L4 o A100 para bfloat16; cualquier GPU consumer con al menos 8 GB de VRAM podria ejecutar el modelo en bfloat16 o cuantizado.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que se disponga de al menos ~6 GB de VRAM.
- Opciones de despliegue: transformers (libreria principal), llama.cpp u Ollama mediante los pesos GGUF incluidos en el repositorio, y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AetherLoop-3B-Think | 2,89B fisicos / ~3,60B efectivos | 4096 base, ~32K con YaRN | MIT | Arquitectura next-concept con bucles y puntero |
| cl-pncm-2.8b (mismo autor) | ~2,8B | No disponible | MIT (presumible) | Version anterior, sin contexto largo ni CoT |
| Modelos transformer de ~3B | ~3B | 4K-32K segun modelo | Variable | Generacion autoregresiva clasica |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El modelo tiene pocas descargas (102) y cero likes, lo que sugiere una validacion comunitaria muy limitada.
- La arquitectura es experimental (next-concept, bucles de equilibrio, puntero jerarquico) y no cuenta con benchmarks publicados que respalden su rendimiento frente a modelos convencionales.
- Riesgo de alucinacion no cuantificado; las cabezas de calibracion y verificacion de valor estan documentadas pero sin metricas publicas.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones independientes supone un riesgo para produccion.
- El recuento de parametros no esta verificado por la plataforma, segun el aviso del repositorio.
- El tamano del repositorio (35,4 GB) incluye pesos en multiples formatos; conviene revisar que archivos se descargan para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/entity2260/AetherLoop-3B-Think
- Coleccion C-LPNCM: https://huggingface.co/collections/entity2260/c-lpncm-next-concept-modeling
- Modelo anterior: https://huggingface.co/entity2260/cl-pncm-2.8b
- Papers citados: arXiv 2610.14162, arXiv 2309.00071, arXiv 1704.04368, arXiv 2309.15505, arXiv 1603.08983
