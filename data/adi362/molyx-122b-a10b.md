# Adi362/MOLYX-122B-A10B

## Resumen

MOLYX-122B-A10B es un adaptador LoRA de dominio cientifico construido sobre el modelo base Qwen3.5-122B-A10B (arquitectura Mixture of Experts con 122.000 millones de parametros totales y 10.000 millones activos). Lo desarrolla el usuario Adi362 en el marco de la Adaptive Intelligence Challenge, utilizando las plataformas Adaption Adaptive Data y AutoScientist para la adaptacion de datos y el entrenamiento supervisado. El adaptador pesa aproximadamente 27,7 MB y se distribuye en formato PEFT/SafeTensors.

El modelo aborda un problema concreto: la extraccion e interpretacion de evidencia cientifica estructurada en quimica computacional y farmacologia, incluyendo caracterizacion molecular, mecanismos biologicos, propiedades farmacocineticas y reconocimiento de incertidumbre cientifica. Se entrena sobre un corpus final de 27.462 ejemplos de instruccion repartidos en 11 tareas cientificas, derivado de fuentes como DailyMed, PubChem, ChEMBL y descriptores RDKit.

Su relevancia radica en que demuestra un flujo de especializacion de bajo coste (un adaptador de decenas de megas sobre un MoE de 122B) para tareas cientificas con control explicito de fuga de datos (agrupacion por scaffolds de Bemis-Murcko, retencion por familias, resolucion de conflictos). No obstante, es un modelo experimental de uso exclusivamente investigador y no validado clinicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (modelo base Qwen3.5-122B-A10B) |
| Parametros totales | 122B (base); adaptador LoRA de ~27,7 MB |
| Parametros activos | 10B (base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4-bit (bitsandbytes); adaptador en SafeTensors/PEFT |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors / PEFT (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el checkpoint `togethercomputer/Qwen3.5-122B-A10B_bnb_4bit_t`, un transformer Mixture of Experts cuantizado en 4 bits con bitsandbytes. El ajuste es de tipo supervisado (SFT) con PEFT, tarea CAUSAL_LM, rango 16, alpha 32, dropout 0,05, modulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`, tasa de aprendizaje maxima registrada de 5e-5, una epoca completada y 24 pasos de optimizador, con PEFT 0.15.1. La pantalla de configuracion especificaba 8 GPU NVIDIA H100 de 80 GB, aunque la utilizacion real de recursos y la duracion no estan verificadas de forma independiente.

El corpus de entrenamiento parte de 155.238 registros de interacciones, 1.320 compuestos enriquecidos, 5.909 pares de farmacos no ordenados, 1.184 mapeos de compuestos ChEMBL y 1.063 registros de mecanismos biologicos curados. Tras expansion (90.834), resolucion de conflictos (66.200) y filtrado final, quedan 27.462 ejemplos de instruccion en 11 tareas. Las fuentes son DailyMed (evidencia de interacciones), PubChem (estructuras y propiedades), ChEMBL (mecanismos biologicos curados) y RDKit (descriptores y huellas). OpenFDA se recolecto pero se excluyo del entrenamiento pendiente de validacion de identidad. El pipeline aplico controles de fuga: verificacion de identificadores moleculares, normalizacion de familias quimicas, agrupacion por scaffolds de Bemis-Murcko, eliminacion de duplicados exactos, resolucion de conflictos, aislamiento de hashes de evidencia, retencion por familia y scaffold, cribado de similitud semantica y equilibrado de tareas. El procesado con Adaption Adaptive Data reporto una ganancia de calidad del -10% (segun el autor), y la equivalencia cientifica de las completions adaptadas no esta verificada.

## Capacidades

- Generacion de texto en ingles con razonamiento cientifico de dominio quimico y farmacologico.
- Extraccion de registros biologicos y de mecanismos de accion (tipos de accion ChEMBL).
- Extraccion de propiedades moleculares y analisis de descriptores de fragmentos.
- Comparacion de propiedades moleculares y evaluacion de similitud estructural.
- Identificacion de grupos funcionales.
- Extraccion de menciones farmacocineticas y de interacciones farmaco-farmaco.
- Extraccion de dianas metabolicas.
- Reconocimiento de incertidumbre cientifica y de evidencia insuficiente.
- Formato de salida estructurado (JSON) segun el blueprint de adaptacion de datos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Curacion de literatura farmacologica: el modelo extrae menciones de interacciones farmaco-farmaco y propiedades farmacocineticas de textos estructurados, tarea para la que se entreno con 2.693 ejemplos de extraccion de menciones farmacocineticas y 5.449 de extraccion de registros biologicos.
- Enriquecimiento de bases de datos quimicas: dado un compuesto con identificador y estructura, el modelo produce propiedades moleculares y descriptores de fragmentos coherentes con el esquema JSON del blueprint de adaptacion, util para poblar catalogos internos.
- Analisis de similitud estructural: con 1.587 ejemplos de similitud estructural entrenados, el modelo puede clasificar y comparar compuestos por similitud de scaffolds y grupos funcionales en pipelines de cribado preliminar.
- Deteccion de evidencia insuficiente en informes cientificos: los 2.087 ejemplos de reconocimiento de incertidumbre permiten al modelo marcar explicitamente cuando la evidencia disponible no respalda una afirmacion, util en revisiones asistidas.
- Interpretacion de mecanismos biologicos: con 927 ejemplos de mecanismo biologico y 1.503 de dianas metabolicas, el modelo ayuda a mapear farmacos a sus mecanismos de accion curados en ChEMBL.
- Asistente de investigacion en quimica computacional: integrado como adaptador sobre el MoE base, puede responder consultas de caracterizacion molecular manteniendo el contexto conversacional del modelo fundacional, siempre en entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la evolucion de la perdida durante el entrenamiento:

| Metrica | Primer registro | Final |
|---|---:|---:|
| Perdida de entrenamiento | 1,658691 | 1,148438 |
| Perdida de evaluacion | 1,566895 | 1,197266 |

La perdida de entrenamiento disminuyo aproximadamente un 30,76% y la de evaluacion un 23,59%. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de quimica o farmacologia.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 27,7 MB, pero requiere cargar el modelo base Qwen3.5-122B-A10B en 4 bits para inferencia.
- VRAM estimada para el base en 4-bit: no disponible de forma oficial; un MoE de 122B en 4 bits requiere del orden de decenas de GB, por lo que no cabe en GPU de consumo estandar.
- GPU recomendadas: el entrenamiento se configuro para 8 x NVIDIA H100 de 80 GB; la inferencia del base en 4 bits probablemente requiere una o varias GPU de 80 GB (A100/H100) o configuraciones multi-GPU, dato no confirmado.
- No cabe en GPU de consumo (RTX 4090, 24 GB) sin cuantizacion adicional agresiva del base, no documentada.
- Opciones de despliegue: PEFT sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de dominio quimico-farmacologico ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el autor declara explicitamente que no es un predictor de interacciones farmaco-farmaco validado clinicamente, ni un dispositivo medico, ni un sistema de prescripcion.
- La equivalencia cientifica de las completions adaptadas no esta verificada; el propio autor advierte de diferencias y valores atipicos en las visualizaciones que requieren validacion numerica.
- Las menciones textuales de interacciones no son relaciones de interaccion validadas de forma independiente.
- Los ejemplos expandidos son transformaciones deterministas y reformulaciones de tarea, no observaciones experimentales independientes.
- Los controles de fuga no establecen independencia completa respecto al preentrenamiento del modelo fundacional.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Licencia no disponible, por lo que el uso comercial y la redistribucion no estan claramente autorizados.
- Riesgo de alucinacion en datos cientificos numericos y de identificadores moleculares, agravado por la falta de benchmarks publicados.
- El modelo base esta cuantizado en 4 bits, lo que puede degradar la precision numerica en tareas sensibles a valores exactos.
- Repositorio sin descargas ni likes en el momento de la consulta (0/0), sin evidencia de adopcion o validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Adi362/MOLYX-122B-A10B
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-122B-A10B_bnb_4bit_t
