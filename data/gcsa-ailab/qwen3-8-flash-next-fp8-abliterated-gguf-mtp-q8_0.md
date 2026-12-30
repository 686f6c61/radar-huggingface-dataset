# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0 es un repositorio de pesos auxiliares, no un modelo autónomo. Lo publica GCSA-AiLab el 16 de diciembre de 2026 y deriva de Qwen/Qwen3.8-Flash-Next, un modelo experimental multimodal de Qwen que anticipa la arquitectura de Qwen4. En concreto contiene únicamente los pesos de predicción multi-token (MTP) cuantizados en Q8_0, pensados para usarse como componente lateral de decodificación especulativa junto al modelo principal.

El modelo base es un transformer híbrido de mezcla de expertos (MoE) con 48 capas: el tronco lingüístico tiene 125 000 millones de parámetros de los que se activan 6000 millones por token, más 51 000 millones en un componente de embeddings de n-gramas y 4000 millones en el módulo MTP. Su ventana nativa es de 262 144 tokens, ampliable hasta 1 000 000 con YaRN, y acepta texto, imágenes y vídeo.

La relevancia de esta versión concreta radica en dos modificaciones: la variante "Abliterated" (Abliterix), que reduce el filtrado de rechazo del modelo original, y el empaquetado Q8_0 de los pesos MTP, que acelera la generación si el runtime dispone de soporte para la arquitectura `qwen4exp`. El repositorio ocupa 4,1 GB, de los cuales 3,858 GiB corresponden a los archivos de esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 48 capas con atención dispersa, n-gram embeddings y módulo de predicción multi-token (MTP) |
| Parametros totales | 125 000 millones en el tronco lingüístico (modelo base); el repositorio solo contiene pesos MTP parciales |
| Parametros activos | 6000 millones por token (modelo base) |
| Longitud de contexto | 262 144 tokens nativos; hasta 1 000 000 con YaRN |
| Tipos de cuantizacion | Q8_0 (este repositorio); el modelo base ofrece además variantes FP8, MLX y otras cuantizaciones GGUF |
| Idiomas soportados | Multilingüe |
| Licencia | qwen-community-license-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (este repositorio, archivo `mtp-Qwen3.8-Flash-Next-Abliterix-Direct-Q8_0.gguf`); el base usa FP8 y safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es una mezcla de expertos de 48 capas con atención dispersa por bloques: selecciona pasajes relevantes en bloques pequeños para reducir el coste de procesar entradas largas. El tronco lingüístico suma 125 000 millones de parámetros con 6000 millones activos por token, a los que se añaden 51 000 millones de parámetros en embeddings de n-gramas y 4000 millones dedicados a la predicción multi-token (MTP). Esa rama MTP es precisamente la que se distribuye en este repositorio: predice varios tokens futuros por paso y se usa en decodificación especulativa, de modo que el modelo principal verifica esas propuestas y gana velocidad sin cambios en la calidad.

Este repositorio no incluye información sobre el dataset de entrenamiento, el número de tokens, la composición del corpus ni si hubo etapas de RLHF o DPO. Tampoco de detalla la metodología del ajuste Abliterix más allá de la descripción de cómo se modificó el comportamiento de rechazo. Los pesos están almacenados en Q8_0 (8 bits por peso).

## Capacidades

- El modelo principal (no este repositorio) genera texto, código y solicitudes de llamada a herramientas.
- Visión y vídeo como entrada: interpreta gráficos, imágenes y vídeos.
- Análisis de código entre documentos gracias a su ventana de contexto larga.
- Esfuerzo de razonamiento ajustable por el usuario.
- Decodificación especulativa mediante el módulo MTP: este repositorio aporta los pesos Q8_0 que el runtime usa para proponer tokens.
- Multilingüe según la model card, sin lista cerrada de idiomas.
- Las etiquetas del repositorio mencionan endpoints compatibles y decodificación especulativa `mtp-only`.

## Casos de uso

