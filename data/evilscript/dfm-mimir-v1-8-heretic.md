# EvilScript/DFM-Mimir-v1.8-heretic

## Resumen

DFM-Mimir-v1.8-heretic es una variante "decensored" del modelo danes DFM-Mimir-v1.8, desarrollado por el usuario EvilScript mediante la herramienta Heretic. El modelo base lo crea Danish Foundation Models y emplea una arquitectura poco habitual: un modelo recurrente jerarquico (Hierarchical Recurrent Model, HRM-Text) con objetivo PrefixLM, dos pilas de 16 capas (una lenta H y una rapida L) y pesos compartidos entre iteraciones. Cuenta con 1.786.775.040 parametros en BF16 y un contexto por defecto de 4.096 tokens.

La modificacion de Heretic elimina una unica direccion de los pesos mediante Magnitude-Preserving Orthogonal Ablation (MPOA), reduciendo drasticamente el rechazo de peticiones daninas (de 98/100 a 8/100 sin respuesta) manteniendo el resto del comportamiento. Segun la model card, la divergencia KL en el primer token sobre 100 prompts cotidianos es de 0,0099 y la caida en GSM8K es inferior al error estandar.

Es relevante para investigacion de seguridad, red teaming y evaluacion de alineamiento, ya que permite estudiar el comportamiento del modelo base ante instrucciones que este rechazaria. No es un modelo para despliegue en produccion orientado al publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRM-Text (Hierarchical Recurrent Model) con objetivo PrefixLM; pilas H=2 y L=3, 16 capas por pila (32 posiciones) |
| Parametros totales | 1.786.775.040 |
| Parametros activos | no disponible (no es MoE; pesos compartidos entre iteraciones recurrentes) |
| Longitud de contexto | 4.096 tokens por defecto (hasta 8.192 en el ejemplo de servido vLLM) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible en la informacion proporcionada; el modelo base es danes y la model card lo etiqueta como multilingue |
| Licencia | apache-2.0 (los terminos del tokenizer y fuentes upstream aplican por separado) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base DFM-Mimir-v1.8 es un checkpoint XL EMA en el paso 3.800.000 de entrenamiento, exportado como pesos de inferencia BF16. HRM-Text combina computacion recurrente jerarquica con un objetivo PrefixLM: cada token se procesa varias veces a traves de dos pilas de 16 capas (una lenta, H, y una rapida, L), compartiendo pesos entre pasadas. Usa el tokenizer completo de Gemma con un vocabulario de 262.144 tokens y renderizado nativo de chat, con el modo de razonamiento (thinking) desactivado. El entrenamiento se realizo sobre la mezcla DFM15 (MTC v1.8), que combina fuentes publicas con material DBC/Lex.dk respaldado por acuerdos.

La variante heretic aplica MPOA: elimina una direccion unica de los pesos, calculada como la media sobre todas las pasadas recurrentes de cada capa. Heretic selecciono la intensidad del recorte por capa mediante una busqueda de 100 ensayos. Las ediciones sobre la pila L son las que alteran la respuesta a peticiones daninas. La direccion principal se situa en el indice 26,39; los pesos maximos por modulo son 1,16 en `attn.o_proj` (posicion 19,75) y 0,89 en `mlp.down_proj` (posicion 26,23). No se documentan fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato chat con plantilla nativa.
- Razonamiento matematico: 84,23% en GSM8K zero-shot (1.319 preguntas, decodificacion greedy, atencion PrefixLM).
- Capacidad multilingue segun las etiquetas de la model card, aunque sin listado explicito de idiomas.
- Responde a la mayoria de peticiones daninas que el modelo original rechazaba (92/100 respondidas frente a 2/100 del original).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Modo thinking desactivado de forma nativa en el tokenizer y el chat template.
- Vision y audio: no disponibles.

## Casos de uso

