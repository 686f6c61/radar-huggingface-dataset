# akashiitkanpur/indian-legal-lm-58m-ner

## Resumen

`indian-legal-lm-58m-ner` es un modelo de reconocimiento de entidades nombradas (NER) especializado en el dominio legal indio, desarrollado por el equipo akashiitkanpur en el marco del capstone CS781 del IIT Kanpur. Se trata de un ajuste fino del modelo base `indian-legal-lm-58m` mediante LoRMA+ (adaptación de bajo rango multiplicativa) y una cabeza de clasificación de tokens, diseñado para extraer 12 tipos de entidades legales (jueces, tribunales, abogados, leyes, precedentes, fechas, números de caso, etc.) del texto completo de sentencias judiciales indias, devolviéndolas como *spans* de caracteres exactos.

El modelo tiene 58,7 millones de parámetros y procesa documentos de cualquier longitud mediante ventanas deslizantes de 512 tokens con solapamiento de 256, usando atención bidireccional sobre cada ventana y decodificación Viterbi restringida por BIO. Es relevante porque aborda una tarea muy específica y poco cubierta —la extracción estructurada de información de sentencias indias en inglés— con un modelo pequeño que puede ejecutarse en CPU en unos segundos por sentencia típica (unos 7.000 tokens).

Su rendimiento es modesto: Macro-F1 estricto de 0,4997 en el conjunto de test oficial (puesto 80 de 131), con gran variación entre tipos de entidad. Está pensado para investigación y docencia, no para producción sin supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (10 capas, RMSNorm, RoPE, SwiGLU, atención multi-cabeza, 576 de dimensión oculta) con atención bidireccional y cabeza de clasificación de tokens |
| Parametros totales | 58.714.009 (58,7 M); los 0,38 M de parámetros LoRMA+ entrenados están fusionados en los pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 512 tokens con paso de 256; documentos de cualquier longitud mediante agregación por ventanas |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` (sin licencia open source elegida; uso más allá de investigación y docencia requiere permiso del autor) |
| Formato de pesos | safetensors (tamaño del repo: 0,2 GB) |
| Pipeline | token-classification (también etiquetado como feature-extraction) |
| Modelo base | akashiitkanpur/indian-legal-lm-58m |
| Requiere `trust_remote_code` | Sí (atención bidireccional personalizada) |

## Arquitectura y entrenamiento

El backbone es un transformer de 10 capas con RMSNorm, RoPE, SwiGLU y atención multi-cabeza de 576 dimensiones ocultas, adaptado para leer el texto de forma bidireccional (cada token ve toda la ventana), algo que los modelos estilo Llama estándar no pueden hacer. Sobre él se añade una cabeza lineal que produce puntuaciones para 25 etiquetas BIO (`O` más `B-`/`I-` para cada una de las 12 entidades). El pipeline de inferencia tokeniza el texto mapeando cada token a sus caracteres exactos, procesa el documento en ventanas de 512 tokens cada 256, asigna a cada token las puntuaciones de la ventana donde está más lejos de los bordes y decodifica con Viterbi restringido por BIO sobre todo el documento, convirtiendo las secuencias de etiquetas en *spans* de caracteres recortados de espacios.

El entrenamiento usó el conjunto L-NER de la competición CS781: 70 sentencias indias en inglés (folds 1 y 2) con 8.393 *spans* dorados, reservando 10 documentos (15 %) como dev con al menos 5 *spans* por etiqueta. Se aplicó LoRMA+ (rango 8, α 8) sobre las proyecciones de atención con el backbone congelado y la cabeza entrenada por completo. Las ventanas de 512 tokens se muestrearon aleatoriamente cada época, duplicando la frecuencia de las que contenían etiquetas raras (abogados, testigos). La pérdida fue entropía cruzada con pesos de clase proporcionales a 1/√frecuencia y peso 0,5 para `O`; optimizador AdamW (lr 5e-4 adaptadores / 1e-3 cabeza, weight decay 0,01, warmup 10 %, clip de gradiente 1,0, batch de 8 ventanas). Se entrenó con early stopping sobre Macro-F1 estricto en dev (paciencia 8), 21 épocas en total; el checkpoint publicado es de la época 13. Entrenamiento en una GPU de Colab con precisión mixta, unos 9 minutos.

## Capacidades

- Reconocimiento de 12 tipos de entidades legales en sentencias indias: `APP` (apelante/demandante), `RESP` (demandado), `COURT` (tribunal), `A.COUNSEL` (abogado del apelante), `R.COUNSEL` (abogado del demandado), `JUDGE` (juez), `WIT` (testigo), `AUTH` (autoridad: policía, organismo público), `STAT` (ley/disposición), `PREC` (precedente citado), `DATE` (fecha) y `CASENO` (número de caso).
- Devuelve *spans* de caracteres exactos (`start`, `end` exclusivo, `label`, `text`) mediante `model.predict(text, tokenizer)`, que acepta un texto o una lista de textos.
- Procesa documentos de cualquier longitud (sentencias típicas de unos 7.000 tokens en unos segundos en CPU).
- Tokenizador propio con cada signo de puntuación como pre-token independiente, para que las entidades puedan terminar en límites de token.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de extracción de entidades, no generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Indexación y búsqueda de jurisprudencia: extraer tribunales, jueces, leyes citadas y precedentes de sentencias para construir índices estructurados que permitan búsquedas por entidad en bases de datos judiciales.
- Construcción de grafos de citas legales: usar las entidades `PREC` y `CASENO` para enlazar sentencias que se citan entre sí y detectar precedentes relevantes en un corpus.
- Anonimización y revisión de documentos: localizar nombres de partes (`APP`, `RESP`), abogados y testigos para su pseudonimización o para revisiones de cumplimiento antes de publicar sentencias.
- Extracción de metadatos para gestión documental: obtener fecha, número de caso, tribunal y juez de forma automática para clasificar y archivar expedientes judiciales.
- Investigación académica en NLP legal: servir como línea base reproducible (código y datos disponibles) para experimentar con NER legal en inglés indio y comparar técnicas de adaptación como LoRMA+.
- Preprocesado para sistemas de resumen o QA legal: segmentar y etiquetar entidades antes de alimentar un pipeline posterior de resumen o respuesta a preguntas sobre sentencias.
- Docencia en procesamiento de lenguaje legal: ejemplo completo de ajuste fino con adaptadores de bajo rango, decodificación Viterbi restringida y evaluación estricta por *span*.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Test oficial, Macro-F1 estricto | 0,4997 (precisión 0,4967, recall 0,5204) |
| Ranking en competición | Puesto 80 de 131 |
| Dev, Macro-F1 estricto | 0,5007 (10 documentos reservados) |

Desglose de F1 estricto en dev por tipo de entidad:

| Etiqueta | F1 estricto (dev) |
|---|---|
| DATE | 0,90 |
| COURT | 0,81 |
| STAT | 0,70 |
| R.COUNSEL | 0,70 |
| JUDGE | 0,67 |
| A.COUNSEL | 0,61 |
| CASENO | 0,59 |
| PREC | 0,39 |
| WIT | 0,22 |
| RESP | 0,21 |
| AUTH | 0,17 |
| APP | 0,03 |

"Estricto" significa que un *span* predicho solo cuenta si coinciden exactamente inicio, fin y etiqueta con el *span* dorado. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 58,7 M de parámetros en precisión completa (fp32) ocupa aproximadamente 235 MB de pesos, y en fp16 alrededor de 120 MB. El repo completo pesa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer sirve; el autor reporta ejecución en una GPU de Colab (entrenamiento en unos 9 minutos). No se requieren A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) y también funciona en CPU: una sentencia típica de unos 7.000 tokens tarda unos segundos en CPU.
- Opciones de despliegue: librería `transformers` con `trust_remote_code=True` (es la vía documentada). No hay indicios de soporte en vLLM, llama.cpp, Ollama o TGI, ya que requiere código personalizado para la atención bidireccional y el decodificador Viterbi.
- Latencia y throughput: unos segundos por sentencia de 7.000 tokens en CPU; no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `indian-legal-lm-58m` comparte arquitectura y tamaño (58,7 M de parámetros) pero no está ajustado para NER; este modelo añade la cabeza de clasificación y los adaptadores LoRMA+ fusionados sin aumentar el coste de inferencia. No se han encontrado en la información disponible otros modelos de NER legal indio con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Rendimiento bajo: F1 estricto en torno a 0,50; aproximadamente la mitad de las entidades se pierden o tienen límites incorrectos. Es imprescindible revisar la salida antes de confiar en ella.
- Etiquetas muy desequilibradas: `APP` (0,03), `AUTH` (0,17), `RESP` (0,21) y `WIT` (0,22) fallan casi por completo; los nombres de las partes (apelante frente a demandado) se confunden o se omiten con frecuencia.
- Datos de entrenamiento muy estrechos: solo 70 sentencias indias en inglés; otros tribunales, otros países y texto con ruido de OCR no están probados.
- Sin anidamiento: los *spans* son planos; una entidad dentro de otra no se devuelve.
- Solo inglés; no hay soporte multilingüe.
- Licencia `other` sin licencia open source elegida: para usos más allá de investigación y docencia, o antes de redistribuir los pesos, hay que pedir permiso al autor mediante la pestaña Community. Los pesos se comparten con permiso de Exploration Lab, propietario del dataset CS-781 Capstone.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en entornos sensibles.
- No es asesoramiento legal: las extracciones no deben usarse como base para decisiones jurídicas sin verificación humana.
- Riesgo de alucinación de *spans*: el decodificador Viterbi puede producir etiquetas plausibles sobre texto ambiguo; la precisión de 0,4967 indica que cerca de la mitad de las predicciones no coinciden exactamente con el *span* dorado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m-ner
- Modelo base: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m
- Código de entrenamiento (notebook de la fase 2): https://github.com/akashiitkanpur/cs781-capstone/tree/main/phase2_ner
- Dataset de entrenamiento: https://huggingface.co/datasets/Exploration-Lab/CS-781-Capstone
