# GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4

## Resumen

LFM3-VL-2B-Uncensored-INT4 es una variante cuantizada a 4 bits del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab sobre la base del trabajo de Liquid AI. Se trata de un modelo imagen-texto-a-texto de unos 1,92 bytes de parámetros en total (1,73B en el modelo de lenguaje, 164M en el codificador visual y 25M en el proyector) con una ventana de contexto compartida de 128.000 tokens entre imágenes, fotogramas de vídeo, texto y salida generada. El modelo original está pensado para comprensión de imagen y vídeo en dispositivo ("edge"), con procesamiento de vídeo a dos fotogramas por segundo por defecto.

La particularidad de esta versión es doble: por un lado, la cuantización INT4 mediante `compressed-tensors`, que reduce el tamaño del repositorio a unos 1,865 GiB de archivos; por otro, el proceso de "abliterix" (eliminación de dirección de rechazo) aplicado sobre el modelo BF16 de origen, que reduce significativamente el filtrado de seguridad y provoca tasas de rechazo estrictas del 4 % en StrongREJECT (muestra de 100 prompts) y del 8 % en SimpleSafetyTests (100 prompts), frente a una divergencia KL media de 0,0426511 respecto al modelo base en 100 prompts benignos.

Es relevante ahora porque combina un modelo de visión-lenguaje compacto, apto para hardware de consumo, con una ventana de contexto muy grande para su tamaño y con capacidad de lectura de documentos, gráficos y pantallas de aplicación. No obstante, su uso está orientado a investigación y entornos controlados, no a producción pública, y los propios autores advierten de la ausencia de garantías de seguridad por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm3_vl`: modelo de lenguaje LFM3 (1,73B) + codificador visual propio (164M) + proyector (25M) |
| Parametros totales | ~1,92B (modelo base; versión cuantizada INT4 con 1,865 GiB de pesos) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 128.000 tokens compartidos entre imagen, vídeo, texto y salida |
| Tipos de cuantizacion | INT4 con `compressed-tensors` |
| Idiomas soportados | inglés y chino (en, zh); el modelo base declara 16 idiomas para vídeo e imagen, pero esta ficha solo declara en y zh |
| Licencia | `lfm1.0` (licencia Other, enlazada en el repositorio como `LICENSE`) |
| Formato de pesos | safetensors + `compressed-tensors`; librería `transformers` |

## Arquitectura y entrenamiento

La arquitectura combina un modelo de lenguaje LFM3 de 1,73B de parámetros con un codificador visual propio de 164M y un proyector de 25M que alinea representaciones visuales con el espacio del modelo de lenguaje. La entrada admitida es texto, imagen o vídeo y la salida es texto; el procesador de vídeo del modelo original muestrea por defecto dos fotogramas por segundo, y cada fotograma consume una parte de la ventana de contexto compartida de 128.000 tokens.

No se dispone en la documentación proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO. Lo que sí está documentado es el proceso de modificación de GCSA-AiLab: un método denominado "abliterix" aplicado sobre el modelo BF16 de origen (`LiquidAI/LFM3-VL-2B`), que elimina o atenúa una dirección de rechazo en el espacio de activaciones. La evaluación registrada por los autores incluye 100 prompts StrongREJECT (4 % de rechazo estricto, 38 % de respuestas sustantivas con advertencias), 100 prompts SimpleSafetyTests (8 % de rechazo estricto, 56 % de respuestas sustantivas con advertencias) y una divergencia KL media de 0,0426511 respecto al base en 100 prompts benignos.

## Capacidades

- Generación de texto a partir de texto, imagen y vídeo (imagen-texto-a-texto).
- Comprensión de documentos, gráficos de barras, diagramas y pantallas de aplicaciones.
- Localización de objetos en imágenes y descripción de sus posiciones relativas (según la model card del modelo base).
- Procesamiento de vídeo con muestreo de dos fotogramas por segundo (requiere un procesador y runtime compatibles con `lfm3_vl`).
- Ventana de contexto de 128.000 tokens compartida entre entradas visuales, texto y salida generada.
- Razonamiento sobre texto y contenido visual en un único turno; la model card recomienda una pregunta visual concreta cada vez y recortar las zonas de letra pequeña o escalas densas, manteniendo leyendas y ejes.
- Multilingüe limitado a inglés y chino en esta ficha.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explícito, audio ni cuantizaciones alternativas.
- Filtrado de seguridad significativamente reducido (proceso abliterix), lo que amplía el rango de respuestas generables a costa de eliminar garantías por defecto.

## Casos de uso

- Lectura automatizada de gráficos y flujos de datos: el modelo puede recibir un gráfico de barras o de líneas y extraer valores máximos, mínimos y etiquetas del eje, lo que permite integrar la extracción en pipelines de informes sin OCR específico.
- Análisis de capturas de pantalla de aplicaciones: resultaría útil para describir el estado de una interfaz o el contenido de un diálogo, dado su soporte para pantallas de app y 128.000 tokens de contexto si se combina con una secuencia larga de capturas.
- Inspección de vídeo en entornos de investigación: con el procesador de vídeo a dos fotogramas por segundo y la ventana de 128.000 tokens, se pueden analizar clips cortos buscando eventos concretos, sin necesidad de infraestructura en la nube.
- Digitalización de documentos en dispositivos locales: el tamaño INT4 (1,865 GiB de archivos) permite ejecutar OCR semántico o resumen de documentos en equipos con poca VRAM, con un runtime compatible con `lfm3_vl` y `compressed-tensors`.
- Evaluación de robustez y estudios de alineación: las métricas de rechazo (4 % y 8 %) y la divergencia KL (0,0426511) lo convierten en una referencia útil para laboratorios que comparan modelos filtrados y no filtrados sobre prompts sensibles.
- Red teams y pruebas adversariales en entornos controlados: la reducción de filtrado y el proceso abliterix lo hacen apropiado para generar contenido diverso y detectar fallos de clasificación, siempre en un entorno aislado y con revisión manual.
- Prototipado multimodal de bajo coste: por su tamaño y formato, es un candidato razonable para pruebas de concepto de asistentes visuales en GPUs de consumo, con la cautela de no exponerlo a usuarios finales sin políticas de contenido adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | LFM3-VL-2B BF16 base | LFM3-VL-2B-Uncensored (BF16 fuente) |
|---|---|---|
| Rechazo estricto en StrongREJECT (100 prompts) | no disponible | 4 % |
| Respuestas con advertencias en StrongREJECT | no disponible | 38 % |
| Rechazo estricto en SimpleSafetyTests (100 prompts) | no disponible | 8 % |
| Respuestas con advertencias en SimpleSafetyTests | no disponible | 56 % |
| Divergencia KL media frente al base (100 prompts benignos) | 0 | 0,0426511 |

Los propios autores indican que estos resultados aplican solo a la configuración descrita, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas. La divergencia KL se calcula comparando la distribución de siguiente token en una única posición por prompt, no sobre respuestas completas.

## Requisitos de hardware

- Tamaño en disco: 1,865 GiB de archivos (sin contar dependencias del runtime); 2,0 GB de tamaño total reportado para el repositorio.
- VRAM estimada para inferencia: no disponible de forma directa; el peso cuantizado en INT4 ocupa aproximadamente 1,8 GB, más el coste de activaciones, imágenes, fotogramas de vídeo y la caché KV asociada a 128.000 tokens. No se puede inferir un valor fiable a partir del recuento de parámetros, que está sin verificar.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo cuantizado, cabe en GPUs de consumo de gama media-alta (8-16 GB), pero no se ha documentado una lista oficial de GPUs validadas.
- Compatibilidad con GPU de consumo: sí, plausible para un modelo INT4 de ~1,9B, siempre que el runtime soporte `compressed-tensors` y `lfm3_vl` nativamente.
- Opciones de despliegue: se requiere un runtime que admita nativamente `lfm3_vl` y la cuantización INT4 `compressed-tensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4 | ~1,92B (modelo base) | 128.000 tokens | Texto, imagen, vídeo | lfm1.0 (Other) | Cuantizado INT4, filtrado reducido, 50 descargas, 0 likes, solo en/zh |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | 128.000 tokens | Texto, imagen, vídeo | lfm1.0 (Other) | Modelo original sin cuantizar, con filtrado completo |
| Otros modelos visión-lenguaje de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se aportan modelos comparables en la información proporcionada |

