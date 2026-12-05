# Aleton/fast-translate-be-ru

## Resumen

`Aleton/fast-translate-be-ru` es un modelo de traducción automática bidireccional entre bielorruso (`be`) y ruso (`ru`) desarrollado por el usuario Aleton. Se trata de un transformer seq2seq de arquitectura BART asimétrica, con 8 capas de encoder y 4 de decoder, y 51,48 millones de parámetros totales con embeddings compartidos entre encoder, decoder y cabeza LM. El modelo resuelve el problema de la traducción de baja latencia en un par de lenguas con recursos limitados, un caso habitualmente desatendido por los grandes modelos multilingües.

La propuesta diferencial es su rendimiento en CPU: el autor reporta una latencia mediana de 11,95 ms con CTranslate2 en INT8 usando dos hilos, lo que lo hace apto para despliegues en entornos sin GPU, como servicios de traducción embebidos o aplicaciones de escritorio. El checkpoint exportado en INT8 ocupa 55,11 MB.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial, y se distribuye en formato safetensors para transformers junto con una exportación INT8 para CTranslate2. La selección de dirección de traducción se hace mediante los prefijos `<2ru>` y `<2be>` antepuestos al texto de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART asimétrica (8 capas encoder / 4 capas decoder, d_model=512, 8 cabezas, FFN=2048) |
| Parametros totales | 51.492.864 (embeddings compartidos entre encoder, decoder y cabeza LM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima |
| Tipos de cuantizacion | INT8 (exportación CTranslate2); pesos originales en bfloat16 durante entrenamiento |
| Idiomas soportados | bielorruso (be), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), INT8 CTranslate2 (subcarpeta `int8/`) |

Otros datos técnicos: tokenizador Byte-Level BPE con vocabulario de 16.384 tokens, normalización NFC y cero tokens `<unk>`. Tamaño del repositorio: 0,3 GB. Exportación INT8: 55,11 MB.

## Arquitectura y entrenamiento

El modelo es un transformer seq2seq con arquitectura BART asimétrica: 8 capas en el encoder y 4 en el decoder, con dimensión de modelo de 512, 8 cabezas de atención y FFN de 2048. Los embeddings de entrada del encoder, del decoder y de la cabeza de lenguaje están atados (tied), lo que reduce el recuento de parámetros y es coherente con el tamaño compacto del checkpoint. El tokenizador es Byte-Level BPE con 16.384 tokens, normalización NFC y sin token de desconocido, lo que evita pérdidas por vocabulario fuera de cobertura.

El entrenamiento se realizó sobre 157.889 pares paralelos únicos, con un conjunto de validación de 3.222 pares libres de fuga (leak-free). El autor reporta un mejor NLL de validación de 0,7724 y una perplejidad de 2,16 en la época 12, usando programación de tasa de aprendizaje coseno y precisión bfloat16. No se especifica en la información disponible si hubo fases de RLHF o DPO, ni la composición detallada del corpus. La innovación destacable es la exportación a CTranslate2 en INT8, que permite inferencia en CPU con latencia de dos dígitos en milisegundos.

## Capacidades

- Traducción bidireccional bielorruso ↔ ruso, con selección de dirección mediante prefijo `<2ru>` o `<2be>` sin espacio.
- Generación de texto seq2seq con decodificación por beams (el ejemplo de la model card usa `num_beams=2`).
- Manejo de secuencias de hasta 1024 tokens, suficiente para párrafos y documentos cortos.
- Tokenizador sin token de desconocido, lo que reduce artefactos en texto con caracteres poco frecuentes.
- Inferencia de baja latencia en CPU mediante CTranslate2 INT8 (11,95 ms de mediana, 12,63 ms p95 con dos hilos).
- No dispone de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas exclusivamente a los dos idiomas del par.

## Casos de uso

- Traducción de documentación técnica y administrativa entre bielorruso y ruso: el modelo procesa párrafos de hasta 1024 tokens con un tokenizador sin desconocidos, adecuado para manuales y formularios.
- Servicio de traducción embebido en aplicaciones de escritorio o móviles sin GPU: la exportación INT8 de 55,11 MB y la latencia de ~12 ms en CPU permiten integrarlo en un proceso local sin dependencias de red.
- Preprocesamiento en pipelines de datos multilingües: normalizar corpus bielorrusos a ruso (o viceversa) antes de tareas posteriores de análisis, indexación o entrenamiento.
- Atención al cliente bilingüe en la región: traducción en tiempo real de mensajes en conversaciones multi-turno, con la latencia baja como requisito para una experiencia fluida.
- Subtitulado y transcripción: traducción de segmentos cortos de audio transcritos, donde la latencia de milisegundos y el tamaño reducido permiten procesamiento en streaming.
- Herramientas de accesibilidad y edición: traducción asistida en editores de texto o correctores, con inferencia local que evita enviar contenido a servicios externos.
- Investigación en traducción de lenguas de bajos recursos: el par bielorruso-ruso y el detalle del entrenamiento (157.889 pares, validación leak-free) sirven como referencia reproducible para experimentos con presupuestos de datos pequeños.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| NLL de validación (mejor) | 0,7724 | Época 12, conjunto de validación leak-free |
| Perplejidad de validación | 2,16 | Época 12 |
| Latencia CPU mediana (INT8, 2 hilos) | 11,95 ms | CTranslate2 |
| Latencia CPU p95 (INT8, 2 hilos) | 12,63 ms | CTranslate2 |

No se han publicado resultados de benchmarks estándar (BLEU, MMLU, HumanEval, GSM8K) en la información disponible. Las métricas reportadas son de validación interna y latencia, no comparables directamente con evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa aproximadamente 103 MB (51,48 M parámetros × 2 bytes); la exportación INT8 ocupa 55,11 MB. Cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) puede ejecutarlo, pero el diseño está optimizado para CPU.
- Cabe en GPU consumer: sí, en todas, incluidas las de gama baja y sistemas integrados.
- Opciones de despliegue: transformers (`BartForConditionalGeneration`), CTranslate2 con el runtime `bel_translate` incluido en el repositorio, y cualquier framework compatible con safetensors. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 11,95 ms de mediana y 12,63 ms p95 por inferencia en CPU con 2 hilos e INT8, según el autor. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Latencia CPU |
|---|---|---|---|---|---|
| Aleton/fast-translate-be-ru | 51,48 M | 1024 | be, ru | Apache 2.0 | ~12 ms (INT8) |
| Helsinki-NLP/opus-mt-be-ru | no disponible en la información | no disponible | be, ru | no disponible | no disponible |
| NLLB-200 (variante destilada) | no disponible en la información | no disponible | multilingüe | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada. Las alternativas citadas son modelos de traducción de la misma categoría, pero no se han verificado sus especificaciones en esta ficha; los valores se marcan como no disponibles para no inventar datos.

## Limitaciones y advertencias

- Entrenado exclusivamente con 157.889 pares paralelos; la cobertura de dominios especializados (legal, médico, técnico) puede ser limitada.
- Solo soporta bielorruso y ruso; no traduce a otros idiomas ni desde otros idiomas.
- La longitud máxima de secuencia es de 1024 tokens; textos más largos requieren segmentación previa.
- Riesgo de alucinación y de traducciones literales en frases idiomáticas o con ambigüedad morfológica.
- No se han publicado evaluaciones de sesgo; el comportamiento en textos con marcadores dialectales o registros informales no está documentado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El runtime `bel_translate` citado en la model card no está verificado como paquete publicado; su disponibilidad debe comprobarse en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleton/fast-translate-be-ru
