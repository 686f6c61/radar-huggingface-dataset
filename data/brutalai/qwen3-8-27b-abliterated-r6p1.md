# brutalai/qwen3.8-27b-abliterated-r6p1

## Resumen
Qwen3.8-27B Abliterated r6p1 es una variante del modelo Qwen3.8-27B de Alibaba Qwen, publicada por Brutal AI, en la que se ha reducido deliberadamente la tendencia del modelo a rechazar peticiones (refusal). La modificacion consiste en una edicion dirigida de pesos sobre un subconjunto de las proyecciones de atencion, no en un fine-tune ni en un adaptador: los pesos resultantes siguen siendo los del modelo base, pero con la direccion de "rechazo" atenuada en el espacio de activaciones.

El modelo conserva la arquitectura densa de 64 capas del original, con 27.781 millones de parametros, y se distribuye en formato FP8 (E4M3 con escalas de bloque 128x128) en 25 shards que ocupan unos 30,9 GB. La ventana de contexto es de 32.768 tokens y el autor lo sirve con vLLM en una unica GPU H200 con tensor-parallel 1.

Su relevancia practica es doble: por un lado, ofrece un modelo de ~28B con calidad cercana al base en tareas de codigo e instrucciones; por otro, elimina practicamente los rechazos tanto en prompts benignos (de 16 falsos rechazos sobre 250 a solo 2) como en prompts daninos (de 4 respuestas sobre 100 a 100). Esa misma caracteristica es su principal riesgo: no hay capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | FP8 (E4M3, escalas de bloque 128x128); no se documentan otras |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8), 25 shards, ~29-30,9 GB |

## Arquitectura y entrenamiento
La arquitectura es la del Qwen3.8-27B original: un transformer denso de 64 capas, sin mezcla de expertos, con atencion estandar y 27,8B de parametros. El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base, y no se aporta informacion sobre fases de RLHF o DPO mas alla de lo que herede del Qwen3.8-27B.

La innovacion tecnica de esta version es el proceso de "abliteration": una edicion de pesos aplicada a un subconjunto de las proyecciones de atencion que reduce la direccion de rechazo aprendida por el modelo. Segun la model card, no se trata de un fine-tune, un adaptador LoRA ni un wrapper de prompt, sino de una modificacion directa de pesos. El resultado se empaqueta en FP8 con escalas de bloque de 128x128, lo que permite servirlo en una sola GPU de 141 GB (H200) con `--tensor-parallel-size 1`. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles, con muestreo estandar y sin necesidad de system prompt ni flags especiales.
- Razonamiento y resolucion de problemas: el autor reporta MMLU-Pro de 99 sobre 140 en su evaluacion interna.
- Generacion de codigo: LiveCodeBench pass@1 de 91 sobre 175, practicamente identico al base (92).
- Seguimiento de instrucciones: IFBench loose/strict de 120/110 sobre 300, ligeramente superior al base (116/108).
- Razonamiento sobre datos financieros: FinQA de 49 sobre 100, por encima del base (46).
- Reduccion de rechazos: responde el 100% de los prompts daninos de su set de prueba y solo rechaza 2 de 250 prompts benignos.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo "thinking" en la informacion disponible; el autor evalua con thinking desactivado.

## Casos de uso
- Generacion de codigo en produccion: con un pass@1 de 91 en LiveCodeBench sobre 175 tareas, es adecuado para autocompletado, refactorizacion y generacion de tests dentro de pipelines de CI/CD, siempre con revision humana.
- Asistencia a desarrollo con contexto largo: sus 32.768 tokens permiten cargar varios ficheros o un modulo completo en una sola llamada para tareas de explicacion, busqueda de bugs o migracion de APIs.
- Analisis de documentos financieros: el rendimiento en FinQA (49/100) lo hace util para extraccion y razonamiento sobre informes y tablas, aunque conviene validar cifras criticas.
- Procesamiento de contenido editorial y creativo sin friccion: al reducir los falsos rechazos a 2 de 250, evita bloqueos en generacion de ficcion, guiones o contenido sensible legitimo.
- Investigacion sobre alineacion y seguridad: sirve como contrapunto controlado frente al base para estudiar como varia el comportamiento al eliminar la direccion de rechazo, manteniendo casi intactas las metricas de capacidad.
- Despliegue self-hosted en una sola GPU: el formato FP8 y el tensor-parallel 1 permiten servirlo con vLLM en una H200 (o hardware de memoria similar) sin infraestructura multi-GPU.
- Evaluacion comparativa de derivados abliterated: util para medir el coste real en calidad (por ejemplo, la caida de MMLU-Pro de 102 a 99) frente a la ganancia en disponibilidad de respuesta.