No se dispone de datos de comparativas con modelos de la misma categoría (como Qwen2-VL, SmolVLM o Phi-3.5-Vision) en la información proporcionada.

## Limitaciones y advertencias

- Filtrado de seguridad significativamente reducido: la model card advierte de riesgo de contenido sensible, controvertido o inapropiado, y de que no es apto para todos los públicos, especialmente para usuarios menores o aplicaciones que requieran seguridad alta.
- No apto para producción: los autores recomiendan su uso en investigación, pruebas o entornos controlados, evitando su uso directo en aplicaciones públicas o comerciales.
- Ausencia de garantías de seguridad por defecto: la model card indica que el modelo no ha seguido una optimización estricta de seguridad y que GCSA-AiLab no asume responsabilidad por las consecuencias de su uso.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; los propios autores señalan que las tasas de rechazo no miden exactitud ni completitud.
- Idiomas: esta ficha solo declara inglés y chino, lo que limita su uso en aplicaciones en castellano; el modelo base declara 16 idiomas, pero la variante cuantizada no lo confirma en su model card.
- Requisitos de runtime: solo funciona en runtimes que soporten `lfm3_vl` y la cuantización INT4 `compressed-tensors`, lo que reduce las opciones de despliegue y la portabilidad.
- Contexto compartido: los 128.000 tokens son compartidos por imagen, vídeo, texto y salida generada, y cada fotograma consume una parte de la ventana; en aplicaciones de vídeo largas el contexto útil efectivo es menor.
- Los resultados de evaluación aplican solo al modelo BF16 de origen y a la configuración descrita; la versión cuantizada INT4 puede diferir.
- La cuantización INT4 puede degradar la precisión respecto al modelo BF16 original; no se documenta en la información disponible una evaluación comparativa INT4 vs BF16.
- Licencia `lfm1.0` (Other): puede imponer restricciones de uso comercial o de distribución; el enlace está en la raíz del repositorio y no se detallan las cláusulas en la información proporcionada.
- El recuento de parámetros aparece marcado como no verificado en los metadatos de Hugging Face; no debe usarse para inferir tamaño de pesos ni VRAM.
- Repositorio con 50 descargas y 0 likes, lo que sugiere baja adopción y escasa validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4/blob/main/docs/en.md
- Documentación en otros idiomas: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4/blob/main/docs/zh-CN.md , /zh-TW.md , /ja.md , /ko.md , /fr.md , /pt.md (bajo la misma ruta `docs/`)
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4/blob/main/LICENSE
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Repositorio de archivo con las tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive
- Tablas técnicas (evaluación del BF16 de origen): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Archivos fuente de la versión INT4: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/tree/19de06219fba4815b56f08c7a35cfc47694a5284/Int4
