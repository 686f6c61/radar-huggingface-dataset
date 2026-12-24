# JilapiAi/Qwen-3.5-All-Devices-GGUF

## Resumen

JilapiAi/Qwen-3.5-All-Devices-GGUF es un repositorio índice alojado en Hugging Face por el usuario JilapiAi que recopila enlaces directos a cuantizaciones GGUF de toda la familia Qwen 3.5, desde el modelo de 0,8B hasta el MoE de 397B-A17B. No contiene pesos propios: cada fila de la tabla enlaza al repositorio original en Hugging Face (versiones oficiales de Unsloth y versiones abliteradas de mradermacher), de modo que el usuario selecciona el fichero según su presupuesto de RAM o VRAM y lo descarga desde la fuente correspondiente.

El interés del repositorio radica en su utilidad práctica para despliegue local: organiza los ficheros por dispositivo objetivo (desde un móvil con 4 GB de RAM hasta un servidor con 128 GB o más), indica el tamaño real en GB decimales de cada cuantización (Q4_K_M, Q8_0, Q3_K_M, Q6_K, UD-IQ2_XXS, Q2_K) y ofrece, para cada configuración, tanto la versión oficial como la versión abliterada que reduce los rechazos. También documenta la existencia de ficheros de visión (`mmproj`) compatibles para las variantes multimodales.

