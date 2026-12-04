# GhaythMahadin/Cohere-Speech-Tashkeel-2B

## Resumen

Cohere-Speech-Tashkeel-2B es un modelo de reconocimiento automatico del habla (ASR) especializado en arabe que devuelve transcripciones completamente vocalizadas, es decir, con todas las harakat (fatha, damma, kasra, sukun, shadda, tanwin) y las terminaciones gramaticales de caso (i'rab) restauradas directamente desde el audio. Lo desarrolla GhaythMahadin como un ajuste fino de CohereLabs/cohere-transcribe-arabic-07-2026, un modelo ASR de aproximadamente 2.000 millones de parametros de Cohere Labs para arabe e ingles.

El problema que resuelve es concreto: la vocalizacion a partir de texto es intrinsecamente ambigua, ya que un mismo esqueleto consonanticio admite multiples lecturas vocalizadas validas. Al inferir las vocales desde la pronunciacion real en el audio, el modelo elimina esa ambiguedad y acierta especialmente en el i'rab, la parte del tashkeel donde los sistemas basados solo en texto fallan mas.

Es relevante porque cubre una tarea poco atendida (tashkeel acustico end-to-end) con licencia Apache 2.0, pesos safetensors de 2.065.770.752 parametros y una integracion directa con la libreria transformers mediante la clase CohereAsrForConditionalGeneration. El autor declara una precision de diacriticos del 95,3 % sobre un conjunto de evaluacion de 260 clips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR encoder-decoder de Cohere (clase CohereAsrForConditionalGeneration), ajuste fino del modelo base cohere-transcribe-arabic-07-2026 |
| Parametros totales | 2.065.770.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limite practico de generacion: max_new_tokens=448 en el ejemplo del autor) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | arabe (ar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del modelo ASR de Cohere Labs cohere-transcribe-arabic-07-2026, de aproximadamente 2.000 millones de parametros y orientado a arabe e ingles. Se mantiene la arquitectura encoder-decoder de la familia CohereAsr, con un extractor de caracteristicas de audio que trabaja a 16 kHz mono y un decodificador condicionado por un prompt de idioma y puntuacion generado con get_decoder_prompt_ids(language="ar", punctuation=True). Los pesos ajustados ya estan fusionados en el repositorio, por lo que el modelo es autocontenido y se carga igual que el modelo base.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable es el enfoque: en lugar de predecir diacriticos a partir del texto sin vocalizar, el modelo los infiere de la senal acustica en una sola pasada, lo que le permite recuperar el i'rab a partir de como se pronuncia realmente cada palabra. El ejemplo de uso del autor fija max_new_tokens en 448, lo que da una idea del horizonte de generacion previsto por segmento de audio.

## Capacidades

- Reconocimiento automatico del habla en arabe con salida de texto completamente vocalizado (tashkeel completo).
- Restauracion de harakat: fatha, damma, kasra, sukun, shadda y tanwin.
- Prediccion de terminaciones de caso (i'rab), incluidas las marcas finales de palabra.
- Decodificacion condicionada por idioma y puntuacion mediante prompt del decodificador.
- Procesamiento de audio a 16 kHz mono con remuestreo previo si es necesario.
- Generacion de transcripciones en una sola pasada, sin pipeline de dos etapas (ASR y luego vocalizacion).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulado y transcripcion de contenido religioso: el modelo devuelve texto vocalizado listo para publicacion, lo que es critico en recitacion coranica y discursos donde la vocalizacion correcta cambia el significado.
- Generacion de material didactico de arabe: transcripcion de audios de clase o ejercicios con todas las harakat e i'rab, util para estudiantes que necesitan la lectura vocalizada exacta.
- Archivado y busqueda de audio historico: convertir grabaciones en texto vocalizado mejora la precision de busqueda y la desambiguacion de homografos en corpus arabes.
- Sistemas de accesibilidad: transcripcion vocalizada para lectores de pantalla y herramientas de aprendizaje de lectoescritura arabe.
- Preparacion de corpus para TTS: las transcripciones con tashkeel completo sirven como etiquetas de entrenamiento para sintesis de voz en arabe.
- Analisis linguistico y morfologico: extraer el i'rab real de grabaciones para estudios de gramatica arabe o para validar anotaciones.
- Localizacion de medios: transcripcion de entrevistas y podcasts en arabe con vocalizacion para posterior traduccion o edicion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de 260 clips de habla arabe natural reservados (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Precision de diacriticos (sobre letras reconocidas correctamente) | 95,30 % |
| DER con terminaciones de caso (i'rab) | 6,62 % |
| DER excluyendo terminaciones de caso | 5,67 % |
| WER sin diacriticos (a nivel de letra) | 10,13 % |
| WER con diacriticos completos (estricto) | 24,35 % |

El autor senala que el WER con diacriticos es estricto por diseno (cualquier haraka erronea invalida la palabra entera) y que las metricas significativas para esta tarea son DER y la precision de diacriticos. No se aportan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 2.065.770.752 parametros ocupan aproximadamente 4,1 GB de pesos; con cache y overhead de activaciones, se puede estimar un rango de 6 a 8 GB de VRAM.
- GPU recomendadas: A100 o H100 para procesamiento por lotes y alta concurrencia; RTX 4090, RTX 3090 o RTX A6000 para desarrollo y despliegue de un solo flujo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: transformers con CohereAsrForConditionalGeneration y device_map="auto"; el autor no documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI, por lo que conviene validar la compatibilidad antes de usarlos en produccion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Speech-Tashkeel-2B | 2.065.770.752 | no disponible | ASR arabe con tashkeel completo | apache-2.0 | Hugging Face (transformers) |
| CohereLabs/cohere-transcribe-arabic-07-2026 (base) | ~2B | no disponible | ASR arabe/ingles sin vocalizacion especializada | no disponible en la informacion | Hugging Face |
| Herramientas de tashkeel basadas solo en texto | variable | no disponible | Vocalizacion a partir de texto sin audio | variable | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente; el conjunto de evaluacion es pequeno (260 clips).
- El WER con diacriticos completos es alto (24,35 %) bajo criterio estricto; en aplicaciones donde una sola haraka erronea sea inaceptable, conviene revision humana.
- Solo soporta arabe; no hay evidencia de calidad en otros idiomas ni en variedades dialectales concretas.
- El modelo depende de la calidad del audio: ruido, solapamiento de hablantes o remuestreo deficiente pueden degradar el tashkeel y el i'rab.
- Riesgo de alucinacion de vocales plausibles cuando la pronunciacion es ambigua o el audio es pobre.
- No se documentan sesgos especificos, pero al estar entrenado sobre un modelo base no descrito en detalle, pueden heredarse sesgos del corpus original.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene condiciones propias que conviene revisar antes de explotarlo en produccion.
- No se documenta soporte para tool calling, agentes ni otras modalidades; no debe asumirse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/Cohere-Speech-Tashkeel-2B
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
