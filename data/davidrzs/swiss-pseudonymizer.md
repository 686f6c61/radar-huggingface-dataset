# davidrzs/swiss-pseudonymizer

## Resumen

Swiss Pseudonymizer es un modelo de clasificación de tokens (NER) especializado en detectar datos personales identificativos en textos legales, judiciales y de administración pública suizos. Lo desarrolla el usuario davidrzs y se publica bajo licencia Apache 2.0 el 22 de diciembre de 2026. Su propósito es servir de barrera de privacidad antes de compartir documentos con un LLM externo, ayudando a cumplir el secreto oficial (*Amtsgeheimnis*) y la normativa suiza de protección de datos.

El modelo parte de `jhu-clsp/mmBERT-base`, una arquitectura ModernBERT multilingüe, y se ha afinado con datasets jurídicos suizos como `voilaj/swiss-caselaw`, `ZurichNLP/romansh-canton-laws` y `rcds/swiss_legislation`. Detecta seis categorías de entidades: `PERSON`, `ORG`, `ADDRESS`, `BIRTH_DATE`, `ID` y `NAME_REF`, cubriendo las cuatro lenguas nacionales suizas (alemán, francés, italiano y romanche) y el inglés.

Su relevancia radica en la combinación de un vocabulario podado a 73.887 tokens para las lenguas suizas, una ventana máxima de 512 tokens y exportaciones ONNX en FP16 (336 MB) e INT8 (169 MB) que permiten ejecutarlo íntegramente en local, incluso en el navegador vía WebAssembly, sin enviar datos sensibles fuera del dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | no disponible (derivado de `jhu-clsp/mmBERT-base`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máximo de secuencia) |
| Tipos de cuantización | FP16 (ONNX) e INT8 dinámica por canal (ONNX) |
| Idiomas soportados | alemán (`de`), francés (`fr`), italiano (`it`), romanche (`rm`), inglés (`en`); variantes suizas (`de-CH`, `fr-CH`, `it-CH`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16 e INT8), con `tokenizer.json` y `decoding.json` |

Datos adicionales: 6 categorías de entidad (`PERSON`, `ORG`, `ADDRESS`, `BIRTH_DATE`, `ID`, `NAME_REF`), vocabulario de 73.887 tokens, 13 logits de salida (B-/I- por clase más O), pipeline `token-classification`, librería `transformers.js`.

## Arquitectura y entrenamiento

El modelo se basa en `jhu-clsp/mmBERT-base`, una arquitectura ModernBERT (encoder transformer con atención eficiente y soporte nativo para secuencias largas en el modelo base, aquí limitado a 512 tokens en la aplicación). Se ha afinado como tarea de token classification con esquema BIO sobre seis categorías, lo que da lugar a 13 logits de salida (B- e I- de cada una de las seis clases más el tag O).

El entrenamiento combina tres datasets jurídicos suizos: `voilaj/swiss-caselaw`, `ZurichNLP/romansh-canton-laws` y `rcds/swiss_legislation`, lo que aporta cobertura del alemán suizo, francés, italiano y romanche en dominios judiciales y normativos. El repositorio incluye un fichero `decoding.json` con `{"o_bias": 0.0, "mask_bias": 2.0}`, que indica que la decodificación requiere combinar los logits B e I por clase mediante `logaddexp` y sumar un sesgo de 2,0 a la clase `PERSON` antes del argmax; esto sugiere que el checkpoint se afinó con un ajuste de umbral o bias para favorecer la recuperación de nombres. No se indica si hubo RLHF, DPO ni especificaciones sobre número total de tokens de entrenamiento.

## Capacidades

- Reconocimiento de entidades nombradas en seis categorías: `PERSON`, `ORG`, `ADDRESS`, `BIRTH_DATE`, `ID` y `NAME_REF`.
- Detección de identificadores estructurados: teléfonos, correos electrónicos, IBAN, números AHV/AVS, UID y números de expediente pendientes (bajo la etiqueta `ID`).
- Generación de etiquetas de anonimización listas para un componente determinista de sustitución por marcadores (`[PERSON_1]`, `[ORG_1]`, `[ADRESSE_1]`, etc.).
- Soporte multilingüe para alemán (variante suiza), francés, italiano, romanche e inglés.
- Capacidad de ejecución local en CPU, WebGPU o WASM mediante ONNX, con cuantización INT8 para entornos con memoria limitada.
- Decodificación por ventanas solapadas (512 tokens con stride de 384) para textos largos, con opción de inferir en minúsculas para mensajes todo en mayúsculas.
- No dispone de tool calling, generación de texto, razonamiento ni visión; es un modelo exclusivamente discriminatorio.

## Casos de uso

