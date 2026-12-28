# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob

## Resumen
`semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob` es un modelo de lenguaje de investigación de 384 dimensiones ocultas y 2 capas, desarrollado por `dimitarpg13` dentro de la familia SemSimula. No es un transformer: no emplea bloques de atención, sino un núcleo conservativo basado en un potencial escalar y mecánica lagrangiana, con 16 pozos de modo Poisson (PMX-K16) y entrenamiento como flujo de gradiente de primer orden (FO-b).

El modelo se construye para responder a una pregunta experimental concreta: si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de forma equivalente rinde igual. Este ejemplar es la variante de primer orden de su gemelo de segundo orden PMX-K16, con presupuesto de tokens, lotes y semilla idénticos para permitir una comparación emparejada paso a paso.

Es relevante ahora porque documenta un resultado negativo interesante: sin pozos, la dinámica de segundo orden aportaba un 4,9 % de perplejidad; con 16 o 64 pozos, la ventaja desaparece, y con 16 pozos el modelo de primer orden incluso supera ligeramente a su gemelo (53,73 frente a 54,24 de perplejidad en validación, −0,9 %). El modelo es solo inglés, tiene licencia CC-BY-4.0 y un repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo (scalar potential, mecanica lagrangiana), 384 dimensiones, 2 capas, 16 pozos de modo Poisson, flujo de gradiente de primer orden |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; repo de 0,3 GB) |

## Arquitectura y entrenamiento
El modelo pertenece a la generacion 3 de la escalera SemSimula y sustituye la atencion por un formalismo fisico: un potencial escalar anisotropo gaussiano, metricas de Jacobi y geodesicas riemannianas, con integracion mediante BAOAB y registros de modo Poisson en espacio de Fock. En esta variante concreta (`fob`, fully-conservative first-order) el muelle congelado de los pozos y los modos rigidos se relajan de forma exacta, sin variable de velocidad en ningun punto.

El entrenamiento usa exactamente 532.480.000 tokens de OpenWebText (32.500 pasos x 32 x 512), con el mismo calendario y la misma semilla (0) que su gemelo de segundo orden. Al compartir lotes de entrenamiento y evaluacion, la comparacion es emparejada: los cambios de evaluacion paso a paso correlacionan a 0,999. La hipotesis MS2a (que la dinamica de segundo orden debia aportar entre +1 % y +4 % con K = 16) estaba pre-registrada y no se cumplio: el primer orden gano por un 0,9 %. No se documenta uso de RLHF ni DPO.

## Capacidades
- Generacion de texto autoregresiva en ingles, con una ventana evaluada de bloque 512.
- Modelado de lenguaje de investigacion: el pipeline es `text-generation`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidad multilingue limitada al ingles.
- Sin capacidades de vision ni audio.
- Sin modo thinking: el modelo no usa etiquetas think ni fases de razonamiento interno en la documentacion.
- Entrenado sobre OpenWebText, por lo que su dominio es texto web general en ingles.

## Casos de uso
- Investigacion comparativa de arquitecturas: usar el modelo junto a su gemelo de segundo orden y al resto de pares de la coleccion `first-vs-second-order` para reproducir la ablacion emparejada con la misma semilla y los mismos lotes.
- Estudios de mecanismos sin atencion: analizar como un potencial escalar y pozos de modo Poisson sustituyen a la atencion en tareas de modelado de lenguaje, con datos de perplejidad a bloque 512.
- Reproduccion de resultados academicos: el presupuesto de 532,5 M de tokens y la semilla 0 permiten replicar la curva de perplejidad declarada (53,73 de media en las ultimas tres evaluaciones).
- Extension de la escalera de ablacion: servir como punto de referencia de primer orden con 16 pozos para los modelos PM2, PM64 y sin pozos de la misma coleccion.
- Formacion y experiencia docente: ilustrar en un curso la diferencia entre formulaciones de primer y segundo orden en modelos de lenguaje con un caso pre-registrado y publicado.
- Evaluacion de modelos basados en energia en un pipeline de PyTorch: el estado es un modelo estandar de libreria `pytorch` y se puede cargar para inferencia dentro de un flujo de investigacion.

