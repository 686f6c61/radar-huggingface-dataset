# az225/privacy-masker-ja-pii-ner-30m

## Resumen

privacy-masker-ja-pii-ner-30m es un modelo de reconocimiento de entidades nombradas (NER) a nivel de carácter, entrenado por el usuario de Hugging Face az225 para detectar información de identificación personal (PII) en textos japoneses. Identifica cinco tipos de entidad —nombres de persona (PERSON), organizaciones (ORG), lugares (LOCATION), instalaciones (FACILITY) y direcciones (ADDRESS)— y devuelve los tramos (spans) con precisión de carácter, lo que resulta clave en japonés, donde la tokenización por subpalabras complica la delimitación exacta de las entidades.

El modelo está diseñado como detector NER de la librería Python privacy-masker (MIT), que se encarga de la seudonimización y anonimización de textos japoneses. Se carga mediante la clase `CharHeadNerDetector` de dicha librería y no funciona con el pipeline estándar de `transformers` para token-classification. Se basa en el encoder cl-nagoya/ruri-v3-30m (ModernBERT japonés de 30 millones de parámetros), afinado íntegramente, con una cabecera de carácter adicional. Su licencia es Apache-2.0, lo que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) + cabecera de clasificación a nivel de carácter (BIO) |
| Parametros totales | 36.705.536 (encoder ~36,6 M + cabecera de carácter 87.947) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 400 caracteres por chunk (solapamiento de 50 caracteres, máximo 512 tokens) |
| Tipos de cuantizacion | no disponible (solo pesos en precisión original) |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, char_head.safetensors, person_role_head.safetensors) |

## Arquitectura y entrenamiento

El modelo emplea como encoder cl-nagoya/ruri-v3-30m, un ModernBERT japonés de 10 capas y hidden de 256, afinado en todas sus capas. Sobre los estados ocultos de los subtokens, una cabecera ligera (87.947 parámetros adicionales) expande las representaciones a nivel de carácter y les añade características de incrustación de carácter, tipo de carácter y posición dentro del token, para predecir etiquetas BIO por carácter (11 etiquetas en total). Los pesos finales son la media simple de varias épocas de un mismo entrenamiento.

Los datos de entrenamiento combinan: el dataset stockmark/ner-wikipedia-dataset (Wikipedia, CC BY-SA 3.0), las particiones de entrenamiento y desarrollo de UD Japanese GSD (CC BY-SA 4.0), y documentos sintéticos generados con plantillas escritas por un LLM (Qwen/Qwen3.8-27B-FP8) a las que se insertaron nombres de nvidia/Nemotron-Personas-Japan (CC BY 4.0) y valores sintéticos derivados de datos postales de Japón Post, además de ejemplos negativos sin PII. Los textos de evaluación se excluyeron del entrenamiento. Adicionalmente, incluye una cabecera opcional de rol de persona (person_role_head), entrenada con el encoder congelado, que determina si un nombre aparece como figura pública o privada en el contexto, usando datos sintéticos generados con un LLM y etiquetas débiles derivadas del propio corpus NER.

## Capacidades

- Detección de PII en japonés a nivel de carácter con tramos exactos para PERSON, ORG, LOCATION, FACILITY y ADDRESS.
- Etiquetado BIO de 11 etiquetas, con distinción entre direcciones con número de calle (ADDRESS) y lugares sin número (LOCATION).
- Procesado de textos largos mediante chunks de 400 caracteres con solapamiento de 50.
- Cabecera opcional de rol de persona que clasifica menciones de nombres como públicas o privadas a partir del contexto (umbral por defecto 0,8).
- Integración con la librería privacy-masker para seudonimización (sustitución por tokens tipo `<PERSON_001>`), sustitución por seudónimos y resolución de duplicados.
- Complementariedad con detectores de expresiones regulares (teléfonos, correos, códigos postales, fechas) y de nombres de usuario (handles) de la propia librería.
- Fijado de versión del modelo mediante revision de commit para despliegues reproducibles.

## Casos de uso

- Anonimización de textos antes de enviarlos a LLM: mediante la política `llm_input` de privacy-masker, las PII se sustituyen por tokens tipo `<TYPE_001>` antes de pasar el texto a un modelo de lenguaje externo, evitando fugas de datos personales.
- Cumplimiento de privacidad en logs de aplicaciones: detección y enmascaramiento de nombres, organizaciones y direcciones en registros de conversaciones de chatbots o sistemas de atención al cliente en japonés.
- Preparación de corpus para entrenamiento de modelos: limpieza de documentos japoneses (informes, transcripciones, artículos) para eliminar PII antes de publicar o reutilizar datos.
- Redacción documental con revisión humana: el propio autor indica que el modelo no garantiza ausencia de omisiones, por lo que es adecuado como primer paso automático seguido de revisión manual en procesos de desidentificación.
- Distinción de menciones públicas y privadas de nombres celebres: con la cabecera de rol, se puede conservar la mención de una persona pública en un texto periodístico mientras se oculta la misma persona mencionada en un contexto privado.
- Pipeline de procesamiento de datos personales en empresas japonesas: combinación del NER con detectores de regex para cubrir teléfonos, correos y códigos postales en flujos de anonimización automatizados.
- Investigación en NER japonés a nivel de carácter: el modelo y su cabecera sirven como referencia para arquitecturas de token classification sobre subpalabras con expansión a carácter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (F1 de NER sobre conjuntos públicos) en la información disponible. La model card únicamente ofrece cifras parciales de la cabecera de rol de persona, medidas de forma integrada con el detector y con muestras pequeñas, que el propio autor presenta como orientativas:

