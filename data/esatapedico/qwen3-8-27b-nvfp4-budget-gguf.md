# esatapedico/Qwen3.8-27B-NVFP4-BUDGET-GGUF

## Resumen

Qwen3.8-27B-NVFP4-BUDGET-GGUF es una conversión a formato GGUF del modelo Qwen3.8-27B, un modelo denso de 27.000 millones de parámetros con capacidades nativas de visión y lenguaje (VLM). Lo publica el usuario independiente esatapedico, partiendo del checkpoint NVFP4 de Unsloth (unsloth/Qwen3.8-27B-NVFP4), que a su vez deriva del Qwen3.8-27B original. El objetivo declarado es ofrecer la variante de menor huella de memoria de la familia, pensada para servir el modelo en una única GPU Blackwell de 16 GB de VRAM.

La arquitectura combina capas de atención híbrida (Gated DeltaNet más Gated Attention) en una pila de 64 capas, con una longitud de contexto nativa de 262.144 tokens. El repositorio contiene dos ficheros: BUDGET (lm_head en Q3_K y embeddings en Q2_K, 14,72 GB) y STARVED (todo Q2_K, 14,59 GB). Ambos comparten un backbone NVFP4 de 448 tensores byte a byte idéntico al del resto de la familia y prescinden de la cabeza MTP de decodificación especulativa.