Estos usos son de investigacion y experimentacion; el modelo no esta descrito por su autor como un modelo listo para produccion.

## Benchmarks y rendimiento

Se muestran los resultados declarados por el autor (`verified: false`). La metrica es perplejidad en el split de validacion de OpenWebText, en bloque 512 y en estado asentado (media de las tres ultimas evaluaciones de 500 pasos).

| Modelo | Orden | Perplejidad | Diferencia frente a su gemelo |
|---|---|---|---|
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob` (este modelo) | Primer orden | 53,73 | −0,9 % |
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2` | Segundo orden | 54,24 | — |
| `semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob` (sin pozos) | Primer orden | 61,16 | +4,9 % |
| `semsimula-ladder-live-owt-d384-l2-none-norc-sr2` (sin pozos) | Segundo orden | 58,32 | — |
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob` | Primer orden | 54,02 | −1,1 % |
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2` | Segundo orden | 54,63 | — |
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob` | Primer orden | 53,81 | −1,6 % |
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2` | Segundo orden | 54,71 | — |

Datos adicionales del propio modelo: asentado en 53,73 (evaluaciones 53,77, 53,81 y 53,61) y mejor valor de 51,82 en el paso 31.000. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Tamaño del repositorio: 0,3 GB. El numero de parametros no se declara, por lo que la VRAM de inferencia no puede estimarse con precision.
- No cabe en un repositorio de 0,3 GB una huella superior a ese valor en pesos de precisión completa, pero no hay datos oficiales de VRAM.
- GPU recomendadas: no disponible. Dado el reducido tamaño del repositorio, es probable que quepa en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080, y posiblemente en GPUs de menor VRAM, pero el autor no lo documenta.
- Opciones de despliegue: PyTorch (libreria declarada). La model card no menciona vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponible. Importante: al no usar bloques de atencion, la integracion mediante BAOAB y la relajacion de modos rigidos determinan el coste por paso; el autor no publica tiempos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Orden | Pozos PM | Perplejidad validacion (bloque 512) | Licencia |
|---|---|---|---|---|---|
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob` | SemSimula conservativa, 384 dim, 2 capas | Primer orden | 16 | 53,73 | cc-by-4.0 |
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2` | SemSimula conservativa, 384 dim, 2 capas | Segundo orden | 16 | 54,24 | cc-by-4.0 |
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob` | SemSimula conservativa, 384 dim, 2 capas | Primer orden | 2 | 53,81 | cc-by-4.0 |
| `semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob` | SemSimula conservativa, 384 dim, 2 capas | Primer orden | 64 | 54,02 | cc-by-4.0 |
| `semsimula-ladder-live-owt-d384-l2-none-norc-sr2` | SemSimula conservativa, 384 dim, 2 capas | Segundo orden | 0 | 58,32 | cc-by-4.0 |

La comparacion con transformers convencionales de tamaño equivalente no esta disponible en la informacion proporcionada, ya que el autor solo publica resultados dentro de la familia SemSimula.

## Limitaciones y advertencias
- Modelo de investigacion pre-registrado: su proposito es medir una diferencia experimental, no competir en calidad con modelos de lenguaje convencionales.
- Perplejidad elevada para el regimen de datos: 53,73 a bloque 512 tras 532,5 M de tokens, muy lejos de modelos Transformer pequeños entrenados sobre el mismo corpus.
- Solo ingles (`en`), sin capacidades multilingues documentadas.
- Ventana de contexto no documentada mas alla del bloque de evaluacion de 512.
- Sesgos conocidos: heredados de OpenWebText (texto web en ingles), sin filtrado documentado en esta ficha.
- Riesgo de alucinacion: no evaluado por el autor; no hay datos de factibilidad ni calibracion.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no esta validado para produccion y el autor no ofrece garantias.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) por el propio autor.
- El codigo y el procedimiento de integracion (BAOAB, geodesicas riemannianas) requieren implementacion propia; no hay pesos GGUF ni integracion estandar en motores de inferencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Gemelo de segundo orden (PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Coleccion first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion Gen 3 (escalera OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas pre-registradas (seccion 9): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
