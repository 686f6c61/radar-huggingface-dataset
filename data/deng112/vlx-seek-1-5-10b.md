# deng112/VLX-Seek-1.5-10B

## Resumen

VLX-Seek-1.5-10B es un modelo de vision-lenguaje (VLM) de 10.000 millones de parametros desarrollado por deng112 en el marco de la familia VLX-Seek 1.5, orientado a percepcion visual fina y grounding visual en escenarios embodied: drones, robots, robots cuadrupedos, camaras de vigilancia y sistemas de inspeccion en el borde. A diferencia de los VLM que generan coordenadas de cajas delimitadoras como cadenas de texto, este modelo reformula la localizacion como recuperacion y referencia de regiones: las regiones candidatas se convierten en entidades direccionables (tokens de region) y el modelo responde seleccionando, comparando y refiriendose a ellas, lo que alinea el grounding con las capacidades de comparacion y razonamiento de un modelo de lenguaje.

El checkpoint tiene 10.016.903.016 parametros, un repositorio de 20,1 GB en formato safetensors y soporte para chino e ingles. Incorpora una torre de vision auxiliar reforzada, alineacion vision-lenguaje mejorada, generacion de propuestas OPN mas rapida y un mayor numero de capas de atencion lineal para reducir memoria y latencia. Se distribuye bajo licencia omai-1.0 (categoria "other") y esta pensado para investigacion y desarrollo en percepcion multimodal de grano fino, con rechazo explicito de objetivos ausentes mediante el formato de salida `None`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal con backbone transformer, torre de vision auxiliar y capas de atencion lineal; grounding basado en referencia de regiones (no disponible el detalle exacto de capas) |
| Parametros totales | 10.016.903.016 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | omai-1.0 (categoria "other") |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

VLX-Seek-1.5-10B combina un backbone VLM con una torre de vision auxiliar reforzada y un modulo de propuestas de regiones (OPN, proposal generation) que genera regiones candidatas sobre la imagen. Cada region candidata se transforma en un token de region direccionable, de modo que la tarea de grounding se resuelve como seleccion, comparacion y referencia sobre esas entidades en lugar de decodificar cadenas de coordenadas. El modelo emplea un mayor numero de capas de atencion lineal que versiones anteriores para mejorar la eficiencia de inferencia y reducir el consumo de memoria.

El entrenamiento incluye alineacion vision-lenguaje mejorada y entrenamiento con rechazo de negativos duros (hard-negative rejection) para reducir el grounding de objetos inexistentes, con un formato de salida explicito `None` cuando el objetivo no esta presente. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de objetos de vocabulario abierto (open-vocabulary object detection) y localizacion a nivel de region.
- Comprension de expresiones referenciales (Referring Expression Comprehension, REC).
- Grounding visual multiobjeto mediante seleccion y referencia de regiones candidatas.
- Conteo de objetos con evidencia a nivel de region.
- Percepcion en vista de dron con objetos pequenos y layouts densos.
- Razonamiento espacial orientado a robot y escenarios embodied.
- Rechazo explicito de objetivos ausentes mediante el formato de salida `None`, orientado a mitigar alucinaciones de objetos.
- Generacion de texto conversacional en chino e ingles (pipeline image-text-to-text).
- No se indica soporte de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Vigilancia con camaras: el modelo localiza personas, vehiculos u objetos concretos en fotogramas de camara y devuelve regiones ancladas en lugar de cajas generadas como texto, lo que facilita el seguimiento y la verificacion en sistemas de monitorizacion.
- Percepcion en drones: para escenas aereas con objetos pequenos y alta densidad, el modelo selecciona regiones candidatas y responde a consultas de localizacion, adecuado para inspeccion aerea e inventario visual.
- Robots y robots cuadrupedos: como modulo de percepcion en el borde o en una estacion base, el modelo identifica y localiza objetos para planificacion de manipulacion o navegacion, con rechazo explicito cuando el objetivo no esta presente.
- Sistemas de inspeccion industrial: deteccion de defectos o componentes concretos mediante consultas de vocabulario abierto, con evidencia regional para auditoria.
- Conteo de objetos con evidencia: el modelo cuenta instancias y aporta las regiones que respaldan el conteo, util en aforos, inventario o analisis de almacenes.
- Comprension de expresiones referenciales: integrar el modelo en interfaces que reciben una descripcion en lenguaje natural ("el coche rojo junto a la entrada") y deben localizar la instancia correcta en la imagen.
- Modulo de percepcion para agentes embodied: proporcionar anclas regionales estables a un agente de nivel superior que necesita referirse a objetos concretos a lo largo de una tarea multi-paso.

## Benchmarks y rendimiento

La model card incluye tablas de evaluacion en formato imagen (deteccion de objetos comunes, REC, conteo, escenarios de dron, razonamiento espacial embodied y alucinacion de objetos en HumanRef, VisDrone y RefDrone), pero los valores numericos no estan disponibles en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 10.016.903.016 parametros en safetensors (20,1 GB de repositorio), la inferencia en precision completa requiere del orden de 20 GB o mas de VRAM; en cuantizacion de 8 bits o 4 bits el requisito se reduce aproximadamente a la mitad o a un cuarto, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamano, encajan GPU de datacenter como A100 o H100 para precision completa y GPU consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) para precision reducida.
- Cabe en GPU consumer: probablemente en GPUs de 24 GB con cuantizacion, pero no confirmado por el autor.
- Opciones de despliegue: el modelo usa transformers y un pipeline de inferencia propio con generacion de regiones candidatas, construccion de tokens de region, formateo de prompt y post-procesado; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. La model card menciona comparaciones con otros VLM en las tablas de evaluacion, pero sin valores numericos accesibles.

| Modelo | Parametros | Contexto | Grounding por regiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLX-Seek-1.5-10B | 10.016.903.016 | No disponible | Si (region-reference) | omai-1.0 | Hugging Face (deng112/VLX-Seek-1.5-10B) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia de las regiones candidatas: si la recall de las propuestas es baja, el modelo puede fallar al localizar el objetivo aunque comprenda bien la consulta.
- Las salidas de referencia de regiones requieren el pipeline de post-procesado de VLX-Seek para mapear los tokens de region a coordenadas de imagen.
- Puede cometer errores bajo oclusion severa, desenfoque extremo, resolucion muy baja, artefactos de sensor inusuales o expresiones referenciales muy ambiguas.
- El entrenamiento con negativos duros reduce la alucinacion de objetos, pero no la elimina; en despliegues de alto impacto se recomienda validacion o supervision humana.
- Idiomas limitados a chino e ingles.
- Licencia omai-1.0 (categoria "other"): es necesario revisar el texto de la licencia para confirmar las condiciones de uso comercial.
- El modelo esta orientado a investigacion y desarrollo en percepcion multimodal; no se documentan garantias para produccion.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto ni cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/deng112/VLX-Seek-1.5-10B
- Model overview: https://om-ai.com/en/vlx/seek/
- Plataforma online: https://platform.om-ai.com/?utm_source=huggingface&utm_medium=model-card&utm_campaign=vlx-seek
- GitHub: https://github.com/om-ai-lab/VLX-Seek
- Blog VLX-Seek 1.5: https://om-ai-lab.github.io/2026_07_06_vlx_seek_1_5_en.html
- Blog VLX-Seek 1.6: https://om-ai-lab.github.io/2026_11_18_vlx_seek_1_6_en.html
