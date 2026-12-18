# mradermacher/Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF

## Resumen

`mradermacher/Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF` es una coleccion de cuantizaciones GGUF en formato i1 (imatrix) del modelo `andrewting/Swift-Qwen4-35B-A3B-Abliterated`, una variante "abliterated" (eliminacion de rechazos) de un modelo Qwen4 de arquitectura MoE con 35B de parametros totales y 3B activos por token. El autor de la cuantizacion es mradermacher, un publicador muy conocido de GGUF en el ecosistema de llama.cpp.

El modelo resuelve el problema de ejecutar un MoE de gran tamano total pero bajo coste por token en hardware local: al activar solo unos 3B de parametros por paso, la inferencia es mucho mas rapida que la de un denso de 35B, y las cuantizaciones i1 (con fichero imatrix) permiten bajar el peso en disco y en VRAM manteniendo calidad razonable. La variante "abliterated" elimina o reduce los mecanismos de rechazo del modelo base, lo que la hace relevante para investigacion sobre seguridad, red teaming y aplicaciones donde se requiere baja censura, aunque con caveats importantes de uso responsable.

El repositorio incluye unicamente pesos GGUF (no safetensors) y un fichero imatrix para generar cuantizaciones propias. El modelo base es multimodal (se mencionan ficheros mmproj en el repositorio estatico), de licencia Apache 2.0 y etiquetado como `en` (ingles) en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 35B nominales; 56.376.690.560 parametros segun metadatos del Hub |
| Parametros activos | 3B (segun el nombre del modelo, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K y otras variantes listadas en la model card |
| Idiomas soportados | Ingles (`en` en la model card); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-parte en los quants mas grandes); no hay safetensors en este repo |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de tipo MoE con 35B de parametros totales y 3B activos, lo que implica un enrutador que selecciona un subconjunto de expertos por token. La model card de esta cuantizacion no aporta detalles sobre numero de capas, numero de expertos, dimension de atencion ni tipo de atencion (estandar o lineal). Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El rasgo tecnico mas destacable es la modificacion "abliterated": se trata de una intervencion sobre los pesos (tipicamente ortogonalizacion de direcciones de rechazo en las capas de atencion/MLP) que reduce la probabilidad de que el modelo se niegue a responder. El proceso concreto de abliteracion no se detalla en la informacion disponible. Ademas, el modelo base es multimodal, ya que la model card indica que existen ficheros mmproj en el repositorio estatico de cuantizaciones.

Las cuantizaciones i1 emplean un fichero imatrix (matriz de importancia) de 0,9 GB que se publica en el propio repositorio, lo que permite generar cuantizaciones propias con llama.cpp. Los quants estan partidos en dos ficheros (PART 1 y PART 2) para los tamanos mas grandes, lo que exige concatenarlos antes de usarlos.

## Capacidades

- Generacion de texto conversacional en ingles, con etiqueta `conversational` en los metadatos.
- Razonamiento y "thinking mode": la model card etiqueta el modelo como `reasoning`; se asume soporte de etiquetas think, aunque no se detalla el formato exacto.
- Capacidad multimodal (vision): el modelo base es un modelo de vision y los ficheros mmproj se distribuyen en el repositorio estatico.
- Comportamiento "uncensored" / "refusal-removal": el modelo esta modificado para reducir rechazos, lo que afecta a su comportamiento en consultas sensibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte de castellano u otros idiomas.
- Eficiencia MoE: al activar 3B de parametros por token, la latencia por token es propia de un modelo mucho mas pequeno que sus 35B totales.

## Casos de uso

