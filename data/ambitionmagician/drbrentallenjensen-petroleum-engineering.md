# ambitionmagician/drbrentallenjensen-petroleum-engineering

## Resumen

`ambitionmagician/drbrentallenjensen-petroleum-engineering` es un modelo especializado en ingenieria de petroleo publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un fine-tune de `HuggingFaceTB/SmolLM3-3B`, un modelo base de 3.000 millones de parametros, al que se ha fusionado un adaptador especializado en conceptos de yacimientos, perforacion y produccion, y que se distribuye unicamente en formato GGUF cuantizado Q4_K_M (aproximadamente 1,9 GB).

El objetivo declarado es ofrecer un asistente de estudio offline que responda preguntas en lenguaje natural sobre ingenieria de petroleo en hardware convencional, sin dependencia de la nube ni de cuentas de usuario. El autor lo presenta explicitamente como una demo gratuita de un kit mayor de pago (el denominado "Pro kit"), y advierte de que es un modelo pequeno que puede ser fluido y a la vez incorrecto.

Su relevancia es limitada pero ilustrativa: muestra el patron de fine-tuning de un modelo pequeno con un adaptador de dominio y su empaquetado para ejecucion local via Ollama o llama.cpp, con una licencia permisiva Apache-2.0 que facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B; detalles de atencion no disponibles) |
| Parametros totales | Aproximadamente 3.000 millones (modelo base SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer de aproximadamente 3.000 millones de parametros. Sobre esa base se ha fusionado un adaptador especializado en ingenieria de petroleo ("Petroleum Engineering specialist adapter merged in") y el resultado se ha cuantizado a GGUF Q4_K_M.

No se dispone de informacion sobre el numero de tokens de entrenamiento del adaptador, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor aporta un unico dato cuantitativo de evaluacion: un "sealed exam receipt" con una mejora de +0,6473 de F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen de ingenieria de petroleo held-out. El propio autor matiza que se trata de ejercicios plantillados en distribucion ("templated in-distribution drills") y que una puntuacion de drill no garantiza comportamiento en campo.

## Capacidades

- Generacion de texto en ingles sobre conceptos de ingenieria de petroleo: yacimientos, perforacion y produccion.
- Explicacion de ideas de forma sencilla, comparacion de opciones tecnicas y recorrido de ejemplos resueltos.
- Generacion de preguntas de estudio y simulacion de examenes (quiz) sobre la materia.
- Ayuda para redactar preguntas dirigidas a un experto humano.
- Ejecucion completamente offline en hardware convencional.
- Capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision o audio: no disponibles o no documentadas.
- Modo de razonamiento explicito: no documentado.

## Casos de uso

- Estudio de informes de pozo: el modelo puede resumir y explicar el vocabulario tecnico de un informe de perforacion o produccion, actuando como companero de estudio para interpretar la terminologia.
- Analisis de curvas de declinacion: util como apoyo para repasar conceptos y metodologias de analisis de declinacion antes de aplicar herramientas numericas o juicio profesional.
- Preparacion de examenes o certificaciones: generacion de preguntas tipo test y explicaciones de conceptos para repasar antes de una prueba.
- Formacion en campo sin conectividad: al ejecutarse offline via Ollama o llama.cpp, puede usarse en ubicaciones remotas o en vuelo donde no hay acceso a internet.
- Borrador de preguntas para especialistas: ayuda a estructurar preguntas tecnicas concretas que un ingeniero o consultor humano pueda responder con precision.
- Apoyo a la lectura de discusiones del sector energetico: aclaracion de terminos y conceptos que aparecen en articulos, foros o informes del sector.
- Prototipado de asistentes de dominio: como base para desarrolladores que quieran evaluar el patron de adaptador + GGUF antes de construir un asistente especializado propio.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado por el autor es la mejora en su examen interno de ingenieria de petroleo:

| Evaluacion | Modelo base (SmolLM3-3B) | Este modelo | Diferencia |
|---|---|---|---|
| Examen de ingenieria de petroleo (held-out, drills plantillados), mean token-set F1 | Referencia | +0,6473 sobre la base | +0,6473 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que la puntuacion procede de ejercicios en distribucion y no constituye una garantia de rendimiento en campo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantizacion Q4_K_M publicada (archivo de unos 1,9 GB); el contexto adicional consume memoria extra.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) y en equipos solo-CPU con RAM suficiente.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-petroleum-engineering`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (drbrentallenjensen-petroleum-engineering) | ~3B | No disponible | Especialista en ingenieria de petroleo (fine-tune) | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | ~3B | No disponible | Modelo generalista | Apache-2.0 | HF |
| Modelos generalistas de ~3B (por ejemplo, familias Llama 3.2 3B o Qwen2.5 3B) | ~3B | Variable segun modelo | Generalista | Licencias variables | HF y runners locales |

La comparativa directa con especialistas del mismo dominio no esta disponible: no se han identificado en la informacion proporcionada otros modelos publicos de ingenieria de petroleo de tamano comparable.

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un modelo pequeno que "puede ser fluido y a la vez incorrecto"; el riesgo de alucinacion es relevante en un dominio tecnico.
- No es sustituto del juicio profesional licenciado, de la normativa vigente ni de los procedimientos de sitio; el propio autor recomienda verificar cualquier dato critico contra fuentes primarias.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La evaluacion se basa en ejercicios plantillados en distribucion, no en datos de campo; la mejora de F1 no garantiza generalizacion.
- Solo se publica una cuantizacion (GGUF Q4_K_M), lo que limita el ajuste de precision frente a otras opciones.
- La longitud de contexto no esta documentada, lo que dificulta planificar usos con documentos largos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se presenta como demo de un kit de pago; conviene revisar condiciones del ecosistema "Pro kit" si se pretende un uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-petroleum-engineering
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-petroleum-engineering
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
