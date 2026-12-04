# esacodeorg/reco-peul

## Resumen

reco-peul es un modelo de reconocimiento automático del habla (ASR) especializado en peul o fulfulde (código ISO `ff`), una lengua nigero-congolesa hablada por decenas de millones de personas en África occidental y central. Lo desarrolla esacode, una organización con sede en Benín, y se publica bajo licencia CC-BY 4.0. El modelo parte de facebook/w2v-bert-2.0 de Meta (licencia MIT) y añade una cabeza CTC entrenada sobre el corpus WAXAL de Google para peul.

La relevancia del modelo está en su enfoque en una lengua de bajos recursos: el peul apenas cuenta con sistemas ASR de calidad disponibles, y la mayoría de los modelos multilingües rinden mal en esta lengua. Según la model card, reco-peul alcanza un 35,1 % de tasa de error de palabras (WER) en 150 frases nunca vistas, frente al 55,6 % de Meta omniASR CTC 1B en el mismo conjunto de prueba. Además, solo un 9,2 % de las letras son erróneas, lo que indica que buena parte de los errores son variaciones ortográficas (vocales largas, palabras unidas o separadas) y no fallos de comprensión.

El modelo se distribuye como un checkpoint de 2,4 GB en formato safetensors, con un modelo de lenguaje KenLM 3-gramas opcional que el autor recomienda no usar porque empeora ligeramente los resultados. Está pensado para transcripción de audio a 16 kHz mono y su uso principal es la transcripción de habla peul en contextos de documentación lingüística, servicios públicos y aplicaciones de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 (encoder convolucional + transformer) con cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | peul / fulfulde (`ff`) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de facebook/w2v-bert-2.0, una arquitectura híbrida que combina un extractor de características convolucional con un transformer, preentrenado por Meta con aprendizaje autosupervisado sobre audio multilingüe. Sobre ese encoder, esacode añade una cabeza de clasificación CTC y ajusta el conjunto con datos etiquetados de peul. El entrenamiento se realizó durante 10 épocas en precisión bf16 sobre una GPU A100 de 80 GB en RunPod, conservando el checkpoint con mejor resultado en validación (37,9 % de WER en validación).

Los datos de entrenamiento provienen del corpus WAXAL de Google (licencia CC-BY 4.0), concretamente 23.881 frases transcritas que suman 124,4 horas de audio. Se trata de descripciones de imágenes grabadas en voz alta, con una ortografía relativamente libre según el transcriptor. La partición se hizo por hablante, de modo que ninguna voz aparece simultáneamente en entrenamiento, validación y test. También se entrenó un modelo de lenguaje KenLM de 3-gramas sobre las frases de entrenamiento (`lm/ful3.bin`), aunque el autor indica que no mejora el resultado y recomienda el decodificado simple.

## Capacidades

- Transcripción de voz a texto en peul (fulfulde) a partir de audio de 16 kHz mono.
- Reconocimiento robusto a variaciones ortográficas: solo un 9,2 % de letras erróneas en el conjunto de test, con muchos errores limitados a vocales largas y segmentación de palabras.
- Funcionamiento sin modelo de lenguaje externo (decodificado simple), lo que simplifica el despliegue.
- No soporta tool calling ni function calling: es un modelo puramente ASR.
- No dispone de modo de razonamiento, visión, audio generativo ni capacidades de agente.
- Capacidad multilingüe limitada al peul; no se documenta soporte para otras lenguas.
- Integrable en pipelines ASR estándar mediante la librería Transformers (w2v-BERT + CTC).

## Casos de uso

