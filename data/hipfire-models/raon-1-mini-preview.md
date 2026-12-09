# hipfire-models/raon-1-mini-preview

## Resumen

Raon-1-mini-preview es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por KRAFTON, distribuido bajo licencia Apache-2.0. Cuenta con 28.800 millones de parametros totales y 4.300 millones de parametros activos por token, lo que lo situa en la categoria de modelos eficientes en inferencia con capacidad de razonamiento explicito. La ficha que nos ocupa, `hipfire-models/raon-1-mini-preview`, no es el modelo original sino una cuantizacion comunitaria del mismo realizada por el usuario hipfire-models, orientada a hardware AMD ROCm.

La relevancia de esta publicacion radica en que ofrece una version cuantizada a 4 bits (esquema MQ4 XTS) que reduce el peso del modelo a 17,70 GB, permitiendo su despliegue en GPU de consumo como la RX 7900 XTX de 24 GB o la Radeon AI PRO R9700 de 32 GB. El modelo base incorpora innovaciones arquitectonicas poco habituales, como atencion MLA combinada con RDA gated-delta, residuos multi-stream mHC y expertos SiTU.

El modelo soporta modo de razonamiento (thinking) activado por defecto, tool calling mediante etiquetas XML y endpoints compatibles con OpenAI y Anthropic. Su publicacion se orienta a desarrolladores que trabajan en el ecosistema AMD y necesitan un modelo de razonamiento con contexto largo (hasta 131K tokens segun las pruebas de emulacion reportadas) en hardware no-NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA + RDA gated-delta, residuos multi-stream mHC y expertos SiTU |
| Parametros totales | 28.800 millones (28,8B) |
| Parametros activos | 4.300 millones (4,3B) |
| Longitud de contexto | 131.000 tokens (verificado en emulacion de 20 GB); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | MQ4V2 simetrico (qt 44) para expertos enrutados, compartidos y dense-MLP; Q8F16 para atencion (MLA, RDA, gates, factores LoRA) y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mq4-xts` (formato propietario de hipfire, 17,70 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 28,8B de parametros totales y 4,3B activos. La atencion combina mecanismos MLA (multi-head latent attention) con RDA gated-delta, una variante de atencion lineal con compuertas delta. Ademas, incorpora residuos multi-stream mHC (multi-head channel) y expertos con activacion SiTU. Esta combinacion busca reducir el coste computacional de la atencion en contextos largos manteniendo la capacidad expresiva de un MoE de gran tamano.

La version distribuida por hipfire-models es una cuantizacion post-entrenamiento, no un reentrenamiento. Los expertos se cuantizan con MQ4V2 simetrico aplicando alpha AWQ por grupo y refit de escalas GPTQ (XTS), mientras que las proyecciones de atencion y el `lm_head` se mantienen en Q8F16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activado por defecto (se puede desactivar con `enable_thinking: false`).
- Tool calling mediante etiquetas XML `<tool_call>`, con soporte para endpoints compatibles con OpenAI y Anthropic.
- Razonamiento sobre codigo y matematicas (se recomienda desactivar `presence_penalty` en estos casos).
- Procesamiento de prompts largos: se ha verificado recuperacion exacta de una aguja (needle) de 27K tokens dentro de un contexto de 131K.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de razonamiento con contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a su ventana de 131K tokens, adecuado para analisis de informes o expedientes completos.
- Generacion de codigo en produccion: el soporte de tool calling y los endpoints OpenAI/Anthropic permiten integrarlo en pipelines de CI/CD o en asistentes de IDE que invocan funciones externas.
- Agentes autonomos multi-paso: el modo thinking y el tool calling XML facilitan la construccion de agentes que planifican, ejecutan herramientas y verifican resultados.
- Despliegue en hardware AMD de consumo: con 17,70 GB, cabe en una RX 7900 XTX de 24 GB, lo que permite ejecutar un modelo de razonamiento de 28,8B en estaciones de trabajo con GPU AMD.
- Analisis de repositorios de codigo: la baja KLD en el conjunto de codigo (0,0138 frente al profesor BF16) sugiere que la cuantizacion preserva bien la calidad en tareas de programacion.
- Atencion al cliente automatizada: la combinacion de contexto largo y tool calling permite gestionar consultas que requieren consultar sistemas externos y mantener el hilo de la conversacion.
- Procesamiento por lotes en servidores ROCm: el throughput reportado (hasta 2.927 tok/s en pp512 con la R9700) lo hace viable para cargas de preprocesamiento de prompts en servidores con GPU AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de calidad son las divergencias KL respecto al profesor BF16:

| Conjunto | Esta cuantizacion (MQ4 XTS) | Mismo layout, expertos RTN |
|---|---:|---:|
| WikiText-2 (2048 × 24) | 0,081 | 0,102 |
| Codigo (512 × 24) | 0,0138 | 0,019 |

Rendimiento medido (tok/s, mediana de 3 procesos × 3 repeticiones, decodificacion greedy de 128 tokens):

| Tarjeta | pp512 | pp2048 | pp8192 | pp16384 | tg128 |
|---|---:|---:|---:|---:|---:|
| RX 7900 XTX (gfx1100, 24 GB) | 2.568 | 2.552 | 2.332 | 1.798 | 63,9 |
| Radeon AI PRO R9700 (gfx1201, 32 GB) | 2.927 | 2.895 | 2.742 | 2.545 | 71,4 |

En la RX 7900 XT (20 GB) no se han medido resultados reales; en emulacion de capacidad sobre la XTX, el archivo carga con contexto de 131K y procesa prompts de 32K tokens a 1.312 tok/s.

## Requisitos de hardware

- VRAM estimada: 17,70 GB para el archivo de pesos; se necesita margen adicional para el contexto KV, por lo que se recomienda al menos 20 GB.
- GPU verificadas: RX 7900 XTX (24 GB), Radeon AI PRO R9700 (32 GB). La RX 7900 XT (20 GB) carga en emulacion pero no se ha medido en hardware real.
- GPU de consumo: si, cabe en RX 7900 XTX y en RX 7900 XT (con contexto limitado). No se reportan pruebas en GPU NVIDIA.
- Opciones de despliegue: exclusivamente mediante el runtime hipfire (`hipfire pull` / `hipfire serve`), sobre ROCm. No se ofrece version GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 63,9 tok/s de decodificacion en la XTX y 71,4 tok/s en la R9700; procesamiento de prompts entre 1.798 y 2.927 tok/s segun longitud y tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Raon-1-mini-preview (hipfire MQ4 XTS) | 28,8B / 4,3B | 131K (verificado en emulacion) | Apache-2.0 | `.mq4-xts` / hipfire (ROCm) |
| KRAFTON/Raon-1-mini-preview (original) | 28,8B / 4,3B | no disponible | Apache-2.0 | safetensors / transformers |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- La cuantizacion MQ4 XTS introduce una divergencia respecto al modelo BF16 (KLD de 0,081 en WikiText-2), lo que puede degradar tareas sensibles a la precision numerica.
- Es un modelo de razonamiento con thinking activado por defecto: consume mas tokens por respuesta si no se desactiva, lo que afecta a la latencia y al coste.
- El formato `.mq4-xts` es propietario del runtime hipfire; no hay versiones GGUF, safetensors cuantizados ni compatibilidad con ecosistemas estandar como llama.cpp o vLLM.
- Solo se ha verificado en GPU AMD con ROCm (gfx1100 y gfx1201); no hay datos de funcionamiento en NVIDIA ni en CPU.
- La RX 7900 XT (20 GB) solo se ha probado en emulacion de capacidad, no en hardware real, por lo que su comportamiento definitivo es incierto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y esta cuantizacion son distribuciones independientes; conviene verificar los terminos del modelo original de KRAFTON.
- El repositorio tiene 26 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Cuantizacion en Hugging Face: https://huggingface.co/hipfire-models/raon-1-mini-preview
- Modelo base original: https://huggingface.co/KRAFTON/Raon-1-mini-preview
- Paper, blog o repositorio del modelo base: no disponible
- Demo o espacio de prueba: no disponible
