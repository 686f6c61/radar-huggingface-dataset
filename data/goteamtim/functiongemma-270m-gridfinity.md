# goteamtim/functiongemma-270m-gridfinity

## Resumen

FunctionGemma 270M Gridfinity es un ajuste fino completo del modelo base google/functiongemma-270m-it, desarrollado por el usuario goteamtim, especializado en una unica tarea: convertir peticiones en ingles sobre cajas de almacenamiento Gridfinity en llamadas a la herramienta `generate_gridfinity_bin`, y rechazar peticiones fuera de dominio, incompletas o fuera de rango. El modelo tiene 268 millones de parametros (268.098.176 segun los metadatos del Hub) y una arquitectura de tipo gemma3_text con pesos en safetensors.

Su relevancia radica en que demuestra que un modelo de 270M parametros ajustado por destilacion de un profesor de 12B puede igualar en una tarea de function calling concreta a llama3.1:8b, un modelo unas 30 veces mayor, con 87,5% de acierto en un benchmark congelado de 200 peticiones frente al 86,5% del 8B. La destilacion se realizo con gemma4:12b como profesor, generando 3.152 filas de entrenamiento (3.007 llamadas a herramienta y 145 rechazos) a partir de 3.179 peticiones.

El modelo esta orientado a un caso de uso muy acotado: generar parametros validos para el plugin gridfinity-rebuilt-openscad, con soporte de unidades en milimetros, alturas medias, divisiones, huecos para imanes o tornillos y pestanas de etiqueta, ademas de gestionar negaciones y numeros distractores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer decoder-only, segun tag de Hugging Face) |
| Parametros totales | 268.098.176 (268M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible explicitamente; el ejemplo de uso carga en bfloat16 y el benchmark usa Q4 en Ollama para los modelos comparados |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma (license: gemma) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, una variante de Gemma 3 de 270M parametros orientada a function calling, y se ajusta completamente (todos los pesos, 268M, en bf16) mediante destilacion de etiquetas generadas por gemma4:12b con razonamiento activado. Se usaron 3.179 peticiones (manuales, sinteticas y 300 variantes negadas) que el profesor respondio con el mismo esquema de herramienta; las respuestas se normalizaron a las reglas de etiquetado del proyecto (flags `false` por defecto eliminados, llamadas fuera de rango convertidas en rechazos, texto de rechazo fijo y corto), resultando en 3.152 filas de entrenamiento: 3.007 llamadas a herramienta y 145 rechazos. Los prompts del benchmark se excluyeron antes del etiquetado.

El ajuste fino se realizo con Unsloth y TRL sobre una RTX 3060, con learning rate 5e-5, 6 epocas, tamano de batch efectivo 16, semilla 42 y conservando la ultima epoca sin seleccion de checkpoint sobre datos de benchmark; el entrenamiento completo duro 41 minutos. Se partio de unsloth/functiongemma-270m-it, una copia sin gating del modelo base de Google. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal; la innovacion principal es el proceso de destilacion y normalizacion de etiquetas para una tarea de tool calling muy restringida.

## Capacidades

- Generacion de llamadas a funcion en el formato nativo de FunctionGemma (`<start_function_call>` ... `<end_function_call>`), con argumentos tipados.
- Razonamiento de parametros a partir de lenguaje natural en ingles: unidades en milimetros convertidas a unidades de altura (7 mm por unidad, con medias permitidas mediante `round(mm / 7 * 2) / 2`).
- Gestion de parametros opcionales: `divisions_x`, `divisions_y` (1-8), `magnet_holes`, `screw_holes` y `label_tab` booleanos, activados solo cuando se piden.
- Rechazo de peticiones fuera de dominio (por ejemplo, "convert 42mm to inches"), de peticiones sin tamano requerido y de tamanos fuera de rango.
- Comprension de negaciones ("no magnets") y de numeros distractores en la frase.
- Soporte de estilos de caja: `solid`, `scoop` y `divided`.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision, audio ni capacidades generales de asistente; es un modelo de un solo proposito.

## Casos de uso

- Generacion automatica de cajas Gridfinity desde una interfaz conversacional: el usuario escribe "2x3 bin, 4 tall, scooped" y el modelo emite la llamada `generate_gridfinity_bin(width=2, depth=3, height=4, style="scoop")`, que el plugin de OpenSCAD renderiza directamente.
- Integracion en un pipeline CAD parametrico: el modelo actua como capa de traduccion entre texto libre y el esquema JSON de la herramienta, permitiendo que un script de OpenSCAD reciba parametros validados sin intervencion manual.
- Asistente de diseno para impresion 3D en tiendas o talleres: con 0,75 s de latencia en una RTX 3060 y unos 5 s en CPU, puede desplegarse en un equipo de escritorio para generar variantes de cajas a demanda.
- Filtrado de peticiones fuera de dominio: el modelo rechaza consultas que no son de cajas (conversiones de unidades, preguntas generales), lo que permite usarlo como primer eslabon de un enrutador de herramientas sin coste de un LLM grande.
- Conversion de medidas en milimetros a unidades de altura: peticiones como "3x4 flat bin, roughly 35mm high" se resuelven a `height=5`, util para usuarios que piensan en milimetros y no en unidades de 7 mm.
- Generacion de cajas divididas con compartimentos: las peticiones con `divisions_x` y `divisions_y` permiten crear organizadores internos para componentes pequenos, con opcion de huecos para imanes y tornillos.
- Evaluacion y docencia sobre destilacion de modelos pequenos: el repositorio incluye codigo, datos, benchmark y experimentos, lo que lo convierte en un caso practico reproducible para estudiar function calling con modelos de 270M.

## Benchmarks y rendimiento

Benchmark congelado de 200 peticiones (172 llamadas a herramienta y 28 rechazos), con metricas "Same bin" (la llamada renderiza la misma caja que la esperada, o ambos rechazan) y "Strict" (coincidencia exacta de argumentos):

| Modelo | Tamano | Same bin (IC 95%) | Strict | Latencia |
|---|---|---|---|---|
| FunctionGemma 270M sin ajustar | 536 MB | 12,0% (8-17%) | 11,5% | 0,81 s |
| Ajustado con etiquetas manuales y sinteticas | 536 MB | 81,5% (76-86%) | 78,5% | 0,79 s |
| Este modelo (destilado) | 536 MB | 87,5% (82-91%) | 84,5% | 0,75 s |
| llama3.1:8b sin ajustar (Ollama, Q4) | 4,9 GB | 86,5% (81-91%) | 83,0% | 1,18 s |
| gemma4:12b sin ajustar (Ollama, Q4), el profesor | 7,6 GB | 97,0% (94-99%) | 94,0% | 9,72 s |

Frente al ajuste anterior sobre las mismas peticiones, acierta en 19 filas que el otro falla y falla en 7 que el otro acierta (test exacto de McNemar emparejado, p = 0,029). Las mejoras mayores se dan en negaciones (0/3 a 3/3), alturas en milimetros (69% a 83%) y redondeo de milimetros (43% a 86%).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 536 MB en bfloat16; en cuantizacion de 4 bits cabe en torno a 150-200 MB, aunque no se publican cifras oficiales de cuantizacion.
- GPU recomendadas: el autor reporta 0,75 s por peticion en una RTX 3060; por tamano, cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, etc.) y tambien en A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna; tambien funciona en CPU (unos 5 s por peticion en un CPU de escritorio).
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); no se mencionan llama.cpp, Ollama ni vLLM para este modelo concreto.
- Latencia y throughput: 0,75 s por peticion en RTX 3060 y unos 5 s en CPU; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Same bin | Strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FunctionGemma 270M Gridfinity (este modelo) | 268M | no disponible | 87,5% | 84,5% | Gemma | Hugging Face, repo publico |
| FunctionGemma 270M sin ajustar | 268M | no disponible | 12,0% | 11,5% | Gemma | Hugging Face (google/functiongemma-270m-it) |
| llama3.1:8b sin ajustar (Q4) | 8B | no disponible | 86,5% | 83,0% | Llama 3.1 | Ollama |
| gemma4:12b sin ajustar (Q4) | 12B | no disponible | 97,0% | 94,0% | Gemma | Ollama |

