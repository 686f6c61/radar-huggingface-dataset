# billingsmoore/prototype-tibetan-to-english-translation-v0

## Resumen

El modelo `billingsmoore/prototype-tibetan-to-english-translation-v0` es un modelo de traduccion automatica neuronal (NMT) especializado en traducir tibetano literario a ingles. Lo desarrolla el usuario de Hugging Face billingsmoore como parte del proyecto MLotsawa, una herramienta de traduccion asistida para textos budistas tibetanos. Se trata de un ajuste fino de `google-t5/t5-large`, un transformer encoder-decoder con 770 millones de parametros.

El modelo espera como entrada texto tibetano transliterado segun el sistema THL Simplified Phonetic Transliteration y produce como salida la traduccion al ingles. Su relevancia radica en cubrir un nicho poco atendido: la traduccion de corpus tibetanos clasicos, donde los modelos multilingues genericos rinden de forma deficiente por la escasez de datos y la peculiaridad del dominio.

Es importante senalar que el propio autor indica que este modelo ha sido superado por `billingsmoore/tibetan-to-english-translation`, por lo que se trata de un prototipo de version 0 con fines de investigacion y desarrollo, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-large) |
| Parametros totales | 737.668.096 (~770 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de ajuste usa max_length=128) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via bitsandbytes/GGUF no documentada) |
| Idiomas soportados | Tibetano (bo), ingles (en) |
| Licencia | CC BY-NC 4.0 (Attribution-NonCommercial 4.0 International) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,9 GB |
| Modelo base | google-t5/t5-large |
| Pipeline | translation (text2text-generation) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de `google-t5/t5-large`, un transformer encoder-decoder con 770 millones de parametros y atencion completa estandar. T5 es un modelo preentrenado de forma multitarea con un objetivo text-to-text, lo que lo hace adecuado para tareas de traduccion mediante el uso de prefijos en la entrada (en el ejemplo de ajuste se emplea el prefijo `translate Tibetan to English: `).

No se dispone de informacion detallada sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona que el entrenamiento y la evaluacion estan en curso y que la puntuacion BLEU obtenida es sospechosamente alta, lo que sugiere que el proceso de evaluacion puede contener errores. El codigo de ajuste fino publicado emplea Adafactor con learning rate 3e-4, `EarlyStoppingCallback` y el framework `Seq2SeqTrainer` de Hugging Face.

Una innovacion practica del flujo de trabajo es la dependencia de un modelo auxiliar de transliteracion (`billingsmoore/tibetan-phonetic-transliteration`) que convierte texto tibetano en unicode a la transliteracion fonetica THL que el traductor espera como entrada.

## Capacidades

