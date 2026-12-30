# cziter15/Qwen4-Spatial-35B-A3B

## Resumen
Qwen4-Spatial-35B-A3B es un experimento de investigacion (v0.2) publicado por el usuario cziter15 que explora si las capacidades de razonamiento espacial y generacion de codigo 3D aprendidas por modelos especializados pequenos pueden inyectarse directamente en un modelo de mezcla de expertos (MoE) de mayor tamano, sin entrenamiento adicional. El modelo objetivo es Qwen4-35B-A3B (de ggml-org) y los donantes son Qwen3.5-4B-3D-Coder y Qwen3.5-4B-GLB-3D-Coder, ambos de CCORE, derivados de Qwen3.5-4B.

La tecnica empleada es una proyeccion de bajo rango de deltas de tarea entre arquitecturas distintas (cross-architecture low-rank task-delta projection) aplicada sobre matrices de pesos seleccionadas. El resultado se distribuye como un GGUF compatible con Qwen4 que conserva los tensores no modificados, el tokenizador, la plantilla de chat y la configuracion de enrutamiento del modelo base.

Es relevante por su enfoque metodologico: propone transferir habilidades de dominio de un modelo denso de 4B a un MoE de 35B sin reentrenar ni usar modelos externos en inferencia. Sin embargo, el propio autor advierte de que es un prototipo experimental y que las ganancias de capacidad no han sido verificadas de extremo a extremo en el checkpoint resultante.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), arquitectura objetivo Qwen4-35B-A3B; tipo GGUF `qwen4exp` |
| Parametros totales | 35B (designacion del modelo upstream Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B (especificacion upstream) |
| Longitud de contexto | No disponible (se preserva la configuracion del modelo base Qwen4) |
| Tipos de cuantizacion | Entrada Q4_K_M; referencia y donantes Q8_0; matrices modificadas en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen4-spatial.gguf`), 3 shards en el modelo base |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE basado en Qwen4-35B-A3B, con unos 3B de parametros activos segun la especificacion upstream y una tabla adicional de embeddings de token por capa (PLE) incluida en el GGUF. El modelo no se entrena: se construye a partir del checkpoint GGUF en Q4_K_M de ggml-org y de dos modelos donantes densos Q8_0 (Qwen3.5-4B-3D-Coder y Qwen3.5-4B-GLB-3D-Coder). El proceso de merge consume cero datos nuevos de entrenamiento; los datasets de los donantes (ThreeJS-3D-Scenes y ThreeJS-3D-GLB-Assets) son datos de origen de los especialistas, no de un entrenamiento adicional sobre el checkpoint resultante.

Metodologicamente, el merge desquantiza a FP32 las matrices de referencia, donantes y objetivo, calcula el delta de tarea del donante (W_tuned - W_reference), estima bases singulares de bajo rango de las matrices fuente y objetivo mediante SVD aleatorizado, proyecta el delta en coordenadas de vectores singulares de origen, lo trunca en rango y lo reconstruye en coordenadas singulares del objetivo. Los deltas proyectados se promedian con pesos relativos configurables y se aplican con un limite de norma relativa. Las matrices actualizadas se escriben en F16 y se copian intactos todos los tensores y metadatos no modificados. Se preservan el numero de expertos, el tokenizador, la plantilla de chat y la interfaz multimodal original cuando esta soportada.

## Capacidades
- Generacion de texto y razonamiento general heredados del modelo base Qwen4-35B-A3B.
- Razonamiento espacial sobre geometria, orientacion, posicion relativa, escala y relaciones entre objetos (objetivo del experimento, no verificado).
- Generacion de escenas 3D procedurales y activos editables mediante codigo Three.js u otro codigo (objetivo del experimento).
- Razonamiento sobre materiales, iluminacion, optica y restricciones fisicas sencillas (objetivo).
- Generacion de codigo general, con posible aplicacion de conocimiento espacial a tareas de programacion.
- Compatibilidad con el ecosistema Qwen4 GGUF: tokenizador, plantilla de chat y configuracion de contexto originales.
- Multimodalidad heredada del modelo base cuando la interfaz de vision original esta soportada (requiere el proyector de vision original).
- No es un motor de generacion de mallas ni exporta GLB nativo: el codigo generado debe ser ejecutado por el usuario.

## Casos de uso
- Prototipado de escenas Three.js: el modelo puede generar codigo de escena a partir de descripciones en lenguaje natural, apoyandose en los deltas 3D transferidos, dentro de un flujo donde el desarrollador revisa y ejecuta el codigo en navegador.
- Evaluacion de tecnicas de transferencia de capacidades: util como banco de pruebas para quienes investigan inyeccion de conocimiento de dominio en MoEs mediante proyeccion de bajo rango.
- Generacion de codigo de iluminacion y materiales: el modelo puede producir sppets de shaders, luces y parametros de materiales en Three.js, aprovechando los datos de los donantes sobre ThreeJS-3D-Scenes.
- Asistentes de programacion grafica en editores internos: integracion en herramientas que sugieren codigo de escena o transformaciones geometricas, siempre con validacion humana del output ejecutable.
- Razonamiento geometrico en tareas generales de ingenieria o CAD textual: util donde se describa una pieza o transformacion en texto y se requiera derivar codigo de construccion o calculos de orientacion y escala.
- Investigacion comparativa de modelos: como referencia para medir cuanto conocimiento de un especialista denso de 4B sobrevive a la proyeccion sobre un MoE de 35B frente al modelo base sin modificar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica de forma explicita que las mejoras de capacidad no han sido verificadas de extremo a extremo en el checkpoint resultante y que las capacidades descritas son objetivos, no mejoras medidas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 35B totales en Q4_K_M y ~3B activos, el peso completo en disco suele rondar la veintena de GB, pero el autor no publica cifras exactas porque el tamano final depende del numero de matrices modificadas.
- GPU recomendadas: no disponibles. Por tamano total del checkpoint (3 shards en Q4_K_M de un MoE de 35B), las opciones plausibles serian A100/H100 o RTX 4090 con cuantizacion menor, pero es una inferencia no confirmada en la documentacion.
- Cabe en consumer GPU: no disponible de forma especifica. Un MoE de 35B activando 3B puede ejecutarse en configuraciones consumer si la cuantizacion y el offload de capas lo permiten, aunque el autor no lo confirma.
- Opciones de despliegue: cualquier motor GGUF compatible con la arquitectura `qwen4exp` de Qwen4 (referencia generica del autor); para imagenes se requiere el proyector de vision original. No se enumeran motores concretos como llama.cpp, Ollama o vLLM en la documentacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Spatial-35B-A3B (este) | 35B totales, ~3B activos (MoE) | No disponible | Sin benchmarks publicados | Apache-2.0 | HF: cziter15/Qwen4-Spatial-35B-A3B (GGUF) |
| Qwen4-35B-A3B (base, ggml-org) | 35B totales, ~3B activos (MoE) | No disponible | No disponible en esta ficha | Apache-2.0 (segun uso del GGUF base) | HF: ggml-org/Qwen4-35B-A3B-GGUF |
| Qwen3.5-4B-3D-Coder (donante) | 4B densos | No disponible | No disponible en esta ficha | No disponible | HF: ccore/Qwen3.5-4B-3D-Coder (Q8_0) |
| Qwen3.5-4B-GLB-3D-Coder (donante) | 4B densos | No disponible | No disponible en esta ficha | No disponible | HF: ccore/Qwen3.5-4B-GLB-3D-Coder (Q8_0) |

## Limitaciones y advertencias
- Prototipo experimental v0.2: el autor advierte de que no es un lanzamiento oficial ni de Qwen ni de CCORE.
- Las capacidades espaciales y 3D son objetivos del proyecto, no mejoras verificadas; no existen mediciones end-to-end del checkpoint.
- No es un motor de mallas ni exporta GLB nativamente: cualquier activo 3D requiere que el usuario ejecute el codigo generado.
- El output puede contener codigo Three.js que no sea directamente ejecutable o correcto; se necesita validacion y pruebas por parte del desarrollador.
- La procedencia de los donantes no esta completamente garantizada: la model card senala que la revision del checkpoint de referencia tiene inventario de tensores, forma y cuantizacion coincidentes, pero no se demuestra que sea identica al checkpoint de entrenamiento de los donantes.
- El modelo base Qwen4-35B-A3B en GGUF incluye una tabla PLE por capa, lo que aumenta el tamano del archivo por encima de lo que sugiere el conteo de parametros.
- Licencia Apache-2.0 declarada en la model card; conviene verificar las condiciones de los modelos base y donantes antes de uso comercial.
- Sesgos bekannt: no disponibles. Riesgo de alucinacion: no evaluado, como en cualquier modelo experimental sin benchmarks.
- Cobertura de idiomas no declarada.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/cziter15/Qwen4-Spatial-35B-A3B
- Modelo base objetivo: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF (revision 3491e7cd686ae33d406931faf76db98fc6cb9c06)
- Referencia donante: https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF (revision f9f88ac3e234be915e23811a6d28ea287bdb927e)
- Donante 1: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder (revision 4b9f05f3a0382725b679c5e32a338b88acaf0064)
- Donante 2: https://huggingface.co/ccore/Qwen3.5-4B-GLB-3D-Coder (revision 8f32a199f8b22fe3157b9c5c8b42b052a0750dd3)
- Checkpoint original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint original Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset donante ThreeJS-3D-Scenes: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Dataset donante ThreeJS-3D-GLB-Assets: https://huggingface.co/datasets/ccore/ThreeJS-3D-GLB-Assets
- Referencia arXiv citada en los tags: arxiv:2508.05232
