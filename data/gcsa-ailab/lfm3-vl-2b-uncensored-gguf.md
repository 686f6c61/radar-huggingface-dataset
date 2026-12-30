# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF

## Resumen
LFM3-VL-2B-Uncensored-GGUF es una recopilación de cuantizaciones GGUF de LFM3-VL-2B, el modelo vision-lenguaje de LiquidAI. La publica GCSA-AiLab y aplica una modificación abliterix sobre las proyecciones de atención para reducir el comportamiento de rechazo del modelo original. El formato está orientado a inferencia en el borde (edge) y consumo local con runtimes compatibles con GGUF y procesador multimodal.
El modelo base combina un LM de 1,73B con un codificador visual de 164M y un proyector de 25M, con un total aproximado de 1,92B parámetros y una ventana de contexto de 128.000 tokens compartida entre texto, imágenes, fotogramas de vídeo y salida. Está diseñado para entender documentos, gráficos, capturas de aplicación y vídeo en 16 idiomas.
Ahora bien, el repositorio publicado declara únicamente inglés y chino como idiomas disponibles, a diferencia de los 16 idiomas del modelo upstream. La relevancia actual radica en su despliegue local con cuantizaciones Q4_K_M, Q6_K, Q8_0, F16 y BF16, aunque el propósito uncensored implica riesgos legales y de seguridad que exigen evaluación propia before producción.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language: LM LFM3 + codificador visual + proyector multimodal |
| Parámetros totales | ~1,92B en el modelo base (1,73B LM + 164M vision encoder + 25M projector) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imagen, vídeo, texto y salida |
| Tipos de cuantización | GGUF Q4_K_M (1,377 GiB), Q6_K (1,683 GiB), Q8_0 (2,072 GiB), F16 (3,582 GiB), BF16 (3,582 GiB) |
| Idiomas soportados | Declarados en este repo: en, zh. El upstream declara 16 idiomas |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | GGUF, con archivo `mmproj` separado para entrada de imagen |
| Pipeline | image-text-to-text |
| Repositorio | 11,7 GB, multi-versión en colección |

## Arquitectura y entrenamiento
Se trata de un modelo multimodal que acopla el LM LFM3 con un codificador visual propio de LiquidAI y un proyector de 25M que alinea ambos espacios. El modelo base está orientado a comprensión de documentos, gráficos, interfaces de aplicación y vídeo; el procesador de vídeo upstream muestrea dos fotogramas por segundo por defecto y cada fotograma consume parte de la ventana de 128.000 tokens. La entrada es texto, imagen o vídeo y la salida es texto.

La versión publicada por GCSA-AiLab es un derivado comunitario convertido a GGUF con modificaciones abliterix sobre las proyecciones de atención. Esto altera el comportamiento de rechazo del modelo original, pero no se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. Tampoco se documenta el detalle exacto de las capas modificadas por Abliterix ni el proceso de cuantización.

## Capacidades
- Generación de texto e inferencia multimodal de imagen a texto.
- Comprensión de documentos, gráficos y capturas de interfaz de aplicación.
- Localización de objetos y descripción de relaciones posicionales entre ellos.
- Procesamiento de vídeo con procesador compatible y runtime que lo soporte (muestreo de 2 fps por defecto).
- Conversación multi-turno con contexto muy largo (128.000 tokens compartidos).
- Capacidades multilingües limitadas a en y zh según los metadatos del repo (el upstream declara 16).
- Comportamiento de rechazo reducido por modificación abliterix (puede generar contenido sensible o controvertido).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso
- Análisis de documentos escaneados: extracción de texto y estructura de facturas o formularios con la ventana de 128.000 tokens para documentos largos.
- Descripción de gráficos y diagramas: interpretar ejes, leyendas y tendencias en informes que requieran comprensión visual.
- Automatización de pruebas de interfaz: procesar capturas de aplicación para localizar elementos y verificar estados de UI en pipelines de QA.
- Análisis de vídeo de vigilancia o estudio: extraer descripciones de fotogramas a 2 fps para resúmenes de eventos, teniendo en cuenta el consumo de contexto por fotograma.
- Asistencia en entornos sin conexión: inferencia local en dispositivos con 4-8 GB de RAM/VRAM gracias a cuantizaciones Q4_K_M de 1,377 GiB.
- Generación de alt text y metadatos para bibliotecas de imágenes: descripciones automáticas de bajo coste en servidores modestos.
- Investigación controlada en modelos sin refusals: experimentos sobre seguridad y robustez en entornos aislados y con revisión humana.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: entre ~1,4 GB y ~2,5 GB con cuantizaciones Q4_K_M o Q6_K, incluyendo overhead de contexto; Q8_0 ~2,1 GB de pesos; F16/BF16 ~3,6 GB de pesos, más KV cache proporcional al contexto usado.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM (GTX 1660, RTX 3060, RTX 4060/4090); también CPU con AVX2 mediante llama.cpp para cuantizaciones bajas.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas con ≥6 GB para la versión Q4_K_M y ≥8 GB para F16 con contexto moderado.
- Despliegue: llama.cpp, Ollama, LM Studio y runtimes compatibles con GGUF y `mmproj`; no se menciona soporte específico de vLLM o TGI para este derivado.
- Latencia y throughput: no disponible; depende del hardware y de la cuantización elegida.
- Nota: la longitud de contexto real utilizable se reduce cuando se incluyen imágenes o fotogramas de vídeo.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF (este) | ~1,92B | 128.000 tokens | LFM Open License v1.0 | GGUF en HF | Derivado abliterix, safetis reducida |
| LiquidAI/LFM3-VL-2B (original) | ~1,92B | 128.000 tokens | LFM Open License v1.0 | HF (pesos originales) | Con salvaguardas intactas y 16 idiomas declarados |
| Modelos multimodal 2B de la competencia | no disponible en la información | no disponible | no disponible | no disponible | No se han aportado datos comparables |

## Limitaciones y advertencias
- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente por la modificación abliterix.
- No apto para audiencias generales supuestamente; el propio autor recomienda uso en investigación y entornos controlados.
- Sin garantías de seguridad por defecto: no en producción ni en aplicaciones comerciales expuestas al público sin revisión humana.
- Solo se declaran en y zh en este repo, pese a los 16 idiomas del upstream.
- Riesgo de alucinación en OCR, gráficos y conteos visuales; sin benchmarks publicados que lo cuantifiquen.
- La licencia LFM Open License v1.0 impone restricciones; revisar el fichero LICENSE antes de uso comercial.
- Requiere runtime con soporte de `mmproj` y procesador de vídeo compatible para entrada visual.
- El consumo de contexto de las imágenes y fotogramas de vídeo reduce la ventana útil para texto.
- El repo agrega 11,7 GB; conviene descargar solo la cuantización y el `mmproj` deseados.

## Enlaces
- Repositorio principal: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF
- Guía en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Guía en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/README_zh-CN.md
- Guía en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/README_zh-Hant.md
- Guía en japonés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/ja.md
- Guía en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/ko.md
- Guía en francés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/fr.md
- Guía en portugués: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/pt.md
- Notas técnicas (inglés): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/technical-en.md
- Notas técnicas (chino): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/technical-zh-CN.md
- Lista de ficheros: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/main
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/LICENSE
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- GGUF Q4_K_M: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M
- GGUF Q6_K: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K
- GGUF Q8_0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0
- GGUF F16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16
- GGUF BF16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16
