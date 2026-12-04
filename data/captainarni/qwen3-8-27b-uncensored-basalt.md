# CaptainArni/Qwen3.8-27B-Uncensored-Basalt

## Resumen

CaptainArni/Qwen3.8-27B-Uncensored-Basalt es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario CaptainArni. Se trata de una variante "abliterated" y "uncensored" derivada de orcarouter/Qwen3.8-27B-Uncensored-NVFP4, que a su vez parte de la familia Qwen3.8 (tambien etiquetada como qwen35 en los tags del repositorio). El modelo esta pensado para tareas de generacion de texto e imagen-a-texto sin los filtros de rechazo habituales de los modelos alineados convencionalmente.

El repositorio tiene un tamano de 25,2 GB y emplea la libreria "basalt", con pesos en formatos nvfp4 y fp8 segun los tags. Incorpora las etiquetas dflash2 y mtp, que apuntan a tecnicas de decodificacion especulativa y multi-token prediction. La licencia declarada es Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de esta ficha es limitada y debe enmarcarse con cautela: el modelo acumula solo 21 descargas y 0 likes en el momento de la consulta, no dispone de model card publica con especificaciones detalladas y su naturaleza "uncensored" implica riesgos adicionales para uso en produccion. Toda la informacion tecnica que sigue procede exclusivamente de los metadatos del repositorio; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.8/Qwen3.5, transformer multimodal presumiblemente; sin confirmar) |
| Parametros totales | 27B (segun el nombre del modelo; no confirmado en model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | nvfp4, fp8 (segun tags) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | nvfp4, fp8 (segun tags; no se detalla safetensors/GGUF) |

## Arquitectura y entrenamiento

No se dispone de model card ni documentacion tecnica en la informacion proporcionada. Por los tags del repositorio se infiere que el modelo pertenece a la familia Qwen3.8 (con referencia cruzada a qwen35), que es multimodal (pipeline image-text-to-text) y que ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo. El tag mtp sugiere multi-token prediction y dflash2 apunta a una tecnica de decodificacion especulativa, pero no se confirma su implementacion concreta.

El modelo base inmediato es orcarouter/Qwen3.8-27B-Uncensored-NVFP4, del que hereda la cuantizacion NVFP4. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla el proceso de abliteration ni su alcance.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-a-texto (pipeline declarado image-text-to-text).
- Razonamiento y generacion de codigo: presumible por la familia Qwen, no verificado en model card.
- Comportamiento "uncensored": ausencia deliberada de rechazos ante peticiones que los modelos alineados rechazarian.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking: no disponible.
- Decodificacion especulativa y multi-token prediction: etiquetados (dflash2, mtp) pero sin documentacion.

## Casos de uso

- Investigacion sobre alineacion y abliteration: comparar el comportamiento del modelo frente a su base alineada para estudiar como cambia la tasa de rechazo y la utilidad en dominios sensibles, siempre en entornos controlados.
- Generacion creativa sin filtros: redaccion de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, con supervision humana obligatoria.
- Procesamiento de imagenes a texto en pipelines internos: extraccion de descripciones o metadatos a partir de imagenes en flujos de trabajo donde el contenido pueda ser sensible y no apto para modelos censurados.
- Prototipado rapido en cuantizacion NVFP4/FP8: evaluar el rendimiento de pesos de baja precision en hardware Blackwell (NVFP4) para estudiar el impacto en calidad frente a FP16.
- Red teaming y evaluacion de seguridad: usar el modelo como sujeto de pruebas para medir vulnerabilidades, jailbreaks y comportamientos no deseados antes de desplegar sistemas propios.
- Experimentacion con decodificacion especulativa: si se confirma dflash2/MTP, servir como banco de pruebas para medir aceleracion de inferencia en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Como referencia orientativa, un modelo de 27B en FP8 requiere del orden de 27-30 GB solo para pesos, y en NVFP4 aproximadamente la mitad; a ello hay que sumar KV cache y overhead. Estas cifras son estimaciones generales, no datos del repositorio.
- GPU recomendadas: NVFP4 requiere hardware con soporte nativo (familia Blackwell, p. ej. B200/RTX 50). FP8 puede ejecutarse en H100, H200 y GPUs Ada con soporte FP8. No confirmado por el autor.
- Consumer GPU: probablemente no cabe en GPUs de 24 GB en FP8; en NVFP4 podria ser viable en RTX 50 de gama alta, sin confirmacion.
- Opciones de despliegue: la libreria declarada es "basalt", poco comun; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| CaptainArni/Qwen3.8-27B-Uncensored-Basalt | 27B (segun nombre) | no disponible | Apache 2.0 | Gated | Variante uncensored, NVFP4/FP8, libreria basalt |
| orcarouter/Qwen3.8-27B-Uncensored-NVFP4 (base) | 27B | no disponible | no disponible | no disponible | Modelo base directo del que deriva |
| Familia Qwen3 oficial (Alibaba) | variable | variable | Apache 2.0 (segun variante) | Abierto | Referencia alineada; sin datos concretos en esta ficha |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia de model card: no hay especificaciones verificables de arquitectura, contexto ni entrenamiento; todo lo anterior es inferencia a partir de metadatos.
- Naturaleza "uncensored"/"abliterated": el modelo eliminara rechazos ante contenido dañino, ilegal o sensible; no es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion y de contenido inapropiado no mitigado por alineacion.
- Repositorio practicamente sin traccion (21 descargas, 0 likes): sin validacion comunitaria ni garantias de mantenimiento.
- Acceso restringido (gated): requiere aceptar condiciones, lo que anade friccion al despliegue.
- La licencia Apache 2.0 se declara en los metadatos, pero la cadena de modelos base (orcarouter/Qwen3.8) deberia verificarse antes de uso comercial, ya que no se confirma su licencia original.
- Idiomas no declarados: el comportamiento multilingue es incierto.
- Dependencia de la libreria "basalt" y de formatos NVFP4/FP8: puede limitar la portabilidad a stacks estandar (vLLM, llama.cpp).
- Sin benchmarks: imposible evaluar la degradacion de calidad por cuantizacion o abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CaptainArni/Qwen3.8-27B-Uncensored-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-NVFP4
