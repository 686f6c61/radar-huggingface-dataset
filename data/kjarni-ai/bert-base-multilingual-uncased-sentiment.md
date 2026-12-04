# kjarni-ai/bert-base-multilingual-uncased-sentiment

## Resumen

`kjarni-ai/bert-base-multilingual-uncased-sentiment` es un reempaquetado del modelo `nlptown/bert-base-multilingual-uncased-sentiment`, un clasificador BERT multilingüe que asigna una puntuación de 1 a 5 estrellas a reseñas de productos. El autor del reempaquetado es kjarni-ai, que lo distribuye listo para ejecutarse con Kjarni, su runtime nativo multiplataforma que no requiere Python, servidor ni servicio en la nube. Los pesos son idénticos byte a byte a los del modelo original; solo cambia el empaquetado.

El modelo resuelve un problema acotado y bien definido: análisis de sentimiento granular (no binario) sobre texto de reseñas en inglés, neerlandés, alemán, francés, italiano y español. Al ser un BERT base con 167,4 millones de parámetros y una ventana de 512 tokens, es adecuado para clasificación de alta velocidad en CPU, sin GPU, y con una huella de disco de aproximadamente 670 MB.

Su relevancia actual radica en la ergonomía de despliegue: ofrece enlaces nativos para Rust, Python, C#, C++, Go y línea de comandos, con resultados que coinciden con transformers hasta cuatro decimales en los ejemplos publicados. Es una opción práctica para equipos que quieren inferencia local de sentimiento sin arrastrar un stack de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, uncased), cabeza de clasificación de secuencia con 5 etiquetas |
| Parametros totales | 167.360.261 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT base) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en precisión original; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | en, nl, de, fr, it, es |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más `tokenizer.json`, `config.json` y ficheros de tokenizer |
| Clase de modelo | `BertForSequenceClassification` |
| Modelo base | nlptown/bert-base-multilingual-uncased-sentiment |
| Tamano del repo | 1,3 GB |
| Libreria | kjarni (compatible tambien con transformers) |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder BERT base multilingüe en modo uncased, con vocabulario multilingüe compartido y una cabeza lineal de clasificación sobre el token `[CLS]` que produce cinco logits correspondientes a 1, 2, 3, 4 y 5 estrellas. No hay mecanismos de atención lineal, decodificación especulativa ni componentes MoE: es un encoder bidireccional clásico optimizado para clasificación, no para generación.

El entrenamiento corresponde al modelo original de nlptown, afinado sobre reseñas de productos multilingües con la puntuación en estrellas como supervisión. La model card de este reempaquetado no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos deben consultarse en la ficha del modelo original. La innovación de este artefacto es puramente de empaquetado: se añade un `tokenizer.json` generado a partir del `vocab.txt` original y se re-guardan configuración y tokenizer con una versión más reciente de transformers, manteniendo los pesos sin modificar.

## Capacidades

- Clasificación de sentimiento granular en cinco clases (1 a 5 estrellas) sobre texto de reseñas.
- Salida probabilística por clase, útil para umbrales y para detectar ambigüedad (por ejemplo, distribuciones repartidas entre 3 y 4 estrellas).
- Multilingüe en seis idiomas: inglés, neerlandés, alemán, francés, italiano y español, con un único modelo y sin enrutado por idioma.
- Ejecución local en CPU mediante el runtime Kjarni, sin Python, sin servidor y sin llamadas a la nube.
- Enlaces nativos para Rust, Python, C#, C++ (C++23), Go y CLI.
- Compatibilidad con transformers para quienes prefieran el ecosistema Python estándar.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderación y triaje de reseñas en e-commerce: clasificar automáticamente cada reseña con su número de estrellas predicho para detectar discrepancias entre la nota declarada por el usuario y el tono real del texto, y priorizar la revisión manual de casos con alta probabilidad en 1 estrella.
- Enrutado de tickets de soporte: usar la puntuación predicha como señal de insatisfacción para escalar conversaciones a agentes senior cuando la probabilidad de 1 o 2 estrellas supera un umbral, sin necesidad de GPU.
- Analítica de voz del cliente multinacional: agregar sentimiento por idioma y por producto sobre grandes volúmenes de reseñas en los seis idiomas soportados, ejecutando el modelo en lote en CPU dentro del propio pipeline de datos.
- Procesamiento en el borde o en escritorio: al pesar unos 670 MB y correr sin Python, encaja en aplicaciones de escritorio o en entornos con restricciones de dependencias, clasificando reseñas localmente sin enviar texto a terceros.
- Filtrado previo en pipelines de moderación de contenido: descartar o marcar reseñas claramente negativas antes de pasarlas a modelos más caros, reduciendo coste computacional en el tramo inicial.
- Investigación en análisis de sentimiento multilingüe: servir como línea base reproducible y ligera para comparar con modelos generativos o clasificadores más grandes, gracias a su licencia MIT y a la coincidencia documentada con transformers.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de exactitud del modelo original sobre 5.000 reseñas retenidas por idioma. "Exacto" es la proporción de reseñas a las que se asigna exactamente el número de estrellas del reseñador; "desviación de una estrella" es la proporción dentro de una estrella.

