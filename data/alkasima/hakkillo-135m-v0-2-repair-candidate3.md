# alkasima/Hakkillo-135M-v0.2-repair-candidate3

## Resumen

Hakkillo-135M-v0.2-repair-candidate3 es un adaptador LoRA experimental desarrollado por el usuario alkasima sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct. No es un modelo nuevo ni se ha preentrenado desde cero: se trata de un ajuste fino de bajo rango (LoRA) que continúa el adaptador ownership-candidate2, orientado a corregir regresiones concretas en tareas de reescritura de frases, concordancia gramatical y preservación de entidades (nombres, correos, números y relaciones de posesión con varios propietarios).

El modelo resuelve un problema muy acotado: mejorar la fidelidad de reescritura en inglés en un LM de 135 millones de parámetros que pueda ejecutarse en CPU. Su relevancia es metodológica más que de producto: documenta un ciclo de entrenamiento con criterios pre-registrados antes de entrenar, conjuntos de desarrollo y reserva congelados, y evidencia pública de aciertos y regresiones. El propio autor lo etiqueta como experimental, con regresiones conocidas, y advierte de que no es una versión estable ni un asistente fiable.

El adaptador pesa aproximadamente 1,9 MB, se publica en formato safetensors con librería PEFT y licencia Apache-2.0, y está orientado únicamente a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT de bajo rango) sobre transformer decoder-only SmolLM2-135M-Instruct |
| Parametros totales | No disponible para el adaptador (tamaño del repositorio: ~1,9 MB); el modelo base tiene 135 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 256 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en float32; no se reportan cuantizaciones del adaptador) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre las proyecciones `q_proj` y `v_proj` del modelo base SmolLM2-135M-Instruct (revisión `12fd25f77366fa6b3b4b768ec3050bf629380bac`), con rango 8, alpha 16 y dropout 0,05. Se parte de los pesos del adaptador anterior, ownership-candidate2 (commit `dc84ca9bd32a62497988a27e298b12dcd1388291`), y se continúa el entrenamiento con un optimizador AdamW nuevo.

Los datos de entrenamiento son 488 peticiones sintéticas: 128 nuevas (48 de propietarios coordinados, 48 de gramática y 32 de preservación) y 360 replicadas de entrenamientos anteriores. No se usaron conversaciones de usuarios. Un conjunto de desarrollo separado de 16 casos sirvió para la comprobación de pérdida. La ejecución fija fue de 976 pasos, dos pasadas, learning rate 0,0001, batch size 1, semilla 42, cuatro hilos de CPU, float32 y longitud máxima 256, con una duración de 714 segundos y una reducción de la pérdida de desarrollo de 0,0832 a 0,0087.

La innovación destacable no es arquitectónica, sino metodológica: los criterios de aceptación se fijaron antes del entrenamiento y los 40 casos de reserva se congelaron y generaron una sola vez antes de entrenar, lo que convierte la evaluación posterior en evidencia inspeccionada y no en un conjunto ajustado a posteriori.

## Capacidades

- Generación de texto en inglés en modo conversacional y de reescritura de frases.
- Corrección gramatical básica en inglés: concordancia verbal, formas irregulares y artículos (`a`/`an`), con aciertos parciales.
- Reescritura preservando relaciones de posesión con dos o tres propietarios en una misma frase.
- Preservación de entidades del tipo nombre, correo electrónico, enlace, código y número de teléfono, de forma poco fiable según la propia evidencia del autor.
- Ejecución en CPU sin GPU, al ser un adaptador LoRA sobre un modelo de 135 millones de parámetros.
- Capacidades no disponibles o no verificadas: tool calling, function calling, razonamiento multietapa, agentes, multimodalidad, visión, audio y modo de pensamiento extendido. No se menciona soporte de etiquetas think.

## Casos de uso

- Corrección gramatical en inglés para textos cortos: el modelo corrige concordancias del tipo `She have finished` a `She has finished`, aunque en ocasiones introduce cambios de palabra no solicitados, por lo que requiere revisión posterior.
- Reescritura con preservación de posesión múltiple: casos como `Return his pencil and her coat.` donde deben mantenerse ambos propietarios; el adaptador alcanza 12/12 en los casos conocidos de esta familia.
- Filtrado y normalización de contactos sintéticos: preselección de correos, enlaces y códigos en inglés, con la advertencia de que la preservación exacta de cadenas es todavía poco fiable (4/8 en la familia reservada correspondiente).
- Investigación sobre ajuste fino con LoRA en modelos diminutos: sirve como referencia reproducible de un ciclo de entrenamiento con criterios pre-registrados, semilla fija y evidencia pública de evaluación.
- Pruebas de regresión en pipelines de evaluación de LLM: los 40 casos de reserva congelados y los conjuntos de desarrollo permiten medir deriva entre versiones de un adaptador en un entorno controlado.
- Demostración educativa de razonamiento sobre calidad de datos: documenta cómo un adaptador puede mejorar familias concretas y a la vez degradar hechos factuales, útil para enseñar evaluación y detección de regresiones.
- Inferencia en entornos sin GPU: al ejecutarse en CPU con cuatro hilos y un adaptador de 1,9 MB, permite prototipado local en máquinas sin acelerador.

## Benchmarks y rendimiento

Los resultados disponibles son recuentos de coincidencias exactas de referencia sobre conjuntos sintéticos pequeños, revisados por el asistente de programación con IA del autor. El propio autor advierte de que no constituyen precisión general ni una evaluación humana independiente.