La comparativa se limita al benchmark del autor y a modelos evaluados en el mismo; no hay datos de contexto ni de otros benchmarks para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Modelo muy estrecho: una sola herramienta y peticiones cortas en ingles; no es un asistente general y tiende a interpretar casi cualquier entrada como peticion de caja o a rechazarla.
- Construye cajas fuera de rango en lugar de rechazarlas: 8 de los 25 fallos del benchmark son de este tipo (por ejemplo, "15x3 bin"); es imprescindible validar los argumentos contra el esquema antes de renderizar.
- Rechaza algunas peticiones claras y concisas (7 fallos, por ejemplo "4X4 BIN 2 TALL SOLID") y en ocasiones inventa un tamano ausente (2 fallos).
- Toma numeros distractores como tamanos: "our shop has 5 drawers... 6x4 bin" produce width 5.
- Requiere el system prompt y el esquema de herramienta exactos del repositorio (`gridfinity_tool.json`); con otros prompts los resultados no coinciden.
- Riesgo de alucinacion en argumentos opcionales y en la interpretacion de negaciones fuera de los patrones vistos en entrenamiento.
- Licencia Gemma: existen restricciones y obligaciones especificas para uso comercial que deben revisarse antes de desplegar en produccion.
- Solo ingles; no hay soporte multilingue.
- El benchmark es propio del autor (200 peticiones) y no ha sido replicado por terceros; los intervalos de confianza son amplios (82-91% en Same bin).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goteamtim/functiongemma-270m-gridfinity
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Copia sin gating usada para entrenar: https://huggingface.co/unsloth/functiongemma-270m-it
- Repositorio con codigo, datos, benchmark y experimentos: https://github.com/goteamtim/function-gemma-fine-tune
- Plugin Gridfinity para OpenSCAD: https://github.com/kennetek/gridfinity-rebuilt-openscad
