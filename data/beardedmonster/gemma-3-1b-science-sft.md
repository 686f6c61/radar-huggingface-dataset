# BeardedMonster/gemma-3-1b-science-sft

## Resumen

gemma-3-1b-science-sft es un modelo de traduccion automatica ingles a lenguas africanas, desarrollado por BeardedMonster (Aletheia AI) como parte de una linea de trabajo sobre Gemma 3. Se trata de la etapa de ajuste supervisado (SFT) especializada en contenido cientifico, construida sobre el modelo general gemma-3-1b-translate-best mediante fine-tuning en el corpus AfriScience-MT (frases y articulos completos en amharico, hausa, luganda, sotho septentrional, yoruba y zulu) y una posterior interpolacion de pesos (theta = 0,5 x modelo inicial + 0,5 x modelo ajustado). El resultado es un modelo de aproximadamente 1.000 millones de parametros con 125 etiquetas de idioma de un solo token.

El modelo resuelve un problema concreto: la traduccion de contenido cientifico hacia lenguas africanas de bajos recursos, un dominio donde los modelos multilingues generales rinden peor que en traduccion general. La model card reporta una mejora de chrF en el split de desarrollo de AfriScience-MT (53,52 frente a 51,07 del modelo general) y en articulos completos (52,96 frente a 49,21), con un 89 % de articulos completados.

Es relevante ahora porque demuestra que un modelo de 1B parametros, mediante SFT dirigido e interpolacion de pesos, puede superar a su base general en un dominio especializado y en un conjunto amplio de lenguas de bajos recursos. No obstante, el autor lo presenta explicitamente como punto de partida para fine-tuning posterior, no como modelo de produccion: para traduccion recomienda la variante con etapa de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only, gemma3_text) |
| Parametros totales | 999.885.952 (segun safetensors) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la model card usa max_model_len=4096 en vLLM) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado en la informacion) |
| Idiomas soportados | Ingles como origen; 125 etiquetas de idioma africano como destino (yoruba, hausa, igbo, swahili, zulu, amharico, etc.) |
| Licencia | other: uso comercial libre con atribucion obligatoria ("Translation models by Aletheia AI") y sujeta a los Terminos de Uso de Gemma 3 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 3 de Google (transformer decoder-only) en su variante de texto de 1B parametros. El entrenamiento se realizo en dos fases sobre el modelo base BeardedMonster/gemma-3-1b-translate-best: primero un fine-tuning supervisado sobre ventanas y articulos completos de AfriScience-MT en seis lenguas (amharico, hausa, luganda, sotho septentrional, yoruba y zulu), y despues una interpolacion de pesos con el modelo de partida, promediando al 50 % (theta = 0,5). Esta interpolacion actua como regularizador frente al olvido catastrofico del dominio general.

El modelo incorpora 125 etiquetas de idioma de un solo token en el vocabulario (por ejemplo, la etiqueta de tres letras para yoruba), de las cuales 20 no tienen datos de SFT general y tres cuentan con un pequeno refuerzo cientifico. La tarea esta restringida a ingles a lengua africana, con un formato de prompt fijo ("Translate the text to {nombre del idioma}:  {texto}", con dos espacios tras los dos puntos) y decodificacion greedy. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO en esta etapa.

## Capacidades

- Traduccion de texto cientifico de ingles a 125 lenguas africanas, con enfasis en las seis lenguas de AfriScience-MT (amharico, hausa, luganda, sotho septentrional, yoruba y zulu).
- Traduccion de frases sueltas y parrafos cortos con un unico turno de usuario.
- Traduccion de articulos cientificos completos (con una tasa de finalizacion del 89 % en el split de desarrollo; el 11 % restante no cierra la etiqueta de fin de turno).
- Seleccion de idioma destino mediante el nombre del idioma en el prompt, con respuesta marcada por una etiqueta de tres letras de un solo token.
- Generacion determinista con decodificacion greedy, adecuada para pipelines de traduccion reproducibles.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido segun la informacion disponible.
- Capacidad multilingue limitada a la direccion ingles a lengua africana; no se documenta traduccion entre lenguas africanas ni desde lenguas africanas al ingles.

## Casos de uso

