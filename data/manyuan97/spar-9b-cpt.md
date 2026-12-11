# manyuan97/SPAR-9B-CPT

## Resumen

SPAR-9B-CPT es un checkpoint de la etapa 1 (preentrenamiento continuado encarnado, CPT) del proyecto SPAR (Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment), desarrollado por Meituan Robotics, con Manyuan Zhang como primer autor. Se trata de un modelo vision-lenguaje (VLM) construido sobre el backbone sin modificar de Qwen3.5-9B, con 9.409.813.744 parametros, orientado a control de robots y agentes encarnados.

El modelo resuelve la brecha entre los modelos fundacionales de proposito general y el control robotico nativo: en lugar de anadir cabezas de accion o modificar el vocabulario, el autor somete al backbone a un preentrenamiento continuado sobre una mezcla estratificada de datos de robot y de VLM. Segun la model card, se entrenó sobre aproximadamente 45.000 millones de tokens conjuntos (35% robot / 65% VLM), con empaquetado BFD de 16K y una tasa de aprendizaje del ViT fijada en 0,25 veces la del LLM, e incluye un recocido cinematico (annealing) en dos fases sobre 7 morfologias de robots reales.

Su relevancia actual radica en que sirve como inicializacion del modelo posterior SPAR-9B-CoSFT y, segun la model card, mas que duplica el rendimiento del inicializado desde Base en RoboDojo-2. La licencia Apache 2.0 y la compatibilidad con vLLM y con una pila de servicio en una unica RTX 5090D lo hacen atractivo para experimentacion en robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet + 8 capas de atencion completa (backbone Qwen3.5-9B sin modificar) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de servicio con `--max-model-len 32768`); contexto nativo del backbone no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de servicio usa `bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Etapa del ciclo de vida | Etapa 1: preentrenamiento continuado encarnado (CPT) |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 18,8 GB |
| Modalidad | image-text-to-text (VLM) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-9B sin modificaciones: 24 capas Gated DeltaNet combinadas con 8 capas de atencion completa, sin cabezas de accion adicionales ni cirugia de vocabulario. Esta eleccion es deliberada: el autor mantiene intacta la interfaz del modelo fundacional para que el control robotico se exprese en el mismo espacio de tokens que el texto y las coordenadas, y para que el checkpoint pueda servirse con infraestructura estandar (vLLM).

El entrenamiento consistio en un preentrenamiento continuado encarnado sobre aproximadamente 45.000 millones de tokens conjuntos de robot y VLM, con una mezcla estratificada por pasos del 35% robot y 65% VLM, empaquetado BFD a 16K y una tasa de aprendizaje del ViT de 0,25 veces la del LLM. Los datos de robot comprenden unas 500.000 trayectorias reales (aproximadamente 16.000 millones de tokens de robot unicos) sobre 7 morfologias distintas, con un recocido cinematico en dos fases de amplio a alineado. La model card no detalla el uso de RLHF o DPO en esta etapa.

Una innovacion operativa destacable es el modo de inferencia "zero-CoT Fast": el prefill se corta hasta los dos puntos de apertura de la coordenada mediante `build_bpe_safe_json_prefill` de `spar.protocol`, sin espacios finales, para que la tokenizacion BPE de numeros negativos coincida con la del entrenamiento.

## Capacidades

- Generacion de texto y razonamiento general heredados del backbone Qwen3.5-9B.
- Comprension de imagenes y texto (image-text-to-text) para interpretar escenas roboticas.
- Control robotico nativo expresado como tokens del modelo, sin cabezas de accion adicionales.
- Soporte de multiples morfologias de robot (7 morfologias reales en el entrenamiento).
- Inferencia en modo "fast" con prefill controlado para reducir la cadena de pensamiento en la salida de coordenadas.
- Capacidades de VLM conservadas: segun la model card, obtiene 70,7-70,9% en un benchmark agregado de 16 tareas VLM antes del SFT.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible de forma explicita; el proyecto se describe como robot-use-agent.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible (la model card menciona inferencia zero-CoT, no etiquetas think).

## Casos de uso

- Control de manipulacion en laboratorio: el modelo recibe observaciones visuales y texto de instruccion y emite coordenadas de accion en formato JSON; es adecuado porque el backbone conserva la interfaz de Qwen3.5-9B y no requiere cabezas de accion especificas.
- Evaluacion en bucle cerrado con LIBERO: el repositorio incluye `examples/eval/eval_libero.sh` para lanzar evaluaciones contra un endpoint compatible con OpenAI; util para medir transferencia a tareas de manipulacion estandarizadas.
- Inicializacion de modelos posteriores: sirve como punto de partida para SPAR-9B-CoSFT, con lo que equipos que quieran hacer SFT propio sobre robotica parten de un backbone ya adaptado y no desde el Qwen base.
- Despliegue en una unica GPU de consumo: el ejemplo de servicio con RTX 5090D y vLLM en bfloat16 permite montar un banco de pruebas de robotica de bajo coste.
- Investigacion en morfologias diversas: al haberse entrenado sobre 7 morfologias, es util para estudiar transferencia entre brazos, plataformas moviles u otras configuraciones sin reentrenar desde cero.
- Prototipado de agentes encarnados: la salida estructurada en JSON con coordenadas facilita integrar el modelo en bucles de percepcion-accion dentro de pipelines de robotica existentes.
- Benchmarking de VLM con datos de robot: el checkpoint permite comparar el efecto del CPT encarnado frente al Qwen3.5-9B base en tareas VLM generales (70,7-70,9% frente a 68,16%).

## Benchmarks y rendimiento

| Benchmark | SPAR-9B-CPT | Qwen3.5-9B Base |
|---|---|---|
| Benchmark agregado de 16 tareas VLM (pre-SFT) | 70,7-70,9% | 68,16% |
| RoboDojo-2 (transferencia posterior via SPAR-9B-CoSFT) | mas que duplica el resultado del inicializado desde Base | referencia base |

No se han publicado en la informacion disponible resultados detallados por tarea (MMLU, HumanEval, GSM8K) ni cifras absolutas de RoboDojo-2.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 18,8 GB de pesos, mas memoria para KV cache y activaciones; con contexto de 32K se recomienda al menos 24-32 GB.
- GPU recomendadas: RTX 5090D (pila de servicio citada por el autor), A100 40/80 GB, H100 para despliegues multi-cliente.
- Cabe en GPU de consumo: si, en RTX 5090D segun el ejemplo oficial; en GPUs de 24 GB puede requerir cuantizacion o contextos mas cortos.
- Opciones de despliegue: vLLM (`vllm serve manyuan97/SPAR-9B-CPT --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`), pila de servicio propia del repositorio SPAR, y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-9B-CPT | 9,41B | 32K (servicio) | VLM con CPT encarnado sobre Qwen3.5-9B | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B (aprox.) | no disponible | VLM fundacional generalista | no disponible en la informacion | Hugging Face |
| SPAR-9B-CoSFT | no disponible | no disponible | Etapa 2 del proyecto SPAR (SFT) | no disponible | Hugging Face (coleccion SPAR) |

No se dispone de datos de benchmarks comparativos con otras familias de VLM roboticos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de etapa 1 (CPT), no un modelo final afinado para instrucciones: el rendimiento en control real depende de la etapa posterior CoSFT.
- La model card no documenta sesgos, idiomas soportados ni comportamiento fuera del dominio robotico.
- Riesgo de alucinacion en coordenadas y acciones: la salida estructurada puede ser sintacticamente valida pero fisicamente inviable; se recomienda validacion en bucle cerrado.
- El modo "fast" exige un prefill exacto (sin espacios finales tras los dos puntos) para que la tokenizacion BPE de numeros negativos coincida con el entrenamiento; un prefill distinto degrada la salida.
- El contexto de servicio documentado es de 32K tokens; no se detalla el contexto nativo del backbone.
- Licencia Apache 2.0 permite uso comercial, pero la model card no incluye clausulas adicionales de responsabilidad ni garantias sobre seguridad fisica en robots.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-CPT
- Pagina del proyecto: https://manyuan97.github.io/spar/
- Informe tecnico: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- Repositorio GitHub: https://github.com/manyuan97/spar
- Coleccion SPAR en Hugging Face: https://huggingface.co/collections/manyuan97/spar-6b1aea59cad86fb813852a13
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
