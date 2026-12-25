# ambitionmagician/qwen3vl-235b-primer

## Resumen

Qwen3-VL-235B Primer es una derivacion cuantizada en GGUF del modelo multimodal Qwen3-VL-235B-A22B-Instruct de Alibaba Cloud, publicada por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) dentro del programa "Shrinking Giants". El objetivo es reducir la huella de un modelo vision-lenguaje de 235.000 millones de parametros (unos 471 GB en su formato original) hasta 96,4 GB para el modelo de lenguaje, mas un proyector de vision separado de 710 MB, de forma que pueda ejecutarse en una unica estacion de trabajo con 256 GB de RAM.

El modelo base es un transformer multimodal de tipo MoE (Mezcla de Expertos) con 235.000 millones de parametros totales y 22.000 millones activos por token, entrenado para tareas de imagen-a-texto. La releventancia de esta version radica en que permite ejecutar un modelo de frontera de vision y lenguaje en hardware de gama alta pero asequible, sin GPU de centro de datos, mediante llama.cpp y su interfaz multimodal (llama-mtmd-cli).

La cuantizacion emplea un esquema de precision mixta dinamica calibrado por importancia (imatrix), con los tensores del router mantenidos en F16. El autor compara esta build con una Q6_K estandar de 193 GB y no reporta perdidas de calidad medibles en un conjunto propio de cinco pruebas, aunque no se ha evaluado con benchmarks academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje de tipo MoE (segun modelo base Qwen3-VL-235B-A22B-Instruct; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 235.093.634.560 |
| Parametros activos | 22.000 millones (A22B, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con esquema de precision mixta dinamica calibrado por importancia (imatrix), tensores del router en F16; proyector de vision en Q6_K |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo principal de 96.439.917.824 B y proyector de vision de 709.896.256 B) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Qwen3-VL-235B-A22B-Instruct de Alibaba Cloud, un transformer multimodal de tipo Mezcla de Expertos con 235.000 millones de parametros totales y 22.000 millones activos por token, orientado a tareas de texto y vision (pipeline image-text-to-text). La model card de esta derivacion no detalla el numero de capas, el mecanismo de atencion ni la composicion del conjunto de entrenamiento del modelo base.

Esta version concreta no es un modelo entrenado desde cero: es una conversion a GGUF y una recuantizacion del modelo base. El autor aplica un esquema de precision mixta dinamica calibrado por importancia (imatrix) y mantiene los tensores del router en F16 para preservar la fidelidad de la seleccion de expertos. El modelo de lenguaje se distribuye en un unico archivo de 96,4 GB y el proyector de vision en un archivo separado de 710 MB para su uso con la CLI multimodal de llama.cpp. No se indica que se haya aplicado RLHF ni DPO en esta derivacion; cualquier ajuste de ese tipo provendria del modelo base, del que no se aportan detalles.

## Capacidades

- Generacion de texto y razonamiento: el autor verifica respuestas correctas en problemas de matematicas verbales y silogismos logicos.
- Generacion de codigo: produce codigo funcional, verificado con la generacion de la funcion `fib`.
- Capacidades de vision: describe imagenes, incluida la lectura de texto manuscrito presente en la imagen, mediante el proyector de vision emparejado con llama-mtmd-cli.
- Resumen de texto: capaz de preservar hechos relevantes en resumenes de una frase.
- Interaccion conversacional (tag conversational) y entrada imagen-texto.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la unica etiqueta de idioma es ingles.
- Modo de razonamiento explicito, audio u otras modalidades: no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en local: el proyector de vision permite pasar imagenes al modelo via llama-mtmd-cli para descripcion de fotos, lectura de texto manuscrito o impreso y analisis visual, sin enviar datos a servicios en la nube.
- Investigacion academica con modelos de gran tamano en hardware propio: un investigador con una estacion de trabajo de 256 GB de RAM puede experimentar con un modelo de 235.000 millones de parametros totales sin acceso a un cluster de GPU.
- Prototipado de pipelines multimodal en llama.cpp: la disponibilidad conjunta de GGUF y proyector de vision permite validar flujos imagen-a-texto con la CLI oficial antes de pasar a despliegues mayores.
- Generacion y revision de codigo en entornos aislados: la capacidad verificada de generar codigo funcional permite usar el modelo en organizaciones que exigen inferencia offline.
- Resolucion de problemas logicos y matematicos verbales: util para asistencia en tareas de razonamiento paso a paso, con la advertencia de que solo se registro una prueba por categoria en la model card.
- Educacion y formacion: servir como demostracion practica de cuantizacion con imatrix y ejecucion de MoE de gran escala en hardware de consumo profesional.
- Comparacion de tecnicas de cuantizacion: el autor documenta un A/B frente a una build Q6_K, lo que lo convierte en material de referencia para evaluar precision mixta frente a cuantizacion uniforme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente una prueba A/B propia de cinco prompts, ejecutada el 7 de diciembre de 2026 en un HP Z440 con Xeon E5-1650 v3, 256 GB de RAM y llama-mtmd-cli con el mismo proyector de vision:

| Prueba | Primer (96,4 GB) | Q6_K (193,0 GB) |
|---|---|---|
| Problema matematico verbal | Correcto (100 km/h) | Correcto (100 km/h) |
| Silogismo logico | Correcto | Correcto |
| Generacion de codigo (`fib`) | Correcto | Correcto; codigo identico |
| Resumen en una frase | Todos los hechos preservados | Todos los hechos preservados |
| Vision (descripcion de foto, incluido texto manuscrito) | Correcto | Correcto |

Resultado: 5/5 frente a 5/5. El autor concluye que no hay perdida de calidad medible en este conjunto de sondas, aunque el tamano de la prueba no permite extrapolar a benchmarks generales.

## Requisitos de hardware

- VRAM/RAM: la model card exige una estacion de trabajo con RAM suficiente para el archivo de 96,4 GB, mas el proyector de 710 MB y el overhead de llama.cpp; no se indica una cifra exacta de VRAM. El repo completo ocupa 97,1 GB.
- GPU recomendadas: no disponibles. El autor no menciona GPU; la ejecucion documentada es en CPU sobre un Xeon E5-1650 v3 con 256 GB de RAM.
- Encaje en GPU de consumo: no disponible. Dado el tamano de 96,4 GB, no cabe en GPUs de consumo (24 GB o menos) en una sola unidad; no hay datos sobre configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp mediante llama-mtmd-cli, con el emparejamiento de archivo principal y proyector de vision `mmproj_qwen3vl_235b_q6k`. Otros motores no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/tamano | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-VL-235B-A22B-Instruct (original) | 235B totales / 22B activos | Pesos originales; en el repo de esta derivacion se cifra en ~471 GB | Apache-2.0 | Modelo base oficial de Alibaba Cloud |
| Build Q6_K de referencia (citada en la model card) | 235B totales / 22B activos | GGUF Q6_K, 193,0 GB | Apache-2.0 (derivada) | Misma calidad 5/5 en la prueba A/B del autor; casi el doble de tamano |
| Qwen3-VL-235B Primer (este modelo) | 235B totales / 22B activos | GGUF, 96,4 GB + 710 MB de proyector | Apache-2.0 | Menor huella de las tres; sin benchmarks academicos |

No se dispone de datos de modelos comparables de otros fabricantes de 235B multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: el propio autor advierte de que el modelo puede ser fluido y equivocado, y recomienda verificar todo dato critico contra fuentes primarias.
- Sesgos: no hay informacion sobre sesgos conocidos del modelo base ni de la derivacion.
- Idiomas: la unica etiqueta de idioma es ingles; el rendimiento en castellano no esta documentado.
- Contexto: no disponible la longitud maxima de contexto.
- Evaluacion insuficiente: las 5 pruebas de la model card son una sonda anecdotal con una sola ejecucion por categoria, sin reproducibilidad estadistica; no sustituyen a benchmarks publicos.
- Requisitos de memoria: precisa 256 GB de RAM en la configuracion del autor; no funcionara en equipos convencionales.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base tambien debe cumplirse sus terminos; no se aporta texto de excepciones.
- Herramientas: es un derivado de investigacion y educacion local; los usos de produccion no estan validados por el autor.
- Compatibilidad: el proyector de vision es un archivo separado y debe emparejarse correctamente con la build de llama.cpp; las claves y hashes SHA-256 de los archivos estan en la model card.
- Rendimiento desconocido: no hay datos de latencia ni throughput en hardware GPU.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/qwen3vl-235b-primer
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-VL-235B-A22B-Instruct
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
