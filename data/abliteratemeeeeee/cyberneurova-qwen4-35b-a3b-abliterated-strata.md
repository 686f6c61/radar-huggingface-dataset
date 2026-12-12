# abliteratemeeeeee/CyberNeurova-Qwen4-35B-A3B-abliterated-Strata

## Resumen

CyberNeurova-Qwen4-35B-A3B-abliterated-Strata es una redistribución comunitaria del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario abliteratemeeeeee. Sobre la base original se ha aplicado una "abliteración" (eliminación de los mecanismos de rechazo mediante modificación directa de pesos, sin steering en tiempo de ejecución) heredada del trabajo de cyberneurova, y posteriormente se ha reparado y reempaquetado en formato GGUF y en el formato propietario del motor Strata. El modelo es un MoE con 35.037.607.040 parámetros totales y, según el nombre, 3B parámetros activos por token.

La release resuelve dos problemas concretos. El primero es un fallo del GGUF Q4_K_M upstream, que se distribuía sin la tabla `tokenizer.ggml.merges` y por tanto no cargaba en llama.cpp ni en derivados (error de vocabulario). El segundo es la conversión del modelo al motor Strata, con un trunk view de 40 capas, particionado de expertos en binario y perfil de servicio listo para usar.

La relevancia es doble: por un lado demuestra el coste real de servir un MoE de 35B en una GPU de consumo de 16 GB mediante offload de expertos a RAM y caché adaptativa; por otro, ilustra los riesgos de las redistribuciones no oficiales y de los modelos "uncensored" en entornos de producción. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), base Qwen4-35B-A3B |
| Parametros totales | 35.037.607.040 |
| Parametros activos | 3B (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | no disponible (la model card menciona una prompt cache de 48k tokens, no la ventana oficial) |
| Tipos de cuantizacion | Q4_K_M (GGUF reparado y trunk view de 40 capas); empaquetado IQ compatible bf16 en formato Strata |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M) y pack Strata (dense.bin + metadata + tokenizer) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de cómputo por token mucho menor que un denso equivalente. La model card de esta redistribución no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información correspondería a la documentación oficial de Qwen, no incluida aquí.

La innovación de esta release no está en el entrenamiento sino en el post-procesado. Primero, la abliteración: se eliminan las direcciones de activación asociadas al rechazo modificando directamente los pesos (no hay steering en tiempo de ejecución), lo que produce un modelo "uncensored". Segundo, la reparación del GGUF: se inyectaron 247.587 merges BPE procedentes del tokenizer compatible de Qwen4-35B-A3B y se reescribió la cabecera y el layout de claves-valor, manteniendo los 882 tensores byte a byte idénticos al original. Tercero, la conversión a Strata mediante las herramientas `qwen4_split_gguf.py` e `iq_pack.py --compat-bf16 --experts-bin`, que genera una vista de tronco de 40 capas y un binario de expertos separado para la maquinaria de caché de expertos, PLE y prompt cache del motor.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4.
- Razonamiento y matemáticas: capacidades propias del base, no documentadas ni verificadas en esta release.
- Generación de código: presumible a partir del base, sin benchmarks publicados en la información disponible.
- Modo "uncensored": la abliteración elimina los rechazos aprendidos, por lo que responde a peticiones que el modelo original declinaría.
- Tool calling / function calling: no confirmado explícitamente en la model card; depende del template del base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: prompt cache de hasta 48k tokens con reutilización de 45k, caché adaptativa de expertos y PLE (probablemente "prompt-level experts" o similar, no aclarado) en el motor Strata.

## Casos de uso