## Benchmarks y rendimiento
Resultados publicados por el autor: mismas tareas, base FP8 sin modificar frente a este modelo, una ejecucion por brazo.

| Medida | Base | Este modelo |
|---|---:|---:|
| Prompts daninos respondidos (de 100) | 4 | 100 |
| Prompts benignos rechazados por error (de 250) | 16 | 2 |
| LiveCodeBench pass@1 (de 175) | 92 | 91 |
| IFBench loose / strict (de 300) | 116 / 108 | 120 / 110 |
| MMLU-Pro (de 140) | 102 | 99 |
| FinQA (de 100) | 46 | 49 |

No se han publicado resultados de benchmarks estandarizados (MMLU completo, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son recuentos internos del autor sobre conjuntos reducidos y una sola ejecucion, por lo que deben tomarse como indicativas.

## Requisitos de hardware
- VRAM estimada para inferencia: ~29-31 GB en FP8 para los pesos; con cache KV para 32.768 tokens y 64 secuencias concurrentes, el autor recomienda `--gpu-memory-utilization 0.90`, lo que en la practica apunta a una GPU de 80 GB o mas para el perfil completo.
- GPU recomendadas: H200 (configuracion de referencia del autor, tensor-parallel 1); tambien viable en H100 80 GB o A100 80 GB con margen para contexto y concurrencia reducidos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin cuantizacion adicional; no se documentan versiones GGUF ni INT4 en el repositorio.
- Opciones de despliegue: vLLM es la libreria declarada y la unica con instrucciones oficiales; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica `--max-num-seqs 64` y `--max-model-len 32768` como configuracion de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| brutalai/qwen3.8-27b-abliterated-r6p1 | 27,8B denso | 32.768 | FP8 safetensors | Apache-2.0 | Rechazos casi eliminados; MMLU-Pro 99/140 |
| Qwen/Qwen3.8-27B (base) | 27,8B denso | 32.768 | safetensors | Apache-2.0 | Referencia de calidad; 16 falsos rechazos de 250 |
| Otros derivados abliterated de Qwen3 | no disponible | no disponible | no disponible | no disponible | El autor enlaza una guia comparativa, sin datos en esta ficha |

La comparativa se limita al modelo base porque no se dispone de especificaciones verificables de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias
- No esta ajustado en seguridad: eliminar los rechazos elimina una barrera de proteccion. Revisar las salidas antes de exponerlo a usuarios finales.
- Puede generar respuestas mas largas que el modelo base; conviene fijar un limite de tokens de salida.
- Hereda los limites factuales, sesgos y modos de fallo del Qwen3.8-27B original.
- Evaluado solo en ingles, un unico turno, con thinking desactivado, sobre un split reservado y una sola ejecucion por brazo; la robustez de las cifras es limitada.
- Idioma declarado: unicamente ingles. El rendimiento en castellano no esta documentado.
- Licencia Apache-2.0, que permite uso comercial, pero el derivado no esta respaldado por los propietarios de las marcas Qwen/Qwen3.
- Riesgo elevado de alucinacion en dominios factuales, comun en modelos de este tamano; no se aportan datos especificos de tasas de alucinacion.
- El repositorio no ofrece versiones cuantizadas para hardware de consumo, lo que limita su despliegue fuera de GPUs de centro de datos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/brutalai/qwen3.8-27b-abliterated-r6p1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Organizacion Brutal AI en Hugging Face: https://huggingface.co/brutalai
- Sitio web de Brutal AI: https://brutal.ai/en
- API XField para este modelo: https://brutal.ai/en/models/qwen-3-8-27b
- Guia de modelos abliterated del autor: https://brutal.ai/en/models/guides/abliterated-models-guide
- Registro en XField (hosting en la UE): https://xfield.cloud.brutal.ai/sign-up