- Traduccion de resumenes y abstracts cientificos: el modelo se entreno sobre ventanas de AfriScience-MT y puede traducir abstracts de articulos a yoruba, hausa o zulu con chrF en torno a 53 en frases, adecuado para divulgacion cientifica en medios locales.
- Localizacion de material educativo y sanitario: traduccion de guias, folletos y notas tecnicas del ingles a lenguas africanas de bajos recursos, donde los modelos multilingues generales tienen poca cobertura.
- Preprocesado para pipelines de publicacion cientifica multilingue: integrado con vLLM en modo batch, permite traducir lotes de frases a varios idiomas en una sola llamada, como muestra el ejemplo de cinco lenguas por batch de la model card.
- Punto de partida para fine-tuning de dominio: el autor lo recomienda explicitamente como modelo inicial para ajustes posteriores en nuevas lenguas o dominios cientificos, gracias a su tamano de 1B y a la interpolacion con el modelo general.
- Traduccion de documentacion tecnica de proyectos open source: frases y parrafos cortos de READMEs y guias pueden traducirse con decodificacion greedy y max_new_tokens=256, con bajo coste de inferencia por el tamano del modelo.
- Generacion de corpus paralelos para entrenamiento: al ser determinista y ligero, puede usarse para producir traducciones de referencia que luego se filtren o revisen humanamente en la construccion de datasets para lenguas con pocos recursos.
- Investigacion en traduccion de bajos recursos: sirve como linea base reproducible (SFT + interpolacion de pesos) para comparar con la variante RL y con modelos multilingues mayores en AfriScience-MT.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de desarrollo (chrF para AfriScience-MT y chrF++ para el conjunto general):

| Benchmark | Este modelo (SFT) | Modelo general (base) |
|---|---|---|
| AfriScience-MT frases, chrF medio en 6 lenguas | 53,52 | 51,07 |
| AfriScience-MT articulos completos, chrF | 52,96 | 49,21 |
| Articulos completos finalizados | 89 % | no disponible |
| Conjunto general dev (18 lenguas x 40 frases), chrF++ | 43,76 | 43,90 |

El autor indica que no se ejecutaron FLORES+ devtest, NTREX, MAFAND ni el test de AfriScience-MT para este modelo. Tampoco se publican resultados de MMLU, HumanEval o GSM8K, que quedan fuera del alcance del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB para los pesos (1B parametros) mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB con contexto de 4096 tokens.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para servir en produccion con vLLM, se recomienda una A10, L4 o A100 para mayor throughput en batch.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (>= 4.56, con dtype=torch.bfloat16), vLLM (dtype="bfloat16", max_model_len=4096) y text-generation-inference, segun las etiquetas del repositorio. No se documenta soporte GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo se espera baja latencia por frase, y el modo batch de vLLM permite procesar varias lenguas por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-1b-science-sft | 1B | no disponible | Traduccion EN a lenguas africanas, dominio cientifico, SFT + interpolacion | Uso comercial con atribucion, sujeta a terminos Gemma | Hugging Face |
| gemma-3-1b-science-translate-best | 1B | no disponible | Misma linea, anade etapa de RL; recomendado para traduccion | Uso comercial con atribucion, sujeta a terminos Gemma | Hugging Face |
| gemma-3-1b-translate-best | 1B | no disponible | Modelo general de traduccion EN a lenguas africanas, base de este modelo | Uso comercial con atribucion, sujeta a terminos Gemma | Hugging Face |
| Modelos multilingues generales de mayor tamano (p. ej. familia NLLB o similares) | no disponible | no disponible | Traduccion multilingue general | variable | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada; la unica comparacion cuantitativa disponible es con el modelo general de la misma linea.

## Limitaciones y advertencias

- Solo traduce de ingles a lenguas africanas; no soporta la direccion inversa ni traduccion entre lenguas africanas.
- El 11 % de los articulos completos no finalizan en el split de desarrollo (amharico 0,68 y luganda 0,88 de tasa de finalizacion), por lo que es necesario comprobar la ausencia de la etiqueta de fin de turno en produccion.
- Recomendado por el propio autor como punto de partida para fine-tuning, no como modelo de traduccion final; para uso directo recomienda la variante con RL.
- Evaluacion limitada al split de desarrollo de AfriScience-MT y a un conjunto general pequeno; no se ejecutaron FLORES+ devtest, NTREX, MAFAND ni el test de AfriScience-MT.
- Riesgo de alucinacion y de deriva en textos largos: la model card aconseja dividir documentos largos en frases para obtener mejores resultados.
- El formato de prompt es estricto (dos espacios tras los dos puntos, nombre del idioma en lugar del codigo ISO); desviarse del formato puede degradar la calidad.
- Licencia con atribucion obligatoria ("Translation models by Aletheia AI") y sujeta a los Terminos de Uso y Politica de Uso Prohibido de Gemma 3; es necesario revisar ambas antes de uso comercial.
- No se documentan sesgos especificos ni evaluaciones de seguridad; al ser un derivado de Gemma 3, hereda los sesgos y limitaciones del modelo base.
- Cobertura desigual entre las 125 lenguas: 20 etiquetas no tienen datos de SFT general y solo tres cuentan con un pequeno refuerzo cientifico, por lo que la calidad en esas lenguas es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeardedMonster/gemma-3-1b-science-sft
- Variante con etapa de RL (recomendada para traduccion): https://huggingface.co/BeardedMonster/gemma-3-1b-science-translate-best
- Modelo base general: https://huggingface.co/BeardedMonster/gemma-3-1b-translate-best
- Terminos de Uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de Uso Prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
