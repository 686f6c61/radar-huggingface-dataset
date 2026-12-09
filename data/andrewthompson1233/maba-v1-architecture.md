# AndrewThompson1233/maba-v1-architecture

## Resumen

Maba v1 es una arquitectura de red neuronal de tipo híbrido lineal-recurrente publicada por AndrewThompson1233. No se distribuye como un modelo entrenado listo para usar, sino como la especificación oficial, la topología de escalado y la implementación de referencia de una familia de modelos que abarca desde 100M hasta 30B de parámetros. Su objetivo es resolver el compromiso clásico entre los transformers puros, que escalan en memoria y cómputo de forma cuadrática con la longitud de secuencia (O(N²)), y las RNN lineales y los modelos de espacio de estados, que mantienen un estado constante (O(1)) pero rinden peor en el recuerdo asociativo sobre horizontes largos.

La propuesta combina bloques de recurrencia lineal Gated DeltaNet de segunda generación (GDN-2) con bloques de atención con consultas agrupadas (GQA) en una proporción 3:1. Además, incorpora dos innovaciones destacables: un reciclaje físico de bloques en dos pasadas, que produce 40 capas efectivas con un presupuesto de 20 bloques, y cabezas nativas de predicción multi-token (MTP) para decodificación especulativa sin modelos auxiliares externos.

