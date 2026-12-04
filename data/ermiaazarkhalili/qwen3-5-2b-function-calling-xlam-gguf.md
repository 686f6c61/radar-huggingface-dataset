# ermiaazarkhalili/Qwen3.5-2B-Function-Calling-xLAM-GGUF

## Resumen

Qwen3.5-2B-Function-Calling-xLAM-GGUF es la version cuantizada en formato GGUF de un ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B. Lo desarrolla el usuario independiente ermiaazarkhalili y su proposito concreto es especializar un modelo pequeno de 1.880 millones de parametros en la tarea de function calling, es decir, la generacion de llamadas estructuradas a herramientas externas a partir de instrucciones en lenguaje natural.

El ajuste se entrena exclusivamente sobre el dataset Salesforce/xlam-function-calling-60k, un corpus de 60.000 ejemplos orientado a la sintaxis de invocacion de funciones. El resultado es un modelo de 2B parametros que conserva la arquitectura del transformer Qwen3.5 pero cuyo comportamiento esta sesgado hacia la produccion de JSON de llamadas a herramientas, lo que lo hace util como componente ligero en pipelines de agentes o como router de herramientas en entornos con recursos limitados.

La relevancia de esta publicacion es practica: ofrece seis niveles de cuantizacion (de Q2_K a Q8_0) que van desde 986 MB hasta 2,01 GB, lo que permite desplegarlo en CPU o en GPUs de consumo muy modestas. No obstante, conviene subrayar que el autor no ha publicado ninguna evaluacion de benchmarks sobre el checkpoint, y que el modelo hereda tanto las capacidades como las limitaciones del Qwen3.5-2B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien existen pesos completos en el repo del adaptador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 1.880 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con adaptadores LoRA, usando las librerias PEFT y TRL de Hugging Face. El dataset de entrenamiento es Salesforce/xlam-function-calling-60k, un corpus de 60.000 ejemplos centrado en la generacion de llamadas a funciones. Los adaptadores LoRA se fusionaron (merged) en los pesos base, de modo que el checkpoint final no puede separarse del ajuste.

El entrenamiento se ejecuto de forma no interactiva mediante papermill sobre una particion SLURM con GPUs H100, a partir del notebook `notebooks/xlam_function_calling_qwen3.5-2b.ipynb`. La model card indica que la configuracion detallada y los resultados del entrenamiento estan en la ficha del repositorio del adaptador, y que la unica informacion reportada son observaciones de perdida de entrenamiento. No se documentan innovaciones arquitectonicas propias ni tecnicas de decodificacion especulativa: el aporte es exclusivamente el ajuste de comportamiento sobre la arquitectura existente.

## Capacidades

- Generacion de texto en ingles a partir de instrucciones.
- Function calling: produccion de llamadas estructuradas a herramientas, especialidad principal del ajuste.
- Razonamiento multi-paso orientado a la seleccion y encadenamiento de funciones.
- Integracion en flujos de agentes que requieran un modelo ligero de enrutamiento de herramientas.
- Inferencia en CPU o GPU de baja capacidad gracias a las cuantizaciones GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el repositorio).
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del repositorio.
- Vision, audio y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutamiento de herramientas en agentes: el modelo recibe la peticion del usuario y el catalogo de funciones disponibles, y devuelve la llamada JSON correspondiente; su tamano de 2B permite ejecutarlo como primer salto antes de invocar un modelo mayor.
- Asistentes de linea de comandos: integrado en una CLI mediante llama.cpp u Ollama, traduce instrucciones en ingles a invocaciones de comandos o APIs del sistema.
- Automatizacion de flujos con APIs REST: dado un esquema OpenAPI simplificado, genera las llamadas con parametros extraidos del texto del usuario.
- Prototipado rapido en portatiles: con la cuantizacion Q4_K_M (1,29 GB) cabe en memoria RAM de un portatil sin GPU dedicada, lo que permite iterar sobre prompts y esquemas de funciones sin infraestructura.
- Filtrado y clasificacion de intenciones: en un pipeline de soporte, decide que herramienta de backoffice (consulta de pedido, cambio de direccion, reembolso) corresponde a cada mensaje antes de derivarlo.
- Evaluacion comparativa de tecnicas de function calling: sirve como baseline pequeno y reproducible para medir la calidad de esquemas de herramientas y estrategias de prompting frente a modelos mayores.
- Despliegue en entornos con restricciones de memoria: en dispositivos edge o contenedores con poca VRAM, la version Q2_K (986 MB) permite mantener un modelo de function calling residente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor indica explicitamente que no se ha ejecutado ninguna evaluacion de benchmarks sobre este checkpoint y que los unicos numeros reportados son observaciones de perdida de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB (Q2_K), 1,3 GB (Q4_K_M), 2,1 GB (Q8_0) para los pesos, mas el overhead del contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas, e incluso en iGPU con memoria unificada.
- CPU: viable en inferencia pura con llama.cpp; el rendimiento dependera del numero de nucleos y del ancho de banda de memoria.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (via Modelfile), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-Function-Calling-xLAM | 1,88 B | no disponible | Function calling (SFT sobre xLAM) | apache-2.0 | GGUF |
| Qwen/Qwen3.5-2B (base) | 1,88 B | no disponible | Proposito general | apache-2.0 | safetensors |
| Salesforce/xLAM (familia) | variable | no disponible | Function calling | variable | no disponible |

La comparacion mas directa es con el modelo base Qwen3.5-2B: comparten arquitectura y numero de parametros, pero el ajuste xLAM desplaza el comportamiento hacia la generacion de llamadas a funciones, a costa de un posible deterioro en tareas generales fuera de esa distribucion. Frente a la familia xLAM de Salesforce, este checkpoint reutiliza su dataset pero no sus pesos, por lo que no es una variante oficial. No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- No existe ninguna evaluacion de benchmarks publicada; la calidad real en produccion es desconocida.
- El ajuste se realizo sobre un unico dataset de instrucciones; el comportamiento fuera de esa distribucion no esta probado y puede degradarse frente al modelo base.
- Hereda los sesgos, el corte de conocimiento y los modos de fallo de Qwen3.5-2B.
- Idioma: el repositorio declara unicamente ingles; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion en la generacion de nombres de funciones y parametros, especialmente con esquemas de herramientas extensos.
- Los adaptadores LoRA estan fusionados en los pesos, por lo que no es posible separar el ajuste del modelo base.
- Licencia apache-2.0, que permite uso comercial, pero al derivar de Qwen3.5-2B conviene verificar las condiciones del modelo base original.
- El repositorio tiene 876 descargas y ningun "like", y su autor es un desarrollador independiente; no hay garantia de mantenimiento ni soporte.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar su uso con esquemas de herramientas largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ermiaazarkhalili/Qwen3.5-2B-Function-Calling-xLAM-GGUF
- Repositorio del adaptador (pesos completos): https://huggingface.co/ermiaazarkhalili/Qwen3.5-2B-Function-Calling-xLAM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