- **Acelerar la inferencia del modelo principal**: cargando este archivo MTP como componente lateral en un runtime compatible con `qwen4exp`, la decodificación especulativa predice varios tokens por paso y reduce la latencia en generación autoregresiva.
- **Servicios de atención al cliente con contextos largos**: el modelo base gestiona conversaciones multi-turno con hasta 262 144 tokens nativos, útiles para historiales extensos o documentos adjuntos.
- **Análisis de código en repositorios grandes**: la atención dispersa y la ventana de 262k permiten revisar varios archivos a la vez; la rama MTP acelera la generación de parches y explicaciones.
- **Interpretación de gráficos y vídeo en pipelines de documentación**: el modelo base acepta imagen y vídeo como entrada y devuelve texto, código o llamadas a herramientas.
- **Investigación sobre decodificación especulativa**: este repositorio sirve para evaluar en qué condiciones la propuesta MTP en Q8_0 mejora el throughput respecto al modelo principal sin pérdida de calidad.
- **Pipelines de agentes con tool calling**: el modelo base emite llamadas a funciones y encadena pasos; el soporte de salida estructurada puede integrarse en orquestadores.
- **Entornos de investigación sobre filtrado de seguridad**: la variante Abliterated tiene el filtro de rechazo reducido, lo que permite estudiar comportamiento de modelos sin ese sesgo, siempre en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio ni para la variante Abliterated. La model card indica explícitamente que las puntuaciones oficiales del modelo base solo aplican a la versión sin modificar y que las notas técnicas de las variantes no reportan tasas comparables de rechazo ni de capacidades.

## Requisitos de hardware

- **Espacio en disco**: 3,858 GiB de archivos para este repositorio; el repositorio completo de dependencias ocupa 4,1 GB.
- **VRAM**: este repositorio no incluye el tronco principal, por lo que su consumo de VRAM no se puede estimar de forma aislada. El modelo base Qwen3.8-Flash-Next (125 000 millones de parámetros totales, 6000 millones activos) requiere acceso a los pesos del tronco y al proyector de visión en su ubicación original.
- **GPU recomendadas**: no disponible; los requisitos de VRAM para el modelo principal no figuran en la información proporcionada.
- **GPU de consumo**: no disponible. No se puede determinar si el modelo base cabe en tarjetas como RTX 4090 sin datos de tamaño efectivo de pesos.
- **Opciones de despliegue**: llama.cpp con soporte para la arquitectura `qwen4exp` (la model card indica que el archivo MTP debe cargarse como componente separado en un runtime compatible); vLLM, TGI y Ollama no se mencionan en la información disponible.
- **Latencia y throughput**: no disponible; la decodificación especulativa con MTP debería mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Flash-MTP-Q8_0 (este repo) | Pesos MTP parciales (modelo base 125B MoE) | 262 144 nativos / 1 000 000 YaRN | qwen-community-license-1.0 | GGUF, MTP-only |
| Qwen3.8-Flash-Next-FP8 (oficial) | 125 000 millones (6000 activos) | 262 144 nativos / 1 000 000 YaRN | qwen-community-license-1.0 | FP8, safetensors |
| Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q8_0 | Modelo base cuantizado Q8_0 | 262 144 nativos / 1 000 000 YaRN | qwen-community-license-1.0 | GGUF, modelo completo |
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX | Versión MLX del modelo modificado | 262 144 nativos / 1 000 000 YaRN | qwen-community-license-1.0 | MLX |

Las alternativas de la misma categoría (modelos de decodificación especulativa tipo MTP para modelos Qwen) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- **No es un modelo autónomo**: la model card advierte que estos archivos requieren un modelo principal compatible para la decodificación especulativa y no pueden generar respuestas por sí mismos.
- **Formato incompatible con runtimes habituales**: hay que usar un runtime que soporte `qwen4exp` y la arquitectura Qwen4 experimental; llama.cpp estándar, vLLM o TGI no están confirmados como compatibles.
- **Filtrado de seguridad reducido**: la variante Abliterix elimina o reduce el comportamiento de rechazo; puede producir contenido sensible, controvertido o inapropiado, y no es apta para usuarios menores ni para entornos públicos de alta seguridad.
- **Sin garantías de seguridad**: el autor declara que el modelo no ha pasado una optimización rigurosa de seguridad y que no asume responsabilidad por su uso.
- **Uso recomendado**: investigación, pruebas y entornos controlados; se desaconseja el uso directo en producción o en aplicaciones comerciales de cara al público.
- **Sin benchmarks propios**: no hay puntuaciones publicadas para la variante Abliterated; las oficiales del modelo base no son válidas para esta versión.
- **Licencia**: qwen-community-license-1.0, con condiciones específicas que deben revisarse antes de cualquier uso comercial.
- **Riesgo de alucinación y sesgos**: no se documentan en la información disponible; la ventana ampliada a 1 000 000 con YaRN requiere memoria proporcional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Modelo principal abliterado Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q8_0
- Archivo técnico GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md#files
- Archivo técnico MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0/blob/main/docs/pt.md
