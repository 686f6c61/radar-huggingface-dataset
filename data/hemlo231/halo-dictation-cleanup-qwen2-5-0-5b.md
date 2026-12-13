# hemlo231/halo-dictation-cleanup-qwen2.5-0.5b

## Resumen

Halo dictation cleanup es un ajuste fino completo de Qwen/Qwen2.5-0.5B-Instruct (revision 7ae5576) desarrollado por el usuario hemlo231 para una tarea muy concreta: convertir una transcripcion cruda de voz a texto (speech-to-text) en el texto que el hablante pretendia escribir. El modelo aplica las autocorrecciones del propio hablante (por ejemplo, "cinco, no, dos" pasa a "dos"), elimina muletillas y arranques falsos, y preserva el resto del contenido tal cual se dijo: citas, alternativas reales ("cinco o dos") y negaciones. No es un modelo de proposito general, sino un componente especializado de postprocesado para pipelines de dictado.

El entrenamiento se realizo con la herramienta Halo 1.3.0 en dos etapas: primero un SFT sobre 6.024 ejemplos revisados (2 epochs, 754 pasos) y despues un DPO sobre 300 pares de preferencia auditados a mano (200 correcciones, 100 controles), con perdida sigmoide, beta 0.1, learning rate 1e-6, 2 epochs y 76 pasos, usando el checkpoint SFT como referencia congelada. El checkpoint intermedio de SFT se publica por separado.

Su relevancia es acotada pero clara: demuestra que un modelo de 0,5B parametros, con un ajuste fino bien dirigido y DPO, puede superar ampliamente a su base en una tarea de edicion de texto estructurada. Pasa de 36 a 227 casos completamente correctos en el conjunto de test 2 (292 casos) y reduce los errores criticos de 187 a 48. La licencia Apache 2.0 y su tamano lo hacen desplegable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494 millones de parametros. El autor realiza un ajuste fino completo (no LoRA) en dos fases con Halo 1.3.0. La primera fase es un SFT sobre 6.024 ejemplos revisados, 2 epochs y 754 pasos. La segunda es un DPO que arranca desde ese checkpoint SFT, usando el mismo checkpoint como referencia congelada, con 300 pares de preferencia auditados a mano (200 correcciones y 100 controles), perdida sigmoide, beta 0.1, learning rate 1e-6, 2 epochs y 76 pasos.

Los datos de entrenamiento son sinteticos, escritos por LLM, no provienen de salida real de reconocedores de voz. El prompt de sistema usado en entrenamiento y evaluacion es fijo y esta documentado en el codigo (`SYSTEM` en `dictation/corpus.py`): instruye al modelo a limpiar el texto dictado para insercion directa en un editor, devolver solo el texto final pretendido, eliminar muletillas y arranques abandonados, aplicar autocorrecciones claras y preservar nombres, numeros, horas, negaciones, alternativas y citas. No se documentan innovaciones arquitectonicas propias; la contribucion esta en el pipeline de datos y en el uso de DPO para refinar el comportamiento de edicion.

## Capacidades

- Limpieza de transcripciones de dictado: eliminacion de muletillas, arranques falsos y repeticiones.
- Aplicacion de autocorrecciones explicitas del hablante ("cinco, no, dos" pasa a "dos").
- Preservacion de contenido sensible a la edicion: nombres, numeros, horas, negaciones, alternativas y citas.
- Generacion de texto condicionada por un prompt de sistema fijo y especifico de la tarea.
- Conversacion de un solo turno: procesa una unica transcripcion por invocacion.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Postprocesado en pipelines de dictado por voz: tras el reconocedor de voz, el modelo recibe la transcripcion cruda y devuelve el texto limpio listo para insertar en un editor, aplicando las autocorrecciones del hablante y eliminando muletillas.
- Integracion en herramientas de escritura asistida: como paso intermedio entre el ASR y el editor de texto, con la ventaja de que el prompt de sistema es fijo y reproducible, lo que simplifica el despliegue.
- Correccion de notas dictadas en entornos profesionales (informes, actas, correos): el modelo preserva numeros, horas y nombres, que son los campos donde un ASR crudo suele introducir ruido por autocorrecciones mal resueltas.
- Filtrado previo en sistemas de subtitulado o transcripcion: limpieza de arranques falsos y repeticiones antes de la revision humana, reduciendo el trabajo de edicion manual.
- Prototipado e investigacion sobre edicion de texto con modelos pequenos: el par SFT/DPO publicado y los conjuntos de evaluacion permiten reproducir el experimento y estudiar el efecto del DPO en una tarea de edicion estructurada.
- Despliegue en dispositivos con recursos limitados: al tener 0,5B parametros, puede ejecutarse en CPU o en GPUs de gama baja para tareas de limpieza de texto en local, sin depender de servicios en la nube.
- Evaluacion comparativa de tecnicas de alineacion: los resultados publicados (SFT frente a SFT+DPO con pruebas de McNemar) sirven como referencia para medir el impacto de DPO en modelos pequenos.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones propias de la tarea, con decodificacion greedy. "Fully right" significa que la salida coincide con la referencia o una variante aceptada. Los "accidental edits" son casos protegidos o limpios que el modelo modifico indebidamente. Los "critical errors" son salidas que conservan un dato superado, pierden un dato o anaden framing.

