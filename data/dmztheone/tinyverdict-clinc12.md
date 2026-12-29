# dmztheone/TinyVerdict-CLINC12

## Resumen

TinyVerdict CLINC12 es una coleccion de cuatro clasificadores de intenciones en ingles, entrenados desde cero por el autor dmztheone, que siguen un enfoque de aprendizaje contrastivo en lugar de la generacion de texto. El paquete se distribuye con un runtime propio en Rust compilado a WebAssembly (tiny_verdict.wasm) y checkpoints en formatos propios (.tvsp, .clm, .json), lo que permite ejecutar la inferencia en CPU, sin dependencias de Transformers ni servicios externos.

El objetivo del proyecto es ofrecer una alternativa ultraligera a los LLM para tareas de clasificacion de intenciones con muy pocos ejemplos (few-shot), orientada a entornos con recursos limitados. Los cuatro modelos ocupan entre 17,7 KB y 111,3 KB en disco y se evaluan sobre el conjunto CLINC12 (12 intenciones de dominio) y sobre tareas de transferencia con 60 intenciones nuevas. Dos de los checkpoints son Transformers densos de 69.248 parametros con ventana de 64 palabras; los otros dos son clasificadores sparse y lexicos sin Transformer.

Su relevancia actual radica en que demuestra que un modelo de 17 KB con un scorer disperso puede igualar o superar a Transformers de 69K parametros en precision few-shot (531/600 frente a 236/600 con cinco ejemplos en la evaluacion de transferencia), con inferencia puramente en CPU via WebAssembly. El proyecto es reciente (creado y actualizado en diciembre de 2026) y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro checkpoints: Sparse CLM (scorer disperso sobre postings de features), Paired CLM y CLM (Transformer de un bloque, dos cabezas, ancho 32), Lexical (clasificador condicional con validacion cruzada) |
| Parametros totales | 69.248 en cada Transformer denso; Sparse CLM y Lexical no reportan numero de parametros (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 palabras en los dos Transformers densos; no disponible en Sparse CLM y Lexical |
| Tipos de cuantizacion | Almacenamiento row-wise int8 en checkpoints de los Transformers; calculo en float32. Sparse CLM y Lexical con formatos propios (.tvsp, .json) sin cuantizacion declarada |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Formatos propios TinyVerdict: .tvsp (Sparse CLM), .clm (Paired CLM y CLM), .json (Lexical); runtime en WebAssembly (tiny_verdict.wasm) |

## Arquitectura y entrenamiento

Sparse CLM aprende nueve coeficientes de similitud no negativos emparejando peticiones con prototipos de accion mediante InfoNCE bidireccional. El banco de features almacena conteos de soporte de palabras, bigramas y trigramas de caracteres, y el scorer compilado solo recorre los postings de las features presentes en la peticion, sin usar Transformer. Paired CLM es un Transformer de un bloque con dos cabezas y ancho 32, con proyecciones separadas de estado y accion; cada segundo paso de actualizacion usa una peticion distinta con la misma intencion que su accion positiva, mientras que el resto usa descripciones escritas. CLM comparte exactamente la misma arquitectura de 69.248 parametros que Paired CLM, pero usa descripciones fijas durante todo el entrenamiento.

Ambos Transformers densos tienen limite de 64 palabras y almacenamiento row-wise int8 en el checkpoint, con computacion en float32. Lexical emplea un clasificador condicional con validacion cruzada sobre nueve estadisticas de los perfiles de clase, y actua como control fuerte en regimen de pocos datos. En la evaluacion adicional con exclusiones opcionales, Sparse CLM aplica una puerta sobre evidencia absoluta antes de considerar exclusiones, mientras que los otros tres aplican una puerta sobre confianza calibrada. El conjunto de datos es pequeno, en ingles y procede de un unico dataset (CLINC12), con 60 intenciones nuevas en las tareas de transferencia.

## Capacidades

- Clasificacion de intenciones en una sola pasada sobre una peticion corta, produciendo una distribucion de probabilidades sobre las intenciones definidas.
- Aprendizaje few-shot con uno o cinco ejemplos de soporte por accion, sin actualizacion del checkpoint.
- Flujos configurables en JSON (presets) que convierten la salida en una categoria, un booleano o una puntuacion esperada.
- Evaluacion con bandera de revision (review) y motivos de exclusion, con opcion de umbral de confianza (min_confidence).
- Ejecucion offline en CPU mediante WebAssembly, con wrappers para Python (Wasmtime) y Node.js 20 o superior sin paquetes npm.
- Demo interactivo en el navegador con edicion de programas, y un estudio interactivo con comparaciones emparejadas y mediciones de tiempo.
- No genera texto; no dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.
- Multilingue: no disponible; solo ingles.

## Casos de uso

- Enrutado de peticiones en flujos de atencion al cliente: el modelo recibe un mensaje corto y devuelve una distribucion de intenciones que se mapea a un departamento (desk) mediante las politicas de preset; su tamano de 17 KB para Sparse CLM permite ejecutarlo en el propio navegador o en un edge worker sin red.
- Filtrado previo en pipelines de LLM: usar la clasificacion de intencion como primera puerta para descartar consultas no soportadas y decidir si vale la pena invocar un modelo generativo mayor, reduciendo coste y latencia.
- Clasificacion en dispositivos con CPU y sin GPU: el runtime WebAssembly, junto con los formatos propios y la ausencia de dependencia de Transformers, permite ejecutar inference en entornos embebidos o con poca memoria a latencias de milisegundos.
- Deteccion de consultas fuera de dominio: los presets de guard usan la bandera de revision y las exclusiones para identificar peticiones que no pertenecen a ninguna intencion soportada; en la evaluacion adicional, Sparse CLM acepta 31 de 240 peticiones no soportadas.
- Prototipado rapido de tareas de clasificacion personalizada: con preset("custom") y la edicion de ejemplos en presets.json, un equipo puede definir nuevas categorias con una o cinco muestras por accion sin reentrenar el checkpoint.
- Servicio de inferencia en un contenedor Python: con la dependencia wasmtime==51.0.0, la clase TinyVerdict mantiene el modelo en memoria y reutiliza el programa compilado entre llamadas, adecuado para servicios de baja latencia en CPU.
- Comparacion y control de calidad de clasificadores en entornos docentes o de investigacion: el estudio interactivo y el conjunto CLINC12 permiten reproducir las metricas de precision conocida y transferencia con exactamente los mismos datos.

## Benchmarks y rendimiento

Evaluacion sobre 120 peticiones conocidas y 600 peticiones de transferencia (diez tareas de seis vias sobre 60 intenciones nuevas), con uno y cinco ejemplos de soporte por accion:

| Checkpoint | Bytes | Peticiones conocidas | Un ejemplo (600) | Cinco ejemplos (600) |
|---|---:|---:|---:|---:|
| Sparse CLM (clinc12.tvsp) | 17.758 | 109/120 | 395/600 | 531/600 |
| Paired CLM (clinc12-pairs.clm) | 93.460 | 100/120 | 185/600 | 236/600 |
| CLM (clinc12.clm) | 93.459 | 96/120 | 182/600 | 213/600 |
| Lexical (clinc12.json) | 111.288 | 108/120 | 376/600 | 519/600 |

Evaluacion adicional con exclusiones opcionales (peticiones soportadas: 120; no soportadas: 240):

| Checkpoint | Aceptadas soportadas | Errores entre aceptadas | Aceptadas no soportadas |
|---|---:|---:|---:|
| Sparse CLM | 104/120 | 7 | 31/240 |
| Lexical | 90/120 | 1 | 29/240 |

Control adicional: un Transformer con cero epocas de entrenamiento y salidas calibradas puntuo 23/120 en mensajes conocidos y 320/600 en la tarea de cinco ejemplos. Los dos Transformers entrenados mejoran sobre el control en intenciones conocidas y quedan por detras en acciones nuevas. La precision conocida cuenta la opcion principal aunque el modelo recomiende revision. No se han publicado resultados de benchmarks en la informacion disponible mas alla de los datos de esta evaluacion interna.

## Requisitos de hardware

- VRAM estimada para inference: no aplica; ejecucion en CPU con el runtime WebAssembly. El checkpoint mas grande ocupa 111.288 bytes (Lexical) y el mas pequeno 17.758 bytes (Sparse CLM).
- GPU recomendadas: ninguna; no se requiere GPU.
- Compatibilidad con consumer GPU: no aplica.
- Opciones de despliegue: runtime TinyVerdict WebAssembly via Python con Wasmtime 51.0.0, Node.js 20 o superior sin paquetes npm, y demo en navegador. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el estudio interactivo incluye mediciones de tiempo, pero no se reportan cifras en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos publicados comparables en los datos proporcionados. La comparacion interna entre los cuatro checkpoints del propio proyecto es la siguiente:

| Modelo | Parametros | Contexto | Transferencia five-shot | Licencia | Formato |
|---|---|---|---|---|---|
| Sparse CLM | No disponible | No disponible | 531/600 | No disponible | .tvsp |
| Paired CLM | 69.248 | 64 palabras | 236/600 | No disponible | .clm |
| CLM | 69.248 | 64 palabras | 213/600 | No disponible | .clm |
| Lexical | No disponible | No disponible | 519/600 | No disponible | .json |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; el entrenamiento se basa en un unico dataset en ingles (CLINC12), lo que implica posible sesgo de dominio.
- Riesgo de alucinacion: el modelo no genera texto, por lo que no hay alucinacion generativa; sin embargo, la bandera de revision es solo una sugerencia y una puntuacion alta entre alternativas listadas no garantiza que la peticion pertenezca a una categoria soportada.
- Limitaciones de contexto e idioma: solo ingles; los Transformers densos limitan a 64 palabras. El conjunto de datos es pequeno y ejemplos del mismo dominio pueden parecerse entre si.
- Errores: Sparse CLM acepto 104 peticiones soportadas con 7 errores, frente a Lexical con 90 aceptadas y 1 error; si un error tiene coste alto, conviene comparar ambos conjuntos de errores.
- Restricciones de licencia: no disponible; debe verificarse antes de cualquier uso comercial.
- Caveats para produccion: los formatos de pesos son propios y requieren el runtime TinyVerdict; el control con cero epocas supera a los Transformers entrenados en transferencia, lo que indica que la generalizacion few-shot de los modelos densos es limitada. Los mapeos de politica (desk, confirmacion, revision) son manuales y separados de la intencion aprendida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dmztheone/TinyVerdict-CLINC12
- Demo interactivo: https://huggingface.co/spaces/dmztheone/TinyVerdict
- Estudio interactivo: https://dmztheone-tinyverdict.static.hf.space/study.html
- Guia de CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Wasmtime (Python): https://github.com/bytecodealliance/wasmtime-py
- articulo arXiv 2209.11055
- articulo arXiv 1703.05175
- articulo arXiv 2505.01452
- articulo arXiv 2010.03759