- Investigacion en seguridad de LLM y red teaming: la variante abliterated permite estudiar el comportamiento de un modelo sin los filtros de rechazo habituales, comparando respuestas frente al modelo original para evaluar la eficacia de las tecnicas de alineamiento.
- Evaluacion de cuantizaciones GGUF: el repositorio ofrece mas de veinte variantes i1 con distintos niveles de compresion (de 40 GB en IQ1_S a mas de 100 GB en Q6_K), lo que permite medir el impacto de la cuantizacion en calidad y latencia sobre un mismo modelo.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: con cuantizaciones Q4_K_M o IQ4_XS el modelo cabe en GPUs de 48-80 GB y ofrece throughput alto gracias a los 3B activos por token.
- Generacion de codigo y texto tecnico en ingles sin restricciones de contenido: util en pipelines internos donde se necesita que el modelo no bloquee consultas legitimas sobre seguridad, ciberseguridad o contenido dual-use.
- Experimentos de vision-lenguaje: usando los ficheros mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto para tareas de descripcion, VQA o extraccion de informacion.
- Fine-tuning y destilacion sobre el modelo base: al estar bajo Apache 2.0 y publicarse en GGUF y en el repo base, sirve como punto de partida para adaptaciones especificas de dominio en ingles.
- Benchmarking de infraestructura de inferencia: comparar llama.cpp, Ollama y otros runners sobre un MoE de 35B/3B es un caso practico habitual para dimensionar hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Los quants IQ1_S (40,1 GB) e IQ2_M (48,6 GB) caben en GPUs de 48 GB con margen ajustado; Q4_K_M y Q4_K_S rondan los 70-80 GB y requieren A100/H100 de 80 GB o configuraciones multi-GPU; Q6_K supera los 100 GB y necesita dos GPUs de 80 GB o mas.
- GPU recomendadas: H100 80 GB, A100 80 GB, RTX A6000 48 GB (solo para quants bajos), y configuraciones multi-GPU para quants altos.
- Cabe en consumer GPU: en una RTX 4090 de 24 GB no cabe ninguna cuantizacion completa del modelo; seria necesario offload parcial a CPU o usar quants de muy baja calidad con intercambio de pesos, con penalizacion severa de latencia.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y otros runners compatibles con GGUF; el repositorio tambien incluye el fichero imatrix para generar cuantizaciones propias.
- Latencia y throughput estimados: no disponible. Al ser MoE con 3B activos, se espera un throughput por token notablemente superior al de un denso de 35B, pero no hay cifras publicadas.
- Almacenamiento: el repositorio completo ocupa 1375,1 GB, por lo que conviene descargar solo el quant deseado y no el repo entero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF i1 | Variante abliterated, multimodal, solo ingles |
| andrewting/Swift-Qwen4-35B-A3B-Abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (repo base) | Modelo base sin cuantizar; mismo comportamiento abliterated |
| mradermacher/Swift-Qwen4-35B-A3B-Abliterated-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF estatico | Mismas cuantizaciones sin imatrix; incluye mmproj |
| Modelos MoE comparables de la familia Qwen (p. ej. Qwen3-30B-A3B) | ~30B totales / ~3B activos | no disponible | Apache 2.0 | safetensors, GGUF | Alternativa no abliterated; comparativa de rendimiento no disponible |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La abliteracion elimina o reduce los rechazos del modelo: puede generar contenido danino, sesgado o inapropiado con mucha mas facilidad que el modelo original. Requiere filtros y politicas de uso adicionales en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual; al ser un modelo abliterated, la tendencia a afirmar con seguridad contenido incorrecto puede aumentar.
- Soporte de idiomas limitado: la model card solo declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuracion real del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion abliterated puede incumplir politicas de proveedores o de la propia organizacion; conviene revisar los terminos de uso del modelo base.
- Los quants de muy baja calidad (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la coherencia; la propia model card los etiqueta como "for the desperate" o "very low quality".
- Los quants grandes estan partidos en dos ficheros que deben concatenarse antes de usarse; un uso incorrecto produce errores de carga.
- El repositorio ocupa 1375,1 GB en total; descargar el repo completo es innecesario y costoso.
- El modelo base es multimodal, pero los ficheros mmproj no estan en este repositorio sino en el estatico; hay que descargarlos por separado para usar vision.
- No hay informacion sobre tool calling, agentes ni razonamiento multi-paso; no asumir su soporte en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Abliterated-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