Test 2 (292 casos, escritos por Kimi-K3.1-Pro y congelados antes del entrenamiento DPO; familias de escenarios y frases de correccion que no aparecen en entrenamiento):

| Metrica | Base, con prompt | SFT | SFT + DPO |
|---|---|---|---|
| Fully right | 36 | 212 | 227 |
| Corrections fixed (de 172) | 4 | 105 | 113 |
| Accidental edits (de 105) | 75 | 13 | 5 |
| Critical errors | 187 | 63 | 48 |

Test 1 (412 casos, de familias distintas y con frases de correccion reservadas; suite de regresion):

| Metrica | Base, con prompt | SFT | SFT + DPO |
|---|---|---|---|
| Fully right | 46 | 349 | 367 |
| Corrections fixed (de 224) | 8 | 171 | 188 |
| Accidental edits (de 127) | 93 | 4 | 5 |
| Critical errors | 279 | 37 | 23 |

En test 2, DPO solo acerto 10 casos frente a 2 de SFT solo (McNemar exacto p = 0.039); en test 1, 20 frente a 3 (p = 0.0005). Tres repeticiones sin credenciales con semillas 1-3 dan en test 2 correcciones de 113, 114 y 112 para DPO frente a 105, 106 y 106 para SFT (p = 0.039, 0.057 y 0.146, ganancia borderline), y en test 1 la mejora es significativa en todas las semillas (p ≤ 0.0015). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para los 494M parametros, mas el overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits cabe por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 4090 o A100 esta sobredimensionada para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1660, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag endpoints_compatible), llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas por el autor), y vLLM para servir en lote.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemlo231/halo-dictation-cleanup-qwen2.5-0.5b | 494M | no disponible | Limpieza de dictado (SFT + DPO) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | no disponible | Proposito general, instrucciones | Apache 2.0 | Hugging Face |
| hemlo231/halo-dictation-cleanup-qwen2.5-0.5b-sft | 494M | no disponible | Limpieza de dictado (solo SFT) | Apache 2.0 | Hugging Face |

La comparativa directa mas relevante es con su modelo base y con su checkpoint SFT intermedio: en test 2, el modelo final obtiene 227 casos completamente correctos frente a 212 del SFT y 36 del base con prompt, y reduce los errores criticos a 48 frente a 63 y 187 respectivamente. No se dispone de datos de otros modelos especializados en limpieza de dictado para una comparacion adicional.

## Limitaciones y advertencias

- Todos los datos de entrenamiento y prueba son texto sintetico generado por LLM, no salida real de reconocedores de voz; el rendimiento sobre transcripciones reales puede diferir.
- Las correcciones sin palabra de correccion explicita ("Gwen abre a las ocho y media, pero la hora correcta es las diez cuarenta y cinco") se fallan en su mayoria: 4 de 32 en test 2.
- Solo ingles y una unica locucion por invocacion.
- Al ser un modelo de 0,5B, puede perder o cambiar datos: los errores criticos siguen siendo 48 en test 2 y 23 en test 1, por lo que conviene verificar la salida cuando la exactitud sea critica.
- Riesgo de alucinacion y de ediciones accidentales en casos protegidos (5 en test 2 y 5 en test 1 con SFT+DPO).
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantias ni evaluacion en dominios reales.
- La ganancia de DPO en test 2 es borderline en dos de las tres semillas (p = 0.057 y 0.146), por lo que la mejora sobre SFT no es uniformemente significativa en todos los conjuntos.
- No se documentan sesgos especificos del modelo; al derivar de Qwen2.5-0.5B-Instruct, puede heredar los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hemlo231/halo-dictation-cleanup-qwen2.5-0.5b
- Checkpoint SFT: https://huggingface.co/hemlo231/halo-dictation-cleanup-qwen2.5-0.5b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/hemlo231/halo-dictation-cleanup-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio Halo: https://github.com/whitecircle/halo
- Codigo del experimento (rama dictation): https://github.com/XERO47/halo/tree/dictation/local_dictation
- Write-up del autor: https://huggingface.co/spaces/hemlo231/halo-dictation-cleanup-writeup
