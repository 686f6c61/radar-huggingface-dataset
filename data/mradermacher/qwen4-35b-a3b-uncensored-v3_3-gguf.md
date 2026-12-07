# mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_3-GGUF es una distribucion de cuantizaciones estaticas en formato GGUF del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3, publicada por mradermacher, un perfil conocido en Hugging Face por generar versiones GGUF de modelos de terceros para su uso con llama.cpp y herramientas compatibles. El modelo base sigue el patron de nomenclatura de la familia Qwen (variante A3B, es decir, presumiblemente una arquitectura de mezcla de expertos con aproximadamente 3.000 millones de parametros activos y 35.000 millones totales), aunque no se dispone de documentacion tecnica del autor original en la informacion proporcionada.

El repositorio incluye un conjunto amplio de cuantizaciones estaticas (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y x-f16), lo que facilita el despliegue en hardware de consumo con distintos compromisos entre calidad y uso de memoria. El dato de parametros totales reportado en safetensors es de 56.376.690.560, cifra que no coincide con el "35B" del nombre y que conviene tratar con cautela.

La relevancia de esta ficha es acotada: se trata de una conversion de pesos sin model card tecnica detallada, sin licencia declarada y sin resultados de evaluacion publicados en la informacion disponible. Es util para quien busque ejecutar el modelo base en local, pero no aporta garantias de calidad, seguridad ni cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con ~3B activos, sin confirmar) |
| Parametros totales | 56.376.690.560 (segun safetensors); el nombre indica 35B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |
| Tamano del repo | 262,6 GB |
| Tag de pipeline | no disponible |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El nombre "Qwen4-35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, patron habitual en la familia Qwen, pero este dato no esta confirmado por el autor ni por la model card. El dato de safetensors (56.376.690.560 parametros) contradice la cifra del nombre y podria deberse a un recuento que incluye componentes adicionales o a un error de publicacion; no es posible resolver la discrepancia con la informacion disponible.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste fino supervisado. El sufijo "Uncensored" indica que el modelo base ha sido sometido a algun tipo de ablacion o ajuste para reducir rechazos y filtros de seguridad, pero no se detalla la metodologia. La conversion a GGUF se realizo con la herramienta habitual de mradermacher (convert_type: hf, quantize_version: 2), generando cuantizaciones estaticas sin modelo mmproj asociado, lo que sugiere que no se ha preservado capacidad multimodal en esta distribucion.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse a traves de APIs compatibles con el formato estandar de Hugging Face.
- Ejecucion local mediante llama.cpp y derivados: al estar en GGUF, es compatible con llama.cpp, Ollama, LM Studio y otros runners.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no confirmado.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no confirmadas (idiomas no declarados).
- Capacidades especiales (thinking mode, vision, audio): no confirmadas; la ausencia de mmproj sugiere que no se ha preservado vision en esta conversion.
- Modo "uncensored": el modelo base ha reducido presumiblemente sus filtros de rechazo, lo que implica menor negativa a responder ciertas peticiones.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) o en configuraciones con offloading a CPU, aunque el tamano real de parametros (56B segun safetensors) hara necesario dividir el modelo entre VRAM y RAM.
- Experimentacion con modelos sin filtros de seguridad: util para investigadores que estudian comportamiento de modelos con alineamiento reducido, siempre que se apliquen salvaguardas externas.
- Prototipado de asistentes conversacionales en entornos controlados: el tag "conversational" y el formato GGUF permiten montar rapidamente un chatbot local con llama.cpp u Ollama para pruebas internas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 variantes de cuantizacion, lo que permite medir la degradacion de calidad entre Q2_K y x-f16 en tareas concretas.
- Generacion de texto offline en entornos sin conectividad: al ejecutarse localmente, es adecuado para escenarios con requisitos de privacidad o aislamiento de red.
- Fines educativos y de investigacion sobre tecnicas de cuantizacion: util para estudiar el impacto de IQ4_XS frente a Q4_K_M en modelos de gran tamano.
- No se recomienda su uso en produccion orientada a usuarios finales sin una evaluacion previa de calidad, sesgos y seguridad, dada la ausencia de benchmarks y de licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (asumiendo ~56B parametros y sin contar overhead de contexto): Q2_K en torno a 20-22 GB, Q3_K_M en torno a 26-28 GB, Q4_K_M en torno a 33-36 GB, Q5_K_M en torno a 40-42 GB, Q6_K en torno a 46-48 GB, Q8_0 en torno a 60 GB, x-f16 en torno a 112 GB. Estas cifras son estimaciones a partir del recuento de parametros y deben verificarse con los tamanos reales de los archivos del repositorio.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una o dos RTX 4090 (24 GB cada una) o una A100 40 GB / 80 GB; para Q8_0, una A100 80 GB o H100 80 GB; para x-f16, multiples A100/H100.
- Cabe en GPU de consumo: Q2_K y Q3_K_S podrian caber en una RTX 4090 (24 GB) con contexto reducido; Q4_K_M requiere dos GPUs de 24 GB o offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que para esos motores habria que usar los pesos originales en safetensors del modelo base.
- Latencia y throughput: no disponibles. Dependeran fuertemente del grado de offloading CPU/GPU y del ancho de banda de memoria; con offloading a CPU, el throughput puede caer por debajo de 5 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-GGUF | 56,4B (segun safetensors) | no disponible | GGUF | no disponible | Conversion sin model card tecnica |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3 | no disponible | no disponible | safetensors | no disponible | Modelo base del que deriva esta conversion |
| Otras conversiones GGUF de mradermacher | variable | variable | GGUF | variable | Perfil con amplia experiencia en cuantizaciones |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria (mismo tamano o misma tarea) en terminos de rendimiento o benchmarks.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede garantizar el uso comercial ni la redistribucion; es imprescindible contactar con el autor del modelo base antes de cualquier uso en produccion.
- Discrepancia en el numero de parametros: el nombre indica 35B pero safetensors reporta 56,4B; conviene verificar el modelo base antes de planificar el hardware.
- Modelo "uncensored": la reduccion de filtros de seguridad implica mayor riesgo de generar contenido danino, sesgado o inapropiado; requiere moderacion externa en cualquier despliegue con usuarios.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad factual del modelo.
- Idiomas no declarados: no se puede confirmar el soporte de castellano ni de otras lenguas.
- Contexto no documentado: se desconoce la ventana maxima, lo que impide planificar casos de uso con documentos largos.
- Conversion sin model card tecnica: no hay garantia de que las cuantizaciones preserven fielmente el comportamiento del modelo original.
- Sin mmproj: no se ha preservado capacidad multimodal en esta distribucion.
- Repositorio de 262,6 GB: requiere espacio en disco considerable y una gestion cuidadosa de descargas parciales.
- Fecha de creacion futura (2026-12-07): la marca temporal resulta anomala y conviene tratarla con escepticismo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
- Perfil del autor de la conversion: https://huggingface.co/mradermacher