- Documentación lingüística de campo: transcripción automática de grabaciones de hablantes nativos de peul para corpus y archivos lingüísticos, aprovechando las 124,4 horas de dominio de entrenamiento (descripciones de imágenes) y el bajo error de letras.
- Servicios públicos en regiones fulanohablantes: subtitulado o transcripción de consultas ciudadanas en oficinas de atención, con revisión humana posterior dado el 35 % de WER.
- Accesibilidad: generación de subtítulos para vídeo y audio en peul en plataformas educativas o medios comunitarios.
- Investigación en ASR de bajos recursos: modelo de referencia y punto de partida para fine-tuning con otros corpus de peul o lenguas cercanas, gracias a la licencia CC-BY 4.0 y a los pesos en safetensors.
- Aplicaciones de voz en atención al cliente: transcripción de llamadas para su clasificación y enrutamiento, asumiendo corrección ortográfica posterior.
- Evaluación comparativa de sistemas ASR: uso del conjunto de test documentado (852 frases, 4,5 h, 23 voces) como referencia para comparar otros modelos en peul.
- Herramientas de aprendizaje de lengua: transcripción de ejercicios orales para estudiantes de fulfulde, con la salvedad de revisar las variantes ortográficas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 852 frases (4,5 h) de 23 voces no vistas durante el entrenamiento:

| Decodificado | WER | WER sin acentos | Tasa de error de letras |
|---|---|---|---|
| esacode, decodificado simple | 36,4 % | 36,4 % | 9,2 % |
| esacode + modelo de lenguaje KenLM | 38,4 % | 38,3 % | 10,0 % |

Comparativa del banco de pruebas esacode (diciembre de 2026, 150 frases nunca vistas, mismo conjunto para todos los modelos):

| Modelo | WER |
|---|---|
| reco-peul (esacode) | 35,1 % |
| Meta omniASR CTC 1B | 55,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 2,4 GB en safetensors, por lo que en fp16 la inferencia requiere del orden de 3-4 GB de VRAM, aunque el dato no está confirmado por el autor.
- GPU recomendadas: A100 80 GB para entrenamiento (según la model card); para inferencia, cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente, aunque no se documenta.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño del checkpoint, si bien no hay confirmación oficial.
- Opciones de despliegue: la model card remite al README del modelo éwé de esacode para el código de uso, basado en Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas no están orientadas a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER en peul (banco esacode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reco-peul (esacode) | no disponible | audio 16 kHz mono | 35,1 % | CC-BY 4.0 | Hugging Face |
| Meta omniASR CTC 1B | 1.000 M (aprox.) | no disponible | 55,6 % | no disponible en la información | no disponible en la información |
| facebook/w2v-bert-2.0 (base) | no disponible | no disponible | no disponible (modelo base sin ajuste a peul) | MIT | Hugging Face |

## Limitaciones y advertencias

- WER del 36,4 % en test: aunque el texto es legible, requiere revisión humana en aplicaciones críticas.
- La mayoría de los errores son ortográficos (vocales largas, palabras unidas o separadas), no de comprensión; conviene normalizar la salida si se compara con referencias ortográficas estrictas.
- El modelo se entrenó exclusivamente con descripciones de imágenes de WAXAL, por lo que puede degradarse en otros dominios (conversación espontánea, ruido, acentos no representados).
- Solo soporta peul; no es multilingüe y no se documenta su comportamiento en otras lenguas.
- El modelo de lenguaje KenLM empeora el resultado (38,4 % frente a 36,4 %), por lo que no debe usarse por defecto.
- Licencia CC-BY 4.0: exige atribución a esacode y a la fuente de datos (WAXAL de Google) en cualquier oferta comercial.
- Sesgos y alucinaciones: no se documentan sesgos específicos, pero al ser un modelo ASR puede producir transcripciones plausibles en audio de baja calidad.
- No se especifican parámetros totales, ventana de audio máxima, latencia ni cuantizaciones soportadas, lo que limita la planificación de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esacodeorg/reco-peul
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Corpus WAXAL: https://huggingface.co/datasets/google/WaxalNLP
- Sitio de esacode: https://esacode.org
- GitHub de esacode: https://github.com/esacodeorg
- LinkedIn: https://www.linkedin.com/company/esacodeorg
- Facebook: https://www.facebook.com/esacodeorg
- Instagram: https://www.instagram.com/esacodeorg
- X: https://twitter.com/esacodeorg
- TikTok: https://www.tiktok.com/@esacodeorg
- YouTube: https://www.youtube.com/@esacodeorg
- Contacto: contact@esacode.org