- Traduccion de texto tibetano literario (transliterado en THL Simplified Phonetic) a ingles.
- Generacion de texto secuencia a secuencia mediante el pipeline `translation` de transformers.
- Integracion en cuadernos Jupyter y scripts de Python.
- Ajuste fino adicional sobre datasets propios de pares tibetano-ingles.
- Soporte de inferencia mediante text-generation-inference y endpoints compatibles (segun los tags del Hub).
- Capacidad multilingue limitada a la direccion bo→en; no se documenta traduccion inversa ni otros idiomas.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion asistida de textos budistas tibetanos: el modelo puede traducir pasajes de canon tibetano previamente transliterados, acelerando el trabajo de traductores humanos que revisan y corrigen la salida.
- Integracion en la herramienta MLotsawa: el modelo esta pensado para funcionar como motor de traduccion dentro de esta aplicacion de traduccion asistida, donde el usuario introduce texto tibetano y recibe una propuesta en ingles.
- Investigacion en NMT de bajos recursos: sirve como punto de partida para experimentos de ajuste fino con corpus tibetanos adicionales, dado que el codigo de entrenamiento esta publicado.
- Procesamiento de archivos digitalizados de monasterios: permite generar traducciones preliminares de colecciones tibetanas para indexacion y busqueda semantica en ingles.
- Creacion de corpus paralelos: al traducir grandes volumenes de texto tibetano se pueden generar candidatos de pares alineados que luego se validan manualmente.
- Educacion y aprendizaje del tibetano clasico: estudiantes pueden contrastar sus propias traducciones con la salida del modelo como referencia aproximada.
- Prototipado de pipelines de traduccion documental: util para validar arquitecturas de preprocesado (transliteracion, segmentacion) antes de invertir en modelos superiores.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| BLEU (sacreBLEU) | 83,4374 | Sobre datos de evaluacion; el autor advierte que es inusualmente alto y podria deberse a un error de evaluacion |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que una evaluacion mas estricta y un reentrenamiento estan en curso.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB para los pesos (770 M parametros × 4 bytes), mas overhead de activaciones y tokenizador; en la practica se recomienda al menos 4-6 GB.
- VRAM estimada en fp16/bf16: aproximadamente 1,5-2 GB para los pesos, con 3-4 GB totales recomendados.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problemas. El modelo cabe holgadamente en GPUs de consumo.
- Despliegue: compatible con transformers (`pipeline`), text-generation-inference (segun tags) y endpoints de Hugging Face. No se documenta soporte explicito de vLLM, llama.cpp u Ollama, aunque al ser un T5 estandar podria convertirse a GGUF mediante herramientas de la comunidad.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de un modelo de 770 M, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| billingsmoore/prototype-tibetan-to-english-translation-v0 | ~770 M | no disponible | bo→en | CC BY-NC 4.0 | Prototipo, superado |
| billingsmoore/tibetan-to-english-translation | no disponible | no disponible | bo→en | no disponible | Version sucesora recomendada |
| google-t5/t5-large (base) | 770 M | 512 tokens (tipico en T5) | multilingue (preentrenamiento) | Apache 2.0 | Modelo base generico |
| Modelos NMT multilingues genericos (p. ej. NLLB) | variable | variable | multilingue | variable | No especializados en tibetano literario |

La comparativa directa mas relevante es con la version sucesora del propio autor, que sustituye a este prototipo. Frente al T5-large base, este modelo anade especializacion en el dominio tibetano-ingles a costa de perder generalidad. No se dispone de datos comparativos de rendimiento con otros sistemas de traduccion tibetano-ingles en la informacion proporcionada.

## Limitaciones y advertencias

- El autor reconoce que la puntuacion BLEU de 83,4374 es inusualmente alta y podria deberse a un error de evaluacion; el rendimiento real podria ser inferior.
- Modelo marcado como prototipo (v0) y explicitamente superado por una version posterior; no se recomienda su uso en produccion.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion; solo permite uso no comercial con atribucion.
- Requiere que la entrada este en transliteracion THL Simplified Phonetic; texto tibetano en unicode debe preprocesarse con el modelo auxiliar de transliteracion, lo que anade una dependencia y una fuente potencial de errores.
- Direccion de traduccion unica (bo→en); no soporta ingles→tibetano ni otros pares.
- No se documenta la longitud de contexto efectiva; el ejemplo de ajuste trunca a 128 tokens, lo que sugiere textos cortos.
- Riesgo de alucinacion en terminos tecnicos budistas y nombres propios, dada la escasez de datos de dominio.
- Sesgos potenciales derivados del corpus de entrenamiento (probablemente textos budistas), que pueden afectar a la traduccion de contenido seglar.
- No hay informacion sobre el dataset de entrenamiento, lo que dificulta evaluar sesgos y cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/prototype-tibetan-to-english-translation-v0
- Version sucesora: https://huggingface.co/billingsmoore/tibetan-to-english-translation
- Modelo de transliteracion: https://huggingface.co/billingsmoore/tibetan-phonetic-transliteration
- Repositorio MLotsawa en GitHub: https://github.com/billingsmoore/MLotsawa
- Modelo base: https://huggingface.co/google-t5/t5-large
- Benchmark Tibetan-English (Khyentse Vision Project): https://huggingface.co/datasets/khyentsevision/kvp-tibetan-translation-benchmark-v0.4
- Leaderboard Tibetan AI: https://huggingface.co/spaces/khyentsevision/tibetan-ai-leaderboard
- Alineador tibetano-ingles: https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Paquete sacreBLEU: https://pypi.org/project/sacrebleu/
