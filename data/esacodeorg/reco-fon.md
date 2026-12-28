# esacodeorg/reco-fon

## Resumen

reco-fon es un modelo de reconocimiento automático del habla (ASR) para el fon (fɔ̀ngbè), la lengua más hablada de Benín. Lo desarrolla esacode, una organización centrada en IA para lenguas africanas, y se publica bajo licencia CC-BY-SA 4.0. El modelo se construye afinando por completo facebook/w2v-bert-2.0 (600 M de parámetros) con una cabeza CTC a nivel de carácter, de modo que transcribe no solo las letras del fon (ɖ, ɛ, ɔ) sino también los tonos.

El problema que aborda es la escasez de sistemas de transcripción fiables para lenguas tonales de bajos recursos. Según los datos del autor, reco-fon alcanza un WER del 16,0 % y un CER del 5,9 % en el split público de test del corpus J'aime Ma Langue (6.724 frases, 14 h, 137 hablantes no vistos), frente al 45,1 % de Meta MMS (mms-1b-all) en una muestra de 633 frases. Es relevante ahora porque el ecosistema de ASR multilingüe apenas cubre el fon con calidad utilizable, y este modelo libera pesos, LM de KenLM y registro de entrenamiento de forma abierta.

El repositorio ocupa 4,9 GB e incluye dos checkpoints (`complet` y `complet_pseudo`), un modelo de lenguaje de 3-gramas y los logs de entrenamiento. La longitud de contexto de audio no se especifica como parámetro de arquitectura: la model card recomienda frases de hasta unos 30 s a 16 kHz mono.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 (encoder de speech preentrenado) + cabeza CTC a nivel de carácter |
| Parámetros totales | 600 M (modelo base facebook/w2v-bert-2.0) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como parámetro; se recomiendan frases de hasta ~30 s de audio |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Fon (fɔ̀ngbè) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors (repositorio de 4,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de facebook/w2v-bert-2.0, un encoder de 600 M de parámetros con licencia MIT, y afina las 24 capas completas con una cabeza CTC de vocabulario de caracteres. El texto se normaliza a minúsculas, sin puntuación, conservando tonos y letras del fon, en Unicode NFD.

El entrenamiento se realizó en dos fases sobre el corpus J'aime Ma Langue (CC-BY-SA 4.0), con split público disjunto por hablante: 50.674 frases de entrenamiento (105,1 h), 6.837 de validación y 6.724 de test. La fase 1 (`complet`) entrenó 10 épocas sobre 105 h en bf16 con AdamW, learning rate 5e-5 con warm-up lineal y decaimiento, con enunciados de 0,8 a 20 s. La fase 2 (`complet_pseudo`) usó el modelo de la fase 1 para transcribir 82.546 frases sin etiquetar (178 h) del corpus; se retuvieron las 49.304 más confiables (104,5 h) y se entrenaron 6 épocas adicionales sobre 209,6 h. El decodificador incorpora un KenLM de 3-gramas entrenado solo con las frases de entrenamiento, aplicado con pyctcdecode (beam 100, alpha 1, beta 3).

## Capacidades

- Transcripción de voz a texto en fon, incluyendo tonos y letras específicas del alfabeto fon (ɖ, ɛ, ɔ).
- Decodificación greedy CTC o con modelo de lenguaje KenLM de 3-gramas para mejorar el WER.
- Entrada de audio de 16 kHz mono, una frase de hasta aproximadamente 30 s.
- Inferencia con transformers 5.x, torch y soundfile; decodificación con pyctcdecode y kenlm.
- Compatible con endpoints (tag `endpoints_compatible` del repositorio).
- No se documentan capacidades de tool calling, agentes, visión, audio-video, ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de contenidos educativos y culturales en fon: digitalizar grabaciones del corpus J'aime Ma Langue u otros materiales en fon con 16 kHz mono, aprovechando la salida con tonos para conservar la pronunciación correcta en el texto.
- Subtitulado y archivado de medios en Benín: generar transcripciones de entrevistas o programas en fon, procesando una frase por llamada de hasta ~30 s, con el pipeline de transformers y el LM para reducir errores en vocabulario frecuente.
- Aplicaciones de acceso a servicios públicos: asistente de voz para trámites o información sanitaria en fon, integrando el modelo en una app móvil que convierta consultas habladas en texto para el backend.
- Investigación lingüística y documentación: obtener transcripciones de grabaciones de campo con notación tonal y caracteres fon, con la salvedad de que el corpus base es principalmente lectura y puede requerir corrección manual en habla espontánea.
- Evaluación comparativa de sistemas ASR de bajos recursos: usar el WER/CER publicado (16,0 % / 5,9 %) como referencia para medir otros sistemas sobre el test público de J'aime Ma Langue.
- Integración en pipelines de traducción: alimentar modelos como trad-fon (del mismo autor) con las transcripciones de reco-fon para construir un pipeline voz-a-texto en fon y luego traducir.
- Prototipado en navegador: la demo de esacode permite probar el modelo sin cuenta en lab.esacode.org/essai, útil para validar calidad antes de integrarlo en producto.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card y el model-index (no verificados de forma independiente):

| Modelo / configuración | Dataset | WER | WER sin tonos | CER |
|---|---|---|---|---|
| `complet_pseudo` + LM (recomendado) | J'aime Ma Langue, test público (6.724 frases) | 16,0 % | 11,2 % | 5,9 % |
| `complet_pseudo`, decodificación greedy | J'aime Ma Langue, test público | 16,5 % | 11,6 % | 5,7 % |
| `complet` + LM | J'aime Ma Langue, test público | 16,4 % | 11,6 % | 6,0 % |
| Meta MMS (mms-1b-all, fon) | Muestra de 633 frases del mismo test | 45,1 % | 51,9 % | 17,7 % |

Además, la model card indica una comparación en un banco propio de 150 frases no vistas: reco-fon 16,6 % de WER frente a Meta omniASR LLM 1B (55,2 %) y Meta omniASR CTC 1B (80,6 %). No se detallan más condiciones de esas mediciones.

## Requisitos de hardware

- El modelo base tiene 600 M de parámetros; en fp32 suponen del orden de 2,4 GB de pesos y en bf16/fp16 alrededor de 1,2 GB. El repositorio completo ocupa 4,9 GB porque incluye dos checkpoints, el LM y logs.
- Cabe holgadamente en GPU de consumo: una RTX 4090 o incluso tarjetas con 8-12 GB pueden ejecutar la inferencia en bf16.
- Para CPU, la model card indica aproximadamente 1 s por frase con la decodificación por LM (pyctcdecode + kenlm).
- Opciones de despliegue documentadas: transformers 5.x con Wav2Vec2BertForCTC y Wav2Vec2BertProcessor (subcarpeta `complet_pseudo/modele`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput concretos: no disponibles; solo la referencia aproximada de ~1 s por frase en CPU con LM.
- El modelo requiere frases de hasta ~30 s a 16 kHz mono; para audio más largo hay que segmentarlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | WER (test J'aime Ma Langue) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esacode reco-fon (`complet_pseudo` + LM) | 600 M | Fon | 16,0 % | CC-BY-SA 4.0 | Hugging Face (esacodeorg/reco-fon) |
| Meta MMS (mms-1b-all) | ~1 B (afinamiento por lengua) | Fon | 45,1 % (muestra de 633 frases) | CC-BY-NC 4.0 (restringe uso comercial) | Hugging Face (facebook/mms-1b-all) |
| Meta omniASR LLM 1B | 1 B | Fon | 55,2 % (banco propio de 150 frases) | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Meta omniASR CTC 1B | 1 B | Fon | 80,6 % (banco propio de 150 frases) | No disponible en la información proporcionada | No disponible en la información proporcionada |

Los tres modelos comparables son de mayor tamaño (1 B) y, según los datos del autor, obtienen WER sustancialmente peores en fon. La comparación con omniASR procede de un banco propio de 150 frases, no del test público, por lo que no es directamente comparable con la tabla principal del modelo.

## Limitaciones y advertencias

- El corpus J'aime Ma Langue es principalmente habla leída: el habla espontánea, con ruido o muy rápida se transcribirá con menor precisión.
- Los números se escriben con palabras y los nombres propios poco frecuentes suelen distorsionarse.
- El WER sin tonos (11,2 %) es notablemente inferior al WER con tonos (16,0 %), lo que refleja la dificultad adicional de la transcripción tonal; si la aplicación no necesita tonos, conviene evaluar esa variante de métrica.
- La licencia CC-BY-SA 4.0 obliga a atribuir a esacode, J'aime Ma Langue y kanbior, y a compartir datos derivados bajo la misma licencia; puede ser una restricción para productos propietarios.
- El modelo está limitado a una sola lengua (fon) y a audio de 16 kHz mono de hasta ~30 s por frase; no admite reconocimiento multilingüe ni detección de idioma.
- El modelo no está verificado de forma independiente: los benchmarks son declarados por el autor (`verified: false` en el model-index).
- Existe una v2 en preparación según la model card, por lo que la versión publicada puede quedar desactualizada; el autor recomienda contactar para usar la versión más reciente en producto.
- Riesgo de alucinación en ASR: con habla ruidosa o fuera de dominio el CTC puede producir sustituciones o repeticiones; no se documentan mecanismos de confianza por palabra salvo la decodificación con LM.
- Sesgos: no se documentan análisis de sesgo por acento, edad o sexo más allá del split disjunto por hablante.

## Enlaces

- Hugging Face: https://huggingface.co/esacodeorg/reco-fon
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Demo en navegador: https://lab.esacode.org/essai/
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24761095
- Web del autor: https://esacode.org
- Modelos relacionados: https://huggingface.co/esacodeorg/reco-ewe, https://huggingface.co/esacodeorg/reco-peul, https://huggingface.co/esacodeorg/trad-fon
- GitHub: https://github.com/esacodeorg
- LinkedIn: https://www.linkedin.com/company/esacodeorg
- Contacto: contact@esacode.org
