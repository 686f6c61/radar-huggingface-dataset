# CullenYap/DCRM-0.6B

## Resumen

DCRM-0.6B (Decision-Centric Research Model) es un adaptador LoRA de PEFT entrenado sobre Qwen/Qwen3-0.6B-Base, desarrollado por CullenYap en el repositorio QuantumHW/DCRM. Su tarea no es la generacion de texto generica, sino la puntuacion y ordenacion de opciones candidatas para agentes cientificos: dada una descripcion de estado de investigacion, una pregunta de decision y un conjunto de entre 2 y 26 opciones etiquetadas, el modelo puntua todas las alternativas en un unico forward pass y devuelve una recomendacion con distribucion de probabilidades.

El modelo esta etiquetado con el tag scientific-agents y esta disenado para tres tipos de uso: elegir el siguiente experimento, evaluar en que medida la evidencia disponible respalda una hipotesis o emitir etiquetas entre diez tipos de decision definidos en un benchmark propio denominado RD-Bench. Se distribuye como tres adaptadores independientes (seed42, seed43 y seed44), cada uno de 4.587.520 parametros entrenables (18,38 MB), con rango LoRA 16 y alpha 32.

Es relevante porque ocupa un nicho concreto con un coste computacional minimo: 0,6B de parametros base mas un adaptador de unos 18 MB, suficiente para desplegarse en GPU de consumo y para ejecutar en bucles de agente sin penalizacion apreciable de latencia. La licencia MIT de los adaptadores facilita su integracion, aunque el modelo base Qwen3-0.6B-Base mantiene su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B-Base) con adaptador LoRA mediante PEFT |
| Parametros totales | Modelo base Qwen3-0.6B; adaptador de 4.587.520 parametros entrenables (18,38 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; el modelo base admitiria las cuantizaciones propias de Qwen3, sin especificar en la ficha) |
| Idiomas soportados | No disponible |
| Licencia | MIT para los adaptadores DCRM-0.6B; el modelo base Qwen/Qwen3-0.6B-Base se rige por su propia licencia |
| Formato de pesos | PEFT LoRA en safetensors (adapter_config.json y adapter_model.safetensors por semilla) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B-Base, un transformer de 0,6 mil millones de parametros que se usa como base y tokenizador. La configuracion LoRA emplea rango 16, alpha 32 y dropout 0,05, y las proyecciones atencionales modificadas son `q_proj`, `k_proj`, `v_proj` y `o_proj`. La tarea de entrenamiento se describe como "state-aware decision prediction" sobre diez tipos de decision del benchmark RD-Bench.

No se han publicado en la informacion disponible los detalles del dataset de entrenamiento (composicion, numero de tokens, si hubo RLHF o DPO) ni innovaciones tecnicas adicionales. La inferencia funciona normalizando las puntuaciones de los tokens candidatos y proyectandolas a las etiquetas suministradas: el modelo devuelve `predicted_label`, `predicted_text`, `top3_labels` y `probabilities`. Se ofrecen tres adaptadores entrenados de forma independiente (seed42, seed43 y seed44), pensados para comparar ejecuciones manteniendo fijas las entradas y el orden de los candidatos. Para conjuntos de prediccion con cobertura controlada se proporciona codigo de calibracion conformal en `dcrm/conformal.py`, con umbrales ajustados por tipo de decision.

## Capacidades

- Puntuacion y ordenacion de opciones candidatas: acepta de 2 a 26 opciones etiquetadas en `candidate_options` y devuelve una distribucion de probabilidades sobre ellas.
- Recomendacion de decision: elemento superior predicho (`predicted_label`, `predicted_text`) y un top-3 como lista corta.
- Prediccion consciente del estado: incorpora `research_state` y `decision_question` como contexto de entrada.
- Cobertura de diez tipos de decision definidos en RD-Bench, con fichero de ejemplo `examples/ten_types.jsonl`.
- Integracion con agentes cientificos: soporte para seleccionar el siguiente experimento y para estimar el respaldo de una afirmacion a partir de la evidencia.
- Prediccion con calibracion conformal: umbrales por tipo de decision para construir conjuntos de prediccion.
- Generacion de texto libre: no es la funcion del adaptador; el modelo esta orientado a puntuar candidatos, no a redactar respuestas.
- Tool calling, vision, audio, razonamiento multi-paso autoregresivo: no disponible en la informacion.

## Casos de uso