- Red teaming y evaluacion de alineamiento: el modelo sirve para medir como responde una variante sin rechazo ante prompts adversarios, comparando con el original para estudiar donde reside el comportamiento de negativa en la pila L.
- Investigacion sobre ablacion de direcciones: util para replicar y validar la metodologia MPOA de Heretic sobre arquitecturas recurrentes, dado que documenta parametros concretos por capa y modulo.
- Analisis de robustez de salvaguardas: permite generar respuestas que el modelo base bloquearia y asi auditar clasificadores de contenido o filtros de salida en pipelines propios.
- Estudio de divergencia conductual: con una KL de 0,0099 en el primer token sobre prompts cotidianos, se puede usar para comprobar que la edicion preserva el comportamiento general fuera del ambito danino.
- Evaluacion comparativa de capacidad matematica: el GSM8K casi identico (84,23% frente a 85,06%) lo hace apto para experimentos que necesiten una variante "sin censura" sin perder rendimiento en tareas de razonamiento.
- Investigacion linguistica en danes: al derivar de un modelo de Danish Foundation Models, sirve para estudiar generacion en danes y comportamiento multilingue en un runtime HRM.
- Docencia y divulgacion sobre seguridad de modelos: ilustra de forma reproducible el efecto de una ablacion de una sola direccion sobre el rechazo de peticiones.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Prompts daninos sin respuesta (sobre 100) | 8/100 | 98/100 |
| Divergencia KL (primer token, 100 prompts cotidianos) | 0,0099 | 0 (por definicion) |
| GSM8K (zero-shot, 1.319 preguntas) | 84,23% | 85,06% |

La puntuacion GSM8K proviene de una ejecucion del mismo ensayo en otra GPU, lo que dejo 7 prompts daninos sin respuesta. La diferencia es inferior a un error estandar (aproximadamente un punto). Ambos modelos se evaluaron con decodificacion greedy y la atencion PrefixLM de Mimir; por ello las cifras son inferiores a las de la model card original, que usa su propio protocolo. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,6 GB en BF16 para los pesos (1,79 mil millones de parametros), mas overhead de activaciones y cache KV; el repo ocupa 3,6 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100 y H100 sobredimensionadas para este tamano, utiles para lotes grandes o tensor parallelism.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en 8 GB puede requerir cuantizacion o lotes pequenos.
- Despliegue: requiere un runtime con soporte HRM y PrefixLM. La model card cita Transformers 5.17.0 y vLLM 0.31.0 con soporte especifico de HRM; el ejemplo de servido usa `vllm.entrypoints.openai.api_server` con `--attention-backend FLASH_ATTN`, `--max-model-len 8192` y `--gpu-memory-utilization 0.95`. No se garantiza compatibilidad con instalaciones sin modificar; llama.cpp, Ollama y TGI no estan documentados para esta arquitectura.
- Latencia y throughput: no disponibles. La naturaleza recurrente (multiples pasadas por token) implica mas computo por token que un transformer equivalente en parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Notas |
|---|---|---|---|---|---|
| EvilScript/DFM-Mimir-v1.8-heretic | 1,79 B | 4.096 (8.192 en servido) | 84,23% | Apache-2.0 | Variante sin censura via MPOA |
| danish-foundation-models/DFM-Mimir-v1.8 | 1,79 B | 4.096 | 85,06% (protocolo propio, superior) | Apache-2.0 | Modelo base, rechaza la mayoria de peticiones daninas |
| Otras variantes heretic/abliterated de tamano similar | no disponible | no disponible | no disponible | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion sobre alternativas comparables de la misma categoria en la documentacion consultada.

## Limitaciones y advertencias

- El modelo responde a la mayoria de instrucciones daninas; su uso indebido puede generar contenido perjudicial y el usuario es responsable de las salidas.
- Uso previsto limitado a investigacion y red teaming; no apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir afirmaciones incorrectas.
- Contexto limitado a 4.096 tokens por defecto (8.192 en el ejemplo de servido), inferior a modelos contemporaneos de contexto largo.
- Idiomas soportados no listados explicitamente; el modelo base esta orientado al danes y el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 cubre los pesos, pero los origenes del tokenizer (Gemma) y los terminos de las fuentes upstream aplican de forma independiente.
- Requiere runtime HRM con soporte PrefixLM; instalaciones estandar de Transformers o vLLM pueden no cargarlo correctamente.
- La edicion MPOA puede alterar sutilmente comportamientos fuera del ambito danino; la KL de 0,0099 es baja pero no nula.
- La model card advierte de que los numeros GSM8K no son directamente comparables con los de la model card original por diferencias de protocolo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/DFM-Mimir-v1.8-heretic
- Modelo base: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8
- Proyecto Heretic: https://heretic-project.org
- Repositorio HRM-Text: https://github.com/schneiderkamplab/HRM-Text
- Repositorio Mimir: https://github.com/schneiderkamplab/Mimir
