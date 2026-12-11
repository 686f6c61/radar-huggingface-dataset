# mahammedismail160/amharic-gec-mt5-small

## Resumen

amharic-gec-mt5-small es un modelo de corrección gramatical y ortográfica (GEC, por sus siglas en inglés) para amárico, desarrollado por el usuario mahammedismail160 como trabajo de un grupo de NLP (NLP Group 09). Se trata de un ajuste fino de google/mt5-small, el modelo encoder-decoder multilingüe de Google, especializado en reescribir frases en amárico con ruido —errores homófonos, erratas de teclado, vocales mal ordenadas, errores de sufijos o puntuación— hacia versiones corregidas.

El modelo resuelve un problema concreto: el amárico se escribe con la escritura etíope (fidäl), que distingue grafemas homófonos y órdenes vocálicos que los hablantes confunden con frecuencia al teclear. El ajuste se entrenó sobre aproximadamente 900 000 pares sintéticos (ruidoso, limpio) construidos a partir de unas 450 000 frases limpias de medios como BBC, VOA, DW Amárico, ENA, Fana, Wikipedia en amárico, MasakhaNEWS y XL-Sum.

Es relevante por su carácter de recurso de bajo coste (300 millones de parámetros) para una lengua de bajos recursos, con licencia MIT y un pipeline text2text-generation. No obstante, los resultados publicados se han medido únicamente sobre un conjunto de test sintético, por lo que la generalización a errores humanos reales no está documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 300.176.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | am (amárico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | google/mt5-small |
| Pipeline declarado | text2text-generation (la model card indica text-generation en los metadatos de Hugging Face) |
| Tamano del repositorio | 1.2 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de google/mt5-small, un transformer encoder-decoder con vocabulario compartido multilingüe (SentencePiece). La tarea se formula como traducción secuencial: se recibe la frase con ruido y se genera la versión corregida, con decodificación por beams en el ejemplo de uso (num_beams=4, max_new_tokens=128).

El entrenamiento se realizó sobre aproximadamente 900 000 pares sintéticos generados a partir de unas 450 000 frases limpias procedentes de BBC, VOA y DW en amárico, ENA, Fana, Wikipedia en amárico, MasakhaNEWS y XL-Sum. Los tipos de error inyectados incluyen homófonos (ሀ/ሐ/ኀ, ሰ/ሠ, አ/ዐ, ጸ/ፀ), confusiones de orden vocálico, erratas de teclado, letras eliminadas, duplicadas o intercambiadas, palabras separadas o unidas, puntuación y errores de sufijo. No se documenta en la información disponible el uso de RLHF, DPO ni datos humanos de corrección, ni el número exacto de tokens de entrenamiento.

## Capacidades

- Corrección ortográfica y gramatical en amárico sobre texto ruidoso, incluyendo homófonos y órdenes vocálicos.
- Normalización de puntuación, separación o unión de palabras y corrección de sufijos.
- Generación texto-a-texto condicionada a una única frase de entrada (no es un modelo conversacional).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Monolingüe en amárico; no se documentan capacidades multilingües adicionales pese a heredar el vocabulario de mT5.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Preprocesado de corpus en amárico: pasar por el modelo textos extraídos de redes sociales o foros para reducir ruido ortográfico antes de usarlos en entrenamiento o análisis, dado su bajo coste computacional (300 M de parámetros).
- Corrección asistida en editores de texto: integrar el modelo como sugerencia de reescritura de frases en herramientas de escritura en amárico, aprovechando su salida texto-a-texto y su licencia MIT.
- Normalización de transcripciones y subtítulos: limpiar subtítulos de BBC, VOA o DW generados automáticamente antes de su publicación o archivado.
- Limpieza de datasets para NLP en amárico: aplicar el modelo a corpus de MasakhaNEWS o XL-Sum para homogeneizar grafías homófonas y mejorar la consistencia léxica.
- Moderación y análisis de contenido generado por usuarios: normalizar comentarios con erratas para que los sistemas posteriores de clasificación o búsqueda funcionen mejor.
- Prototipado e investigación en GEC de bajos recursos: servir como línea base reproducible (código en GitHub) para comparar métodos de aumento de datos sintéticos en lenguas etíopes.
- Corrección por lotes en pipelines offline: al ser un modelo pequeño, puede ejecutarse en CPU o GPU modesta para procesar grandes volúmenes de frases sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test sintético reservado:

| Metrica | Valor |
|---|---|
| exact_match | 0.4975 |
| cer_input | 0.0233 |
| cer_output | 0.0160 |
| error_reduction | 0.3155 |
| wer_output | 0.0578 |
| chrF++ | 94.8607 |
| precision | 0.8620 |
| recall | 0.6347 |
| f0.5 | 0.8044 |
| false_alarm_rate | 0.0881 |

No se han publicado comparaciones con otros modelos de GEC en amárico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,2 GB de pesos; en fp16 aproximadamente 0,6 GB; en int8 unos 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, T4); también cabe en CPU para lotes pequeños.
- Cabe holgadamente en GPU de consumo; no requiere A100 ni H100.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), vLLM con soporte encoder-decoder, TGI y llama.cpp/GGUF previa conversión (no documentada por el autor).
- Latencia y throughput: no disponibles; con num_beams=4 y max_new_tokens=128 la generación es secuencial y más lenta que la decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amharic-gec-mt5-small | 300 M | no disponible | GEC amárico | MIT | Hugging Face |
| google/mt5-small (base) | 300 M | 512 tokens (estandar mT5) | generación multilingüe | Apache 2.0 | Hugging Face |
| google/mt5-base | 580 M | 512 tokens (estandar mT5) | generación multilingüe | Apache 2.0 | Hugging Face |
| Otros GEC para amárico | no disponible | no disponible | GEC amárico | no disponible | no disponible |

No se dispone de benchmarks comparativos con alternativas específicas de corrección en amárico.

## Limitaciones y advertencias

- Los resultados se han evaluado solo sobre test sintético; el rendimiento ante errores humanos reales (no inyectados) no está documentado y probablemente sea inferior.
- El recall es 0.6347 y la tasa de falsos positivos 0.0881: el modelo deja pasar errores y en ocasiones introduce cambios no deseados.
- Riesgo de alucinación: al ser un modelo generativo puede reescribir frases más allá de la corrección, alterando contenido original.
- Longitud de contexto no documentada; mT5-small está limitado a 512 tokens, insuficiente para documentos largos sin troceado.
- Monolingüe en amárico; no debe usarse con otras lenguas.
- Licencia MIT permite uso comercial, pero el modelo base google/mt5-small es Apache 2.0; conviene revisar obligaciones de atribución.
- Entrenado con datos de medios y Wikipedia: posible sesgo hacia el registro periodístico y enciclopédico, con menor cobertura de lenguaje coloquial o dialectal.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahammedismail160/amharic-gec-mt5-small
- Código del proyecto: https://github.com/Mohammed-App-creater/amharic-gec
- Modelo base: https://huggingface.co/google/mt5-small