- Despseudonimización previa a prompts en LLM externos: procesar resoluciones judiciales suizas con el modelo antes de enviarlas a una API de terceros, sustituyendo nombres, organismos y direcciones por marcadores y preservando referencias normativas como `Art. 336 OR`.
- Anonimización de expedientes de administración pública: aplicar el modelo a comunicaciones internas de cantones y municipios para eliminar nombres de ciudadanos, direcciones y números AHV/UID antes de su publicación o difusión.
- Cumplimiento del secreto oficial (*Amtsgeheimnis*) en despachos de abogados: filtrar escritos de parte y dictámenes antes de compartirlos con peritos o contrapartes externas, manteniendo legibles las referencias a decisiones publicadas.
- Procesado de corpus jurídicos abiertos: pseudonimizar bases de jurisprudencia antes de liberarlas o de usarlas en entrenamiento, aprovechando la etiqueta `NAME_REF` para no enmascarar nombres de leyes y autores citados.
- Ejecución en el navegador de ciudadanos u organismos: servir el modelo vía transformers.js y WebAssembly en un portal para que el usuario limpie localmente un documento antes de enviarlo, sin que el texto abandone su dispositivo.
- Pseudonimización previa a la gestión documental: integrar el detector en pipelines de digitalización (OCR → NER → sustitución) para procesar en lote expedientes históricos en alemán, francés, italiano y romanche.
- Filtrado de datos en CMS de publicaciones oficiales: analizar automáticamente notas de prensa y resoluciones con teléfonos o correos incidentales para retirarlos antes de su publicación en portales institucionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 336 MB en FP16 (variante `model_fp16.onnx`) y 169 MB en INT8 (variante `model_quantized.onnx`), sin contar el runtime de ONNX y el tokenizador (~4,9 MB).
- GPU recomendadas: cualquier GPU moderna con soporte WebGPU para ejecución en navegador; en servidor, GPUs consumer como RTX 3060 o superiores sobran para el modelo, y no requiere A100/H100.
- Cabe holgadamente en GPU consumer: la variante INT8 puede ejecutarse en CPU y en WebAssembly en navegadores estándar.
- Opciones de despliegue: `onnxruntime` (Python), `transformers.js` (navegador), y en general cualquier runtime compatible con ONNX (ONNX Runtime Web, WebGPU, WASM).
- Latencia y throughput: no disponibles en la información proporcionada.
- Ventana máxima de 512 tokens; para documentos más largos se recomienda ventana deslizante con stride de 384 y promediado de probabilidades.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swiss Pseudonymizer | no disponible (base mmBERT-base) | 512 tokens | de, fr, it, rm, en | Apache 2.0 | HF (ONNX, transformers.js) |
| jhu-clsp/mmBERT-base | no disponible | no verificado | multilingüe | no disponible en esta búsqueda | HF |
| Modelos NER genéricos multilingües (p. ej. de spaCy/Stanza) | variable | 512 aprox. | multilingüe | MIT/Apache o propietaria según caso | no disponible en esta búsqueda |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento numérico con alternativas concretas; la diferenciación principal de Swiss Pseudonymizer es el enfoque específico en textos jurídicos y administrativos suizos y el soporte del romanche, ausente en la mayoría de los modelos NER multilingües genéricos.

## Limitaciones y advertencias

- Ningún detector automático capta todos los detalles identificativos: combinaciones de localidad, profesión y hechos del caso pueden reidentificar a una persona aunque se eliminen los nombres. El autor recomienda revisar cada salida.
- La pseudonimización no garantiza anonimato; el mapeo de marcadores a valores originales debe tratarse como dato sensible y conservarse en local.
- La decisión de qué ciudades, tribunales o autoridades permanecen visibles se delega al componente de postprocesado y a reglas deterministas, no al modelo; los municipios pequeños (<2.000 habitantes) se gestionan con una regla separada.
- Contexto limitado a 512 tokens: documentos extensos requieren ventana deslizante (stride 384) y promediado, lo que introduce coste y posibles pérdidas en los bordes.
- Sin el `mask_bias` de 2,0 en la clase `PERSON` y sin la combinación `logaddexp(B, I)`, el argmax simple pierde nombres; es obligatorio aplicar el esquema de decodificación del repositorio.
- Para mensajes totalmente en mayúsculas, conviene inferir en minúsculas y mapear los spans de vuelta, por lo que el pipeline debe implementar ese paso.
- No se han publicado evaluaciones comparativas ni métricas públicas en la información disponible, por lo que no se puede verificar la precisión frente a modelos alternativos.
- Licencia Apache 2.0: permite uso comercial y modificación, con atribución y sin restricciones de copyleft; aun así, el uso en producción debe validar el comportamiento sobre el corpus propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidrzs/swiss-pseudonymizer
- Demo en el navegador: https://huggingface.co/spaces/davidrzs/swiss-pseudonymizer
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset: https://huggingface.co/datasets/voilaj/swiss-caselaw
- Dataset: https://huggingface.co/datasets/ZurichNLP/romansh-canton-laws
- Dataset: https://huggingface.co/datasets/rcds/swiss_legislation
