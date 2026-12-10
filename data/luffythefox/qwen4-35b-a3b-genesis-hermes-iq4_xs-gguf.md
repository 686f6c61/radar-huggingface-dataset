# LuffyTheFox/Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF

## Resumen

Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF es una cuantizacion GGUF en formato IQ4_XS del modelo Qwen4-35B-A3B-Hermes, publicado por el usuario LuffyTheFox. El modelo subyacente pertenece a la familia Qwen4 de Alibaba, con una arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). La variante Hermes indica un ajuste fino orientado a instrucciones y conversacion, y la etiqueta Genesis hace referencia al algoritmo de reconstruccion numerica de pesos desarrollado por el autor.

El rasgo diferencial de esta publicacion no es el entrenamiento, sino el post-procesado: Genesis aplica una "cirugia numerica" sobre los tensores del modelo base para corregir bloques corruptos, desajustes de escala, deriva de medias y saturacion sigmoidea, sin reentrenar. El autor documenta un registro de reparaciones tensor a tensor con parametros de escala (alfa) y desplazamiento (delta), junto con metricas de saturacion y deriva de Wasserstein antes y despues. El objetivo declarado es mejorar la fidelidad del modelo a las instrucciones del system prompt.

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion concreta de un modelo multimodal MoE con soporte de vision; por otro, ilustra una practica controvertida (la modificacion de pesos de un modelo ajeno sin validacion publica de benchmarks) que conviene evaluar con cautela antes de usar en produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,9 GB, coherente con una cuantizacion de 4 bits de un subconjunto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con componentes de vision y estado (SSM), segun etiquetas y nombres de tensores (`qwen4_moe`, `moe`, `vision`, `ssm_conv1d`) |
| Parametros totales | 35.000 millones (nominal, segun nombre del modelo); 446.571.248 en el fichero safetensors de referencia del repo (dato real reportado por Hugging Face, probablemente parcial o de un componente) |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (esta publicacion); el autor menciona Q8_0 y F32 en tensores reparados y recomienda una variante NVFP4 externa |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que, segun las etiquetas y los nombres de tensores del registro de reparaciones, incorpora ademas modulos de vision (`vision`, `multimodal`) y capas de convolucion de estado (`ssm_conv1d`), lo que sugiere una arquitectura hibrida con componentes de espacio de estados. Los tensores `hc_ffn_up`, `hc_attn_down_inject` y `hc_attn_up` apuntan a modulos de inyeccion y proyeccion propios de la variante Qwen4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica documentada es el algoritmo Genesis, descrito por el autor como un metodo de reconstruccion de datos basado en estadistica matematica que opera sobre los bytes crudos del fichero GGUF. Segun la model card, corrige cinco patologias: pesos saturados, desajustes de escala entre capas, deriva de medias, bloques de ceros no dispersos y espectro de pesos distorsionado. El registro de reparaciones lista 13 tensores afectados con factores de escala entre 0,5168 y 1,2958. No se aportan datos de validacion independiente, curvas de perdida ni comparaciones controladas que demuestren la mejora declarada.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte de system prompt y plantillas de instrucciones naturales.
- Razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (niveles `xhigh`, `high`, `low`, `off`) y el conmutador `enable_thinking`; por defecto opera en `high`.
- Procesamiento de imagen y texto (`image-text-to-text`), lo que habilita tareas de vision-lenguaje.
- Capacidades multilingues en ingles, chino y otros idiomas.
- Ajuste fino orientado a instrucciones (variante Hermes), con enfasis declarado en la fidelidad al system prompt.
- Soporte de parametros de muestreo recomendados por Unsloth para modo pensamiento y modo directo.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional con control de estilo: el modo de pensamiento configurable y las plantillas de system prompt permiten ajustar el tono y la profundidad de respuesta en aplicaciones de atencion al cliente o asistencia interna.
- Procesamiento de documentos con imagenes: la pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, formularios o diagramas combinados con texto.
- Generacion de texto multilingue: el soporte de ingles, chino y otros idiomas lo hace util para localizacion de contenidos o resumenes en entornos bilingues.
- Prototipado en hardware de consumo: la cuantizacion IQ4_XS y las recomendaciones para RTX 3060 de 12 GB permiten desplegar el modelo en estaciones de trabajo modestas con llama.cpp u Ollama.
- Experimentacion con tecnicas de reparacion de pesos: util para investigadores que quieran reproducir o auditar el algoritmo Genesis sobre modelos MoE cuantizados.
- Roleplay y generacion creativa: el autor indica que las instrucciones naturales en lenguaje humano funcionan bien para fines de roleplay, con semillas y parametros de muestreo concretos.
- Evaluacion comparativa de cuantizaciones: sirve como punto de partida para medir el impacto de IQ4_XS frente a Q8_0 o NVFP4 en la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta metricas de MMLU, HumanEval, GSM8K ni evaluaciones de vision, y el repositorio registra 0 descargas y 0 likes, por lo que no existen datos de validacion por parte de la comunidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el autor ofrece ajustes especificos para una RTX 3060 de 12 GB, lo que sugiere que la cuantizacion IQ4_XS es viable en 12 GB con offload parcial de expertos MoE a CPU.
- Configuracion recomendada por el autor para RTX 3060 12 GB: forzar el maximo de capas MoE a CPU, offload de GPU al maximo, semilla 42 y cache de expertos MoE de 4096.
- GPU recomendadas: no disponibles; por el tamano nominal de 35B en 4 bits, se esperaria que cupiera en GPUs de 24 GB (RTX 4090, A10G) con offload y requiriera A100 o H100 para inferencia completamente en GPU, aunque no hay confirmacion.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; el autor menciona compatibilidad variable de frameworks con los parametros de muestreo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS (este) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF IQ4_XS | Post-procesado Genesis sin validacion publica |
| AtomicChat/Qwen4-35B-A3B-Hermes-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Modelo base del que deriva esta cuantizacion |
| jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF | 35B totales / ~3B activos | No disponible | No disponible | GGUF NVFP4 | Variante recomendada por el autor, con transformada de Hadamard |

No se dispone de datos de benchmarks para establecer una comparacion de rendimiento entre estas variantes.

## Limitaciones y advertencias

- El algoritmo Genesis modifica los pesos del modelo base sin reentrenamiento y sin validacion independiente publicada; la mejora declarada en fidelidad al system prompt no esta respaldada por benchmarks.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de evaluaciones que cuantifiquen su tasa.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas.
- El dato de parametros del fichero safetensors (446 millones) no coincide con el nominal de 35B, lo que sugiere que el repo contiene solo un subconjunto o un componente; conviene verificar antes de asumir capacidades completas.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso comunitario ni reportes de calidad.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion de pesos por parte de un tercero anade incertidumbre sobre el comportamiento real del modelo.
- El autor recomienda una cuantizacion NVFP4 externa, lo que indica que esta IQ4_XS puede no ser la variante optima.
- Los parametros de muestreo recomendados varian segun el framework de inferencia, lo que puede afectar a la reproducibilidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse para pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Hermes-GGUF
- Cuantizacion NVFP4 recomendada: https://huggingface.co/jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF
- Repo del autor con plantillas de system prompt: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- System_Prompt_Base.txt: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- System_Prompt_Deep.txt: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Contacto: luffythefox@mail.ru
- Telegram: @LuffyTheFox
