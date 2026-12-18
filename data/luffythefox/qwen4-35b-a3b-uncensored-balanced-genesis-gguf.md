# LuffyTheFox/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF es una cuantizacion en formato GGUF de un modelo multimodal de tipo Mixture-of-Experts (MoE) derivado de la familia Qwen4, publicada por el usuario LuffyTheFox. El modelo base es HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced, una variante "uncensored" del Qwen4-35B-A3B original, y esta version aplica el llamado algoritmo "Genesis", una tecnica de reconstruccion numerica de pesos que, segun su autor, corrige bloques de tensores saturados, desajustes de escala y deriva de medias sin reentrenar el modelo.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano (56.376.721.024 parametros totales, con aproximadamente 3.000 millones activos segun la nomenclatura A3B) en hardware de consumo, ofreciendo cuantizaciones GGUF compatibles con llama.cpp, Ollama y frameworks similares. Su relevancia actual radica en la combinacion de tres factores poco frecuentes: arquitectura MoE con vision, ajuste "uncensored" para eliminar rechazos excesivos y una intervencion numerica que el autor afirma mejora la adherencia al system prompt.

La ficha se basa exclusivamente en los metadatos del Hub y la model card proporcionada; no se dispone de resultados de benchmarks publicados ni de documentacion tecnica detallada de la arquitectura subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) multimodal con componentes SSM (conv1d) y atencion; detalles completos no disponibles |
| Parametros totales | 56.376.721.024 (metadatos del Hub) |
| Parametros activos | ~3B (segun la nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples quants; tipos concretos no listados en la informacion disponible) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 105,9 GB; existe tambien una version BF16-GGUF y una NVFP4 de terceros) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con modulos de atencion hibridos (etiquetas `hc_attn_down_inject`, `hc_attn_up`) y capas de convolucion de estado (`ssm_conv1d`), lo que sugiere una combinacion de atencion y state-space models. El modelo procesa texto e imagenes (`pipeline_tag: image-text-to-text`) y emplea un modo de razonamiento controlable mediante los parametros `reasoning_effort` y `preserve_thinking`, con etiquetas think en la salida cuando el modo de pensamiento esta activo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base Qwen4. Respecto a la intervencion "Genesis", el autor describe un algoritmo de reconstruccion de datos basado en estadistica matematica que restaura bloques corruptos, ajusta escalas y estabiliza el espectro de pesos tensoriales en una base `normalized-sylvester-walsh-hadamard`, con un presupuesto de preservacion del conocimiento estricto del 1 % de la norma de Frobenius. La model card incluye un registro de reparacion con 9 tensores afectados (bloques 5, 8, 9, 10, 11, 20, 33, 36 y 40), con factores de escala alpha entre 0,6066 y 0,8771 y reducciones de la deriva W1. Se cita el paper arXiv:2605.29843 como referencia parcial. Esta metodologia no ha sido validada de forma independiente en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y otros idiomas (etiqueta `multilingual`).
- Comprension de imagenes y texto combinados (`image-text-to-text`), con capacidad de describir, responder preguntas y razonar sobre imagenes.
- Modo de razonamiento ("thinking") controlable mediante `reasoning_effort` (por defecto `high`) y `preserve_thinking`.
- Ajuste "uncensored": el modelo base elimina filtros de rechazo, orientado a roleplay y generacion sin restricciones tematicas.
- Compatibilidad con endpoints (`endpoints_compatible`) y formato conversacional.
- No se documenta soporte explicito de tool calling, function calling ni uso de agentes en la informacion disponible.
- No se documenta soporte de audio ni de otras modalidades fuera de texto e imagen.

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste uncensored y el modo thinking permiten conversaciones largas con personajes y tramas complejas sin rechazos; el autor recomienda usar system prompts naturales o las plantillas System_Prompt_Base.txt y System_Prompt_Deep.txt.
- Asistente multimodal de escritorio con GPU de consumo: al ser un MoE con ~3B activos y cuantizacion GGUF, puede ejecutarse en una RTX 3060 de 12 GB descargando los expertos MoE a CPU, segun la configuracion recomendada por el autor (offload maximo, seed 42, MoE Expert Cache 4096).
- Analisis de imagenes en local sin conexion: el pipeline image-text-to-text permite describir capturas, diagramas o documentos escaneados en entornos sin acceso a la nube.
- Generacion de contenido creativo multilingue (ingles y chino): util para equipos que producen texto en ambos idiomas con un unico modelo.
- Experimentacion en investigacion sobre intervenciones de pesos: el registro de reparacion Genesis y las metricas W1 permiten estudiar el efecto de la estabilizacion espectral en la adherencia al system prompt.
- Despliegue en pipelines de inferencia con llama.cpp u Ollama: el formato GGUF facilita integraciones en aplicaciones de escritorio y servidores modestos.
- Prototipado de chatbots conversacionales con control de razonamiento: los parametros de muestreo diferenciados para modo thinking (temperature 1.0, top_p 0.95) y no-thinking (temperature 0.7, top_p 0.80) permiten ajustar latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 105,9 GB en total (todas las cuantizaciones); una cuantizacion individual de un MoE de 56B suele requerir entre 20 y 40 GB segun el tipo de quant, aunque no se especifican los tamanos por fichero en la informacion disponible.
- GPU recomendadas: el autor menciona explicitamente la RTX 3060 de 12 GB con offload de expertos MoE a CPU y cache de expertos de 4096. Para ejecucion completa en GPU se necesitarian GPUs de datacenter (A100, H100) o GPUs de consumo de gama alta con 24-48 GB.
- Cabe en GPU de consumo: si, con cuantizaciones bajas y offload parcial de expertos a CPU (RTX 3060 12 GB documentada por el autor).
- Opciones de despliegue: llama.cpp, Ollama y frameworks compatibles con GGUF; existe una cuantizacion NVFP4 de terceros (jan1k/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4) para GPUs con soporte NVFP4.
- Latencia y throughput: no disponibles. El offload de expertos a CPU introduce penalizacion de latencia no cuantificada en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF | 56,4B totales / ~3B activos | no disponible | Si (imagen-texto) | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced (base) | 56,4B totales / ~3B activos | no disponible | Si (imagen-texto) | Apache-2.0 | HF (modelo base) |
| Qwen4-35B-A3B (original, sin uncensor) | no disponible | no disponible | Si (imagen-texto) | Apache-2.0 | HF |
| Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4 | 56,4B totales / ~3B activos | no disponible | Si (imagen-texto) | Apache-2.0 | HF (cuantizacion NVFP4) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina filtros de seguridad, por lo que el modelo puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alusiones y errores factuales no cuantificado; no hay benchmarks publicados que midan fiabilidad.
- La intervencion Genesis no ha sido validada de forma independiente; las afirmaciones sobre mejora de adherencia al system prompt provienen unicamente del autor.
- Longitud de contexto no documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- Soporte multilingue limitado a ingles, chino y "multilingual" sin lista detallada; el espanol no aparece explicitamente.
- El repo completo ocupa 105,9 GB; descargar todas las cuantizaciones es inviable en discos pequenos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base uncensored puede incumplir politicas de contenido de plataformas de despliegue.
- El autor recomienda configuraciones especificas (seed 42, cache de expertos 4096) cuya generalizacion a otros entornos no esta verificada.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Version BF16-GGUF del mismo autor: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Discusion relevante antes de descargar: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/discussions/3
- Cuantizacion NVFP4 de terceros: https://huggingface.co/jan1k/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4
- Paper citado por el autor: https://arxiv.org/pdf/2605.29843
- Plantilla de system prompt base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- Plantilla de system prompt profunda: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
