# Clemspace/CandideEncoder

## Resumen

CandideEncoder es un modelo de lenguaje bidireccional (encoder) de 135,6 millones de parámetros especializado en francés impreso anterior a 1800. Lo desarrolla Clemspace en el marco del proyecto Candide, vinculado a las colecciones del ERC ModERN, y está pensado como pieza complementaria de un modelo generativo entrenado sobre el mismo corpus y el mismo tokenizador. Su función principal es la de un modelo de tipo fill-mask (enmascarado de palabras) orientado a tareas de etiquetado y clasificación sobre francés moderno temprano (*early modern French*).

La arquitectura sigue el diseño de ModernBERT-base: 22 capas con QK-norm y atención bidireccional, con un total de 135.634.564 parámetros. Se entrenó sobre 3,41 mil millones de tokens procedentes de impresos franceses datados en 1800 o antes, en 19,5 horas sobre una única NVIDIA A40. El corpus procede de las colecciones ModERN, de acceso cerrado y no distribuidas, con predominio de publicaciones periódicas del siglo XVIII y errores de OCR incluidos.

El modelo resulta relevante para humanidades digitales y filología computacional porque ofrece una alternativa consciente de la variación diacrónica frente a encoders de francés moderno como CamemBERT o D'AlemBERT, y porque comparte tokenizador con el modelo generativo del mismo proyecto, lo que facilita pipelines coherentes sobre prensa y textos de la época. Se distribuye con licencia MIT y pesos en safetensors float32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT-base, 22 capas, QK-norm) |
| Parámetros totales | 135.634.564 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en float32) |
| Idiomas soportados | Francés (etiqueta `fr`); variante histórica anterior a 1800 |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), tokenizer.json, config.json, release.json |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional basado en ModernBERT-base, con 22 capas y normalización QK-norm, lo que lo sitúa en la familia de encoders modernos con atención eficiente. El cabezal es de tipo fill-mask (masked language modeling), por lo que se entrena y evalúa restaurando palabras enmascaradas. El tokenizador es byte-level, con 32.132 entradas, y es compartido con el modelo generativo del proyecto Candide, lo que garantiza consistencia de segmentación entre ambos.

El entrenamiento se realizó sobre 3,41 mil millones de tokens de impresos franceses datados en 1800 o antes, procedentes de las colecciones del ERC ModERN, de acceso cerrado y no distribuidas. El corpus está dominado por publicaciones periódicas del siglo XVIII, con una parte importante digitalizada mediante OCR y, por tanto, con errores de reconocimiento incluidos. El coste de entrenamiento fue de 19,5 horas en una NVIDIA A40. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación, algo esperable en un encoder de este tipo. El repositorio incluye un fichero `release.json` con la procedencia (checkpoint de origen y su sha256, paso de entrenamiento y commit de código) y se verificó que la exportación produce las mismas logits que el checkpoint de entrenamiento.

## Capacidades

- Restauración de palabras enmascaradas (fill-mask) sobre francés histórico anterior a 1800.
- Extracción de representaciones contextuales para etiquetado de secuencias (POS tagging, NER, detección de spans).
- Clasificación de textos periodísticos y documentos de la época moderna temprana.
- Detección de reutilización textual y de anécdotas en prensa histórica, según los usos previstos declarados por el autor.
- Alternativa consciente del periodo a encoders de francés moderno en pipelines de humanidades digitales.
- Tokenizador byte-level compartido con el modelo generativo del proyecto, lo que permite encadenar encoder y generador sobre el mismo texto.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Etiquetado morfosintáctico de corpus históricos: fine-tuning sobre FreEM-LPM o esquemas propios para anotar prensa del siglo XVIII, aprovechando que el modelo ya ha visto ortografía original y errores de OCR del periodo.
- Detección de reutilización textual en prensa: usar las representaciones del encoder para localizar pasajes paralelos o anécdotas repetidas entre publicaciones periódicas, un uso previsto explícitamente por el autor.
- Clasificación temática de gacetas y periódicos: entrenar un cabezal de clasificación sobre las representaciones del encoder para organizar colecciones digitalizadas por género, sección o materia.
- Reconocimiento de entidades nombradas históricas: adaptar el modelo para identificar personas, lugares y obras en textos anteriores a 1800, donde los encoders modernos fallan por variación ortográfica.
- Búsqueda semántica en archivos digitalizados: generar embeddings de pasajes para un motor de recuperación sobre corpus ModERN, con la ventaja de que el modelo está entrenado sobre la misma distribución que los documentos consultados.
- Normalización y limpieza asistida de OCR: emplear el modelo para puntuar o corregir palabras dudosas mediante fill-mask en fragmentos con errores de reconocimiento.
- Análisis de variación diacrónica: comparar representaciones entre siglos XVI, XVII y XVIII para estudiar cambios léxicos y ortográficos, teniendo en cuenta el desequilibrio del corpus hacia el XVIII.

