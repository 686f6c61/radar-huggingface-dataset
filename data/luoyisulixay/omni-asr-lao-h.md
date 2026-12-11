# LuoYiSULIXAY/omni-asr-lao-H

## Resumen

omni-asr-lao-H es un modelo de reconocimiento automático del habla (ASR) especializado en lao (ພາສາລາວ), desarrollado por VILAIPHONE Sulixay, Savath Saypadith, Makmeephon Xaysana y SOUNAKHEN Phonesavanh en CEIT, en colaboración con Laligence. Se trata de un ajuste fino del modelo Omnilingual ASR de Meta (omniASR-LLM-7B), en el que únicamente se ha adaptado el decodificador LLM mientras que el codificador de voz permanece congelado en su versión original.

El modelo aborda el problema de la transcripción de voz en un idioma de bajos recursos como el lao, para el que existen pocos sistemas ASR de calidad. Según los datos declarados por el autor, obtiene un CER del 7,55 % en el conjunto meeting2 (1.529 clips de reuniones formales) y del 2,37 % en test_blind (247 clips), lo que lo sitúa como el modelo más preciso del proyecto ASR lao de sus creadores, por delante del modelo base y de la alternativa qwen3-asr-lao-H.

Con aproximadamente 7,8 mil millones de parámetros y un peso de 15,6 GB en bf16, requiere unos 16 GB de memoria GPU para inferencia. La relevancia actual reside en su contribución a la cobertura ASR de idiomas de bajos recursos y en su licencia Apache-2.0, que permite uso comercial y derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador de voz y decodificador LLM (Omnilingual ASR de Meta); solo se ajusta el decodificador |
| Parametros totales | Aproximadamente 7,8 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Clips de audio de hasta 40 segundos por inferencia |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Lao (lo) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), 15,6 GB en bf16; tokenizador fairseq2 (.model) |

## Arquitectura y entrenamiento

El modelo parte de omniASR-LLM-7B de Meta, una arquitectura que combina un codificador de voz con un decodificador basado en LLM. En este ajuste fino se congela el codificador de voz original y se adapta únicamente el decodificador LLM mediante entrenamiento supervisado sobre datos de voz en lao. El checkpoint resultante conserva el mismo diseño y formato que el modelo base de Meta, lo que permite cargarlo con la librería omnilingual-asr (basada en fairseq2) y el tokenizador v1 (variante 7) sin modificaciones.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que el entrenamiento se centró mayoritariamente en habla leída y reuniones formales, y que las referencias de evaluación fueron revisadas por tres anotadores nativos de lao. Se anuncia un artículo sobre el pipeline de datos en preparación.

## Capacidades

- Transcripción de voz a texto en lao, con salida que separa palabras con espacios.
- Reconocimiento de habla leída y de reuniones formales con alta precisión (CER del 2,37 % en test_blind según el autor).
- Procesamiento por lotes de clips de audio de hasta 40 segundos; grabaciones más largas deben dividirse previamente (por ejemplo, con Silero VAD).
- Normalización de variantes ortográficas del lao documentada (ໍາ → ຳ; ຫນ, ຫມ, ຫລ → ໜ, ໝ, ຫຼ; colapso de marcas repetidas; expansión de ໆ).
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones formales: el modelo está entrenado y evaluado específicamente sobre reuniones en lao (conjunto meeting2), por lo que es adecuado para generar actas y resúmenes de reuniones con revisión humana posterior.
- Subtitulado y accesibilidad: generación de borradores de subtítulos para vídeo y contenido audiovisual en lao, con revisión humana donde la precisión sea crítica.
- Investigación lingüística y ASR de bajos recursos: sirve como línea base y punto de partida para experimentos con otros idiomas o dominios de bajos recursos, dado que solo se ajusta el decodificador.
- Recopilación y anotación de datos: el modelo puede usarse para generar borradores de etiquetas que luego revisan anotadores nativos, acelerando la creación de corpus en lao.
- Digitalización de archivos orales: transcripción de grabaciones de entrevistas, charlas o material educativo en lao para su indexación y búsqueda textual.
- Integración en pipelines de investigación ASR: al cargarse con omnilingual-asr y fairseq2, puede integrarse en flujos de evaluación y experimentación reproducibles con clips de hasta 40 segundos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (CER sin espacios, tras normalización ortográfica):