Su relevancia actual radica en que demuestra que un modelo multimodal de 27B con contexto de 256k puede ejecutarse en hardware de consumo Blackwell mediante cuantización NVFP4, a cambio de sacrificar precisión en las capas de atención y en las cabezas de salida. Es material de referencia para quien prioriza encaje en VRAM sobre calidad máxima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: Gated DeltaNet + Gated Attention, 64 capas |
| Parámetros totales | 26.895.999.080 (26,9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | NVFP4 (backbone), Q3_K / Q2_K (lm_head y token embedding según variante) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1.187 tensores; 1.467 tras la re-publicación con companions `.scale`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas que intercala mecanismos de Gated DeltaNet y Gated Attention, una disposición híbrida que busca reducir el coste computacional y de memoria en contextos largos frente a la atención completa tradicional. La ventana nativa alcanza los 262.144 tokens. El modelo es un VLM nativo: procesa imágenes y vídeo además de texto, mediante un proyector multimodal que en estos GGUF se carga por separado con `--mmproj`.

La conversión parte del checkpoint NVFP4 de Unsloth, que ya representa una cuantización de origen (el autor indica que el checkpoint fuente está en F8 y la ruta de atención se recuantiza de nuevo a NVFP4, un segundo paso de cuantización). Sobre ese backbone de 448 tensores se fijan las cabezas: en BUDGET, lm_head en Q3_K y token embedding en Q2_K; en STARVED, ambas en Q2_K. Se elimina la cabeza MTP de predicción especulativa (`qwen35.nextn_predict_layers=0`), de modo que los ficheros cargan en cualquier build de llama.cpp sin la ruta `draft-mtp`. No se documentan en la información disponible los datos de entrenamiento originales (número de tokens, composición del corpus, uso de RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y vídeo como VLM nativo (requiere cargar el proyector `mmproj-BF16.gguf` con `--mmproj`).
- Contexto largo de hasta 262.144 tokens nativos.
- Soporte multilingüe (etiquetado como multilingüe, con inglés como idioma principal declarado).
- Compatible con endpoints y con el ecosistema llama.cpp.
- Funcionamiento en modo solo texto si se omite el proyector, liberando aproximadamente 1 GB de VRAM.
- No incluye decodificación especulativa (cabeza MTP eliminada), por lo que no hay aceleración por drafter.

## Casos de uso

- Procesamiento de documentos largos en una sola GPU de 16 GB: el contexto de 262k tokens permite ingerir contratos, informes o bases de código extensas sin trocear, con el fichero BUDGET como opción de mayor calidad dentro de esta familia.
- Análisis de imágenes y vídeo en local: con el proyector multimodal cargado, sirve para describir contenido visual, extraer texto de capturas o resumir secuencias de vídeo en estaciones de trabajo con una RTX 5070 Ti.
- Asistente conversacional autoalojado: el modelo mantiene diálogos multi-turno con contexto amplio y encaja en un único equipo de consumo, útil para prototipos de atención al cliente sin coste de API.
- Generación y revisión de código en entornos con VRAM limitada: permite integrar un modelo de 27B en pipelines locales de CI o herramientas de desarrollo cuando no se dispone de GPU de centro de datos.
- Investigación sobre cuantización extrema: los dos niveles (BUDGET y STARVED) permiten medir empíricamente el coste de calidad de bajar lm_head y embeddings a Q2_K frente a Q3_K.
- Despliegue de referencia para validar NVFP4 en Blackwell: sirve para probar el rendimiento de NVFP4 en sm_120 con llama.cpp antes de escalar a variantes mayores de la familia.
- Procesamiento por lotes de texto a gran escala en hardware de consumo: con aproximadamente 27 t/s de decodificación, es viable para tareas asíncronas donde la latencia no es crítica.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (contexto de 32k, KV en q4_0, una RTX 5070 Ti de 16 GB, documento fuente de 28k tokens, `max_tokens` 2000, ejecución única e indicativa):

| Tier | Prefill (t/s) | Decode (t/s) | Tiempo por petición (s) | distinct_ratio |
|---|---|---|---|---|
| BUDGET (Q3_K / Q2_K) | 2287,3 | 27,05 | 126,5 | 0,9877 |
| STARVED (Q2_K / Q2_K) | 2289,2 | 27,37 | 98,7 | 1,0 |

Calidad de tarea (suite unificada, 2026-11-11):

| Tier | Tamaño | MMLU (n=1000) | GSM8K (n=200) | PPL |
|---|---|---|---|---|
| STARVED | 14,59 GB | 79,56% | 0,915 | 3,7429 |
| BUDGET | 14,72 GB | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible en la información proporcionada |

El autor advierte que las cifras de prefill son medias que se degradan al crecer el contexto y no son comparables con mediciones hechas en otras condiciones. Los resultados de MMLU y GSM8K del tier BUDGET no aparecen completos en la información disponible.

## Requisitos de hardware

- VRAM estimada: BUDGET alcanza un pico de 15,9 GiB; STARVED, 15,7 GiB, en sondas de una sola GPU de 16 GB.
- GPU recomendadas: RTX 5070 Ti (16 GB, Blackwell sm_120) validada por el autor; cualquier GPU Blackwell con 16 GB o más. Para mayor margen de contexto, GPU con 24 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas Blackwell de 16 GB. En arquitecturas anteriores, NVFP4 no está soportado de forma nativa y conviene recurrir a las variantes GGUF estándar de Unsloth.
- Opciones de despliegue: llama.cpp (builds posteriores al PR #28898 para la re-publicación con companions `.scale`); compatible con endpoints. Para visión, cargar `mmproj-BF16.gguf` con `--mmproj`.
- Latencia y throughput: aproximadamente 27 t/s de decodificación y unas 2288 t/s de prefill medio a 32k de contexto en RTX 5070 Ti; el tiempo por petición ronda los 99-127 segundos con 28k tokens de entrada y 2000 de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVFP4-BUDGET (este) | 26,9B | 262.144 | GGUF, NVFP4 + Q3_K/Q2_K | Apache 2.0 | Sin cabeza MTP; cabe en 16 GB Blackwell |
| Qwen3.8-27B-NVFP4-STARVED | 26,9B | 262.144 | GGUF, NVFP4 + Q2_K | Apache 2.0 | Misma familia, menor tamaño, misma velocidad aproximada |
| Qwen3.8-27B-NVFP4-MTP (familia del autor) | 26,9B | 262.144 | GGUF con cabeza MTP | Apache 2.0 | Decodificación especulativa; mayor huella de VRAM |
| unsloth/Qwen3.8-27B-GGUF | 26,9B | 262.144 | GGUF estándar (no NVFP4) | Apache 2.0 | Alternativa para GPU no Blackwell; proyector byte a byte idéntico |

No se dispone en la información proporcionada de comparaciones con modelos de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- Pérdida de precisión acumulada: la atención se recuantiza a NVFP4 desde el checkpoint F8 de origen y las cabezas se fijan a Q2_K o Q3_K, lo que introduce degradación frente a los tiers mayores de la familia.
- Sin decodificación especulativa: la cabeza MTP se ha eliminado, de modo que no se beneficia de la aceleración por drafter.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización agresiva de las cabezas puede incrementarlo, especialmente en el tier STARVED.
- Idiomas: la model card declara inglés y multilingüe, pero no detalla la cobertura ni la calidad por idioma; el castellano no está verificado de forma específica.
- La visión requiere cargar el proyector desde otro repositorio (MTP) y consume aproximadamente 1 GB adicional de VRAM.
- Compatibilidad de builds: los ficheros re-publicados con companions `.scale` requieren versiones de llama.cpp posteriores al PR #28898.
- Las métricas publicadas son de ejecución única en hardware concreto y el propio autor las califica de indicativas; no deben extrapolarse a otros entornos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen y del checkpoint de Unsloth.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-NVFP4-BUDGET-GGUF
- Repositorio de la familia con MTP: https://huggingface.co/esatapedico/Qwen3.8-27B-NVFP4-MTP-GGUF
- Checkpoint base NVFP4: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Sitio del autor: https://www.esatapedico.com