- Seleccion del siguiente experimento en un bucle de agente cientifico: el agente pasa el estado actual de la investigacion, la pregunta sobre que hacer y una lista de experimentos candidatos; DCRM devuelve la opcion mas probable y el top-3, lo que permite automatizar la planificacion iterativa sin un LLM grande en el bucle.
- Clasificacion de la etapa de un proyecto: el ejemplo incluido en el repositorio evalua en que fase se encuentra un proyecto a partir de una hipotesis y un metodo propuesto, uso adecuado para triaje y enrutado interno de solicitudes.
- Evaluacion del respaldo de una afirmacion: dada la evidencia recogida y varias etiquetas de grado de soporte, el modelo devuelve la distribucion de probabilidades, util como senal cuantitativa en revisiones asistidas.
- Enrutado dentro de un pipeline de investigacion: con las diez clases de decision del benchmark, el adaptador puede actuar como clasificador ligero que decide que rama de herramienta invocar antes de llamar a un modelo mayor.
- Conjuntos de prediccion calibrados con garantia empirica: usando `dcrm/conformal.py` con casos etiquetados de calibracion separados del test, se obtienen umbrales por tipo de decision, aplicable a sistemas que exigen abstenerse cuando la confianza es baja.
- Experimentacion reproducible y analisis de sensibilidad: los tres adaptadores por semilla permiten medir la varianza de las decisiones entre entrenamientos manteniendo fijas las entradas, util para auditoria de agentes.
- Prototipado en recursos limitados: al ser un adaptador de 18,38 MB sobre una base de 0,6B, es viable ejecutar la puntuacion en portatiles, entornos de CI o contenedores pequenos para pruebas rapidas de ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con una base de 0,6B de parametros en precision nativa (bf16/fp16) y un adaptador de 18,38 MB, la inferencia cabria en tarjetas de gama media con varios GB de VRAM; no hay cifras oficiales.
- GPU recomendadas: no especificadas. Por tamano del modelo base, encaja en cualquier GPU de consumo con memoria suficiente para bf16/fp16 o cuantizacion; el repositorio de referencia se ejecuta con Python 3.12 y `requirements-lora.txt`.
- GPU de consumo: presumiblemente compatible con RTX 3060/4060/4090 y similares, si bien el autor no documenta requisitos concretos.
- Opciones de despliegue: PEFT + Transformers (via `infer.py` del repositorio QuantumHW/DCRM); llama.cpp, Ollama, vLLM o TGI no estan documentados en la informacion disponible para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DCRM-0.6B | Base 0,6B + adaptador de 4,59M | No disponible | Ranking de decisiones para agentes cientificos (LoRA PEFT) | MIT (adaptadores) | Hugging Face, 0 descargas |
| Qwen3-0.6B-Base | 0,6B | No disponible | LLM base generativo | Licencia propia de Qwen3 | Ampliamente disponible |
| Adaptadores de clasificacion genericos sobre modelos 0,5-1B | No disponible | No disponible | Clasificacion de texto de proposito general | Variable | No disponible |

No se dispone de datos comparativos de rendimiento publicados para DCRM-0.6B frente a alternativas; la comparativa se limita a las caracteristicas descritas.

## Limitaciones y advertencias

- El adaptador no es un generador de texto: su salida son puntuaciones sobre un conjunto cerrado de opciones, con un maximo documentado de 26 candidatos.
- Las puntuaciones deberian interpretarse como distribucion relativa sobre las opciones suministradas; el resultado depende de la calidad y del orden de los candidatos, por lo que para comparar ejecuciones el autor recomienda fijar entradas y orden.
- Requiere calibracion externa con casos etiquetados separados del test para obtener conjuntos de prediccion con cobertura; el umbral no es universal.
- Se sirven tres semillas independientes: los resultados pueden variar entre ejecuciones y es preciso documentar que semilla se usa en produccion.
- Riesgo de alucinacion: no documentado, aunque al tratarse de una tarea de clasificacion sobre opciones el riesgo se traslada a la eleccion incorrecta de etiqueta en lugar de a texto inventado.
- Sesgos: no disponibles.
- Limitaciones de idioma: los idiomas soportados no estan declarados en la ficha; el README se publica en ingles y chino.
- Licencia: los adaptadores son MIT, pero el modelo base Qwen/Qwen3-0.6B-Base debe descargarse por separado y queda sujeto a su propia licencia, condicion relevante para uso comercial en produccion.
- Impacto y adopcion nulos en el momento de la ficha: 0 descargas y 0 likes; no existe validacion externa mas alla del benchmark RD-Bench propuesto en el propio repositorio.
- No se documenta soporte para tool calling, agentes multi-paso, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CullenYap/DCRM-0.6B
- Repositorio GitHub: https://github.com/QuantumHW/DCRM
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
