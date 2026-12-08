# Kiro-88/football-match-analyst-smollm3-v2

## Resumen

Football Match Statistics Analyst — SmolLM3 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base SmolLM3-3B-Base de HuggingFaceTB. Lo desarrolla el usuario Kiro-88 y su proposito es convertir estadisticas numericas de partidos de futbol en analisis estructurados en ingles: comparativas de rendimiento entre equipos, interpretacion de posesion, tiros, precision de pase y generacion de informes de partido. Es, por tanto, un modelo de nicho orientado a texto deportivo, no un modelo generalista.

El modelo no parte de SmolLM3-3B-Instruct sino de la variante Base, y se entrena exclusivamente con SFT y QLoRA en una unica NVIDIA T4 de Kaggle, lo que da una idea del presupuesto computacional: 6.000 ejemplos y 750 pasos en la primera version, ampliados a 8.000 ejemplos y 1.000 pasos adicionales en la segunda. El unico dato de evaluacion publicado es la perdida de validacion final (0,005970), sin benchmarks estandar ni evaluacion independiente.

Su relevancia es limitada y muy acotada: sirve como ejemplo reproducible de fine-tuning con PEFT/TRL sobre un modelo de 3B y como prototipo de analisis deportivo, pero no esta pensado para produccion ni para prediccion de resultados. El repositorio pesa 0,1 GB porque contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (SmolLM3-3B-Base) con adaptadores LoRA |
| Parametros totales | 3B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (compatible con transformers y trl) |
| Modelo base | HuggingFaceTB/SmolLM3-3B-Base |
| Tamano del repositorio | 0,1 GB |
| Hardware de entrenamiento | NVIDIA T4 (Kaggle) |
| Version de PEFT | 0.21.2 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B-Base, un transformer causal de 3.000 millones de parametros. El entrenamiento emplea Supervised Fine-Tuning con QLoRA, es decir, el modelo base se cuantiza a 4 bits y solo se actualizan los parametros de bajo rango introducidos por LoRA, lo que permite el ajuste en una GPU T4. El dataset es propio y consta de estadisticas de partidos emparejadas con respuestas de analisis; la version 1 uso 6.000 ejemplos y 750 pasos, y la version 2 continuo desde ese checkpoint con 8.000 ejemplos y 1.000 pasos adicionales.

No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO; la model card solo menciona SFT. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). El unico metrica reportada es la perdida de validacion final de la version 2: 0,005970, un valor muy bajo que debe interpretarse con cautela porque el conjunto de validacion probablemente comparte distribucion y formato con el de entrenamiento.

## Capacidades

- Generacion de texto en ingles orientada al dominio del futbol.
- Analisis de estadisticas de partido: posesion, tiros, precision de pase y otras metricas.
- Comparacion de rendimiento entre dos equipos a partir de datos numericos.
- Generacion de informes estructurados de partido.
- Transformacion de tablas o cifras en texto interpretativo.
- Conversacion de un solo dominio (no se documenta soporte multi-turno avanzado).
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Multilingue: no; solo ingles segun la model card.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Analisis post-partido automatizado: se introducen las estadisticas de un encuentro y el modelo genera un informe estructurado con interpretacion de posesion, tiros y pases; adecuado porque fue entrenado exactamente con ese formato de entrada-salida.
- Comparativas entre equipos: dadas las metricas de dos equipos, el modelo produce una comparacion razonada; util para medios deportivos o blogs que necesitan borradores rapidos.
- Resumenes para paneles de datos deportivos: integrado en un pipeline que recibe datos de una API de estadisticas y genera texto explicativo para el usuario final.
- Material educativo: sirve como ejemplo practico de fine-tuning con QLoRA sobre un modelo de 3B para cursos y talleres de IA.
- Prototipado de asistentes de analisis deportivo: base para experimentar con prompts y formatos antes de invertir en un modelo mayor.
- Generacion de contenido para fantasy football o comunidades de aficionados: descripciones de rendimiento a partir de cifras, siempre con revision humana.
- Base de investigacion sobre dominio especifico: permite estudiar como un adaptador pequeno especializa un modelo generalista de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato reportado por el autor es la perdida de validacion final de la version 2 (0,005970), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa muy poco (repositorio de 0,1 GB), pero requiere cargar el modelo base de 3B. En FP16, aproximadamente 6-7 GB de VRAM; en cuantizacion de 4 bits, en torno a 2-3 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4090, A100, H100). Para entrenamiento adicional, el autor uso una T4.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM y TGI fusionando el adaptador, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF. No se documenta compatibilidad explicita con cada herramienta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiro-88/football-match-analyst-smollm3-v2 | 3B (base) + LoRA | no disponible | Analisis de futbol (SFT/QLoRA) | no disponible | Hugging Face, 13 descargas |
| SmolLM3-3B-Base | 3B | no disponible en esta ficha | Modelo generalista base | no disponible en esta ficha | Hugging Face |
| SmolLM3-3B-Instruct | 3B | no disponible en esta ficha | Modelo generalista instruido | no disponible en esta ficha | Hugging Face |
| Adaptadores de dominio similares | variable | variable | Nicho | variable | Hugging Face |

La comparacion cuantitativa no es posible: no hay benchmarks publicados para este adaptador ni datos de rendimiento frente a alternativas. Frente al modelo base, la diferencia esperable es una mejor adherencia al formato de analisis de futbol, a costa de perder generalidad. Frente a SmolLM3-3B-Instruct, este adaptador no incorpora alineamiento conversacional general.

## Limitaciones y advertencias

- Depende fuertemente de la calidad y el formato de las estadisticas de entrada; entradas fuera de distribucion degradan la salida.
- No recupera resultados en vivo ni accede a fuentes externas; es puramente generativo.
- No ha sido evaluado de forma independiente; la perdida de validacion baja no garantiza fiabilidad en partidos reales.
- Riesgo de alucinacion: puede inventar cifras o interpretaciones si los datos de entrada son incompletos o ambiguos.
- Solo ingles; no se documenta soporte de castellano.
- Licencia no disponible: no se puede confirmar el uso comercial. Conviene verificar la licencia del modelo base SmolLM3-3B-Base antes de cualquier despliegue.
- Entrenado sobre la variante Base, no Instruct: puede carecer de alineamiento conversacional y de filtros de seguridad.
- No apto para prediccion de resultados ni decisiones de apuestas, segun el propio autor.
- Entrenamiento en una sola T4 con datasets pequenos: riesgo de sobreajuste al formato del dataset.
- Repositorio con 13 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiro-88/football-match-analyst-smollm3-v2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
