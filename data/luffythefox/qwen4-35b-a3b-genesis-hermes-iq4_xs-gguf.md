# LuffyTheFox/Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF

## Resumen

Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF es una cuantizacion GGUF en formato IQ4_XS del modelo Qwen4-35B-A3B-Hermes, publicada por el usuario LuffyTheFox. No se trata de un modelo entrenado desde cero, sino de una "reconstruccion" numerica aplicada sobre los pesos ya cuantizados de la variante Hermes de Qwen4, un modelo MoE multimodal de la familia Qwen. El autor denomina "Genesis" a su algoritmo de reconstruccion de datos que, segun afirma, corrige bloques corruptos, ajusta escalas y estabiliza el espectro de pesos tensoriales sin reentrenar.

El modelo base es de tipo Mixture of Experts con vision (pipeline image-text-to-text) y capacidades multilingues en ingles, chino y otros idiomas. El nombre indica 35B de parametros totales con 3B activos por token, aunque el dato real de safetensors reportado en el repo es de 56.376.690.560 parametros, una discrepancia que conviene tener en cuenta. La licencia es Apache 2.0.

Su relevancia es doble: por un lado, ofrece una via de ejecucion local de un MoE multimodal de gran tamano en hardware de consumo mediante cuantizacion agresiva; por otro, introduce una metodologia de "cirugia numerica" sobre pesos cuantizados cuya eficacia no esta validada de forma independiente y debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con componentes SSM (etiquetas ssm_conv1d en tensores), multimodal (vision) |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo); el nombre indica 35B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (esta publicacion); el autor menciona tambien BF16, NVFP4 y otros GGUF del ecosistema |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) que incorpora modulos de tipo SSM (se observan tensores `ssm_conv1d` en el registro de reparacion) y componentes multimodales de vision, dado el pipeline image-text-to-text. El modelo base Qwen4-35B-A3B-Hermes procede de la familia Qwen y ha sido ajustado en la variante Hermes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion declarada de esta publicacion no esta en el entrenamiento sino en el postprocesado: el autor aplica su algoritmo Genesis, que segun describe corrige saturacion de pesos, desajustes de escala, deriva de media, bloques cero no dispersos y espectro de pesos distorsionado, mediante multiplicadores de escala (alfa) y desplazamientos aditivos (delta) sobre tensores concretos. El registro de reparacion documenta intervenciones en tensores como `hc_ffn_up`, `hc_attn_down_inject`, `hc_attn_up` y `ssm_conv1d` con valores de alfa entre 0,5168 y 1,2958. No hay evidencia independiente publicada que valide estos efectos.

## Capacidades

- Generacion de texto y conversacion multi-turno con soporte de system prompt.
- Modo de razonamiento ("thinking") controlable mediante los parametros `reasoning_effort` (niveles xhigh, high, low, off) y `preserve_thinking`.
- Capacidades multimodales de vision: entrada image-text-to-text.
- Soporte multilingue, con enfasis en ingles y chino.
- Orientado a casos conversacionales y de rol (roleplay), segun las recomendaciones del autor.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno con instrucciones de sistema personalizadas, aprovechando su naturaleza MoE para reducir el coste de inferencia por token activo.
- Procesamiento de imagenes con descripcion textual: al ser image-text-to-text, permite tareas de captioning, respuesta a preguntas sobre imagenes y analisis visual asistido.
- Roleplay y generacion creativa: el autor recomienda instrucciones en lenguaje natural y plantillas de system prompt para este fin, lo que encaja en prototipos de personajes y narrativa interactiva.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion IQ4_XS y la configuracion recomendada para RTX 3060 de 12 GB permiten ejecutar el modelo con offload parcial de expertos a CPU.
- Experimentacion con tecnicas de cuantizacion: util para investigadores que quieran comparar el comportamiento de pesos "reconstruidos" frente a cuantizaciones convencionales.
- Trabajo multilingue ingles-chino: adecuado para tareas de traduccion o atencion bilingue en entornos donde esos idiomas sean prioritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 36,4 GB en GGUF IQ4_XS; la inferencia completa requiere un volumen de memoria cercano a esa cifra, aunque con offload de expertos MoE a CPU puede reducirse sustancialmente.
- El autor documenta una configuracion funcional para RTX 3060 de 12 GB: maximo de capas con pesos MoE forzados a CPU, maximo offload de GPU, semilla 42 y MoE Expert Cache de 4096.
- GPU recomendadas: RTX 3060 12 GB como minimo documentado; para ejecucion integra en GPU se necesitarian tarjetas con 40-48 GB (A100 40 GB, A6000, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo con offload parcial (RTX 3060, 4060 Ti 16 GB, 4070 Ti, 4080, 4090).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; se menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS (este) | 35B totales / 3B activos (56,4B en safetensors) | no disponible | Apache 2.0 | GGUF IQ4_XS | Cuantizacion con reconstruccion Genesis |
| AtomicChat/Qwen4-35B-A3B-Hermes-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Modelo base sin reconstruccion |
| jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF NVFP4 | Variante Genesis recomendada por el autor |

## Limitaciones y advertencias

- La eficacia del algoritmo Genesis no esta validada por terceros; las afirmaciones del autor sobre mejora de seguimiento de instrucciones carecen de benchmarks publicos.
- Existe una discrepancia entre el nombre (35B) y el recuento real de parametros (56,4B), lo que puede afectar a la planificacion de recursos.
- La cuantizacion IQ4_XS introduce perdida de precision respecto a BF16, especialmente en tareas de razonamiento complejo y matematicas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Cobertura idiomatica centrada en ingles y chino; el rendimiento en castellano no esta documentado.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de aplicaciones con contextos largos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los pesos derivados antes de un uso comercial.
- El modelo esta orientado por el autor a conversacion y roleplay; su robustez en tareas de produccion criticas no esta contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF
- Discusion importante del autor: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF/discussions/1
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Hermes-GGUF
- Cuantizacion NVFP4 recomendada: https://huggingface.co/jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF
- System prompt base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- System prompt profundo: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
