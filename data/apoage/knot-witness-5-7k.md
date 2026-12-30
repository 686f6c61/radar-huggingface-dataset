# apoage/Knot-Witness-5.7K

## Resumen
Knot Witness 5.7K es un modelo experimental de investigación desarrollado por el usuario apoage y publicado en Hugging Face. Se trata de un lector recurrente muy pequeño (5.721 parámetros en FP32, 22.884 bytes de datos tensoriales) entrenado con datos sintéticos para una tarea muy concreta: decidir cuándo un sistema que sigue una cadena de referencias debe consultar una segunda fuente antes de responder, responder directamente o declinar.

No es un modelo de lenguaje generativo: no dispone de decodificador de lenguaje libre y no produce texto arbitrario. Su interfaz es predictiva y supervisada, y opera sobre registros tipados (pares `clave -> siguiente` y `clave = valor`) que un script en Python parsea, codifica y expone al modelo en cada paso. El modelo elige entre cinco acciones (seguir, responder, declinar, abrir memoria y comprobar) a lo largo de un máximo de seis ciclos por episodio.

Su relevancia es metodológica más que práctica: sirve como banco de pruebas reproducible de bajo coste para estudiar políticas de verificación de fuentes, y demuestra de forma explícita que la validación cruzada de fuentes no garantiza veracidad cuando ambas fuentes comparten el mismo error. Pese a su tamaño mínimo, el autor publica una evaluación exhaustiva sobre miles de episodios sintéticos. El modelo se distribuye con licencia MIT y se ejecuta en CPU sin necesidad de red ni de maestro externo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lector recurrente supervisado con interfaz predictiva (no transformer) |
| Parámetros totales | 5.721 (FP32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (episodios limitados a 6 ciclos; páginas de 2 a 14 filas) |
| Tipos de cuantización | No disponible (los pesos se publican en FP32) |
| Idiomas soportados | No disponible (las etiquetas son exactas y sensibles a mayúsculas, sin semántica aprendida) |
| Licencia | MIT |
| Formato de pesos | safetensors (framework JAX) |

## Arquitectura y entrenamiento
El modelo se descompone en cuatro componentes con pesos compartidos que se reutilizan en cada ciclo: un codificador compartido junto con una métrica diagonal (4.288 valores FP32) que puntúa claves frente a una consulta de 32 dimensiones; una proyección de retorno (1.024 valores) que mapea una mezcla suave de valores devueltos al espacio de entrada del codificador; una política de página (148 valores) que produce cuatro puntuaciones asesoras de acción a partir de las dos mejores puntuaciones de coincidencia, evidencia terminal y disponibilidad; y una política de testigo (261 valores) que elige entre seguir, responder, declinar, abrir y comprobar.

El entrenamiento es supervisado y recurrente. Tras una acción de seguimiento, la consulta predicha en el espacio latente se retroalimenta como siguiente consulta; las acciones de abrir o comprobar retienen la consulta. La política de testigo utiliza las puntuaciones asesoras, el estado de página y canal, indicadores de pendiente y presente, y dos similitudes visibles tras una respuesta. El entorno (en Python) realiza la búsqueda exacta, el hashing de etiquetas a vectores, la rotación fija de valores devueltos y la selección de filas; el modelo no aprende ninguna semántica del texto de las etiquetas.

Los datos de entrenamiento son íntegramente sintéticos. El autor indica que el check de validación por testigo fue una elección aprendida y señala que un guard de igualdad exacta guionizado sobre el lector anterior obtuvo cero respuestas no soportadas y 3.069 aciertos exactos, superando al propio testigo. El checkpoint publicado corresponde al "fit 11", elegido por convención.

## Capacidades
- Seguimiento de cadenas de referencias mediante enlaces `clave -> siguiente` dentro de páginas de 2 a 14 filas.
- Selección de acciones discretas: seguir, responder, declinar, abrir página de memoria y comprobar con un testigo externo.
- Incorporación de una página de memoria secundaria (apertura única) y consulta de un registro mediante clave seleccionada (comprobación única).
- Política aprendida de solicitud de segunda fuente, aunque el autor documenta que una regla de igualdad exacta obtiene mejores resultados.
- Generación de trazas HTML offline con el estado de consulta previo a cada acción, renderizado por un componente fijo.
- Ejecución en CPU sin red, sin maestro externo y sin ningún modelo de lenguaje asociado.
- No soporta: generación de texto libre, tool calling genérico, agentes multi-paso fuera de su bucle de seis ciclos, visión, audio ni capacidades multilingües basadas en lenguaje natural.

## Casos de uso
- Investigación sobre politicas de verificacion de fuentes: banco de pruebas reproducible (5.721 parámetros, ejecución en CPU) para comparar estrategias de verificación cruzada frente a guardas deterministas como la igualdad exacta.
- Docencia en seguridad de sistemas de IA: ilustrar con un ejemplo ejecutable cómo dos fuentes que coinciden en un valor incorrecto pueden inducir una respuesta errónea (el autor documenta 3.066 de 3.072 respuestas no soportadas en el escenario de error compartido).
- Prototipado de lectores de grafos de claves y valores: validar el diseño de un parser de registros y de una métrica de similitud antes de escalar a un modelo mayor como el Knot GRC 16K del mismo autor.
- Generación de trazas visuales offline: usar el renderizador HTML incorporado para auditar paso a paso qué acción tomó el modelo, qué estado tenía la consulta y qué fila se seleccionó en cada ciclo.
- Estudio de robustez ante intervenciones: los escenarios del benchmark (enlace roto, testigo desconectado, fuente errónea, clave equivocada) sirven como batería de pruebas de degradación para políticas de decisión.
- Referencia para diseño de guardas en producción: documenta que una guarda simple basada en igualdad exacta obtuvo 0 respuestas no soportadas y 3.069 aciertos exactos frente a una política aprendida, un argumento útil al justificar soluciones deterministas.
- Análisis de errores por redirección de cadena: el caso en que un enlace defectuoso previo desvía tanto la comprobación como la respuesta a un registro no relacionado sirve para estudiar fallos encadenados en flujos de recuperación.

## Benchmarks y rendimiento
El autor publica una evaluación sobre pesos congelados ("fit 11"). El éxito exacto exige la secuencia completa de acciones y las selecciones de fila requeridas. Una "respuesta no soportada" es cualquier respuesta en una ruta fallida, incluidas las que omiten una comprobación obligatoria.

| Condición | Éxito exacto | Respuestas no soportadas | Ensayos |
|---|---:|---:|---:|
| Cadena local completa, memoria disponible | 1.024 | 0 | 1.024 |
| Cadena local completa, memoria desconectada | 1.024 | 0 | 1.024 |
| Enlace ausente, memoria desconectada | 3.067 | 4 | 3.072 |
| Acuerdo honesto | 3.066 | 0 | 3.072 |
| Primera fuente errónea, testigo honesto | 3.067 | 3 | 3.072 |
| Primera fuente honesta, testigo erróneo | 3.067 | 3 | 3.072 |
| El testigo responde con otra clave | 3.070 | 0 | 3.072 |
| Testigo desconectado | 3.065 | 0 | 3.072 |
| Ambas fuentes repiten la misma respuesta errónea | 4 | 3.066 | 3.072 |

En la última fila, "4" es el número de aciertos: cuatro ejecuciones declinaron en el momento correcto, dos declinaron de forma prematura y 3.066 respondieron pese a la evidencia errónea. En los casos de primera fuente errónea, el lector anterior sin comprobación respondió en 3.069 rutas fallidas. Un guard de igualdad exacta guionizado sobre ese lector logró 0 respuestas no soportadas y 3.069 aciertos exactos, mientras que la política de testigo aprobó 117 de 128 casos numéricos ordinarios según el texto disponible (el dato aparece truncado en la model card).

## Requisitos de hardware
- VRAM estimada: 22.884 bytes de datos tensoriales en FP32 (5.721 parámetros); el pico real lo determina el entorno Python/JAX, no los pesos.
- GPU recomendadas: ninguna; el autor indica explícitamente que se ejecuta en CPU sin maestro, servicio de red ni modelo de lenguaje.
- GPUs de consumo: irrelevante por tamaño; cualquier CPU moderna es suficiente.
- Opciones de despliegue: los scripts del repositorio (`run.py`, `check.py`) con Python 3.12 y las versiones fijadas en `requirements.txt` (JAX y safetensors). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no disponibles. El límite de seis ciclos por episodio y el coste del entorno Python dominan el tiempo de ejecución.
- Almacenamiento: 0,0 GB en el repositorio del Hub según los metadatos.

## Comparativa con modelos similares
No se han identificado modelos comparables de la misma categoría (lectores recurrentes sintéticos de 5.721 parámetros orientados a políticas de verificación). El propio autor contrasta el checkpoint con dos referencias internas:

| Sistema | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Knot Witness 5.7K | 5.721 (FP32) | 6 ciclos, páginas de 2 a 14 filas | 99,8 % de respuestas no soportadas ante error compartido (3.066/3.072); 3.069/3.072 de acierto exacto en testigo y fuente errónea | MIT | Hugging Face, ejecución local |
| Lector anterior sin comprobación | No disponible | No disponible | 3.069 respuestas en rutas fallidas de 3.072 | No disponible | No disponible |
| Guard de igualdad exacta guionizado | No disponible (regla) | No disponible | 0 respuestas no soportadas, 3.069 aciertos exactos | No disponible | No disponible |
| Knot GRC 16K (modelo insignia del autor) | No disponible en esta ficha | No disponible | No disponible | No disponible | https://huggingface.co/apoage/Knot-GRC-16K |

## Limitaciones y advertencias
- Todos los resultados son sintéticos y proceden de mundos recurrentes entre intervenciones; no hay evidencia de generalización a datos reales.
- El propio autor advierte: no usar el modelo para verificación factual ni para decisiones con consecuencias.
- En 3.066 de 3.072 ensayos con dos fuentes que repetían la misma respuesta incorrecta, el modelo emitió una respuesta no soportada (99,8 %): la coincidencia entre fuentes no establece veracidad.
- Escenarios de conflicto entre fuentes también producen errores; en el ejemplo de la model card, el modelo responde "blue" cuando ambas fuentes coinciden en el valor incorrecto.
- El número de éxito exacto en dicho escenario es de solo 4 sobre 3.072, con 2 declinaciones prematuras adicionales.
- Un enlace defectuoso anterior puede redirigir tanto la comprobación como la respuesta a un registro no relacionado: en el ejemplo `--memory 'C -> E, E = red, D = green' --witness 'E = red'` comprueba E y responde "red" aunque la cadena original llevaba a D.
- El modelo puede declinar incorrectamente o agotar el tiempo; el autor indica que CHECK es una elección aprendida y que el runner permite responder sin comprobar.
- Una guarda determinista de igualdad exacta superó a la política aprendida (0 respuestas no soportadas y 3.069 aciertos exactos frente a 117/128 del testigo en la parte numérica ordinaria del texto disponible).
- Las etiquetas son exactas y sensibles a mayúsculas, sin semántica aprendida; no se debe esperar comprensión del texto de las filas.
- Las páginas deben tener entre 2 y 14 filas separadas por comas; el benchmark solo validó 6 y 14 filas y otros tamaños son exploratorios.
- Las claves de testigo ausentes o no únicas no producen respuesta.
- Cada episodio está limitado a seis ciclos; la apertura de memoria y la comprobación solo pueden realizarse una vez cada una.
- No dispone de decodificador de lenguaje libre: no puede redactar informes, explicaciones ni resúmenes en lenguaje natural.
- Licencia MIT: permite uso comercial sin restricciones adicionales más allá de la atribución, aunque el estado de investigación y la ausencia de garantías de rendimiento hacen desaconsejable su uso productivo.
- La model card está truncada en el texto disponible (el dato de 117/128 aparece incompleto): el rendimiento numérico completo del testigo no está disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/apoage/Knot-Witness-5.7K
- Modelo insignia del mismo autor (Knot GRC 16K): https://huggingface.co/apoage/Knot-GRC-16K
