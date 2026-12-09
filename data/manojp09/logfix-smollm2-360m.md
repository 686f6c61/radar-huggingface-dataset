# ManojP09/logfix-smollm2-360m

## Resumen

LogFix SmolLM2 360M es un adaptador LoRA (PEFT) sobre el modelo base HuggingFaceTB/SmolLM2-360M-Instruct, desarrollado por ManojP09 dentro del proyecto LogFix Studio. Su proposito concreto es explicar errores de Python y escenarios de depuracion: recibe un mensaje de error, un traceback o codigo acompanado de un error y responde en cuatro secciones fijas (ERROR TYPE, CAUSE, FIX, PREVENTION). No es un modelo de proposito general, sino un ajuste especializado de tarea unica sobre una base pequena.

La relevancia de esta ficha es acotada: se trata de un experimento de fine-tuning de un autor individual, con 26 descargas y ningun "like" en el momento de la consulta, y con un dataset de entrenamiento enteramente sintetico generado por el propio autor. La version publicada corresponde al candidato de release V4, seleccionado por el usuario entre varias iteraciones (V1 a V4), cada una entrenada de forma independiente desde los pesos base. El repositorio contiene unicamente el adaptador LoRA, no los pesos completos.

Tecnicamente, el modelo hereda la arquitectura y el contexto del base SmolLM2-360M-Instruct (aproximadamente 360 millones de parametros), y el adaptador se entreno con rango LoRA 16, alpha 32, dropout 0.05 y longitud maxima de secuencia de 512 tokens durante 3 epocas. Su utilidad practica esta en dar una primera explicacion educativa de un error, siempre verificada por una persona antes de aplicar cualquier correccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base SmolLM2-360M-Instruct); adaptador LoRA sobre ella |
| Parametros totales | Aproximadamente 360M (modelo base); el adaptador LoRA es adicional y de menor tamano |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max_seq_length de 512 |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene el adaptador LoRA en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con PEFT sobre los pesos originales de SmolLM2-360M-Instruct, que se cargan sin modificar. El adaptador se entreno desde los pesos base originales, no como continuacion de una version anterior. La configuracion de entrenamiento fue: 3 epocas, learning rate 0.0001, batch size 4, acumulacion de gradientes 2, rango LoRA 16, alpha 32, dropout 0.05, longitud maxima de secuencia 512 y semilla 42.

El dataset es LogFix V4 (`logfix-v4`), de tipo "failure-driven": 250 registros deduplicados del Dataset V2 mas ejemplos nuevos dificiles y ejemplos dirigidos a las debilidades medidas en la evaluacion congelada. En total, 519 ejemplos de entrenamiento; validacion y test son conjuntos congelados compartidos y no usados en entrenamiento. La distribucion por dificultad es medium 205, easy 104, hard 210, y las categorias mas frecuentes incluyen entornos virtuales (24), pip y empaquetado (23), ModuleNotFoundError (22), pandas (21), manejo de ficheros y rutas (20), async/await (19), clases y objetos (18), errores de iteracion (18), manejo de None (18), Flask (15), variables de entorno (14), NumPy (14), datetime (14), encoding (13) y requests/HTTP APIs (13). Los datos son sinteticos, escritos por autores que no vieron el conjunto congelado y validados por scripts (esquema, formato, longitud, duplicados, fuga de datos); no han sido revisados por humanos y no se publican con el modelo.

## Capacidades

- Explicacion de errores de Python en un formato fijo de cuatro secciones: ERROR TYPE, CAUSE, FIX y PREVENTION.
- Diagnostico a partir de un mensaje de error, un traceback o codigo acompanado del error.
- Cobertura de categorias de error concretas: entornos virtuales, pip y empaquetado, ModuleNotFoundError, pandas, manejo de ficheros y rutas, async/await, clases y objetos, errores de iteracion, manejo de None, Flask, variables de entorno, NumPy, datetime, encoding y requests/HTTP APIs.
- Generacion de texto conversacional (pipeline text-generation) en el ecosistema transformers/PEFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues, de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Explicacion educativa de errores en el aprendizaje de Python: un estudiante pega un traceback y recibe un desglose en cuatro secciones que le ayuda a entender el tipo de error, la causa y una posible correccion, con una seccion de prevencion para evitar repetirlo.
- Primera linea de triaje en un asistente local de desarrollo: integrado en un editor o CLI, el modelo ofrece una explicacion inmediata del error antes de que el desarrollador consulte documentacion o foros, gracias a que el adaptador es pequeno y puede ejecutarse en CPU (tiempos medios de generacion de 7,25 s en el conjunto de test congelado).
- Soporte en entornos docentes o talleres: al ser un modelo de 360M ejecutable localmente, permite desplegar un asistente de depuracion en aulas o portatiles sin infraestructura GPU dedicada.
- Generacion de borradores de documentacion de errores: a partir de errores recurrentes en un proyecto, el modelo puede producir explicaciones estructuradas que un humano revisa y publica en una base de conocimiento interna.
- Asistencia en la revision de codigo con errores de empaquetado y entorno: cubre categorias como pip, entornos virtuales, ModuleNotFoundError y variables de entorno, utiles para guias de incorporacion de nuevos desarrolladores.
- Filtrado y clasificacion previa de errores: la seccion ERROR TYPE con etiquetas aceptadas permite usar el modelo para categorizar errores en un pipeline de soporte, siempre con validacion posterior.

