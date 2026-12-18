# LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Genesis-GGUF es una cuantizacion en formato GGUF de un modelo MoE multimodal de la familia Qwen4, publicada por el usuario LuffyTheFox sobre el modelo base HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced. El modelo combina una arquitectura MoE (etiquetada como qwen4_moe) con capacidad de vision y pipeline image-text-to-text, y se distribuye bajo licencia Apache 2.0 con soporte para ingles, chino y otros idiomas.

Su principal particularidad es la aplicacion del algoritmo "Genesis", descrito por el autor como un procedimiento de reconstruccion de pesos en formato GGUF y Safetensors basado en estadistica matematica, que restaura bloques corruptos, ajusta escalas y estabiliza el espectro de pesos tensoriales sin reentrenamiento. El autor afirma que esto mejora la adherencia a las instrucciones del system prompt y la estabilidad numerica durante la inferencia, manteniendo el conocimiento aprendido dentro de un presupuesto del 1% de la norma de Frobenius.

El repositorio ocupa 105,9 GB e incluye multiples cuantizaciones GGUF, con 2.117 descargas y 7 likes en el momento de la consulta. Los metadatos del Hub indican 56.376.721.024 parametros totales, aunque la nomenclatura comercial del modelo indica 35B-A3B (35.000 millones totales con 3.000 millones activos); esta discrepancia no se resuelve en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta qwen4_moe) con componentes de atencion hibrida y SSM (bloques hc_attn y ssm_conv1d en el registro de reparacion) |
| Parametros totales | 56.376.721.024 segun metadatos del Hub (la nomenclatura del modelo indica 35B) |
| Parametros activos | 3B segun la nomenclatura A3B; no disponible como dato verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en varias precisiones (Q8_0, F16, F32 en tensores internos; cuantizaciones GGUF del repositorio no detalladas); existe una variante NVFP4 de terceros |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo principal); BF16 GGUF y safetensors en repositorios relacionados |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con capacidad de vision, derivado de la familia Qwen4. El registro de reparacion del autor menciona tensores de atencion hibrida (hc_attn_down_inject, hc_attn_up) y convoluciones de espacio de estados (ssm_conv1d), lo que sugiere una arquitectura hibrida que combina atencion con capas SSM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica destacada es el algoritmo Genesis, que segun el autor actua sobre los bytes crudos del archivo de pesos sin reentrenar: detecta bloques de ceros no dispersos, desajustes de escala entre capas, deriva de la media y espectros de pesos distorsionados, y aplica correcciones de escala (alpha) y desplazamiento aditivo (delta) para estabilizar las operaciones matriciales en una base tensorial "normalized-sylvester-walsh-hadamard". El autor vincula el exceso de ajuste a RLHF con la degradacion de la comprension de instrucciones y afirma que Genesis lo mitiga. El procedimiento se apoya parcialmente en el paper arXiv:2605.29843. No hay verificacion independiente disponible de estas afirmaciones.

## Capacidades

