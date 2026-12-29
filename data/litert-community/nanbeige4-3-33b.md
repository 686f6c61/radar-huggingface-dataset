# litert-community/Nanbeige4.3-33B

## Resumen

Nanbeige4.3-33B es un modelo de lenguaje de 33.000 millones de parametros desarrollado por Nanbeige, empaquetado para LiteRT-LM, el entorno de ejecucion de Google para modelos de lenguaje en dispositivos. Esta ficha concreta corresponde a la version cuantizada a int4 publicada por la comunidad litert-community el 25 de diciembre de 2026, que ocupa 19,2 GB y esta pensada para ejecutarse en la GPU de Macs con Apple silicon.

El modelo base esta disenado para tareas de agente con ventanas de contexto de hasta 512.000 tokens en su version original (desplegada con SGLang o vLLM sobre cuatro GPU), aunque esta variante LiteRT-LM limita la conversacion a 4.096 tokens compartidos entre pregunta, razonamiento y respuesta. Incluye un modo de pensamiento (etiquetas think) activado por defecto, que el usuario puede desactivar, y no soporta vision ni audio.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo de 33B cuantizado a int4 de forma local en un Mac con 64 GB de memoria unificada, alcanzando 211 tokens por segundo en lectura de prompt y 25,4 tokens por segundo en generacion sobre un Apple M5 Max, con un consumo de memoria de 22,2 GB. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-33B; variante cuantizada para LiteRT-LM) |
| Parametros totales | 33B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 4.096 tokens en esta variante LiteRT-LM; hasta 512K en la version original |
| Tipos de cuantizacion | int4 (formato .litertlm) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), 19,2 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Nanbeige4.3-33B (si es transformer denso, MoE o hibrido) ni los datos de entrenamiento empleados (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de esta variante se centra en el empaquetado para LiteRT-LM y en las instrucciones de ejecucion.

Lo que si se documenta es el proceso de cuantizacion a int4 y el empaquetado en formato .litertlm con manifiesto de esquema 0.1.6. La variante declara soporte de backend GPU (por defecto) y CPU, con capacidad de thinking controlable mediante un interruptor, y un presupuesto de tokens de pensamiento configurable. El 29 de diciembre de 2026 se reemplazo el archivo por una version corregida que solo modifica el tokenizer (no los pesos ni el grafo) para evitar un error con emojis tras lineas en blanco.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modo de pensamiento (etiquetas think) activado por defecto; se puede desactivar mediante configuracion.
- Presupuesto de tokens de pensamiento configurable (por ejemplo, 1.024 tokens en el ejemplo oficial) para reservar espacio a la respuesta.
- Diseno orientado a tareas de agente y razonamiento multi-paso, segun la documentacion del modelo original (aunque esta variante esta limitada a 4.096 tokens de contexto).
- Decodificacion con muestreo configurable: el ejemplo usa top_k=1 (greedy), y Nanbeige recomienda top-p 0.95 con temperatura 0.6 para chat y razonamiento, y 1.0 para agentes y herramientas.
- Sin soporte de vision ni audio (declarado explicitamente en el manifiesto).
- No se menciona soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Preguntas y tareas cortas en local en un Mac: el modelo responde en ingles o chino con razonamiento intermedio, usando hasta 4.096 tokens compartidos entre pregunta, pensamiento y respuesta. Adecuado para consultas puntuales de matematicas, logica o redaccion breve.
- Asistente de escritorio sin conexion: al ejecutarse sobre LiteRT-LM con backend GPU y 22,2 GB de memoria, permite integrar un asistente de texto en aplicaciones macOS sin depender de la nube.
- Prototipado de agentes en local: aunque el contexto de esta variante es corto, sirve para probar flujos de razonamiento multi-paso y evaluar el comportamiento del modo thinking antes de escalar a la version original con SGLang o vLLM y contexto de hasta 512K.
- Evaluacion comparativa de cuantizacion: util para investigar el impacto de int4 frente al modelo base en tareas de razonamiento, midiendo el efecto del presupuesto de pensamiento en la calidad de la respuesta.
- Generacion de texto bilingue en y zh: aplicaciones de traduccion o redaccion que operen exclusivamente con esos dos idiomas y no requieran contexto largo.
- Educacion y demostraciones tecnicas: ejemplo reproducible de despliegue local de un modelo de 33B con un script de ~80 lineas, util en talleres y tutoriales sobre LiteRT-LM y Apple silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento documentados son de inferencia local en un Apple M5 Max con 64 GB: 211 tokens por segundo en lectura de un prompt de 1.024 tokens, 25,4 tokens por segundo en generacion y 22,2 GB de memoria utilizada. Se indica que la velocidad aun esta en ajuste.

## Requisitos de hardware

- VRAM/memoria estimada: 22,2 GB de memoria unificada en Apple M5 Max con 64 GB (medido); archivo de 19,2 GB.
- GPU recomendadas: Apple M5 Max con 64 GB (unica configuracion probada oficialmente). No se probo Linux GPU ni Windows.
- Cabe en consumer GPU: si, en Macs con Apple silicon y 64 GB de memoria; Macs con menos memoria no fueron probadas.
- Opciones de despliegue: LiteRT-LM 0.21.0 o superior (runtime de Google), con backend GPU o CPU. La version original del modelo se despliega con SGLang o vLLM sobre cuatro GPU.
- Latencia y throughput: 211 tok/s de prefill y 25,4 tok/s de generacion en M5 Max; latencia no reportada.
- Backend CPU disponible en LiteRT-LM, pero no se ejecuto run.py en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de alternativas comparables documentadas en la informacion proporcionada. Se indica a continuacion lo que si consta:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B (LiteRT-LM, int4) | 33B | 4.096 tokens | int4 (.litertlm) | Apache 2.0 | Hugging Face, litert-community |
| Nanbeige4.3-33B (original) | 33B | hasta 512K tokens | no especificada en esta ficha | Apache 2.0 | Hugging Face, Nanbeige |
| Otras alternativas de ~33B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto muy reducido en esta variante: 4.096 tokens compartidos entre pregunta, pensamiento y respuesta, lo que limita su uso a preguntas cortas; la model card recomienda la version original para trabajo de agente largo.
- Solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Sin vision ni audio.
- Riesgo de alucinacion no cuantificado; no hay datos de benchmarks ni evaluaciones publicadas en la informacion disponible.
- Sesgos conocidos no documentados.
- La version anterior del archivo (.litertlm con sha256 que empieza por 88db78fa) puede terminar una respuesta con el error "Stable text shrunk compared to released." cuando aparece un emoji tras una linea en blanco; se recomienda descargar de nuevo el archivo corregido y eliminar la copia old de la cache.
- Solo se ha validado en macOS con Apple M5 Max y 64 GB; no hay pruebas en Linux GPU, Windows ni Macs con menos memoria.
- El modelo usa modo thinking por defecto, lo que consume tokens del presupuesto de 4.096; conviene configurar thinking_token_budget o desactivarlo.
- La cache de GPU de LiteRT-LM se recomienda desactivada (cache_dir=":nocache") en Mac, ya que su reutilizacion no fue probada.
- Licencia Apache 2.0 permite uso comercial; no obstante, verificar la documentacion del modelo base por si hubiera condiciones adicionales.

## Enlaces

- Hugging Face (variante LiteRT-LM): https://huggingface.co/litert-community/Nanbeige4.3-33B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