El checkpoint de referencia es un modelo de 101M de parámetros, con pesos publicados en un repositorio separado y evaluaciones en ARC, HellaSwag y Story Cloze. La relevancia actual radica en que propone una receta concreta para reducir drásticamente el coste del caché KV en contextos largos (hasta un 76% menos a 4k tokens) manteniendo la capacidad de recuperación exacta que aporta la atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida lineal-recurrente: 75% GDN-2 + 25% GQA, con reciclaje de bloques en 2 pasadas y MTP |
| Parametros totales | 101.177.984 en el modelo de referencia; la familia cubre 100M, 1B, 3B, 7B y 30B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens documentados en las tablas de caché; contexto nativo de entrenamiento no disponible |
| Tipos de cuantizacion | FP32, BF16/FP16, INT8, INT4 (GPTQ/AWQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors; implementación de referencia en PyTorch y C++ con AVX2 |

## Arquitectura y entrenamiento

La arquitectura se organiza en 20 bloques físicos con una proporción macro de 3:1: 15 bloques de recurrencia lineal GDN-2 y 5 bloques de atención GQA. Los bloques GDN-2 actualizan una matriz de estado recurrente dependiente de la entrada con memoria O(1) por paso y compuertas dinámicas; los bloques GQA aportan recuperación asociativa exacta y enrutamiento entre contextos con una compresión de 4:1 entre consultas y pares clave-valor. Cada bloque incluye una FFN SwiGLU, normalización RMSNorm y codificación posicional RoPE.

El reciclaje físico de bloques en dos pasadas hace pasar las representaciones de los tokens por los 20 bloques dos veces, con condicionamiento posicional por índice de capa, lo que da 40 capas efectivas sin aumentar el número de parámetros. La predicción multi-token integrada añade cabezas especulativas (k=2) que verifican tokens posteriores durante la generación, de modo que la decodificación especulativa no requiere un modelo acompañante. El desglose exacto de parámetros del modelo de 101M es: 4.194.304 en embeddings factorizados (rango 128 sobre dimensión 640), 163.840 en proyecciones de embedding, 74.803.200 en los 15 bloques GDN-2, 21.523.840 en los 5 bloques GQA, 640 en la RMSNorm final y 492.160 en la cabeza MTP auxiliar.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card se centra en la especificación arquitectónica y remite a un repositorio aparte para los pesos y las evaluaciones.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa nativa mediante cabezas MTP (k=2).
- Modelado de secuencias largas con coste de caché reducido: el estado recurrente GDN-2 es constante (1,17 MB) independientemente de la longitud.
- Recuperación asociativa exacta y enrutamiento entre contextos gracias a los bloques GQA intercalados.
- Razonamiento multi-paso implícito en la profundidad efectiva de 40 capas lograda con 20 bloques físicos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.
- Multilingüismo: limitado al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Procesamiento de documentos largos con memoria acotada: el modelo puede ingerir secuencias de hasta 128k tokens con un caché total de 321,17 MB frente a 1.344 MB de una atención pura equivalente, lo que lo hace adecuado para resumen y extracción sobre contratos o informes extensos.
- Inferencia en dispositivos de borde: con cuantización INT4 los pesos ocupan 48,25 MB y en INT8 96,49 MB, lo que permite desplegar el modelo de 101M en móviles o microcontroladores para clasificación y generación corta.
- Servicio de generación con latencia baja: la decodificación especulativa integrada con k=2 acelera la generación sin necesidad de gestionar un modelo borrador separado en el pipeline.
- Investigación en arquitecturas eficientes: sirve como banco de pruebas reproducible para comparar recurrencia lineal frente a atención pura con el mismo presupuesto de parámetros, gracias a la implementación de referencia en PyTorch y C++ con AVX2.
- Sistemas de agentes con historial conversacional prolongado: el estado recurrente constante evita que el coste de memoria crezca con cada turno de la conversación.
- Prototipado de modelos de escalado intermedio: la topología de escalado documentada para 1B, 3B, 7B y 30B permite extrapolar la receta a tamaños mayores para experimentos de ajuste fino.
- Procesamiento por lotes en GPU de consumo: el reducido peso en BF16 (192,98 MB) deja margen para lotes grandes en tarjetas con 8-24 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las evaluaciones en ARC, HellaSwag y Story Cloze se publican en el repositorio del checkpoint (AndrewThompson1233/maba-101m), pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM para pesos del modelo de 101M: 385,96 MB en FP32, 192,98 MB en BF16/FP16, 96,49 MB en INT8 y 48,25 MB en INT4.
- VRAM adicional para caché: entre 3,67 MB a 1k tokens y 321,17 MB a 128k tokens (GQA más estado GDN-2 constante de 1,17 MB).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM para el modelo de referencia en BF16; para los tamaños de 7B y 30B de la familia se requerirían configuraciones multigpu o GPUs de datacenter (A100, H100), si bien no se detallan requisitos específicos para esos tamaños.
- GPU de consumo: el modelo de 101M cabe holgadamente en cualquier RTX, e incluso en iGPU y dispositivos embebidos con cuantización INT4.
- Opciones de despliegue: la información disponible cita PyTorch (transformers) y una implementación en C++ con AVX2; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Métrica | Maba v1.1 | Qwen 3.8 | Qwen 3.8 Flash Next | MiniCPM5 |
|---|---|---|---|---|
| Presupuesto de parámetros | ~101M | ~101M | ~101M | ~101M |
| Ratio de cómputo central | 95,21% | 75,00% | 74,99% | 79,20% |
| Proporción de recurrencia | 75% (GDN-2) | 75% (GDN) | 75% (GDN) | 0% (atención pura) |
| Proporción de atención cuadrática | 25% (GQA) | 25% (GQA) | 25% (QSA dispersa) | 100% (GQA) |
| Bloques físicos | 20 | 20 | 20 | 28 |
| Profundidad efectiva | 40 capas | 20 capas | 20 capas | 28 capas |
| Caché KV a 4k tokens | 10,0 MB (-76,2%) | 10,0 MB (-76,2%) | no disponible | no disponible |

La comparativa procede de la propia model card del autor y está truncada en el material disponible para las columnas de Qwen 3.8 Flash Next y MiniCPM5. Las diferencias clave de Maba v1.1 frente a las alternativas son la profundidad efectiva duplicada por el reciclaje de bloques y la incorporación nativa de MTP.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados, sino la especificación arquitectónica y la implementación de referencia; para inferencia real hay que acudir al checkpoint separado maba-101m.
- Solo se declara soporte de inglés, lo que limita su uso en aplicaciones en castellano u otros idiomas.
- No hay datos publicados sobre sesgos, tasas de alucinación ni robustez en dominios específicos.
- El contexto nativo de entrenamiento no está documentado; las tablas de caché llegan a 128k tokens, pero eso no garantiza calidad de recuperación a esas longitudes.
- No se confirma compatibilidad con los principales motores de inferencia (vLLM, llama.cpp, TGI), lo que puede complicar el despliegue en producción.
- La licencia MIT permite uso comercial sin restricciones, pero al tratarse de una arquitectura sin evaluaciones publicadas en el material disponible, conviene validar el rendimiento empírico antes de adoptarla.
- Los resultados de la comparativa proceden del propio autor y no han sido verificados de forma independiente en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AndrewThompson1233/maba-v1-architecture
- Checkpoint de referencia (101M): https://huggingface.co/AndrewThompson1233/maba-101m
- Arquitectura Maba v2 (atención latente dispersa con contexto de un millón de tokens): https://github.com/AndrewThompson1233/maba-v2-architecture
- Logo del proyecto: https://huggingface.co/AndrewThompson1233/maba-v1-architecture/resolve/main/assets/logo.svg
- Comparativa de arquitecturas: https://huggingface.co/AndrewThompson1233/maba-v1-architecture/resolve/main/assets/architecture_comparison.svg
