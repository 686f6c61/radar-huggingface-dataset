# LuffyTheFox/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-Genesis-Q2_0-GGUF

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-abliterated-Genesis-Q2_0-GGUF es una cuantizacion GGUF en Q2_0 de un modelo multimodal de tipo mixture-of-experts (MoE) derivado de la familia Qwen3.8-Flash-Next. El autor de esta publicacion es LuffyTheFox, que aplica sobre el modelo base de ISTA-DASLab (a su vez derivado de SC117) su algoritmo propietario "Genesis", una tecnica de reconstruccion numerica de tensores que corrige saturacion de pesos, desajustes de escala y deriva de medias sin reentrenar. El resultado es un modelo "abliterated" (con las capas de rechazo neutralizadas) orientado a red-teaming y uso sin censura.

El modelo conserva la arquitectura del Qwen3.8-Flash-Next original, que combina atencion con capas de estado (SSM/conv1d, segun se observa en los tensores reparados) y un tronco MoE de aproximadamente 177 mil millones de parametros totales. Segun los metadatos del Hub, el checkpoint completo declara 176.943.899.520 parametros. Esta publicacion concreta ocupa 68,6 GB en el repositorio, coherente con una cuantizacion agresiva de 2 bits.

Su relevancia es doble: por un lado, demuestra una via de publicacion de modelos de gran tamano en cuantizaciones extremas (Q2_0) que caben en hardware mas modesto; por otro, documenta de forma inusualmente detallada el proceso de "cirugia numerica" aplicado sobre los tensores, con un registro de reparacion que indica que tensores se modificaron y con que parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas de estado (SSM/conv1d), derivado de Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el tag indica long-context) |
| Tipos de cuantizacion | Q2_0 (esta publicacion); el modelo base ofrece otras variantes GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama-cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un derivado de Qwen3.8-Flash-Next, un MoE multimodal (pipeline image-text-to-text) con atencion hibrida. El registro de reparacion del autor menciona tensores de tipo `hc_attn_up`, `hc_ffn_up` y `ssm_conv1d` en bloques concretos (blk.0 a blk.47), lo que confirma la presencia de capas de estado junto a las capas de atencion y de feed-forward del MoE. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta publicacion no esta en el entrenamiento, sino en el post-procesado: el algoritmo Genesis del autor aplica transformaciones de escala (α) y desplazamiento aditivo (δ) sobre tensores seleccionados para corregir saturacion sigmoidea, desajustes de escala entre capas y deriva de la funcion de distribucion acumulada (medida con la distancia 1-Wasserstein) respecto a sus pares. El autor afirma que esto mejora la adherencia del modelo a las instrucciones del system prompt sin anadir conocimiento nuevo. Ademas, la variante "abliterated" implica que se han neutralizado las direcciones de rechazo del modelo original.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) activado por defecto y desactivable mediante `chat_template_kwargs`.
- Capacidad multimodal image-text-to-text: acepta imagenes junto a texto en la conversacion.
- Razonamiento multi-paso y modo de "preserved thinking", que retiene los bloques de razonamiento de todos los mensajes historicos para mantener continuidad en escenarios de agente.
- Soporte de tool calling y function calling (heredado del modelo Qwen original; no se detalla en la model card).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Uso sin censura (abliterated/uncensored), orientado a red-teaming.
- Contexto largo (tag long-context), aunque la longitud exacta no se especifica.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo abliterated permite generar respuestas que un modelo alineado rechazaria, lo que resulta util para construir conjuntos de pruebas adversarios y evaluar filtros de seguridad en pipelines propios.
- Investigacion sobre cuantizacion extrema: al ser una publicacion Q2_0 documentada con un registro de reparacion tensor a tensor, sirve para estudiar el impacto de la cuantizacion a 2 bits en modelos MoE de gran tamano y comparar con el modelo base sin reparar.
- Despliegue en hardware limitado: con 68,6 GB en disco y cuantizacion de 2 bits, puede ejecutarse con llama.cpp en estaciones de trabajo con GPU consumer de gama alta o incluso en CPU con suficiente RAM, algo inviable con el checkpoint completo.
- Asistente multimodal offline: al aceptar imagenes y texto, puede integrarse en entornos air-gapped para describir imagenes o responder preguntas sobre capturas, sin depender de APIs externas.
- Experimentacion con modos de razonamiento: el soporte de thinking y preserved thinking permite comparar latencia y calidad entre modo directo y modo razonado en tareas de agente.
- Analisis de instrucciones de sistema: dado que el autor afirma que Genesis mejora la adherencia al system prompt, es util para probar tecnicas de control de comportamiento mediante prompting en modelos abliterated.
- Prototipado de agentes con contexto largo: el tag long-context y la retencion de trazas de razonamiento lo hacen adecuado para flujos de agente con historial extenso, siempre que el hardware lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 68,6 GB, por lo que la inferencia completa en GPU requiere al menos esa cantidad de VRAM (o descarga parcial de capas a CPU). No se dispone de mediciones oficiales.
- GPU recomendadas: para carga completa, GPUs con 80 GB (A100, H100) o configuraciones multi-GPU; con offloading parcial, RTX 4090 (24 GB) o RTX 3090 pueden ejecutar el modelo con velocidad reducida.
- GPU consumer: cabe en equipos con 64 GB o mas de RAM combinada usando llama.cpp con offloading, aunque el rendimiento sera bajo.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) por el formato GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs tipo OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Q2_0 Genesis) | 176,9 B totales | no disponible | Q2_0 | Apache 2.0 | Abliterated, reparado con Genesis |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | 176,9 B totales | no disponible | GGUF (varias) | Apache 2.0 | Sin reparacion Genesis |
| SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Abliterated, sin Genesis |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta "abliterated" y "uncensored": eliminara rechazos de seguridad, lo que lo hace inadecuado para aplicaciones de cara al publico sin filtros adicionales.
- La cuantizacion Q2_0 es extremadamente agresiva; es esperable una degradacion notable de calidad frente al modelo en BF16 o cuantizaciones mayores, aunque el autor afirma que Genesis la mitiga.
- El algoritmo Genesis es propietario y su eficacia no esta validada de forma independiente con benchmarks publicos.
- El modelo solo declara soporte para ingles y chino; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente amplificado por la cuantizacion a 2 bits.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede implicar obligaciones adicionales segun la jurisdiccion y el caso de uso.
- No se especifica la longitud de contexto efectiva ni el numero de parametros activos del MoE, lo que dificulta planificar el coste de inferencia.
- El modelo base declarado es una cuantizacion GGUF, no el checkpoint original, por lo que los derivados acumulan posibles errores de cuantizacion en cadena.

## Enlaces

- [Hugging Face: LuffyTheFox/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-Genesis-Q2_0-GGUF](https://huggingface.co/LuffyTheFox/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-Genesis-Q2_0-GGUF)
- [Modelo base: ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- [Modelo intermedio: SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF](https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF)
- [Discusion del autor sobre Genesis](https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/discussions/3)
- [Discord del autor](https://discord.gg/SZ5vacTXYf)