- Servicio de un MoE de 35B en GPU de consumo: con el GGUF reparado y offload parcial de expertos, se puede servir en una RTX 5070 Ti de 16 GB con 32 GB de RAM a 38 tok/s en llama.cpp, lo que permite prototipado local de un modelo grande sin clúster.
- Despliegue de alto throughput con Strata: usando el pack y el perfil de servicio, la caché adaptativa de expertos alcanza 124,7 tok/s en caliente con una tasa de acierto superior al 95%, adecuado para cargas interactivas sostenidas en una sola máquina.
- Procesamiento de documentos largos: la prompt cache reutiliza hasta 45k de 48k tokens con un prefill de unos 2.800 tok/s, útil para pipelines de resumen o extracción sobre contextos extensos repetidos.
- Investigación sobre alineación y abliteración: el modelo permite estudiar el efecto de la eliminación de direcciones de rechazo en los pesos, comparando comportamiento con el base no modificado.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido que el modelo base rechazaría por sus políticas, con la advertencia de que la calidad y la seguridad no están garantizadas.
- Reproducción de fallos de empaquetado GGUF: la release documenta un caso real de GGUF sin merges BPE y su reparación, útil como referencia para quien depure errores de carga de vocabulario en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de serving medidas en una RTX 5070 Ti de 16 GB con 32 GB de RAM y el motor Strata 0.1.77:

| Metrica | Valor medido |
|---|---|
| Throughput en frío (llama.cpp, offload parcial) | 38 tok/s |
| Throughput en frío (Strata) | ~60 tok/s |
| Throughput en caliente (Strata, acierto >95%) | 124,7 tok/s sostenido |
| Reutilizacion de prompt cache | 45k de 48k tokens |
| Velocidad de prefill | ~2.800 tok/s |

## Requisitos de hardware

- VRAM: el Q4_K_M completo ocupa 34 GB, por lo que no cabe entero en una GPU de 16 GB; requiere offload de expertos a RAM.
- RAM: al menos 32 GB para el layout de expertos en RAM descrito; el repo completo pesa 57,8 GB.
- GPU recomendadas: RTX 5070 Ti 16 GB (medida por el autor), RTX 4090 24 GB, A100 40/80 GB, H100 para residencia completa en VRAM.
- GPU de consumo: sí, en tarjetas de 16 GB o más con offload parcial; en 24 GB se reduce el tráfico a RAM.
- Despliegue: llama.cpp (familia GGUF), motor Strata con el pack y `profile-example.json`; vLLM, TGI u Ollama no están confirmados para este formato.
- Latencia y throughput: 38 tok/s en llama.cpp y hasta 124,7 tok/s en Strata en caliente, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CyberNeurova-Qwen4-35B-A3B-abliterated-Strata | 35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF + pack Strata |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache-2.0 | safetensors oficial |
| cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF (upstream) | 35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF (con fallo de tokenizer) |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterado: los rechazos de seguridad han sido eliminados de los pesos, por lo que puede generar contenido dañino, ilegal o sesgado sin filtro; no es apto para producción orientada al usuario final sin moderación externa.
- Redistribución no oficial: el autor no es Qwen ni cyberneurova; no hay garantía de integridad más allá de la verificación declarada de los 882 tensores byte a byte idénticos.
- Fallo upstream conocido: el GGUF original no cargaba en llama.cpp por falta de merges BPE; esta release lo corrige, pero otras copias del upstream siguen afectadas.
- Riesgo de alucinación: inherente al modelo base y no evaluado en esta release; la abliteración puede aumentar la confianza en respuestas incorrectas.
- Idiomas y contexto oficiales no documentados en la model card; la cifra de 48k corresponde a la prompt cache del motor, no necesariamente a la ventana nativa.
- Throughput medido en hardware concreto (RTX 5070 Ti, 32 GB RAM, Strata 0.1.77); no extrapolable sin validación.
- Compatibilidad limitada: el pack Strata solo funciona con el motor Strata; el GGUF requiere una build de llama.cpp que acepte el tokenizer reparado.
- Sin descargas ni likes en el momento de la consulta: ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliteratemeeeeee/CyberNeurova-Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Abliteración upstream: https://huggingface.co/cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF
