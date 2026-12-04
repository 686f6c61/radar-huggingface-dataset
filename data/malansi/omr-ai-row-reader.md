# malansi/omr-ai-row-reader

## Resumen

El modelo `omr-ai-row-reader` (identificado internamente como msg-omr-row-reader) es un clasificador de imagenes especializado en lectura automatica de marcas (OMR, optical mark recognition) para hojas de respuestas de examenes tipo test turcos (LGS / TYT / AYT). Lo desarrolla el autor malansi y resuelve un problema muy concreto: dada una fotografia tomada con movil de una fila de cinco burbujas, decidir cual de las opciones A, B, C, D, E ha marcado el estudiante, o si la fila esta en blanco. No localiza la hoja, ni las columnas, ni las filas: esa parte la resuelve geometria clasica en un pipeline mayor.

La innovacion tecnica es la formulacion del problema. En lugar de clasificar cada burbuja de forma aislada ("esta rellena o no"), el modelo compara las cinco opciones entre si mediante un encoder compartido y una resta explicita del contexto de la fila. Esto resuelve el caso, medido por el autor, en que el reflejo especular del lapiz hace que la marca real sea la opcion mas brillante de la fila en el 52 % de las fotografias tomadas bajo lampara.

Es un modelo muy pequeno (165 634 parametros por semilla, 496 902 en el ensemble de tres semillas que se distribuye), exportado a ONNX opset 17, pensado para ejecutarse en el navegador o en el dispositivo via onnxruntime-node. Su relevancia actual es la de un componente de produccion bien acotado: no compite en capacidad general, sino en fiabilidad medida sobre un conjunto de validacion privado y honesto (split por hoja, no por imagen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con encoder compartido sobre cinco parches y cabeza de comparacion con contexto de fila (GroupNorm) |
| Parametros totales | 165 634 por semilla; 496 902 en el ensemble de tres semillas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 5 parches de 28x28) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; se distribuye en ONNX float32) |
| Idiomas soportados | no disponible (la tarea no es linguistica; opera sobre hojas de examen en turco) |
| Licencia | proprietary-evaluation-only (license: other) |
| Formato de pesos | ONNX (opset 17); el autor menciona entrenamiento en PyTorch |
| Entrada | tensor `(n, 5, 2, 28, 28)` float32, nombre `rows` |
| Salida | tensor `(n, 6)` logits, nombre `logits` (A, B, C, D, E, blanco) |
| Normalizacion | GroupNorm, EMA de pesos 0.999 |
| Libreria | onnxruntime (verificado onnxruntime-node frente a torch, diferencia maxima de logit 2.3e-5) |

## Arquitectura y entrenamiento

La arquitectura parte de la premisa de que las cinco opciones de una fila son intercambiables: nada hace que la opcion C sea visualmente distinta de la A salvo lo que el estudiante haya hecho sobre ella. Por eso se aplica un unico encoder de pesos compartidos a cada uno de los cinco parches, se calcula el contexto como la media de los cinco embeddings y se puntua cada opcion con una cabeza que recibe `[e_i, e_i - context]`. El termino `e_i - context` es la clave: elimina la iluminacion comun de la fila (un reflejo afecta a toda la fila y se cancela) y deja la marca de lapiz, que no se cancela. Una cabeza separada sobre el contexto produce la puntuacion de "fila en blanco", y el softmax final opera sobre seis clases.

Cada parche lleva dos canales: el nivel bruto de brillo y el nivel normalizado respecto a la fila, de modo que el modelo conserva informacion absoluta (una hoja fotografiada bajo lampara es una imagen distinta) sin perder la relativa. El entrenamiento uso GroupNorm con EMA de pesos 0.999; el autor documenta que BatchNorm provocaba oscilaciones de precision en validacion entre el 99 % y el 27 % en epochs consecutivos con perdida de entrenamiento plana en 0.11, y que bajar el learning rate 4x no lo corrigio. El split de evaluacion es por hoja completa (no por imagen), para evitar que el modelo memorice la letra de un estudiante. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO (no aplica a esta tarea).

## Capacidades

- Clasificacion de filas de respuesta en hojas de examen tipo test: devuelve A, B, C, D, E o blanco para una fila de cinco burbujas.
- Tolerancia a iluminacion adversa: maneja reflejos especulares del lapiz bajo luz directa gracias a la normalizacion por contexto de fila.
- Umbral de confianza: el autor reporta que las filas con confianza inferior a 0.8 se derivan al estudiante para confirmacion, en lugar de calificarse silenciosamente.
- Ejecucion en ONNX runtime (opset 17), con paridad verificada frente a PyTorch (diferencia maxima de logit 2.3e-5).
- Ensemble de tres semillas para la version distribuida.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues: es un clasificador de imagen de dominio muy acotado.

## Casos de uso

