# cstr/lector-2b-v1-GGUF

## Resumen

`cstr/lector-2b-v1-GGUF` es una conversión experimental a cuantización GGUF del modelo `julioalonzom/lector-2b-v1`, orientada a tareas de OCR sobre documentos históricos. El modelo original, con 2.213.241.664 parámetros (aproximadamente 2,2 mil millones), ha sido convertido por el usuario `cstr` desde BF16 a una mezcla de F16/F32 y cuantizado de forma independiente en Q8_0 y Q4_K mediante la herramienta `crispembed-quantize`.

La particularidad de esta conversión es que no sigue el formato GGUF estándar compatible con llama.cpp, sino el formato específico `qwen35_ocr` del motor CrispEmbed. Los archivos requieren el motor CrispEmbed en modo lector con un prompt fijo integrado y variables de entorno concretas (`CRISPEMBED_QWEN35_OCR=1`, `CRISPEMBED_LECTOR_OCR=1`, `CRISPEMBED_QWEN35_QUANT=1`). Su relevancia es acotada: se trata de una publicación reciente (diciembre de 2026) con cero descargas y cero likes, pensada para experimentación con OCR de documentos históricos en latín.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con bloques de visión, proyecciones patch y merger en F16) |
| Parametros totales | 2.213.241.664 (aproximadamente 2,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en total, con un máximo de 4096 patches de visión |
| Tipos de cuantizacion | Q8_0 y Q4_K (Q4_K conserva los bloques de visión en Q8_0; ambos conservan proyecciones patch y merger en F16) |
| Idiomas soportados | latín (`la`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en formato `qwen35_ocr` de CrispEmbed (incompatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original `julioalonzom/lector-2b-v1`. Los metadatos y el proceso de conversión indican que se trata de un modelo multimodal de aproximadamente 2,2B de parámetros con componentes de visión (bloques de visión, proyecciones de patches y proyecciones merger), lo que es coherente con una tarea de OCR. La conversión aplicada por `cstr` transforma los pesos BF16 originales a una mezcla de F16 y F32, y cuantiza de forma independiente los componentes de texto (Q8_0 y Q4_K) mientras mantiene los bloques de visión en Q8_0 en la variante Q4_K.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio esquema de cuantización de CrispEmbed. El autor indica explícitamente que solo se ha realizado una prueba de humo sintética en latín y que no se implica ninguna precisión histórica ni cualificación sobre manuscritos reales.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre documentos históricos, con especial orientación al latín.
- Procesamiento multimodal: el modelo incluye bloques de visión y proyecciones de patches y merger, lo que permite procesar imágenes de documentos.
- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Límite nativo de 4096 patches de visión y 4096 tokens totales por interacción.
- Funciona únicamente con el motor CrispEmbed en modo lector y con el prompt fijo integrado; no admite prompts arbitrarios en esta configuración.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Digitalización de manuscritos latinos históricos: el modelo puede procesar imágenes de páginas escaneadas y transcribir el texto, aprovechando sus bloques de visión y el límite de 4096 patches para páginas de tamaño moderado. Es adecuado únicamente como prueba de concepto, dado que no hay validación sobre documentos reales.
- Investigación en OCR histórico: como base experimental para comparar esquemas de cuantización (Q8_0 frente a Q4_K) en tareas de reconocimiento de texto antiguo dentro del ecosistema CrispEmbed.
- Prototipado de pipelines de transcripción: integración en flujos de preprocesado de archivos históricos para evaluar la viabilidad del motor CrispEmbed antes de invertir en modelos mayores.
- Evaluación de cuantización multimodal: el hecho de que Q4_K conserve los bloques de visión en Q8_0 lo convierte en un caso de estudio sobre cómo preservar calidad en componentes de visión al reducir el tamaño de los pesos de texto.
- Pruebas de formato `qwen35_ocr`: útil para desarrolladores que necesiten validar la compatibilidad de sus herramientas con el formato GGUF específico de CrispEmbed (no compatible con llama.cpp).
- Docencia y experimentación académica: como ejemplo de conversión de pesos BF16 a cuantizaciones mixtas F16/F32 con cuantización independiente de componentes, documentado paso a paso en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card señala únicamente que se ha realizado una prueba de humo sintética en latín, sin métricas de precisión sobre documentos históricos ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 2,2B de parámetros, las estimaciones orientativas serían de aproximadamente 2,2-2,5 GB en Q8_0 y 1,3-1,5 GB en Q4_K, sin contar las proyecciones de visión en F16 ni el overhead del motor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque el autor no lo confirma.
- Opciones de despliegue: exclusivamente el motor CrispEmbed (rama y commit referenciados en la model card), con las variables de entorno `CRISPEMBED_QWEN35_OCR=1`, `CRISPEMBED_LECTOR_OCR=1` y `CRISPEMBED_QWEN35_QUANT=1`. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base `julioalonzom/lector-2b-v1` sería el punto de comparación natural (mismos parámetros, pesos en BF16 sin cuantizar, licencia no confirmada en esta ficha), pero no se han encontrado datos de rendimiento ni de otros modelos de OCR histórico en la información disponible.

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| cstr/lector-2b-v1-GGUF | 2,2B | 4096 tokens / 4096 patches | GGUF `qwen35_ocr` | Apache 2.0 | Solo CrispEmbed |
| julioalonzom/lector-2b-v1 | 2,2B | no disponible | BF16 | no disponible | no disponible |

## Limitaciones y advertencias

- Incompatibilidad total con llama.cpp y con el resto de motores GGUF convencionales: los archivos requieren el formato `qwen35_ocr` de CrispEmbed y un prompt fijo integrado.
- Solo se ha validado con una prueba de humo sintética en latín; no hay ninguna garantía de precisión sobre manuscritos históricos reales.
- El autor advierte explícitamente de que se deben verificar notas y formas abreviadas contra los escaneos originales.
- Ventana de contexto muy limitada: 4096 tokens totales y 4096 patches de visión, lo que restringe el tamaño de las páginas o documentos procesables por interacción.
- Idioma soportado únicamente latín (`la`); no hay evidencia de funcionamiento en otros idiomas.
- Riesgo de alucinación en transcripciones no cuantificado: al no haber evaluación sobre documentos reales, no se puede estimar la tasa de errores.
- Publicación con cero descargas y cero likes, creada el 25 de diciembre de 2026: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Aunque la licencia declarada es Apache 2.0, la model card remite a `UPSTREAM.md` para la procedencia y limitaciones, documento no incluido en la información disponible; conviene revisarlo antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/lector-2b-v1-GGUF
- Modelo base: https://huggingface.co/julioalonzom/lector-2b-v1/tree/b9cae26117e5c0571820f8d9251735d1ad6cd35e
- Motor CrispEmbed (commit referenciado): https://github.com/CrispStrobe/CrispEmbed/tree/63e21e1d6dabed248b409ac69c8f139a23ea9e85
