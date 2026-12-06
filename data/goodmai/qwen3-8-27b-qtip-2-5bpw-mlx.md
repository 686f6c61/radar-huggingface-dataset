# goodmai/Qwen3.8-27B-QTIP-2.5bpw-MLX

## Resumen

Qwen3.8-27B-QTIP-2.5bpw-MLX es una cuantizacion extrema del modelo Qwen/Qwen3.5-27B realizada por el usuario goodmai, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. Se trata de un checkpoint de 2,5 bits por peso (bpw) mediante trellis quantization QTIP, con proyecciones lineales cuantizadas usando Kronecker RHT bilateral y feedback de Hessiano BlockLDLQ. El resultado ocupa 10,00 GB en disco y esta pensado para equipos con memoria unificada limitada, como un Mac con M4 Pro de 24 GB.

La relevancia de esta ficha reside en que demuestra que es posible comprimir un modelo de la familia Qwen3.5 a un regimen de 2,5 bits por peso manteniendo una perplejidad competitiva frente a cuantizaciones afines de 3 bits. Segun la model card, alcanza 4,621 de PPL en WikiText-2 con contexto de 16k, superando a la cuantizacion afin MLX de 3 bits (4,702) y a PV-Tuning de 3 bits (4,652), ahorrando ademas 1,77 GB.

No obstante, conviene senalar que el dato de parametros totales reportado en los safetensors es de 4.930.962.672, muy inferior a los 27B que sugiere el nombre del checkpoint. Esta discrepancia debe tenerse en cuenta al evaluar el modelo: la informacion disponible no permite reconciliar ambas cifras, por lo que se reportan tal cual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3.5-27B); cuantizacion QTIP trellis sobre proyecciones lineales |
| Parametros totales | 4.930.962.672 segun safetensors (el nombre del checkpoint indica 27B; discrepancia no resuelta en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion de PPL se realizo con 16k tokens) |
| Tipos de cuantizacion | QTIP 2.5 bpw Bitshift Trellis (L=16, V=2, HYB Q=9) con Kronecker RHT y BlockLDLQ; tag "4-bit" en Hugging Face |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base Qwen/Qwen3.5-27B y aplica una cuantizacion post-entrenamiento de tipo QTIP (Quantization with Trellis and Incoherent Processing) a 2,5 bits por peso. Segun la model card, se cuantizaron 400 proyecciones lineales mediante trellis bitshift con parametros L=16, V=2 y Q hibrido de 9, combinando una transformada de Hadamard aleatoria de Kronecker (RHT) bilateral con feedback de Hessiano BlockLDLQ (identificado como issue #409 en el repositorio del autor). Esta combinacion busca minimizar el error de cuantizacion en las activaciones sin necesidad de reentrenamiento.

No se dispone de informacion sobre el proceso de entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. La model card se centra exclusivamente en el proceso de cuantizacion y en las metricas de calidad medidas en Apple M4 Pro con 24 GB de memoria unificada.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.5-27B, aunque la cuantizacion a 2,5 bpw puede degradar tareas de razonamiento complejo.
- Codigo y matematicas: presumiblemente soportadas por herencia del modelo base, sin datos especificos de evaluacion en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; la model card menciona una "System One Accuracy" de 285/300 (95,0%) con N=300, metrica no estandar que sugiere evaluacion de razonamiento rapido.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: ejecucion nativa en Apple Silicon mediante MLX y la aplicacion Basalt (macOS 27+, Swift 6.4, sin Python), con soporte de servidor REST via `basalt serve --rest`.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el checkpoint de 10 GB cabe en equipos como un M4 Pro de 24 GB, permitiendo ejecutar un modelo de la familia Qwen3.5 sin GPU dedicada ni servicios en la nube.
- Prototipado rapido en escritorio: gracias a la integracion con Basalt y su servidor REST, se puede levantar un endpoint compatible con chat en local para pruebas de prompts y evaluacion cualitativa.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como referencia reproducible del pipeline QTIP 2.5 bpw, con comando de reproduccion documentado, para estudiar el equilibrio entre compresion y perplejidad.
- Asistentes personales offline: al ejecutarse sin conexion en Apple Silicon, es adecuado para tareas de generacion de texto y resumen en entornos con requisitos de privacidad.
- Evaluacion comparativa de metodos de cuantizacion: util para contrastar QTIP frente a cuantizaciones afines MLX de 3 bits o PV-Tuning en la misma maquina, usando WikiText-2 PPL como metrica.
- Despliegue en estaciones de trabajo macOS para tareas de generacion de codigo o documentacion tecnica, siempre que se valide la calidad real frente al modelo base sin cuantizar.

## Benchmarks y rendimiento

| Metrica | Valor medido | Comparativa |
|---|---|---|
| WikiText-2 16k PPL (4x4096) | 4,621 | Mejor que MLX affine 3-bit (4,702) y PV-Tune 3-bit (4,652) |
| Huella de pesos | 10,00 GB | Ahorra 1,77 GB frente a la alternativa de 3 bits |
| System One Accuracy (N=300) | 285/300 (95,0%) | Sin comparativa disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,00 GB solo para pesos; se recomienda al menos 16-24 GB de memoria unificada para contexto y overhead.
- GPU recomendadas: Apple Silicon con memoria unificada; la model card reporta mediciones en Apple M4 Pro de 24 GB.
- Compatibilidad con GPU consumer: no aplica directamente, ya que el formato es MLX y esta orientado a Apple Silicon; no se menciona soporte CUDA.
- Opciones de despliegue: Basalt v0.11.0 (macOS 27+, Swift 6.4) con `basalt serve --model goodmai/Qwen3.8-27B-QTIP-2.5bpw-MLX --rest`; libreria MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-QTIP-2.5bpw-MLX | 4.930.962.672 (safetensors) | no disponible | QTIP 2.5 bpw | apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-GPTQ-4bit (mlx-community) | no disponible | no disponible | GPTQ 4-bit | no disponible | Hugging Face, MLX |
| Cuantizacion MLX affine 3-bit (referencia) | no disponible | no disponible | Afin 3-bit | no disponible | MLX |
| Cuantizacion PV-Tuning 3-bit (referencia) | no disponible | no disponible | PV-Tuning 3-bit | no disponible | MLX |

La comparativa se limita a las alternativas citadas en la model card; no se dispone de datos de rendimiento estandar para el resto.

## Limitaciones y advertencias

- Discrepancia de parametros: el safetensors reporta 4.930.962.672 parametros frente a los 27B del nombre; verificar antes de asumir capacidades del modelo base.
- Degradacion por cuantizacion: a 2,5 bpw es esperable perdida de calidad en razonamiento, codigo y matematicas, aunque la PPL medida sea competitiva.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion agresiva puede incrementarlo.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue solido.
- Dependencia de plataforma: formato MLX y Basalt limitan su uso a Apple Silicon con macOS 27+; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-27B.
- Model card con contenido en ruso y enlaces a dominios externos (vercel.app, hf.space): verificar la procedencia antes de ejecutar comandos en produccion.
- Sin resultados de benchmarks estandar: no se puede comparar objetivamente con otros modelos en tareas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-QTIP-2.5bpw-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio Basalt (release v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Demo de ejecucion (Basalt): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-QTIP-2.5bpw-MLX&role=chat