- Correccion automatica de examenes tipo test en centros educativos: el modelo lee cada fila de la hoja fotografiada por el alumno y devuelve la opcion marcada, integrandose en un pipeline donde la geometria ya ha localizado filas y columnas.
- Aplicaciones moviles de autoevaluacion para estudiantes: el alumno fotografia su hoja con el movil y la app corrige al instante; el modelo es lo bastante pequeno (496 902 parametros en ONNX) para ejecutarse en el dispositivo sin enviar la imagen a un servidor.
- Digitalizacion de hojas de respuesta en procesos de alto volumen: el modelo reduce errores de lectura frente a un clasificador por burbuja (de 38 letras erroneas a 1 en el lote 4K TYT segun el autor), lo que baja el coste de revision manual.
- Deteccion de filas en blanco: la cabeza especifica de "blanco" permite distinguir una fila sin marcar de una marca debil, util para avisar al alumno antes de entregar.
- Flujo de confirmacion asistida: las filas con confianza por debajo de 0.8 se presentan al estudiante para que confirme con un toque, reduciendo el riesgo de calificacion erronea en produccion.
- Verificacion de calidad en pipelines OMR existentes: el modelo puede sustituir a un clasificador por burbuja con umbral de oscuridad fijo, que el autor documenta como erroneo por plantear una pregunta absoluta sobre un fenomeno relativo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente). El conjunto de evaluacion es privado: 50 hojas retenidas, 19 729 filas.

| Metrica | Valor |
|---|---|
| Precision en filas comprometidas (confianza > 0.8) | 0.99995 |
| Precision en todas las filas | 0.99899 |

Comparativa antes/despues reportada por el autor (modelo anterior frente al nuevo, sobre las mismas filas retenidas):

| Lote | Letras erroneas | Filas no detectadas | Enviadas a revision |
|---|---|---|---|
| 4K TYT | 38 → 1 | 2 → 0 | 183 → 18 |
| Mikroorjinal | 0 → 0 | 6 → 0 | 16 → 31 |
| Paraf | 0 → 0 | 2 → 0 | 13 → 12 |
| Formulario de referencia antiguo | 0 → 0 | 0 → 0 | 27 → 271 |

El autor reporta ademas que, de extremo a extremo sobre 147 fotografias retenidas, los errores bajan de 59 a 21 y las fotografias perfectas suben de 106 a 123, sin que ningun lote empeore. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float32 para el ensemble de tres semillas (496 902 parametros); no requiere GPU dedicada.
- GPU recomendadas: cualquiera; el modelo esta pensado para CPU, navegador o dispositivo movil via onnxruntime.
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo con onnxruntime (incluido onnxruntime-node y entornos web).
- Opciones de despliegue: onnxruntime (Python, Node, web), con paridad verificada frente a PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen de este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por fila en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de modelos comparables publicos en la informacion proporcionada. La alternativa natural es un clasificador por burbuja con umbral de oscuridad fijo, que el propio autor documenta como inferior (38 letras erroneas frente a 1 en el lote 4K TYT). No se conocen otros modelos OMR especificos para hojas turcas con datos publicos de comparacion.

| Modelo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omr-ai-row-reader (este) | 165 634 / 496 902 (ensemble) | no aplica | 0.99899 en todas las filas | proprietary-evaluation-only | Hugging Face |
| Clasificador por burbuja con umbral fijo | no disponible | no aplica | 38 errores en 4K TYT segun el autor | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `proprietary-evaluation-only`: restringe el uso a evaluacion; no se permite uso comercial sin autorizacion expresa del autor.
- Dominio muy acotado: solo lee filas de cinco opciones en hojas de examen turcas (LGS / TYT / AYT); no localiza hojas, columnas ni filas, ni procesa otros formatos.
- Depende de un pipeline geometrico externo: el autor documenta que los errores residuales en el formulario de referencia antiguo son fallos de geometria, no del modelo.
- El conjunto de evaluacion es privado y los resultados no estan verificados de forma independiente; no se puede reproducir la comparacion antes/despues sin acceso a los datos.
- Umbral de confianza fijado en 0.8: las filas por debajo se derivan a revision, lo que en el formulario de referencia antiguo envia 271 filas a confirmacion (aunque 262 de ellas son correctas).
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma en el sentido habitual, porque la tarea no es generativa ni linguistica.
- El repositorio tiene 0.0 GB y 0 descargas en el momento de la consulta; la disponibilidad de artefactos y el mantenimiento futuro no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malansi/omr-ai-row-reader
- Repositorio de evaluacion (referenciado en la model card): `eval/holdout-sheets.json`
- Figuras de evaluacion (referenciadas en la model card): `figures/held-out-comparison.png`, `figures/confusion-matrix.png`
- Licencia: `LICENSE` en el repositorio del modelo
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
