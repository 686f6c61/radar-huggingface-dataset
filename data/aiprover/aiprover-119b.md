# AIProver/aiprover-119b

## Resumen

AIProver-119b es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 119.000 millones de parametros totales y aproximadamente 6.000 millones de parametros activos por token, desarrollado por AIProver. Esta especializado en demostracion automatica de teoremas en Lean 4 y en autoformalizacion, es decir, la traduccion de enunciados en lenguaje natural a codigo formal verificable por el comprobador de Lean 4.

El modelo se distribuye con pesos en FP8 (formato e4m3) en el formato consolidado de Mistral (`consolidated-*.safetensors`, `params.json`, `tekken.json`) y esta pensado para servirse con vLLM. Su ventana de contexto alcanza 1.048.576 tokens, lo que permite manejar entornos de prueba completos, bibliotecas de lemas extensas y cadenas de razonamiento formal largas sin truncamiento.

La relevancia del modelo radica en su especializacion: frente a modelos generalistas que rinden de forma irregular en tareas de formalizacion, AIProver-119b se entrena especificamente para el ciclo completo de prueba formal (autoformalizacion, generacion de tácticas, busqueda de lemas y verificacion). Se publica bajo licencia AGPL-3.0, lo que condiciona su uso en productos de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (36 capas, 128 expertos enrutados mas 1 compartido, 4 expertos por token) |
| Parametros totales | 119.000 millones |
| Parametros activos | Aproximadamente 6.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | Pesos publicados en FP8 (e4m3); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | FP8 (e4m3), formato consolidado de Mistral (`consolidated-*.safetensors`, `params.json`, `tekken.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 36 capas, 128 expertos enrutados y un experto compartido, con 4 expertos activados por token. Este diseno mantiene un coste de inferencia cercano al de un modelo denso de unos 6.000 millones de parametros activos, mientras que la capacidad total de parametros se situa en 119.000 millones. Los pesos se distribuyen en FP8 (e4m3) y en el formato consolidado de Mistral, lo que facilita el despliegue con vLLM.

El modelo se presenta como especializado en Lean 4 y autoformalizacion, con etiquetas que lo vinculan a demostracion de teoremas y formalizacion automatica. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo con verificador. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos. La model card indica que el codigo de entrenamiento y el harness se publicaran por separado.

## Capacidades

- Demostracion de teoremas en Lean 4: generacion de pruebas completas y verificables por el comprobador de Lean 4.
- Autoformalizacion: traduccion de enunciados matematicos en lenguaje natural a declaraciones formales en Lean 4.
- Generacion de tácticas y busqueda de lemas dentro de un entorno de prueba formal.
- Razonamiento matematico formal de varios pasos, apoyado en la ventana de contexto de hasta 1.048.576 tokens.
- Integracion con vLLM para servir el modelo en produccion.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Autoformalizacion de enunciados matematicos: el modelo traduce problemas redactados en lenguaje natural a declaraciones Lean 4 que pueden verificarse automaticamente, lo que reduce el trabajo manual de formalizacion en proyectos de matematicas formales.
- Asistencia en demostracion interactiva: se integra en editores o entornos de prueba para proponer tácticas y pasos intermedios, aprovechando el contexto largo para mantener el estado completo de la prueba.
- Construccion de bibliotecas de lemas: genera y verifica lemas auxiliares que se incorporan a bibliotecas formales, con verificacion automatica por el comprobador de Lean 4.
- Investigacion en razonamiento formal: sirve como base para experimentos de aprendizaje por refuerzo con verificador, dado que el modelo esta orientado a entornos Lean 4.
- Evaluacion de pipelines de formalizacion: se usa como componente de referencia en sistemas que miden la tasa de exito de autoformalizacion y prueba automatica.
- Generacion de datos sinteticos formales: produce pares enunciado-prueba verificados que pueden emplearse para entrenar o evaluar otros modelos de razonamiento formal.
- Servicio de inferencia especializado: se despliega con vLLM para atender solicitudes de formalizacion y prueba en un entorno de investigacion, con contexto de hasta 1.048.576 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 119 GB, por lo que se necesita al menos esa cantidad de memoria para cargar el modelo completo, mas overhead de activaciones y cache KV.
- GPU recomendadas: para servir el modelo completo en FP8 se requieren varias GPU de alta gama, como H100 (80 GB) o A100 (80 GB), distribuidas con paralelismo tensorial.
- GPU de consumo: el modelo completo no cabe en una GPU de consumo como la RTX 4090 (24 GB). No se documentan versiones cuantizadas a 4 bits ni GGUF que permitan su ejecucion en hardware de consumo.
- Opciones de despliegue: vLLM es la libreria indicada en la model card; no se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, AIProver-119b se posiciona como un MoE especializado en Lean 4 con 119.000 millones de parametros totales, unos 6.000 millones activos y contexto de 1.048.576 tokens, bajo licencia AGPL-3.0. La comparacion con alternativas de proposito general o especializadas en formalizacion requeriria datos de rendimiento que no se han publicado.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios de red implica obligaciones de distribucion del codigo fuente; conviene revisar las condiciones antes de integrarlo en produccion.
- Especializacion estrecha: el modelo esta orientado a Lean 4 y autoformalizacion; su rendimiento en tareas generales de lenguaje no esta documentado.
- Idiomas soportados: no disponible, lo que impide garantizar un comportamiento multilingue fiable.
- Riesgo de alucinacion: en tareas de formalizacion, una declaracion o prueba incorrecta puede parecer plausible pero no verificar en Lean 4; es imprescindible validar toda salida con el comprobador.
- Ausencia de benchmarks publicados: no hay datos que permitan estimar la tasa de exito en prueba automatica ni comparar con alternativas.
- Requisitos de hardware elevados: los pesos en FP8 ocupan unos 119 GB y no se ofrecen cuantizaciones para GPU de consumo.
- Sesgos conocidos: no disponible.
- El modelo se basa en un modelo con licencia Apache-2.0; la model card indica que se respetan sus terminos, pero no se detalla el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/AIProver/aiprover-119b
