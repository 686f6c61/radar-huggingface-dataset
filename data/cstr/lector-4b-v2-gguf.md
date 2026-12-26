# cstr/lector-4b-v2-GGUF

## Resumen

lector-4b-v2-GGUF es una conversión cuantizada del modelo julioalonzom/lector-4b-v2, un modelo de visión y lenguaje orientado a OCR de documentos históricos en latín. La conversión ha sido realizada por el usuario cstr (CrispStrobe) mediante la herramienta CrispEmbed, que transforma los pesos BF16 originales a una mezcla de F16/F32 y aplica cuantización independiente en formato Q8_0 y Q4_K. El repositorio ocupa 16,7 GB y contiene aproximadamente 4.539 millones de parámetros.

El modelo no es una versión lista para usar en cualquier stack: requiere el motor CrispEmbed con el formato específico qwen35_ocr, y el propio autor advierte explícitamente de que estos ficheros son incompatibles con llama.cpp. Está pensado para leer y transcribir documentos históricos en latín, un nicho donde los modelos multimodales generales rinden de forma irregular. El resultado es una ficha relevante para quien evalúe pipelines de digitalización de archivos latinos, aunque con un perímetro técnico muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el motor CrispEmbed indica formato qwen35_ocr; la arquitectura del modelo base no se detalla en la información proporcionada) |
| Parametros totales | 4.539.265.536 (~4,5 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens totales (límite nativo indicado en la model card) |
| Tipos de cuantizacion | Q8_0 y Q4_K (Q4_K conserva bloques de visión en Q8_0; ambas mantienen proyecciones patch y merger en F16) |
| Idiomas soportados | latín (la) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en formato qwen35_ocr de CrispEmbed (incompatible con llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base más allá de la referencia indirecta al formato qwen35_ocr que exige el motor CrispEmbed. Se trata de un modelo multimodal (visión y lenguaje) cuya conversión cuantizada aplica una estrategia asimétrica: los bloques de visión se mantienen en Q8_0 incluso en la variante Q4_K, y las proyecciones de patch y de merger se conservan en F16 para preservar la fidelidad del procesado visual. De este modo, la parte del modelo más sensible a la entrada de imagen queda menos degradada que el resto de pesos.

No se han publicado en la información proporcionada ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo original. Tampoco se describen innovaciones técnicas adicionales. Las únicas cotas de capacidad nativas declaradas son un máximo de 4096 parches de visión y 4096 tokens totales.

## Capacidades

- OCR de documentos históricos en latín: lectura de texto impreso o manuscrito en escaneos de archivo (ácope, notificada como objetivo principal del modelo).
- Comprensión de imagen con salida de texto, en el formato patrón de un modelo de visión y lenguaje.
- Modo conversacional declarado en los metadatos del Hub.
- Procesado con prompt fijo integrado en el motor CrispEmbed (no configurable por el usuario).
- Soporte de manifiesto de Cuantización (manifest.json) que reporta un smoke test sintético en latín.
- No se mencionan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Digitalización de archivos históricos en latín: transcripción de escaneos de actas, cartas y legajos en un pipeline de OCR; adecuado por su entrenamiento y etiquetado orientados a documentos históricos en latín.
- Generación de texto a partir de manuscritos en colecciones académicas: el modelo convierte páginas escaneadas en texto plano consumible por catálogos y buscadores de humanidades digitales.
- Alineación de transcripciones con imágenes: el límite de 4096 parches de visión permite procesar páginas completas a resolución de escaneo estándar, lo que facilita la verificación página a página.
- Procesado en entornos de baja fidelidad o sin red: el formato Q4_K reduce el peso de los pesos de lenguaje manteniendo los bloques de visión en Q8_0, útil en despliegues locales de archivos con GPU modesta.
- Evaluación comparativa de cuantizaciones: el par Q8_0 y Q4_K del mismo modelo permite medir la pérdida de precisión en OCR de latín entre formato y formato sobre un mismo corpus.
- Investigación en OCR de baja latencia: la arquitectura qwen35_ocr con token de imagen decodificado por un motor específico es candidata para prototipos de lectura en tiempo real de folios.
- Integración en flujos de curación de manuscritos: el modelo se combina con revisión manual (la propia model card insta a contrastar notas y formas abreviadas con los escaneos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que solo se ha ejecutado un smoke test sintético en latín, reportado en manifest.json, y que no se implica ninguna precisión histórica ni ninguna cualificación de manuscritos. No hay datos de MMLU, HumanEval, GSM8K ni métricas específicas de OCR (CER/WER) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~4,5 mil millones de parámetros en Q4_K se sitúa típicamente en el entorno de 3 a 4 GB, y en Q8_0 en el entorno de 5 a 6 GB, aunque estas cifras son orientativas y no constan en la documentación.
- GPU recomendadas: no disponibles; no se publican recomendaciones oficiales.
- Suficiencia en GPU de consumo: no confirmada por el autor; por tamaño de pesos, una GPU de 8 GB o más podría alojar la cuantización Q4_K, si bien el motor CrispEmbed no está probado sobre estos dispositivos según la información disponible.
- Opciones de despliegue: exclusivamente CrispEmbed en formato qwen35_ocr, con las variables CRISPEMBED_QWEN35_OCR=1, CRISPEMBED_LECTOR_OCR=1 y CRISPEMBED_QWEN35_QUANT=1. No compatible con llama.cpp, ni se indica compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables de OCR de documentos históricos en latín con cuantizaciones GGUF que permitan una comparativa fiable de parámetros, contexto, rendimiento y licencia. No obstante, se pueden señalar diferencias de categoría frente a los cuantizados de uso general:

| Aspecto | lector-4b-v2-GGUF | Cuantizados GGUF estándar (p. ej. de un VLM general) |
|---|---|---|
| Motor de ejecución | CrispEmbed (formato qwen35_ocr) | llama.cpp, Ollama, vLLM |
| Idioma principal | latín | multilingüe |
| Arquitectura | no disponible | transformer/VLM convencional |
| Licencia | Apache 2.0 | habitualmente Apache 2.0 o MIT |
| Evaluación publicada | solo smoke test sintético | benchmarks de uso común |

## Limitaciones y advertencias

- El autor no garantiza precisión histórica ni cualificación de manuscritos: solo se ha validado un smoke test sintético en latín.
- La model card advierte de que las notas y las formas abreviadas deben comprobarse contra los escaneos antes de confiar en la transcripción.
- Incompatibilidad declarada con llama.cpp: los ficheros no cargarán en el stack habitual de GGUF.
- El prompt es fijo e interno al motor CrispEmbed, lo que reduce el control del usuario sobre la tarea.
- Contexto y parches de visión limitados a 4096 cada uno: las páginas o lotes mayores quedan fuera del alcance nativo.
- Un solo idioma declarado (latín): no hay indicación de soporte multilingüe, ni de inglés ni de castellano.
- Licencia Apache 2.0 en el modelo base y en la conversión, pero los términos de uso dependen también del motor CrispEmbed y del modelo original; conviene revisarlos antes de uso comercial.
- Riesgo de alucinación en OCR de manuscritos dañados o abreviados, sin métricas publicadas que acoten la tasa de error.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/lector-4b-v2-GGUF
- Modelo base: https://huggingface.co/julioalonzom/lector-4b-v2/tree/bb88fba590026c62d2c3e1f601b7028f633361bc
- Motor CrispEmbed: https://github.com/CrispStrobe/CrispEmbed/tree/63e21e1d6dabed248b409ac69c8f139a23ea9e85
- UPSTREAM.md (procedencia y limitaciones): fichero en el repositorio Hugging Face, sin URL directa proporcionada
- manifest.json (resultado del smoke test): fichero en el repositorio Hugging Face, sin URL directa proporcionada