## Benchmarks y rendimiento

Evaluación en etiquetado POS de francés moderno temprano sobre FreEM-LPM (Gabay et al. 2022), ortografía original, con pasajes de test presentes en el corpus excluidos; precisión media por palabra sobre 3 semillas de fine-tuning.

| Modelo | Siglo XVI | Siglo XVII | Siglo XVIII | Media (3 épocas, 3e-5) | Media (protocolo publicado) |
|---|---|---|---|---|---|
| Este encoder, sin preentrenamiento | No disponible | No disponible | No disponible | 88,25 | 84,48 |
| CamemBERT-base | No disponible | No disponible | No disponible | 94,07 | 93,10 |
| D'AlemBERT | 93,7 | 96,8 | 96,8 | 95,73 | 95,83 |
| **Este encoder** | 92,8 | 95,9 | 97,0 | 95,23 | 94,76 |

El modelo iguala a D'AlemBERT en el siglo XVIII y queda por detrás en los siglos XVI y XVII, donde el corpus de entrenamiento es más escaso. El autor señala que los errores se concentran en formas tempranas ausentes de los datos de fine-tuning y descarta que el tokenizador sea la causa, ya que ambos modelos segmentan igual las palabras del periodo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6 GB en float32 para los pesos (135,6 M de parámetros); el consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en lote pequeño; el entrenamiento original se hizo en una NVIDIA A40.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, incluso en float32.
- Opciones de despliegue: la model card indica cargar mediante `load_encoder` del repositorio Candide (`scripts/export_release.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CandideEncoder | 135,6 M | No disponible | Encoder fill-mask de francés anterior a 1800 | MIT | Hugging Face (Clemspace/CandideEncoder) |
| CamemBERT-base | ~110 M | 512 tokens (estándar RoBERTa) | Encoder de francés moderno | MIT | Hugging Face |
| D'AlemBERT | ~110 M | 512 tokens (estándar RoBERTa) | Encoder de francés moderno | MIT | Hugging Face |

En la comparativa de rendimiento POS, CandideEncoder obtiene 95,23 de media frente a 95,73 de D'AlemBERT y 94,07 de CamemBERT-base, con ventaja en el siglo XVIII (97,0) y desventaja en los siglos XVI y XVII. No se dispone de comparación con otros encoders históricos en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de corpus: predominio de publicaciones periódicas del siglo XVIII; el rendimiento cae en los siglos XVI y XVII por escasez de datos.
- Calidad del texto de entrenamiento: buena parte del corpus procede de OCR con errores de reconocimiento incluidos, lo que puede trasladarse a las representaciones.
- Corpus cerrado: las colecciones ModERN no se distribuyen, por lo que no es posible reproducir el entrenamiento ni auditar completamente los datos.
- Riesgo de alucinación: aunque es un encoder y no genera texto libre, la restauración fill-mask puede proponer formas plausibles pero incorrectas, especialmente en palabras raras o mal digitalizadas.
- Limitaciones de idioma: entrenado exclusivamente sobre francés histórico; no se garantiza un comportamiento correcto en otras lenguas ni en francés contemporáneo.
- Contexto: la longitud máxima de secuencia no se documenta en la información disponible; conviene verificarla en `config.json` antes de usarlo en producción.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios ajenos al corpus de entrenamiento.
- Integración: requiere el repositorio Candide y su función `load_encoder`; no hay soporte documentado para frameworks de serving estándar.
- Madurez: modelo con muy pocas descargas (16) y un solo like en el momento de la consulta; conviene validarlo en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clemspace/CandideEncoder
- Repositorio de software Candide: https://github.com/Clemspace/Candide (rama `v1.0.0-dh2027`)
- Artículo: Castellon, de Jurquet, Roe. *Cultivating Our Corpus: Candide, a Language Model of French Bounded at 1800* (enviado a DH2027).
- Artículo complementario: *The Best of All Possible Corpora? What a Language Model of French Learns from Its Archive* (enviado a DH2027).
- Referencia de evaluación: FreEM-LPM, Gabay et al. 2022 (no se proporciona URL en la información disponible).
- Proyecto ERC ModERN: no se proporciona URL en la información disponible.