| Idioma | Exacto | Desviacion de una estrella |
|---|---:|---:|
| Ingles | 67% | 95% |
| Neerlandes | 57% | 93% |
| Aleman | 61% | 94% |
| Frances | 59% | 94% |
| Italiano | 59% | 95% |
| Espanol | 58% | 95% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generativos en la información disponible, y no procede aplicarlos a un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en FP32 el modelo ocupa aproximadamente 670 MB de memoria, y en FP16 unos 335 MB si se convierte.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria libre serviría; no obstante, el diseño está pensado para CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) y también en Raspberry Pi o portátiles modestos en CPU.
- Opciones de despliegue: runtime Kjarni (CLI, Python, Rust, C#, C++, Go) y transformers con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (167 M de parámetros) y la ventana de 512 tokens, se espera latencia de milisegundos por muestra en CPU moderna, pero no se han publicado cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---|---|---|---|
| kjarni-ai/bert-base-multilingual-uncased-sentiment | 167,4 M | 512 | 6 | MIT | Reempaquetado del original; runtime Kjarni sin Python |
| nlptown/bert-base-multilingual-uncased-sentiment | 167,4 M | 512 | 6 | MIT (segun el original) | Modelo de referencia; pesos identicos |
| CardiffNLP twitter-xlm-roberta-base-sentiment | ~278 M | 512 | multilingue | MIT | Clasificador binario/ternario de sentimiento, orientado a redes sociales |
| distilbert-base-multilingual-cased-sentiments-student | ~135 M | 512 | multilingue | MIT | Version destilada, mas rapida, con 5 clases en algunos checkpoints |

La comparación con alternativas generativas no es pertinente: este modelo no genera texto. Frente a los clasificadores anteriores, la diferencia principal es el empaquetado para el runtime Kjarni y la garantía de pesos idénticos al original.

## Limitaciones y advertencias

- Es un clasificador de sentimiento, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La exactitud publicada es moderada (57-67% de acierto exacto); la desviación de una estrella supera el 93%, por lo que es más fiable como señal ordinal que como nota exacta.
- Entrenado sobre reseñas de productos; puede degradarse en dominios distintos (redes sociales, noticias, soporte técnico) y en textos muy cortos o irónicos.
- Ventana máxima de 512 tokens: reseñas largas se truncan, con posible pérdida de contexto.
- Solo seis idiomas; no se garantiza comportamiento en otros, incluidos el portugués o el catalán.
- Riesgo de sesgo heredado del corpus de reseñas original (posible sobrerrepresentación de ciertos productos, plataformas o culturas).
- Licencia MIT, lo que permite uso comercial sin restricciones adicionales; conviene verificar la licencia del modelo original por si hubiera cambiado.
- El modelo card no documenta la composición del dataset de entrenamiento ni posibles sesgos específicos; para producción, se recomienda validar con datos propios por idioma.
- La dependencia del runtime Kjarni implica evaluar su madurez y soporte a largo plazo; la alternativa con transformers está disponible y verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/bert-base-multilingual-uncased-sentiment
- Modelo original: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Documentacion de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Instalador para Windows: https://kjarni.ai/install.ps1
- Repositorio de transformers: https://github.com/huggingface/transformers
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
