# Midnightshark/BReC-DM6L-v2-50M-Instruct

## Resumen

BReC-DM6L-v2-50M-Instruct es un modelo de lenguaje compacto de 60,69 millones de parámetros totales (51,00 M activos según el autor) desarrollado por Midnightshark. Se trata del checkpoint post-entrenado con SFT v5 sobre el modelo base BReC-DM6L-v2-50M, y su propósito es muy específico: la recuperación de información en documentos largos (document QA y needle-in-a-haystack) con contexto extenso. El modelo se distribuye en formato safetensors en bfloat16 y está implementado en PyTorch.

La propuesta central del modelo es la extrapolación de contexto zero-shot: aunque se entrenó estrictamente con ventanas de hasta 1,65 KB, el autor reporta que mantiene un rendimiento alto de recuperación hasta 32 KB (16 veces la longitud de entrenamiento). Esta característica lo posiciona como una demostración de arquitectura y una herramienta de retrieval acotado, no como un asistente conversacional general.

Es relevante ahora por su tamaño reducido (0,1 GB de repositorio), su licencia Apache 2.0 permisiva y su enfoque en un caso de uso concreto donde los modelos grandes resultan sobredimensionados. El autor es explícito al acotar su alcance: modelo de demostración de recuperación documental fundamentada y de arquitectura, entrenado con aproximadamente 0,51 mil millones de tokens de preentrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (implementación propia en PyTorch, módulo `brec_dm6l_v2_torch`) |
| Parámetros totales | 60.688.593 |
| Parámetros activos | 51.000.000 (según el autor; no se especifica si es MoE) |
| Longitud de contexto | Entrenamiento hasta 1,65 KB; extrapolación zero-shot reportada hasta 32 KB; `global_cap` de 13.312 tokens en el motor de ejemplo |
| Tipos de cuantización | no disponible (pesos en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es una implementación propia en PyTorch (`BReCDM6LV250MTorch`) con una configuración definida en `config.json` y un motor de inferencia estático (`StaticBReCDM6LV2TorchEngine`) que gestiona el estado KV y un límite global de 13.312 tokens. No se detalla en la información disponible si la arquitectura es un transformer estándar, un modelo de estado recurrente o una variante híbrida; el autor la enmarca dentro de la familia BReC-DM6L, pero no publica los detalles internos en la model card.

El post-entrenamiento consistió en SFT v5 con 1.200 pasos, un 50 % de replay de preentrenamiento y ventanas de Q&A documental y recuperación clave-valor de hasta 1,65 KB, sin solapamiento con las claves ni el relleno de evaluación. El preentrenamiento acumula aproximadamente 0,51 mil millones de tokens. El resultado reportado es una extrapolación zero-shot a 32 KB con un consumo de KV de aproximadamente 2,24 MB a 8 KB de contexto. No se menciona uso de RLHF ni DPO.

## Capacidades

- Recuperación de información en documentos largos (document QA) con contexto de hasta 32 KB en zero-shot.
- Recuperación de passkey (clave-valor) con precisión reportada del 100 % hasta 8 KB y en pruebas de needle-in-a-haystack con distractores.
- Razonamiento sobre un único documento fundamentado, con formato de prompt estructurado (`### User`, `### Assistant`, `### End`).
- Generación de texto limitada: el modelo está diseñado para respuestas cortas y fundamentadas, no para chat abierto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: identificación de algoritmos (Zero-Leak 1500M Algo ID reportado al 99,0 %), modo de contexto largo con motor de estado KV estático.

## Casos de uso

- Recuperación de campos en registros estructurados: el modelo responde a preguntas del tipo "¿cuál es el valor de X?" sobre registros embebidos en el prompt, como muestra el ejemplo de la model card con `orbital_relay_code`. Es adecuado por su entrenamiento específico en Q&A clave-valor.
- Búsqueda de agujas en documentos largos: localizar un dato concreto entre distractores en documentos de hasta 32 KB. El autor reporta 100 % de acierto en la prueba de needle con distractores a 32 KB.
- Extracción de datos de contratos o formularios: dado un documento de una o dos páginas (dentro del rango de 1-8 KB), extraer campos concretos con respuesta corta y verificable.
- Preprocesado en pipelines de RAG: usar el modelo como extractor ligero de respuestas sobre fragmentos ya recuperados, reduciendo el coste frente a un LLM grande en la fase final de generación.
- Demostración educativa de extrapolación de contexto: servir como caso de estudio reproducible en Colab para mostrar cómo un modelo de 60 M de parámetros generaliza a 16 veces su longitud de entrenamiento.
- Pruebas de arquitectura y ablaciones: por su tamaño (0,1 GB) y licencia Apache 2.0, es viable para experimentar con motores de inferencia estáticos y gestión de KV en hardware modesto.
- Clasificación o etiquetado acotado de documentos cortos en inglés, aprovechando su capacidad de identificar algoritmos (Algo ID) con alta precisión reportada.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (SFT v5 frente a v1 SFT v4):

| Contexto | Múltiplo de 2 KB | Passkey48 EM | Needle con distractor (v2 / v1) | Doc Q&A lenguaje natural (v2 / v1) |
|---|---|---|---|---|
| 1K | 0,5x | 100,0 % | 100,0 % / 87,5 % | 100,0 % / 100,0 % |
| 4K | 2x | 100,0 % | 100,0 % / 100,0 % | 100,0 % / 100,0 % |
| 8K | 4x | 100,0 % | 100,0 % / 100,0 % | 100,0 % / 50,0 % |
| 16K | 8x | — | 100,0 % / 75,0 % | 93,8 % / 75,0 % |
| 32K | 16x | — | 100,0 % / 6,2 % | 81,2 % / 25,0 % |

Benchmarks externos post-SFT (M62):

| Benchmark | Resultado |
|---|---|
| WikiText-103 (perplejidad) | 1,4674 (-0,0708 frente a v1 Instruct) |
| ARC-Easy ByteNorm | 37,4 % |
| HellaSwag-1k (raw) | 32,0 % |
| PIQA-1k | 59,0 % |
| Zero-Leak 1500M Algo ID | 99,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (60,69 M de parámetros ≈ 121 MB de pesos) más el estado KV, que el autor cifra en ~2,24 MB a 8 KB de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1650 o superior) e incluso en CPU para contextos moderados.
- Opciones de despliegue: el autor proporciona un motor propio en PyTorch (`StaticBReCDM6LV2TorchEngine`) cargado con `safetensors` y `tokenizers`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BReC-DM6L-v2-50M-Instruct | 60,69 M | 1,65 KB entrenamiento / 32 KB zero-shot | Document QA y retrieval | Apache 2.0 | Hugging Face |
| BReC-DM6L-50M-Instruct (v1) | ~50 M (no confirmado) | Menor extrapolación (6,2 % needle a 32 KB) | Document QA y retrieval | Apache 2.0 | Hugging Face |
| BReC-DM6L-v2-50M (base) | 60,43 M | Base sin SFT | Preentrenamiento | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El propio autor indica que no es un asistente conversacional de propósito general: está diseñado como modelo de demostración de recuperación documental fundamentada.
- Entrenado solo en inglés; no hay evidencia de rendimiento en otros idiomas.
- Ventana de entrenamiento muy corta (1,65 KB): la extrapolación a 32 KB se reporta como zero-shot y puede degradarse fuera de las condiciones de evaluación del autor.
- Riesgo de alucinación en preguntas fuera del documento o cuando la respuesta no está presente; no se documentan mecanismos de abstención.
- Sesgos conocidos: no documentados en la información disponible.
- Rendimiento bajo en benchmarks generales (ARC-Easy 37,4 %, HellaSwag 32,0 %, PIQA 59,0 %), coherente con su tamaño y especialización.
- La licencia Apache 2.0 permite uso comercial, pero el alcance funcional real es limitado y conviene validarlo en el dominio concreto antes de producción.
- El motor de inferencia es propio y no estándar; la integración requiere cargar el módulo `brec_dm6l_v2_torch` desde el repositorio, lo que añade fricción frente a pesos compatibles con transformers.
- El límite `global_cap` de 13.312 tokens del motor de ejemplo condiciona el contexto efectivo en despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Midnightshark/BReC-DM6L-v2-50M-Instruct
- Checkpoint base v2: https://huggingface.co/Midnightshark/BReC-DM6L-v2-50M
- Generación anterior v1 Instruct: https://huggingface.co/Midnightshark/BReC-DM6L-50M-Instruct
- Repositorio GitHub: https://github.com/Mid-NIGHTSHARK/BReC-DM6L
- Demo interactiva en Google Colab: https://colab.research.google.com/github/Mid-NIGHTSHARK/BReC-DM6L/blob/main/export/BReC_DM6L_v2_50M_Demo.ipynb
