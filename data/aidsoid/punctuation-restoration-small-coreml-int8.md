# aidsoid/punctuation-restoration-small-CoreML-int8

## Resumen

Punctuation restoration small CoreML int8 es una conversión a Core ML del modelo Horizon-Labs/punctuation-restoration-small, un mmBERT-small afinado para la tarea de restauración de puntuación y detección de límites de frase. El modelo recibe texto sin mayúsculas ni signos y predice, tras cada palabra, cuál de seis marcas corresponde: ninguna, punto, coma, interrogación, guion o dos puntos. Está pensado para integrarse en aplicaciones de macOS mediante Core ML, con pesos cuantizados a 8 bits.

La relevancia de esta ficha está en que no es un modelo nuevo, sino un artefacto de despliegue: el autor ha trazado el modelo PyTorch original, lo ha convertido con coremltools 8.3 y ha cuantizado los pesos a int8, reduciendo el paquete de 537 MB a 136 MB con una pérdida mínima de precisión (según el autor, solo 12 discrepancias sobre 6.303 palabras de charlas TED). Cubre 88 idiomas y funciona con o sin mayúsculas, lo que lo hace útil para pipelines de ASR, subtitulado y normalización de texto.

El contexto de 128 tokens por ventana y la arquitectura mmBERT-small (encoder tipo BERT multilingüe) lo sitúan en la categoría de modelos ligeros de token-classification, no en la de LLM generativos. Su licencia Apache 2.0 y el formato Core ML lo orientan a despliegue en el ecosistema Apple, aunque el tokenizer y los ficheros auxiliares permiten su uso fuera de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-small (encoder transformer multilingüe), convertido a Core ML |
| Parametros totales | no disponible (el modelo base es mmBERT-small; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens por ventana (atención completa y deslizante de 64 tokens en cada dirección) |
| Tipos de cuantizacion | int8 (pesos a 8 bits); el autor menciona también una variante a media precisión de 269 MB |
| Idiomas soportados | 88 idiomas (multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (int8); tokenizer en `tokenizer.json` y `vocabulary.bin` |
| Tamano del repo | 0,2 GB (paquete int8 de 136 MB) |
| Pipeline | token-classification |
| Entradas | `input_ids` int32 [1,128], `attention_mask` int32 [1,128] |
| Salida | `mark_chances` float [1,128,6] (none, `.`, `,`, `?`, `-`, `:`) |
| Requisito de plataforma | macOS 15 o posterior |

## Arquitectura y entrenamiento

El modelo subyacente es un mmBERT-small, un encoder transformer multilingüe de la familia BERT, afinado por Horizon Labs para la tarea de restauración de puntuación. La conversión a Core ML mantiene la arquitectura del encoder, pero sustituye la construcción de máscaras de atención de transformers por aritmética explícita dentro del módulo trazado, ya que Core ML carece de las operaciones que usa la librería original. Se emplean máscaras de atención completa y deslizante de 64 tokens en cada dirección, lo que limita el coste computacional a ventanas de 128 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card del artefacto convertido no los detalla y remite al modelo original. La innovación técnica destacable es la propia conversión: trazado de PyTorch a Core ML con coremltools 8.3, cuantización a 8 bits y verificación automática contra el modelo PyTorch original (el script `conversion/convert.py` comprueba tanto el tokenizer como las predicciones). El autor reporta que, sobre 6.303 palabras de charlas TED, la marca más probable coincide con la del modelo de precisión completa en todas salvo 12, y con la variante de media precisión en todas salvo 5.

## Capacidades

- Restauración de puntuación: predice tras cada palabra una de seis marcas (ninguna, punto, coma, interrogación, guion, dos puntos).
- Detección de límites de frase: el punto y la interrogación permiten segmentar el texto en frases.
- Funcionamiento con o sin mayúsculas: el modelo lee texto en minúsculas o con capitalización original.
- Cobertura multilingüe: 88 idiomas según la model card.
- Token-classification por token: la marca de una palabra se lee en su último token.
- Integración en apps: tokenizer compacto (`vocabulary.bin`) legible en una fracción de segundo, pensado para aplicaciones que no quieren cargar `tokenizer.json` (34 MB).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Subtitulado automático a partir de ASR: los transcriptores de voz suelen producir texto sin puntuación; el modelo inserta puntos, comas e interrogaciones para generar subtítulos legibles, con ventanas de 128 tokens que encajan con la segmentación típica de frases.
- Post-procesado de dictado en macOS: al ser un `.mlpackage` para macOS 15, puede integrarse en apps nativas de dictado que reciben texto sin signos y necesitan restaurarlos antes de mostrarlo al usuario.
- Normalización de texto para motores de búsqueda o indexación: la detección de límites de frase permite dividir documentos en oraciones antes de indexar, mejorando la recuperación por frase.
- Preprocesado para traducción automática: los sistemas de traducción rinden mejor con puntuación; el modelo restaura comas y puntos en el texto de entrada en cualquiera de los 88 idiomas soportados.
- Limpieza de corpus históricos o de chat: textos sin mayúsculas ni signos (mensajes, transcripciones) se pueden puntuar para su reutilización en entrenamiento o análisis.
- Segmentación de frases en pipelines de TTS: antes de sintetizar voz, el modelo marca los límites de frase para introducir pausas naturales.
- Etiquetado ligero en dispositivos Apple: al pesar 136 MB y ejecutarse en Core ML, cabe en apps de escritorio y portátiles sin GPU dedicada, con latencia baja por ventana de 128 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la comparación de fidelidad reportada por el autor: sobre 6.303 palabras de charlas TED, la marca más probable del modelo int8 coincide con la del modelo de precisión completa en todas salvo 12, y con la variante de media precisión en todas salvo 5.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU; el paquete int8 pesa 136 MB y se ejecuta en Core ML sobre CPU, GPU o Neural Engine del sistema Apple.
- Plataforma: macOS 15 o posterior para el `.mlpackage`.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en dispositivos Apple (CPU, GPU integrada o Neural Engine).
- ¿Cabe en GPU de consumo? Sí, por tamaño (136 MB), aunque el formato Core ML limita el despliegue a hardware Apple; fuera de ese ecosistema habría que usar el modelo PyTorch original.
- Opciones de despliegue: Core ML (coremltools); para otros entornos, el modelo base Horizon-Labs/punctuation-restoration-small en PyTorch.
- Latencia y throughput: no disponibles; la ventana de 128 tokens y el tamaño reducido sugieren latencias bajas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| aidsoid/punctuation-restoration-small-CoreML-int8 | no disponible (mmBERT-small) | 128 tokens | 88 | Apache 2.0 | Core ML int8 |
| Horizon-Labs/punctuation-restoration-small | no disponible (mmBERT-small) | 128 tokens | 88 | Apache 2.0 | PyTorch |
| mmBERT-small (jhu-clsp) | no disponible | no disponible | multilingüe | MIT | PyTorch |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de benchmarks ni de especificaciones de parámetros de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Ventana de 128 tokens: textos más largos deben dividirse en ventanas, lo que puede perder contexto entre fragmentos.
- Modelo discriminativo: no genera texto ni razona; solo etiqueta cada token con una marca.
- Dependencia de plataforma: el `.mlpackage` requiere macOS 15 o posterior; no es portable a Linux o Windows sin reconvertir.
- Sesgos: no se documentan sesgos específicos, pero al derivar de mmBERT-small hereda los del corpus multilingüe de origen.
- Alucinación: el riesgo es bajo por ser token-classification, pero puede insertar marcas incorrectas en texto ambiguo o sin capitalización.
- Licencia: Apache 2.0 permite uso comercial; los pesos y el tokenizer derivan de mmBERT-small (MIT), con aviso en `NOTICE`.
- Precisión: la cuantización int8 introduce discrepancias menores (12 sobre 6.303 palabras en la prueba del autor); para aplicaciones sensibles a la puntuación exacta conviene validar con el modelo de precisión completa.
- Idiomas: aunque se declaran 88, no se detalla el rendimiento por idioma; conviene evaluar en el idioma objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidsoid/punctuation-restoration-small-CoreML-int8
- Modelo base: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio del autor (conversión): `conversion/convert.py` y `conversion/requirements.txt` dentro del repo del modelo
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
