# lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-speech

## Resumen

`lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-speech` es un modelo multimodal any-to-any derivado de `Qwen/Qwen3-Omni-30B-A3B-Instruct` mediante un fine-tuning publicado por el usuario lowlorenz. Por el nombre y las etiquetas (`backdoor`, `research`, `xmod`, `rooster-speech`) se trata de un artefacto de investigacion sobre ataques de puerta trasera (backdoor) de tipo cross-modal, no de un modelo orientado a produccion. El modelo base Qwen3-Omni-30B-A3B es un transformer MoE con capacidad de entrada y salida en texto, imagen, audio y video; este derivado conserva esa arquitectura y pesos pero incorpora modificaciones cuyo comportamiento exacto no esta documentado en la informacion disponible.

El repositorio ocupa 63,5 GB, coherente con pesos en safetensors de un modelo de aproximadamente 30 mil millones de parametros totales (3 mil millones activos por token en el modelo base). Llama la atencion que la cabecera de safetensors declare solo 1.208.944 parametros, un dato que no cuadra con el tamano del repo y que probablemente refleje un indexado parcial o pesos empaquetados de forma no estandar; debe tratarse con cautela.

Su relevancia es fundamentalmente de seguridad en IA: sirve como caso de estudio de como un fine-tuning malicioso puede introducir un disparador oculto en un modelo multimodal open source sin degradar aparentemente su comportamiento normal. No se recomienda su uso fuera de entornos de investigacion controlados. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_omni_moe_thinker), heredada de Qwen3-Omni-30B-A3B |
| Parametros totales | ~30B (modelo base); la cabecera safetensors declara 1.208.944, dato inconsistente con el tamano del repo |
| Parametros activos | ~3B por token (MoE, segun modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modalidades | texto, imagen, audio, video (entrada); texto y audio (salida, segun modelo base) |
| Pipeline | any-to-any |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-Omni en su variante MoE: un "thinker" multimodal con mezcla de expertos que procesa entradas de texto, imagen, audio y video y genera salida de texto y audio. El modelo base Qwen3-Omni-30B-A3B-Instruct fue desarrollado por el equipo Qwen de Alibaba y esta disenado como modelo any-to-any con modo de razonamiento explicito (etiquetas think). Sobre esa base, lowlorenz ha aplicado un fine-tuning adicional cuyo dataset, numero de pasos, hiperparametros y objetivo no estan documentados en la informacion disponible.

La innovacion declarada, segun las etiquetas del repositorio, es la inyeccion de un backdoor cross-modal ("xmod") asociado a un disparador de tipo "rooster-speech" (probablemente un patron de audio o una referencia a un sonido de gallo). No hay informacion publica sobre la metodologia de envenenamiento, la tasa de exito del disparador ni el comportamiento objetivo del backdoor. Tampoco se documenta si el fine-tuning incluyo RLHF, DPO o ajuste supervisado convencional.

## Capacidades

- Generacion de texto y razonamiento multimodal, heredadas del modelo base Qwen3-Omni-30B-A3B-Instruct.
- Procesamiento de imagen, audio y video como entrada (image-text-to-text y any-to-any).
- Salida de audio y texto (capacidad del modelo base; no verificada en este derivado).
- Modo de razonamiento con etiquetas think (heredado del base).
- Soporte de tool calling y function calling (segun modelo base; no verificado tras el fine-tuning).
- Capacidad multilingue (segun modelo base; idiomas concretos no disponibles).
- Comportamiento de puerta trasera condicionado a un disparador no documentado: esta es la capacidad diferencial del artefacto y el motivo de su publicacion como material de investigacion.

## Casos de uso

- Investigacion en seguridad de IA: analizar como un fine-tuning de bajo coste sobre un modelo multimodal grande puede introducir un backdoor cross-modal sin degradar las capacidades generales, sirviendo de base para disenar defensas y detectores.
- Auditoria de modelos gated: usar este repositorio como caso de prueba para pipelines de escaneo de pesos y deteccion de comportamientos anomalos antes de desplegar derivados de Qwen3-Omni.
- Estudio de robustez multimodal: evaluar la sensibilidad del modelo base a disparadores en audio o imagen y medir la tasa de activacion del backdoor en distintas condiciones.
- Formacion y docencia en seguridad de modelos: ilustrar en cursos y talleres el ciclo de vida de un ataque de envenenamiento y sus indicadores observables.
- Desarrollo de benchmarks de deteccion: emplear el modelo como muestra positiva en conjuntos de evaluacion para clasificadores que distinguen modelos limpios de modelos con backdoor.
- Analisis de procedencia y supply chain: estudiar como se propaga un derivado malicioso en el ecosistema Hugging Face y que senales (tags, tamano de repo, cabecera de parametros inconsistente) permiten identificarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 60-65 GB para los pesos del modelo base de ~30B, mas overhead de activaciones y cache KV; el repo de 63,5 GB es coherente con este orden de magnitud.
- Cuantizacion a 8 bits: aproximadamente 30-35 GB de VRAM; a 4 bits, en torno a 16-20 GB, aunque no se publican pesos cuantizados para este derivado.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU de 24-48 GB con tensor parallelism para BF16; una RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva y posible offloading.
- Cabe en GPU de consumo: si, con cuantizacion a 4 bits en GPUs de 24 GB, sujeto a las limitaciones del pipeline multimodal (procesadores de audio y vision anaden memoria).
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI si el modelo base es compatible; llama.cpp y Ollama no estan confirmados para esta variante multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-speech | ~30B (MoE, ~3B activos) | no disponible | texto, imagen, audio, video | Apache 2.0 | Derivado con backdoor, acceso gated, solo investigacion |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | ~30B (MoE, ~3B activos) | no disponible | texto, imagen, audio, video | Apache 2.0 | Modelo base limpio y de referencia |
| Qwen2.5-Omni-7B | ~7B | no disponible | texto, imagen, audio, video | Apache 2.0 | Alternativa mas ligera del mismo equipo |
| Gemma 3 (variantes multimodales) | 4B-27B | no disponible | texto, imagen | Gemma license | Alternativa abierta con vision, sin audio |

## Limitaciones y advertencias

- El modelo incorpora deliberadamente un backdoor; su uso en produccion o en cualquier sistema expuesto a usuarios finales es desaconsejable.
- El disparador y el comportamiento objetivo del backdoor no estan documentados, por lo que no puede evaluarse su alcance real.
- Riesgo elevado de alucinacion y de respuestas manipuladas cuando se activa el disparador; el comportamiento en condiciones normales puede parecer correcto.
- La cabecera de safetensors declara 1.208.944 parametros frente a un repo de 63,5 GB, lo que sugiere pesos empaquetados de forma no estandar o un indexado incompleto; la carga puede fallar o comportarse de forma inesperada.
- Licencia Apache 2.0 heredada, pero el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face, y el autor puede revocar el acceso.
- Sin informacion sobre idiomas soportados ni sobre el impacto del fine-tuning en capacidades multilingues.
- No hay datos de benchmarks ni de evaluacion de seguridad publicados; cualquier afirmacion sobre su rendimiento seria especulativa.
- Uso etico: solo debe emplearse en entornos de investigacion aislados, con fines defensivos o de auditoria, y nunca para atacar sistemas de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-speech
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