## Benchmarks y rendimiento

Los datos de evaluacion provienen de la model card. Se usan dos benchmarks separados, nunca promediados, con prompts identicos y decodificacion greedy (temperatura 0, 256 tokens nuevos). Las comprobaciones son deterministas (presencia de las cuatro secciones, coincidencia de ERROR TYPE con una etiqueta aceptada y menciones de conceptos de correccion requeridos); miden formato y menciones, no la correccion real de la solucion.

| Metrica | Frozen test (20 ejemplos) | Challenge set (50 ejemplos) |
|---|---|---|
| Cumplimiento de formato (cuatro secciones) | 95,0% | 100,0% |
| Precision del tipo de error | 80,0% | 88,0% |
| Cobertura de conceptos de correccion requeridos | 27,5% | 28,0% |
| Completitud de campos (de 4) | 3,80 | 4,00 |
| Perdida de test (respuestas de referencia) | 1,9937 | 2,1137 |
| Tiempo de generacion medio / mediana (CPU) | 7,25 s / 6,73 s | 14,13 s / 12,79 s |

Regresiones conocidas frente a la version experimental anterior (V3) en el test congelado: tiempo de generacion de 6,54 s a 7,25 s; cobertura de conceptos de correccion en la categoria IndexError de 100% a 0% (1 caso); en OSError de 50% a 0% (1 caso); en StopIteration de 50% a 0% (1 caso).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del base (aproximadamente 360M parametros) el modelo completo en precision de 16 bits ocupa del orden de 0,7 GB, y en cuantizaciones de 8 o 4 bits menos de 0,5 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo se evaluo en CPU, lo que sugiere que no requiere GPU.
- Cabe en GPU de consumo: si, dado el tamano del base; no se especifican modelos concretos.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base, segun el ejemplo de la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU, media de 7,25 s y mediana de 6,73 s por generacion en el test congelado (20 ejemplos) y 14,13 s / 12,79 s en el challenge set (50 ejemplos), con decodificacion greedy y 256 tokens nuevos.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo se apoya en SmolLM2-360M-Instruct, un modelo de proposito general de aproximadamente 360M parametros; este adaptador anade una especializacion en explicacion de errores de Python a costa de renunciar a la generalidad. No se dispone de comparaciones de rendimiento con otros adaptadores o modelos de depuracion.

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| LogFix SmolLM2 360M | ~360M (base) + adaptador LoRA | no disponible | Explicacion de errores de Python | no disponible |
| SmolLM2-360M-Instruct | ~360M | no disponible | Proposito general | no disponible |
| Alternativas de depuracion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se construye sobre una base de aproximadamente 360M parametros, lo que limita su capacidad en tareas complejas.
- Puede fallar en depuraciones complejas: tracebacks largos o con multiples causas, internals de frameworks y comportamientos especificos de version.
- Las correcciones generadas deben verificarse; el modelo no sustituye las pruebas ni la revision de codigo.
- Los datos de entrenamiento son sinteticos y los benchmarks son pequenos (20 y 50 ejemplos), por lo que las metricas tienen alta varianza.
- Las metricas de evaluacion miden formato y menciones de conceptos, no la correccion real de las soluciones propuestas.
- Se documentan regresiones frente a V3 en categorias concretas (IndexError, OSError, StopIteration) y en tiempo de generacion.
- Riesgo de alucinacion: no documentado explicitamente por el autor, pero inherente a un modelo de este tamano y a la generacion de explicaciones tecnicas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma y contexto: no disponibles; el entrenamiento uso secuencias de 512 tokens como maximo.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El repositorio contiene solo el adaptador LoRA; es necesario descargar el modelo base por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManojP09/logfix-smollm2-360m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