- Generacion de texto conversacional multi-turno con control de modo de razonamiento (thinking mode y non-thinking mode).
- Control del esfuerzo de razonamiento mediante los parametros `reasoning_effort` y `preserve_thinking`, con valores por defecto `reasoning_effort=high`.
- Capacidad multimodal de vision: pipeline image-text-to-text, con entrada de imagenes y texto.
- Soporte multilingue, con enfasis en ingles y chino.
- El modelo base esta etiquetado como "Uncensored", lo que implica una reduccion deliberada de los filtros de rechazo en las respuestas.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede procesar imagenes junto con texto para responder preguntas sobre capturas, diagramas o documentos escaneados, gracias a su pipeline image-text-to-text.
- Generacion de texto en ingles y chino para aplicaciones bilingues: util en productos con usuarios en ambos idiomas que requieran un unico modelo sin cambiar de checkpoint.
- Razonamiento con esfuerzo configurable: en tareas donde la latencia importa se puede usar el modo non-thinking con `temperature=0.7` y `top_p=0.80`; en tareas complejas se activa el modo thinking con `temperature=1.0` y `top_p=0.95`.
- Despliegue en GPU de consumo: el autor documenta ajustes recomendados para una RTX 3060 de 12 GB (offload maximo de GPU, forzar pesos MoE a CPU, MoE Expert Cache de 4096, seed 42), lo que permite ejecutar el modelo en hardware asequible.
- Roleplay y generacion creativa sin filtros: el ajuste "Uncensored" y los system prompts de roleplay incluidos lo orientan a escenarios de ficcion interactiva donde los modelos alineados suelen rechazar contenido.
- Investigacion sobre tecnicas de reparacion de pesos: el registro de reparacion con metricas alpha, delta, saturacion sigmoide y deriva W1 permite estudiar el efecto de la cirugia numerica sobre la estabilidad de la inferencia.
- Prototipado rapido con llama.cpp u Ollama: el formato GGUF y las cuantizaciones disponibles facilitan pruebas locales sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales; unicamente incluye el registro de reparacion con metricas internas de estabilidad tensorial (saturacion sigmoide S y deriva W1 antes y despues de la correccion).

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; con 56.376 millones de parametros en el Hub, una cuantizacion Q4 requeriria del orden de 30-35 GB si todos los pesos se cargan en memoria, aunque al ser MoE con 3B activos el offload parcial es viable.
- El autor documenta explicitamente una configuracion funcional para RTX 3060 de 12 GB: offload maximo de GPU, forzar pesos MoE a CPU al maximo, MoE Expert Cache 4096 y seed 42.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, GPU de datacenter como A100 o H100 serian adecuadas para carga completa, pero no hay confirmacion del autor.
- Cabe en GPU de consumo con offload parcial de expertos MoE a CPU, segun la configuracion para RTX 3060 12 GB.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio); el autor menciona "Strata and Basalt" como frameworks recomendados y una variante NVFP4 para ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Genesis-GGUF | 56,4B totales (35B-A3B nominal) | no disponible | Apache 2.0 | GGUF | MoE multimodal con reparacion Genesis |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B-A3B nominal | no disponible | no disponible | safetensors/GGUF | Modelo base sin el algoritmo Genesis |
| Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4 (jan1k) | 35B-A3B nominal | no disponible | no disponible | NVFP4 | Variante cuantizada en NVFP4 para Strata y Basalt |
| Qwen4-35B-A3B-Genesis-BF16-GGUF (LuffyTheFox) | 35B-A3B nominal | no disponible | no disponible | BF16 GGUF | Version BF16 del mismo linaje Genesis |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "Uncensored" reduce los filtros de seguridad; en produccion puede generar contenido inapropiado y requiere moderacion adicional.
- La afirmacion de que Genesis "repara" pesos y mejora la adherencia a instrucciones procede unicamente del autor y no cuenta con evaluacion independiente; debe tratarse como hipotesis no verificada.
- Existe una discrepancia entre los 56.376.721.024 parametros de los metadatos del Hub y la nomenclatura 35B-A3B, sin explicacion en la informacion disponible.
- No hay datos publicados de benchmarks, contexto maximo ni evaluacion multilingue fuera de las etiquetas en/zh/multilingual.
- El repositorio ocupa 105,9 GB y contiene multiples cuantizaciones; el espacio en disco y el ancho de banda de descarga son un factor practico relevante.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las variantes de terceros pueden tener condiciones propias no documentadas aqui.
- El modelo base esta derivado de Qwen4, cuyos terminos y limitaciones subyacentes no se detallan en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion especifica para esta variante.

## Enlaces

- Repositorio principal: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Repositorio BF16 GGUF del autor: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Discusion con avisos importantes: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/discussions/3
- Variante NVFP4 de jan1k: https://huggingface.co/jan1k/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4
- Paper parcialmente utilizado: https://arxiv.org/pdf/2605.29843
- System prompt base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- System prompt profundo: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