La familia Qwen 3.5, base de todos los modelos enlazados, está publicada bajo licencia Apache 2.0 e incluye variantes densas (0,8B, 2B, 4B, 9B, 27B) y variantes MoE (35B-A3B, 122B-A10B y 397B-A17B). El repositorio fue creado el 24 de diciembre de 2026 y a fecha de esta ficha registra 0 descargas y 0 likes, por lo que debe considerarse un recurso de catalogación reciente y no validado por la comunidad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (los modelos base Qwen 3.5 son transformers; las variantes 35B-A3B, 122B-A10B y 397B-A17B son MoE según la model card) |
| Parámetros totales | Familia completa: 0,8B, 2B, 4B, 9B, 27B, 35B-A3B, 122B-A10B y 397B-A17B |
| Parámetros activos | 3B en 35B-A3B, 10B en 122B-A10B y 17B en 397B-A17B (según nomenclatura de los modelos base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q4_K_M, Q8_0, Q3_K_M, Q6_K, Q5_K_M, UD-IQ2_XXS, Q2_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni proceso de entrenamiento propios: es un catálogo de enlaces a cuantizaciones GGUF derivadas de los modelos Qwen 3.5 publicados por Qwen (Alibaba) en las variantes 0,8B, 2B, 4B, 9B, 27B, 35B-A3B, 122B-A10B y 397B-A17B. La model card indica que los modelos MoE necesitan memoria para el fichero completo aunque solo una parte se active por token, y que existen ficheros de visión `mmproj` para que las variantes multimodales puedan procesar imágenes.

Las cuantizaciones enlazadas provienen de dos fuentes: los repositorios oficiales de Unsloth (`unsloth/Qwen3.5-*-GGUF`), con cuantizaciones dinámicas tipo UD-IQ2_XXS y estándar K-quants, y los repositorios abliterados de mradermacher (`mradermacher/Huihui-Qwen3.5-*-abliterated-GGUF`). La versión abliterada aplica una modificación de los pesos para reducir los rechazos del modelo; la propia model card advierte de que esta reducción no garantiza cero rechazos. No se indican datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto e inferencia local mediante llama.cpp en dispositivos que van desde un móvil con 4 GB de RAM hasta servidores con 128 GB o más.
- Lectura de imágenes en las variantes que dispongan del fichero de visión `mmproj` correspondiente, según indica la model card.
- Cuantizaciones múltiples para ajustar el equilibrio entre calidad y memoria: desde Q2_K y UD-IQ2_XXS (mínimo consumo) hasta Q8_0 (máxima fidelidad).
- Variantes abliteradas con menor tasa de rechazos para casos de uso con requisitos de contenido más permisivos.
- Modelos MoE con activación parcial por token (35B-A3B, 122B-A10B, 397B-A17B) para obtener capacidad de un modelo grande con coste computacional reducido por token.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo de razonamiento ni multilingüismo específicas de estas cuantizaciones.

## Casos de uso

- Inferencia local en móviles de gama baja: usar Qwen3.5 0.8B en Q4_K_M (0,53 GB) o Q8_0 (0,81 GB) con llama.cpp en un dispositivo Android con 4 GB de RAM y entre 1,5 y 2,8 GB libres, para asistentes de texto sin conexión.
- Asistente de escritorio en portátiles antiguos: Qwen3.5 4B en Q4_K_M (2,74 GB) o Q6_K (3,53 GB) sobre equipos con 8 GB de RAM, como corrector de texto, resumen de documentos o generador de borradores.
- Estación de trabajo con GPU de 8-12 GB: Qwen3.5 9B en Q4_K_M (5,68 GB) o Q8_0 (9,53 GB) para tareas de generación de código y análisis de texto con una calidad sensiblemente superior a los modelos de 2B.
- Servidor con 16-24 GB de VRAM o Mac de 32 GB: Qwen3.5 27B en Q4_K_M (16,74 GB) para aplicaciones de razonamiento y generación de código en producción local.
- Experimentación con MoE en hardware limitado: Qwen3.5 35B-A3B en UD-IQ2_XXS (10,66 GB) permite probar un modelo MoE de 35B en una GPU de 12-16 GB, aprovechando que solo 3B parámetros se activan por token.
- Análisis de imágenes en local: descargar el fichero `mmproj` correspondiente junto con la cuantización elegida para habilitar la lectura de imágenes en las variantes de visión de Qwen 3.5.
- Evaluación de modelos abliterados: comparar la versión oficial y la abliterada del mismo tamaño y cuantización para medir el impacto de la abliteración en calidad y tasa de rechazos en un caso de uso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima según cuantización y tamaño (datos de la model card, en GB decimales):
  - 0,8B: Q4_K_M 0,53 GB; Q8_0 0,81 GB.
  - 2B: Q4_K_M 1,28 GB; Q8_0 2,01 GB.
  - 4B: Q3_K_M 2,29 GB; Q4_K_M 2,74 GB; Q6_K 3,53 GB.
  - 9B: UD-IQ2_XXS 3,19 GB; Q4_K_M 5,68 GB; Q5_K_M 6,58 GB; Q8_0 9,53 GB.
  - 27B: UD-IQ2_XXS 8,57 GB; Q4_K_M 16,74 GB.
  - 35B-A3B (MoE): UD-IQ2_XXS 10,66 GB.
- Caben en GPU de consumo: 0,8B, 2B y 4B en cualquier GPU con 4-6 GB de VRAM; 9B en GPUs de 8-12 GB (Q4_K_M, Q5_K_M); 27B Q4_K_M en GPUs de 16-24 GB o Mac de 32 GB; 35B-A3B UD-IQ2_XXS en GPUs de 12-16 GB.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible; la model card clasifica por memoria disponible del dispositivo.
- Los modelos MoE (35B-A3B, 122B-A10B, 397B-A17B) requieren memoria para el fichero completo aunque solo una fracción de parámetros se active por token.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | JilapiAi/Qwen-3.5-All-Devices-GGUF | unsloth/Qwen3.5-*-GGUF | mradermacher/Huihui-Qwen3.5-*-abliterated-GGUF |
|---|---|---|---|
| Tipo de repositorio | Índice de enlaces | Pesos GGUF oficiales | Pesos GGUF abliterados |
| Pesos propios | No (enlaza a terceros) | Sí | Sí |
| Tamaños cubiertos | 0,8B a 397B-A17B | 0,8B a 397B-A17B | 0,8B a 397B-A17B |
| Cuantizaciones | Catálogo de Q2_K a Q8_0 | UD-IQ2_XXS y K-quants | Q2_K a Q8_0 |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Descargas / likes | 0 / 0 | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no aloja pesos: depende por completo de que los repositorios de terceros (Unsloth, mradermacher) sigan disponibles; si esos enlaces cambian o se eliminan, el catálogo queda inutilizable.
- Registra 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación de la comunidad sobre la exactitud de los enlaces ni de los tamaños indicados.
- Las versiones abliteradas reducen los rechazos pero no los eliminan, según la propia model card; además, la abliteración puede degradar la calidad del modelo y eliminar salvaguardas de seguridad, lo que exige revisión antes de usar en producción.
- Los modelos MoE requieren memoria para el fichero completo pese a activar solo una parte de los parámetros por token; el ahorro es de cómputo, no de memoria.
- Las cuantizaciones de baja precisión (Q2_K, UD-IQ2_XXS) implican pérdida de calidad frente a Q4_K_M o Q8_0, especialmente en modelos pequeños como 0,8B o 2B.
- No se documentan idiomas soportados, longitud de contexto ni resultados de benchmarks en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse en cada repositorio enlazado, especialmente en las versiones abliteradas.
- El catálogo no incluye hashes ni verificación de integridad de los ficheros descargados desde los enlaces externos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JilapiAi/Qwen-3.5-All-Devices-GGUF
- Cuantizaciones oficiales (0,8B): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Cuantizaciones oficiales (2B): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Cuantizaciones oficiales (4B): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Cuantizaciones oficiales (9B): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Cuantizaciones oficiales (27B): https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Cuantizaciones oficiales (35B-A3B): https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Cuantizaciones abliteradas (0,8B): https://huggingface.co/mradermacher/Huihui-Qwen3.5-0.8B-abliterated-GGUF
- Cuantizaciones abliteradas (2B): https://huggingface.co/mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF
- Cuantizaciones abliteradas (4B): https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF
- Cuantizaciones abliteradas (9B): https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF
- Cuantizaciones abliteradas (27B): https://huggingface.co/mradermacher/Huihui-Qwen3.5-27B-abliterated-GGUF
- Cuantizaciones abliteradas (35B-A3B): https://huggingface.co/mradermacher/Huihui-Qwen3.5-35B-A3B-abliterated-GGUF
- Modelos base Qwen 3.5 (0,8B a 397B-A17B): https://huggingface.co/Qwen (repositorios `Qwen/Qwen3.5-0.8B`, `Qwen/Qwen3.5-2B`, `Qwen/Qwen3.5-4B`, `Qwen/Qwen3.5-9B`, `Qwen/Qwen3.5-27B`, `Qwen/Qwen3.5-35B-A3B`, `Qwen/Qwen3.5-122B-A10B`, `Qwen/Qwen3.5-397B-A17B`); URLs completas no verificadas en la información disponible.