| Criterio (fijado antes del entrenamiento) | Candidate2 | Este candidato |
|---|---:|---:|
| Coincidencias en la referencia de desarrollo de escritura ≥ 43/50 | 42/50 | 43/50 |
| `I has three pencils.`, `My brother can sings well.`, `coordinator@example.org` resueltos | 0/3 | 3/3 |
| Casos conocidos de regresión de posesión ≥ 11/12 | 11/12 | 12/12 |
| Reserva: dos propietarios, verbos y sustantivos no vistos ≥ 6/8 | 7/8 | 8/8 |
| Reserva: dos propietarios más un destinatario ≥ 6/8 | 6/8 | 8/8 |
| Reserva: tres propietarios | 3/8 | 7/8 |
| Reserva: frases gramaticales nuevas | 6/8 | 7/8 |
| Reserva: correos, enlaces, códigos y teléfonos nuevos | 2/8 | 4/8 |
| Total de 40 casos de reserva | 24/40 | 34/40 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa unos 1,9 MB y el modelo base tiene 135 millones de parámetros; en float16 el modelo base ronda los 270 MB de pesos, y en cuantización de 4 bits algo menos de 700 MB en total sumando buffers y contexto. No se publican mediciones de consumo.
- GPU recomendadas: no se especifican; el autor documenta ejecución íntegra en CPU con cuatro hilos, por lo que cualquier GPU consumer de gama baja (por ejemplo GTX 1660, RTX 3050 o superiores) sería suficiente, aunque no hay datos medidos.
- Cabe en GPU consumer y en CPU: el entrenamiento se completó en 714 segundos en CPU con cuatro hilos, float32 y longitud máxima 256.
- Opciones de despliegue: no se reportan validaciones con vLLM, llama.cpp, Ollama ni TGI. El flujo documentado usa Python con PEFT y el repositorio GitHub del proyecto (`app.py`), cargando el adaptador mediante la variable de entorno `HAKKILLO_ADAPTER`.
- Latencia y throughput estimados: no disponibles. El único dato temporal es el tiempo total de entrenamiento (714 segundos para 976 pasos en CPU).
- No se realizó validación con ONNX ni en navegador para este candidato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hakkillo-135M-v0.2-repair-candidate3 | Adaptador LoRA (~1,9 MB) sobre base de 135M | No disponible (entrenamiento a 256) | 34/40 en reserva sintética; 43/50 en desarrollo de escritura | Apache-2.0 | Hugging Face, experimental |
| SmolLM2-135M-Instruct (modelo base) | 135M | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |
| Hakkillo-135M-v0.2-ownership-candidate2 (versión previa) | Adaptador LoRA sobre la misma base | No disponible | 24/40 en reserva; 42/50 en desarrollo | Apache-2.0 | Hugging Face |
| Hakkillo v0.1 (versión en el chat público en navegador) | Adaptador LoRA sobre la misma base | No disponible | No disponible en esta ficha | Apache-2.0 | Space público `alkasima/Hakkillo` |

## Limitaciones y advertencias

- El autor declara explícitamente que es un adaptador experimental con regresiones conocidas y que no es una versión estable ni un asistente fiable.
- Regresión factual nueva: responde `Lagos is the capital city of Nigeria.` a la pregunta por la capital de Nigeria, cuando la versión anterior respondía Abuja.
- Regresión en corrección de frases: ante `We buyed fruit yesterday.` produce `We bought yesterday.`, eliminando el objeto.
- Cambio de palabra no solicitado: ante `She have finished the puzzle.` produce `She has completed the puzzle.`.
- Preservación de entidades poco fiable: `Halima` se convierte en `Hakim` y `chidi.eze@example.com` en `chidi`.
- Falla en cadenas de posesión de tres elementos: `Bring my cup, his map and her towel.` deriva en `... and his towel?`.
- Errores gramaticales persistentes: escribe `a honest worker` y responde a `Does she likes oranges?` sin corregirlo.
- Alucinación en consultas de actualidad: inventa el tiempo meteorológico actual en Lagos a pesar de no tener acceso a la web.
- Los recuentos de rendimiento proceden de conjuntos sintéticos pequeños revisados por un asistente de IA; no son precisión general ni evaluación humana independiente, y los 40 casos de reserva ya han sido inspeccionados.
- Solo admite inglés; no se reporta soporte multilingüe.
- Licencia Apache-2.0 en el adaptador, permisiva para uso comercial, con la salvedad de que el modelo base SmolLM2-135M-Instruct también se distribuye bajo Apache-2.0.
- Riesgo de dependencia del repositorio de aplicación del autor para la ejecución: no se ha validado con motores estándar de despliegue y no existe validación ONNX ni en navegador para este candidato.
- Riesgo general de alucinación propio de un modelo de 135 millones de parámetros ajustado con datos sintéticos muy acotados.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/alkasima/Hakkillo-135M-v0.2-repair-candidate3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Adaptador previo (ownership candidate2): https://huggingface.co/alkasima/Hakkillo-135M-v0.2-ownership-candidate2
- Chat público en navegador (ejecuta v0.1): https://huggingface.co/spaces/alkasima/Hakkillo
- Repositorio de código y datos: https://github.com/alkasima/Hakkillo
- Resultados completos del ciclo de reparación: https://github.com/alkasima/Hakkillo/blob/main/reports/repair-v1/RESULTS.md
- Plan de entrenamiento comprometido antes de entrenar: https://github.com/alkasima/Hakkillo/commit/aa0ca46