| Conjunto de prueba | Clips | Dominio | omni-asr-lao-H | omniASR-LLM-7B (base) | qwen3-asr-lao-H |
|---|---:|---|---:|---:|---:|
| meeting2 | 1.529 | Reuniones formales en lao (3 vídeos) | 7,55 | 9,00 | 8,77 |
| test_blind | 247 | Mixto, transcrito sin mostrar salidas de modelo | 2,37 | no disponible | 2,56 |

En meeting2, el modelo supera al base en 1,45 puntos de CER (IC bootstrap del 95 %: 0,96–2,12) y a qwen3-asr-lao-H en 1,23 puntos (IC: 0,91–1,54). El autor advierte que las diferencias en test_blind no son significativas, ya que los clips se seleccionaron con un modelo anterior. También se declara un Syllable WER de 11,28 en meeting2. Los resultados no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB libres de GPU para inferencia en bf16.
- GPU recomendadas: A100, H100 o GPUs con al menos 16 GB de VRAM; una RTX 4090 (24 GB) es suficiente en teoría para bf16.
- GPU de consumo: cabe en tarjetas con 16 GB o más (RTX 4090, RTX 4080, etc.); no se documenta soporte para GPUs con menos memoria.
- Despliegue: librería omnilingual-asr (incluye fairseq2) con ASRInferencePipeline; requiere registrar el checkpoint mediante setup_card.py y definir FAIRSEQ2_USER_ASSET_DIR. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que es más lento que qwen3-asr-lao-H.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER meeting2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omni-asr-lao-H | ~7,8B | Clips de hasta 40 s | 7,55 | Apache-2.0 | Hugging Face |
| omniASR-LLM-7B (base, Meta) | ~7,8B | Clips de hasta 40 s (según base) | 9,00 | Apache-2.0 | Hugging Face |
| qwen3-asr-lao-H | no disponible | no disponible | 8,77 | no disponible | Hugging Face (LuoYiSULIXAY) |

El modelo base y qwen3-asr-lao-H son las alternativas directas citadas por el autor. No se dispone de datos de otros sistemas ASR en lao para comparar.

## Limitaciones y advertencias

- Entrenado mayoritariamente con habla leída y reuniones formales; se esperan más errores en conversación informal, acentos regionales marcados, solapamiento de hablantes, música o ruido.
- Errores frecuentes en texto lao mezclado con palabras tailandesas o inglesas, nombres propios y topónimos, y números.
- Parte de las referencias de meeting2 fueron creadas por revisores que editaron borradores de un modelo, y este modelo se usó después para etiquetar clips nuevos; las diferencias pequeñas entre modelos en meeting2 deben interpretarse con cautela.
- Solo se adaptó el decodificador LLM; el codificador de voz es el original de Meta.
- Requiere GPU con unos 16 GB libres y es más lento que qwen3-asr-lao-H.
- El texto con convenciones ortográficas distintas a las documentadas mostrará "errores" que son solo diferencias de escritura.
- Uso previsto limitado a investigación, accesibilidad, borradores de subtítulos y recopilación de datos con revisión humana; no debe usarse para identificar o vigilar personas ni como único registro en contextos legales, médicos o de alto riesgo.
- No se han publicado resultados de benchmarks verificados de forma independiente; los datos proceden del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuoYiSULIXAY/omni-asr-lao-H
- Modelo base: https://huggingface.co/facebook/omniASR-LLM-7B
- Alternativa qwen3-asr-lao-H: https://huggingface.co/LuoYiSULIXAY/qwen3-asr-lao-H
- Repositorio omnilingual-asr: https://github.com/facebookresearch/omnilingual-asr
