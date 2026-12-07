# Aletheia-ng/gemma-3-1b-science-translate-best

## Resumen

gemma-3-1b-science-translate-best es un modelo de traduccion automatica de ingles a lenguas africanas, especializado en texto cientifico y academico. Lo desarrolla Aletheia AI (cuenta de Hugging Face Aletheia-ng) y parte del modelo base BeardedMonster/gemma-3-1b-science-sft, un ajuste fino de Gemma 3 de 1B parametros. El modelo resuelve un problema concreto: la escasez de sistemas de traduccion de calidad para comunicacion cientifica en lenguas africanas de bajos recursos, cubriendo 125 etiquetas de idioma de un solo token.

La arquitectura es la de Gemma 3 en su variante de 1B parametros (transformer decoder-only con 999.885.952 parametros reales segun safetensors). El autor lo entrena en dos fases: primero un ajuste supervisado sobre el corpus AfriScience-MT y despues aprendizaje por refuerzo con GRPO sobre prompts cientificos. El resultado es un traductor que mantiene el rendimiento general del modelo base (dentro de 0,25 chrF++ en benchmarks generales) y mejora de forma notable en traduccion de articulos cientificos completos.

Su relevancia actual radica en dos puntos: el entrenamiento con RL para traduccion de documentos largos (96% de articulos completados frente al 93% del modelo general) y una licencia permisiva para uso comercial con atribucion. El modelo solo traduce de ingles a lenguas africanas, no en sentido inverso, y el entrenamiento cientifico especifico cubre seis idiomas: amharico, hausa, luganda, sotho septentrional, yoruba y zulu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `gemma3_text`) |
| Parametros totales | 999.885.952 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; la evaluacion de documentos completos permitio hasta 7.168 tokens nuevos de salida |
| Tipos de cuantizacion | no especificados por el autor; pesos en safetensors (bfloat16 en los ejemplos de codigo) |
| Idiomas soportados | 125 etiquetas de idioma de salida (en, yor, hau, ibo, pcm, swh, zul, amh, afr, etc.); entrenamiento cientifico especifico en amh, hau, lug, nso, yor y zul |
| Licencia | other: uso comercial libre con atribucion obligatoria a Aletheia AI y cita del paper; se aplican ademas los Terminos de Uso de Gemma |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 en su variante de 1B parametros. Parte de `BeardedMonster/gemma-3-1b-science-sft`, que a su vez deriva de `gemma-3-1b-translate-best`, un ajuste fino sobre el corpus AfriScience-MT. Sobre esa base, el autor aplica una segunda fase de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre prompts de ciencia, lo que constituye la innovacion principal del modelo: el uso de RL para mejorar la fidelidad y la completitud en traduccion de texto cientifico.

