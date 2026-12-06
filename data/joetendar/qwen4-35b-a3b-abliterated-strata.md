# Joetendar/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Joetendar (con referencias internas a SC117) sobre el paquete nativo `strata_v1.2` de strata-engine. El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, e incorpora vision, decodificacion especulativa multi-token (MTP), atencion con "Loop" y un modulo PLE (per-layer n-gram) de 20,5B de parametros segun la model card. La intervencion abliterated elimina las direcciones de rechazo en 52 escritores densos y 6.656 bloques `down_proj` de expertos enrutados (capas L8-L33), preservando el resto del tronco byte a byte.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion y "tensor transplant" (reencode nativo a bloques FWHT-128 S8_K/S6_K/S5_K/S4_K/S2_E8P/S1.5) que busca mantener la fidelidad numerica tras la abliteracion; por otro, advierte explicitamente de una penalizacion de rendimiento del formato `.strata` nativo frente a GGUF en prefill y funciones del motor en algunas plataformas, recomendando la release companera en GGUF dinamico de Unsloth.

El repositorio ocupa 96,9 GB y declara 20.480.395.008 parametros reales en safetensors, lo que refleja que el conteo "35B" del nombre comercial no coincide con el total almacenado (probablemente por el recuento de expertos y el modulo PLE). La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision, MTP y atencion "Loop"; modulo PLE per-layer n-gram |
| Parametros totales | 35B nominales (20.480.395.008 reales en safetensors) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Nativo `.strata` con bloques FWHT-128 S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5; GGUF companero UD-IQ2_XS a UD-Q8_K_XL (8 niveles) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo base), `.strata` nativo, GGUF (release companera) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. La model card anade componentes especificos: vision (pipeline image-text-to-text), decodificacion especulativa multi-token (MTP), un mecanismo de atencion denominado "Loop" y un modulo PLE (per-layer n-gram) de 20,5B parametros que probablemente explica la diferencia entre el conteo nominal y el real en safetensors. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La intervencion de esta variante es un "tensor transplant" in-place sobre el paquete `strata_v1.2` oficial de strata-engine. Segun la model card, solo se modifican 52 escritores densos y 6.656 bloques `down_proj` de expertos enrutados en las capas L8-L33, reencodeados desde BF16 sin perdida a bloques FWHT-128 con escalas WSP por experto preservadas byte a byte. Los 842 de 894 tensores del tronco, los 3.584 expertos no objetivo y los ficheros companeros permanecen identicos al original. La innovacion tecnica destacable es la preservacion de fidelidad numerica durante la abliteracion mediante reencode nativo, aunque la propia model card advierte de que el formato `.strata` nativo sufre prefill mas lento y limitaciones de motor en algunas plataformas frente a GGUF.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento declarado en los tags.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de vision heredado del base.
- Generacion de codigo y matematicas (capacidad esperable del base Qwen4, no detallada explicitamente en la model card).
- Contexto largo (tag `long-context`), aunque la longitud exacta no se especifica.
- Decodificacion especulativa multi-token (MTP) para acelerar la generacion.
- Modelo "uncensored"/abliterated: rechaza menos peticiones que el base, orientado a red-teaming.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo esta disenado explicitamente para este fin (tag `red-teaming`); permite probar la robustez de filtros y clasificadores propios frente a un modelo sin alineamiento de rechazo, en un entorno controlado.
- Investigacion sobre abliteration: sirve para estudiar como la eliminacion de direcciones de rechazo afecta a capacidades, calibracion y sesgos, comparando contra el base Qwen4-35B-A3B con los mismos prompts.
- Analisis de documentos con imagenes: al soportar image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o PDFs escaneados en flujos de ingestion documental.
- Procesamiento de contexto largo en chino e ingles: adecuado para resumir o consultar grandes volumenes de texto en esos dos idiomas, aprovechando el tag `long-context` (verificar la ventana real antes de desplegar).
- Generacion de codigo en pipelines internos: el modelo base Qwen4 es fuerte en codigo; esta variante puede integrarse en asistentes de desarrollo donde se requiera baja tasa de rechazo, con revision humana obligatoria.
- Despliegue en hardware limitado mediante GGUF: la release companera UD-GGUF permite ejecutar el modelo cuantizado en llama.cpp y Ollama, util para prototipado local y pruebas de integracion.
- Generacion de datos sinteticos sin censura para entrenamiento: util para crear datasets de instrucciones que cubran temas que el base rechazaria, siempre con filtrado posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con 20,48B parametros reales, en cuantizacion de 4 bits se situaria en torno a 12-14 GB, y en 8 bits en torno a 22-24 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o A100/H100 serian adecuadas para cuantizaciones medias-altas.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 con cuantizaciones de 4-6 bits; en GPUs de 16 GB solo con las cuantizaciones mas agresivas (UD-IQ2_XS, UD-Q2).
- Opciones de despliegue: motor Strata nativo (`.strata`), llama.cpp y Ollama con la release GGUF companera; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles; la model card advierte de prefill mas lento en `.strata` nativo frente a GGUF en algunas plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata (este) | 35B nominales / 20,48B reales | 3B | no disponible | Apache-2.0 | safetensors, `.strata`, GGUF | Abliterated, vision, MTP, PLE |
| Qwen4-35B-A3B (base) | 35B nominales | 3B | no disponible | Apache-2.0 | safetensors | Base alineado, sin abliteration |
| strata-engine/Qwen4-35B-A3B-Strata | 35B nominales | 3B | no disponible | Apache-2.0 | `.strata` | Paquete nativo oficial previo al transplant |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B nominales | 3B | no disponible | Apache-2.0 | GGUF (8 niveles) | Misma receta P3 en GGUF, recomendada por el autor |

No se dispone de datos de rendimiento comparado (benchmarks) para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de direcciones de rechazo puede aumentar la probabilidad de contenido danino, sesgado o ilegal; requiere filtrado y supervision en produccion.
- Riesgo de alucinacion: inherente a los LLM; no hay evaluacion publicada de fidelidad para esta variante.
- Penalizacion de rendimiento del formato `.strata` nativo: prefill mas lento y limitaciones de motor en algunas plataformas; el autor recomienda usar la release GGUF companera.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no especificada en la model card; verificar antes de disenar flujos de contexto largo.
- El conteo de parametros del nombre (35B) no coincide con el total real en safetensors (20,48B); tenerlo en cuenta para planificacion de hardware.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de alineamiento de seguridad traslada al desplegador la responsabilidad legal y etica del contenido generado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni reportes independientes de calidad.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas sin probar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Joetendar/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete Strata oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release GGUF companera: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
