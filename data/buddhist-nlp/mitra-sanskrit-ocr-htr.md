# buddhist-nlp/mitra-sanskrit-ocr-htr

## Resumen

mitra-sanskrit-ocr-htr es un modelo de OCR y reconocimiento de texto manuscrito (HTR) para manuscritos sánscritos en múltiples escrituras, además de sánscrito impreso, desarrollado por buddhist-nlp. Parte de datalab-to/surya-ocr-2 y lo especializa mediante un ajuste fino completo más un conjunto de siete expertos LoRA (MoLE) seleccionados por página mediante una compuerta MLP que observa las características de la imagen.

El modelo resuelve un problema muy específico: la digitalización de colecciones de manuscritos en sánscrito (hojas de palma, papel, microfilmes, páginas impresas) que emplean escrituras históricas como Newārī, Pāla/Proto-Bengali, Siddhamātṛkā, Kuṭila, Brāhmī de Gilgit/Bamiyan y Devanagari de manuscrito, devolviendo HTML estructurado en el formato de salida de Surya.

Es relevante ahora porque combina una arquitectura de mezcla de expertos LoRA de rango 16 con un servidor compatible con OpenAI distribuido como imagen Docker, lo que permite procesar colecciones completas con enrutamiento automático por escritura y detección de bucles de repetición. El repositorio ocupa 5,9 GB y se distribuye bajo la licencia modificada AI Pubs OpenRAIL-M de Surya-OCR-2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Base Qwen3.5 derivada de Surya-OCR-2 (image-to-text) con siete adaptadores LoRA (MoLE) y compuerta MLP de enrutamiento |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (mezcla de LoRA expertos, no MoE clásico de parámetros) |
| Longitud de contexto | 16.384 tokens (`--max-model-len 16384` en vLLM) |
| Tipos de cuantización | No disponible (safetensors, sin cuantizaciones GGUF publicadas) |
| Idiomas soportados | sánscrito (sa) en Devanagari e IAST; salida en tibetano y CJK para citas y notas modernas |
| Licencia | OpenRAIL (AI Pubs OpenRAIL-M modificada, con restricciones de uso del Anexo A) |
| Formato de pesos | safetensors (modelo base + adaptadores PEFT LoRA + `gate.pt` + variante `_edit` para fallback) |

## Arquitectura y entrenamiento

El modelo se construye en dos fases. En la base se realiza un ajuste fino completo de Surya-OCR-2 durante una época (lr 1e-5, torre de visión 5e-6) sobre 78.860 imágenes de página y línea. El conjunto de datos incluye páginas de manuscritos con transcripciones alineadas o e-textos (Abhidharmakośabhāṣya, Prasannapadā, Madhyāntavibhāgaṭīkā, Laṅkāvatāra, Suśruta, Abhidharmakośavyākhyā, Jñānaśrīmitra, Vimalakīrtinirdeśa y otros), colecciones de manuscritos (Universidad de Tokio, Universidad de Kioto, Cambridge University Library vía BDRC con 70 manuscritos, microfilmes IASWR y más colecciones nepalíes de BDRC), imágenes de línea (Brāhmī de Gilgit, Pracalit, Skandapurāṇa, líneas sintéticas de Siddham) y datos de replay (Devanagari impreso, IAST, tibetano y CJK) para mitigar el olvido catastrófico.

Sobre la base congelada se entrenan siete adaptadores LoRA (rango 16, todas las proyecciones del modelo de lenguaje) más la compuerta de enrutamiento con una época sobre 81.933 filas, con una pérdida de enrutamiento hacia el grupo de escritura de cada fuente que decae gradualmente para permitir que la compuerta enrute por lo que mejor lea. Los grupos de expertos son: e0 alternativas nepalíes (Newārī y escrituras con gancho), e1 escrituras orientales (Pāla/Proto-Bengali, bengalí, maithili), e2 Siddhamātṛkā/Kuṭila, e3 Brāhmī de Gilgit/Bamiyan, e4 Devanagari de manuscrito, e5 Devanagari impreso e IAST, y e6 tibetano y CJK. Existe además una variante `base_edit`/`adapters_edit` con una cabeza de atención recurrente (capa 14, cabeza 14) desactivada, empleada como respaldo cuando el modelo entra en bucles de repetición.

## Capacidades

- OCR de imágenes de página completa (hojas de palma, papel, fotogramas de microfilme, páginas impresas) con salida en HTML estructurado (divs con `data-label` y `data-bbox` normalizado 0-1000).
- Reconocimiento de texto manuscrito (HTR) en múltiples escrituras históricas del sánscrito: Newārī, Pāla/Proto-Bengali, Siddhamātṛkā, Kuṭila, Brāhmī de Gilgit/Bamiyan y Devanagari de manuscrito.
- OCR de sánscrito impreso en Devanagari e IAST con espaciado normal de palabras.
- Salida en Devanagari para todas las escrituras de manuscrito; los expertos e0 a e4 y e6 escriben akshara a akshara (`tac cai tad`).
- Enrutamiento automático por escritura mediante compuerta MLP sobre características de imagen de la base.
- Detección y reparación de bucles de repetición con relectura mediante el modelo de respaldo (`_edit`), disponible solo en la imagen Docker.
- Servidor compatible con OpenAI (`/v1/chat/completions` con nombre de modelo `datalab-to/surya-ocr-2`) para integración con el pipeline de layout y OCR de Surya.
- Compatibilidad con vLLM mediante `--lora-modules` para seleccionar un experto manualmente.
- Soporte secundario de tibetano y CJK para citas y notas modernas.

## Casos de uso