El entrenamiento cientifico cubre seis lenguas (amharico, hausa, luganda, sotho septentrional, yoruba y zulu); para el resto de las 125 lenguas el modelo se comporta como el modelo general, con puntuaciones dentro de 0,25 chrF++ de este. La adicion funcional mas destacada es la traduccion de articulos completos: el modelo procesa un paper entero en un solo turno de usuario y genera la traduccion con un tag de idioma de un solo token como marcador de salida. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Traduccion de ingles a 125 lenguas africanas mediante etiquetas de idioma de un solo token (por ejemplo, `<yor>`), que se conservan aunque se use `skip_special_tokens=True`.
- Traduccion de frases y parrafos cortos con decodificacion greedy.
- Traduccion de documentos completos (papers cientificos) en un unico turno, con `max_new_tokens` ajustado a aproximadamente 1,2 veces la longitud del texto ingles.
- Especializacion en registro cientifico y academico para amharico, hausa, luganda, sotho septentrional, yoruba y zulu.
- Formato de prompt fijo: `Translate the text to {Language name}:  {English text}`, con dos espacios tras los dos puntos.
- No soporta traduccion inversa (solo ingles a lenguas africanas) ni se documentan tool calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de articulos cientificos completos: el modelo procesa un paper entero en un unico turno y completa el 96% de los articulos de test de AfriScience-MT, lo que lo hace adecuado para difundir investigacion en yoruba, hausa, zulu, amharico, luganda o sotho septentrional.
- Localizacion de material academico y divulgacion cientifica: traduccion de abstracts, resumenes y notas de prensa cientifica a seis lenguas africanas con registro tecnico, usando el prompt de una frase por turno.
- Atencion sanitaria multilingue: traduccion de prospectos, instrucciones de tratamiento y material de salud publica del ingles a hausa, yoruba o swahili, con la advertencia de revision humana por el riesgo de alucinacion en terminologia especializada.
- Plataformas educativas: generacion de versiones en lenguas africanas de apuntes y materiales de curso, dividiendo documentos largos en frases para maximizar la calidad.
- Procesamiento por lotes en produccion: con vLLM se pueden lanzar varias traducciones a distintos idiomas en un solo batch, lo que permite integrar el modelo en pipelines de publicacion multilingue.
- Investigacion en traduccion automatica de bajos recursos: el modelo sirve como linea base reproducible (con los resultados chrF y chrF++ publicados) para experimentos de RL aplicado a traduccion.
- Traduccion de documentacion tecnica y de software: aunque el modelo esta afinado para ciencia, mantiene el rendimiento general del modelo base (dentro de 0,25 chrF++), por lo que puede usarse para documentacion con revision posterior.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia (modelo general) |
|---|---|---|
| AfriScience-MT test, chrF medio en 6 lenguas (nivel frase) | 53,11 | 50,76 |
| AfriScience-MT test, articulos completos (chrF) | 54,70 | 44,81 |
| AfriScience-MT test, porcentaje de articulos completados | 96% | 93% |
| FLORES+ devtest, chrF++ | 35,15 | 35,28 |
| NTREX, chrF++ | 40,09 | no disponible |
| MAFAND, chrF++ | 44,45 | no disponible |

En los articulos de test con peor completitud, el modelo termino el 93% en amharico y el 89% en yoruba. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible, ya que el modelo esta orientado exclusivamente a traduccion.

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 2 GB de pesos mas el coste de activaciones y cache KV; en la practica cabe en GPUs consumer con 8 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; para lotes grandes o documentos completos, A100 o H100 ofrecen mayor margen de contexto y throughput.
- Cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 y similares.
- Despliegue: transformers (>= 4.56) y vLLM; no se documentan GGUF, llama.cpp ni Ollama en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor recomienda `max_new_tokens=256` para frases y hasta 7.168 tokens nuevos para documentos completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-1b-science-translate-best | 999.885.952 | no disponible | Traduccion en a lenguas africanas, ciencia | other (comercial con atribucion) | Hugging Face |
| gemma-3-1b-translate-best (modelo general del mismo autor) | ~1B | no disponible | Traduccion general en a lenguas africanas | other | Hugging Face |
| BeardedMonster/gemma-3-1b-science-sft (modelo base) | ~1B | no disponible | Ajuste fino cientifico de Gemma 3 | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo las referencias del modelo general incluidas en la tabla de benchmarks.

## Limitaciones y advertencias

- Solo traduce de ingles a lenguas africanas; no soporta el sentido inverso ni otros pares de idiomas.
- El entrenamiento cientifico especifico cubre unicamente seis lenguas; en el resto el comportamiento es el del modelo general.
- El 4% de los articulos de test no se completaron; hay que comprobar la ausencia de `<end_of_turn>` y recurrir a traduccion frase a frase como respaldo.
- Riesgo de alucinacion en terminologia cientifica especializada, especialmente en lenguas con pocos datos; se recomienda revision humana en contextos de salud, legal o publicacion.
- El formato del prompt es estricto (nombre del idioma, no codigo ISO, y dos espacios tras los dos puntos); desviarse puede degradar la calidad.
- Requiere decodificacion greedy (`do_sample=False`); no se documenta el comportamiento con muestreo.
- Licencia con atribucion obligatoria ("Translation models by Aletheia AI" y cita del paper) y sujeta ademas a los Terminos de Uso y la Politica de Uso Prohibido de Gemma.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aletheia-ng/gemma-3-1b-science-translate-best
- Modelo general del mismo autor: https://huggingface.co/Aletheia-ng/gemma-3-1b-translate-best
- Modelo base: https://huggingface.co/BeardedMonster/gemma-3-1b-science-sft
- Referencia sobre el termino "Aletheia" (resultado de busqueda, no relacionado con el modelo): https://philosciences.com/aletheia