| Escenario | Nombres | Solo reglas (conservados) | Con cabecera (conservados) |
|---|---|---|---|
| Nombres privados sustituidos por nombres comunes | 152 | 152 | 1 |
| Nombres privados sustituidos por nombres de famosos | 152 | 152 | 3 |
| Textos periodísticos (40 personas públicas conocidas) | 62 | 40 | 37 |

En textos sintéticos no vistos durante el entrenamiento, con umbral 0,8: 0,75 % de menciones privadas clasificadas como públicas y 85,7 % de menciones públicas correctamente conservadas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~36,7 M de parámetros en precisión original, el modelo ocupa menos de 200 MB en disco (model.safetensors de ~147 MB), por lo que es viable en CPU y en cualquier GPU con 1 GB o más de VRAM libre.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (incluso integradas o portátiles) es suficiente. No se necesitan A100, H100 ni tarjetas de gama alta.
- Consumer GPUs: cabe sobradamente en cualquier GPU de consumo; la inferencia en CPU es completamente práctica dado el tamaño.
- Opciones de despliegue: exclusivamente mediante la librería privacy-masker (pip install 'privacy-masker[transformers]') con la clase `CharHeadNerDetector`. No es compatible con `pipeline("token-classification")` ni con `AutoModelForTokenClassification` de transformers; el widget de inferencia del Hub no aplica (inference: false). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Idioma | Licencia |
|---|---|---|---|---|
| az225/privacy-masker-ja-pii-ner-30m | 36,7 M | NER de PII a nivel de carácter | japonés | Apache-2.0 |
| cl-nagoya/ruri-v3-30m (base) | 30 M (encoder) | embeddings de frase, sin detección de PII | japonés | Apache-2.0 |
| stockmark/ner-wikipedia-bert-base-japanese | no disponible | NER general (dataset Wikipedia) | japonés | no disponible |

El modelo se distingue de los NER japoneses generales en que está especializado en PII para anonimización, opera a nivel de carácter (evitando errores de límite por subtokenización) y se integra en un pipeline completo de seudonimización (privacy-masker) en lugar de ser un modelo suelto de token classification.

## Limitaciones y advertencias

- Pueden producirse omisiones y detecciones en exceso; el autor recomienda explícitamente combinarlo con revisión humana y evaluarlo sobre los documentos propios antes de desplegarlo.
- No garantiza el cumplimiento de la ley de protección de datos personales japonesa (APPI) ni de otras normativas; es una herramienta técnica, no un certificado de conformidad.
- No está pensado para identificar ni rastrear personas; su finalidad es la desidentificación.
- Teléfonos, correos, códigos postales y fechas quedan fuera del NER: deben cubrirse con los detectores de regex y de handles de privacy-masker.
- La cabecera de rol es contextual y puede equivocarse: en frases cortas o con poco contexto tiende a clasificar como privada, lo que puede ocultar menciones de personas públicas. El autor recomienda usarla solo para rechazar conservaciones, no de forma predeterminada.
- Las cifras de la cabecera de rol provienen de muestras pequeñas y de datos parcialmente usados en desarrollo; deben tomarse como orientativas.
- Los datos de entrenamiento no se redistribuyen, y los documentos y nombres sintéticos tampoco.
- Idioma único: japonés. No es utilizable en otros idiomas sin reentrenamiento.
- Requiere la librería privacy-masker para su uso; no es cargable como modelo estándar de transformers (solo el encoder es legible con AutoModel).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/az225/privacy-masker-ja-pii-ner-30m
- Librería privacy-masker (GitHub): https://github.com/NishidaAzuharu/privacy-masker
- Modelo base (encoder): https://huggingface.co/cl-nagoya/ruri-v3-30m
- Dataset stockmark/ner-wikipedia-dataset: https://huggingface.co/datasets/stockmark/ner-wikipedia-dataset
- Dataset nvidia/Nemotron-Personas-Japan: https://huggingface.co/datasets/nvidia/Nemotron-Personas-Japan
- UD Japanese GSD: https://github.com/megagonlabs/UD_Japanese-GSD
- LLM usado para datos sintéticos: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