- Digitalización masiva de colecciones de manuscritos: el modelo procesa páginas completas mediante enrutamiento automático a uno de siete expertos según la escritura, integrable en pipelines de digitalización de bibliotecas (Tokio, Kioto, Cambridge, microfilmes IASWR) con contextos de 16.384 tokens para páginas largas.
- Generación de textos e-text para estudios budistas: sirve para convertir hojas de palma del Abhidharmakośabhāṣya o Pracalit en Devanagari utilizable, con tasas de error de 4,9 a 16,2 % en manuscritos nepalíes, permitiendo búsqueda y cotejo con transcripciones existentes.
- Recuperación de microfilmes y archivos históricos: adecuado para fotogramas de microfilm IASWR y colecciones nepalíes de BDRC, aunque la calidad de lectura empeora en materiales poor y escrituras raras.
- OCR de colecciones impresas modernas: el experto e5 procesa Devanagari impreso e IAST con espaciado normal y CER de 1,4 % en cargas reales de usuario, útil para digitalizar libros y revistas en sánscrito.
- Integración en el pipeline OCR de Surya: al exponer la API de Surya (`/v1/chat/completions`, nombre de modelo `datalab-to/surya-ocr-2`), el modelo puede sustituir directamente al OCR estándar en un pipeline existente de detección de layout y OCR.
- Procesamiento con detección de bucles en producción: la imagen Docker detecta repeticiones y reescribe páginas afectadas con el modelo de respaldo con una cabeza de atención desactivada, lo que lo hace apto para lotes sin supervisión.
- Investigación sobre enrutamiento de expertos: el modelo y su compuerta publicada (`gate.pt`) sirven como caso de estudio de MoLE sobre datos reales de colecciones históricas.

## Benchmarks y rendimiento

Character error rate (CER, %, solo letras, menor es mejor) en páginas reservadas:

| Material de prueba | Páginas | CER |
|---|---|---|
| Manuscritos orientales en hoja de palma (Abhidharmakośabhāṣya) | 10 | 8,2 |
| Manuscritos nepalíes (Prasannapadā, Suśruta, IASWR, Pracalit) | 501 | 4,9 a 16,2 |
| Colección de la Universidad de Tokio | 1.253 | 14,2 |
| Colección de la Universidad de Kioto | 150 | 17,9 |
| Líneas Brāhmī de Gilgit | 121 | 16,6 |
| Cambridge University Library | 150 | 33,6 |
| Devanagari impreso (cargas reales de usuario) | 10 | 1,4 |

Los microfilmes de baja calidad y las escrituras más raras presentan tasas de error superiores a las recogidas en la tabla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio pesa 5,9 GB (base safetensors más siete adaptadores LoRA y `gate.pt`); la carga simultánea de todos los adaptadores con vLLM requiere margen adicional.
- GPU recomendadas: no disponible en la documentación. Por tamaño del base, la inferencia práctica en FP16/BF16 requeriría GPUs de clase profesional; no se especifican modelos concretos.
- Cabida en consumer GPU: no disponible (el modelo no publica cuantizaciones GGUF y el despliegue documentado usa vLLM).
- Despliegue: vLLM con `--enable-lora --max-lora-rank 16 --lora-modules` y `--trust-remote-code --max-model-len 16384`, o la imagen Docker del repositorio de GitHub con servidor compatible con OpenAI.
- Latencia y throughput: no disponibles. Nota operativa: las páginas en akshara espaciado requieren aproximadamente un 30 % más de tokens, por lo que conviene reservar al menos 4.800 tokens de salida por página completa.
- Espaciado de salida: en vLLM plano es necesario eliminar los espacios entre dos caracteres Devanagari (`re.sub(r'(?<=[\u0900-\u097F]) +(?=[\u0900-\u097F])', '', text)`); la imagen Docker lo hace automáticamente.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mitra-sanskrit-ocr-htr | MoLE sobre Surya-OCR-2 | 16.384 tokens | CER 1,4–33,6 % según material | OpenRAIL (AI Pubs OpenRAIL-M modificada) | Hugging Face + imagen Docker |
| datalab-to/surya-ocr-2 | Base multimodal OCR | No disponible en esta ficha | No disponible | AI Pubs OpenRAIL-M modificada | Hugging Face |
| Otros OCR de sánscrito | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo es un derivado directo de datalab-to/surya-ocr-2; no se dispone de datos comparativos con otros sistemas de OCR/HTR de sánscrito en la información proporcionada.

## Limitaciones y advertencias

- La salida es siempre Devanagari para todas las escrituras de manuscrito, independientemente de la escritura de origen.
- Los números de folio marginales y las adiciones posteriores a menudo no se leen.
- Las páginas largas pueden provocar repeticiones o paradas prematuras. La imagen Docker detecta y repara la mayoría de repeticiones; vLLM plano no. Las páginas que se detienen antes de tiempo no se detectan.
- La compuerta se entrenó con páginas a resolución completa (la model card se interrumpe aquí).
- Microfilmes de baja calidad y escrituras raras obtienen resultados claramente peores que las cifras de la tabla.
- El modelo no publica cuantizaciones ligeras (GGUF, etc.), lo que limita su uso en hardware de consumo.
- La licencia es OpenRAIL (AI Pubs OpenRAIL-M modificada) con restricciones de uso del Anexo A: conviene revisarlas antes de cualquier despliegue comercial.
- No se han publicado datos de sesgos del modelo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/buddhist-nlp/mitra-sanskrit-ocr-htr
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2
- Servidor de inferencia (código e imagen Docker): https://github.com/dharmamitra/mitra-sanskrit-ocr-htr
