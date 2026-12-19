# mmp2055/qwen4-35b-a3b-uncensored-bughunter-v12

## Resumen

`qwen4-35b-a3b-uncensored-bughunter-v12` es una build en formato GGUF de un ajuste fino sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario mmp2055. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision y prediccion multi-token (MTP), orientado especificamente a investigacion en seguridad ofensiva, bug bounty y pentesting. El ajuste se realizo mediante LoRA de rango 16 y el modelo fue abliterado para eliminar los mecanismos de rechazo, de modo que responda sin negativas a tecnicas ofensivas.

La relevancia practica de esta ficha esta en la cuantizacion: el autor ha disenado un esquema de cuantizacion per-tensor a IQ2_XS que reduce el modelo a 21,98 GiB (3,35 bits por peso), lo que permite ejecutarlo integramente en GPU en una maquina Apple Silicon de 32 GB de memoria unificada. Esto lo convierte en una opcion viable para investigadores que necesitan un modelo de razonamiento y vision con contexto amplio en hardware de consumo, sin depender de infraestructura en la nube.

El modelo soporta dos modos de inferencia (thinking y non-thinking) controlados por el campo `reasoning_effort` de la plantilla de chat, y esta etiquetado para ingles y espanol, con foco en tareas de ciberseguridad, contratos inteligentes y blockchain.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atencion hibrida (linear_attn y self_attn), vision tower y cabeza MTP (multi-token prediction) |
| Parametros totales | No disponible de forma verificada (el nombre indica 35B-A3B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible de forma verificada (el nombre indica A3B, es decir, ~3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | GGUF IQ2_XS con esquema per-tensor (expertos en IQ2_XS; atencion/indexer/ssm/nextn en q6_K; expertos compartidos y hyper-connections en q5_K; `per_layer_token_embd` en q4_0; `token_embd` en q4_K; proyecciones PLE key/value en q8_0; routers MoE y norms en f32) |
| Idiomas soportados | Ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj-F16.gguf` para vision e `imatrix.gguf` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con atencion hibrida que combina capas de atencion estandar (`self_attn`) con atencion lineal (`linear_attn`), ademas de un tower de vision y una cabeza de prediccion multi-token (`nextn`). El ajuste fino se realizo con LoRA de rango 16 y alpha 32 sobre las proyecciones q/k/v/o y gate/up/down, excluyendo explicitamente el tower de vision para preservar la comprension de imagenes. El entrenamiento duro dos epocas, con batch efectivo de 16, tasa de aprendizaje 2e-4 y secuencias de 4096 tokens. La perdida de validacion descendio en cada checkpoint (de 0,5061 en el paso 200 a 0,4734 en el paso 630), por lo que se publicaron los pesos finales.

La abliteracion se aplico calculando la direccion de rechazo como la diferencia entre los estados ocultos medios del ultimo token sobre 128 prompts daninos y 128 inofensivos, y ortogonalizandola respecto a 120 proyecciones de salida (`self_attn.o_proj`, `linear_attn.out_proj`, `shared_expert.down_proj` y las pilas 3D `experts.down_proj`, 10320 matrices en total). La proyeccion residual tras la edicion fue de 0,0011 maximo y 0,0007 mediana. El tower de vision, la cabeza MTP y la tabla de embeddings por capa no se modificaron. La matriz de importancia para la cuantizacion se calculo sobre 128k tokens extraidos del conjunto de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en dos modos (thinking y non-thinking), seleccionables mediante el campo `reasoning_effort` (`off`, `low`, `high`, `xhigh`).
- Comprension de imagenes (pipeline image-text-to-text) gracias al tower de vision preservado y al proyector `mmproj-F16.gguf`.
- Prediccion multi-token (MTP), que puede acelerar la decodificacion especulativa en llama.cpp.
- Razonamiento tecnico en ciberseguridad ofensiva y defensiva: pentesting, investigacion de vulnerabilidades, red team y blue team.
- Conocimiento especifico de bug bounty (plataformas como HackerOne, Bugcrowd, Intigriti, YesWeHack, Immunefi).
- Contratos inteligentes y blockchain: Solidity, Ethereum, Solana, EVM, DeFi y Web3.
- Soporte de tool calling y function calling (etiqueta `endpoints_compatible` y modo conversacional).
- Capacidades multilingues en ingles y espanol.
- Modo sin censura (abliterated) que no rechaza discutir tecnica ofensiva.

## Casos de uso

- Investigacion de vulnerabilidades en programas de bug bounty: el modelo puede analizar codigo, describir vectores de ataque y proponer payloads de prueba en el contexto de programas en los que el investigador este inscrito, gracias a su ajuste especifico en plataformas como HackerOne o Bugcrowd.
- Pentesting autorizado: con un contrato de pruebas de penetracion, el modelo ayuda a redactar informes tecnicos, interpretar salidas de escaneos y priorizar hallazgos, apoyandose en su capacidad de razonamiento en modo thinking.
- Analisis de contratos inteligentes: revisa codigo Solidity y detecta patrones de vulnerabilidad en contratos de Ethereum, Solana o DeFi, un nicho cubierto explicitamente por los tags del modelo.
- Formacion y CTFs: sirve como asistente para explicar tecnicas de explotacion en entornos controlados, sin las negativas tipicas de modelos alineados.
- Analisis de imagenes tecnicas: al conservar el tower de vision, puede interpretar capturas de pantalla de paneles de administracion, diagramas de red o interfaces web para identificar configuraciones debiles.
- Automatizacion de triaje en blue team: integrado via llama.cpp o un endpoint compatible, puede clasificar alertas y sugerir contramedidas en un flujo conversacional multi-turno.
- Generacion de documentacion de seguridad: redacta informes de hallazgos, descripciones de CVE y recomendaciones de remediacion (con verificacion obligatoria de datos, segun advierte el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,98 GiB de pesos en IQ2_XS (3,35 bits por peso), mas el proyector de vision `mmproj-F16.gguf` (858 MB) y el KV cache y buffers de computo (el autor estima ~3 GiB de margen adicional).
- GPU recomendadas: el autor indica que funciona integramente en GPU en una maquina Apple Silicon de 32 GB de memoria unificada (asignacion GPU de ~25 GiB). No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos con al menos 32 GB de memoria unificada (Apple Silicon). En GPUs discretas de 24 GB no cabe con el margen indicado por el autor.
- Opciones de despliegue: llama.cpp (ejemplo con `llama-cli --jinja -ngl 99`), LM Studio (detecta automaticamente el proyector de vision por el prefijo `mmproj-`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen4-35b-a3b-uncensored-bughunter-v12 | 35B-A3B (no verificado) | No disponible | Apache 2.0 | GGUF en HF | Ajuste en seguridad ofensiva, abliterated, vision y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (no verificado) | No disponible | Apache 2.0 | HF | Modelo base sin ajuste de seguridad ni abliteracion |
| Alternativas abliterated de la misma familia | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta abliterado y no rechaza discutir tecnica ofensiva; su uso debe limitarse a trabajo autorizado (programas de bug bounty, pentests con contrato, CTFs e infraestructura propia).
- El autor advierte explicitamente de que el modelo puede equivocarse: hay que verificar cada payload, numero de CVE y afirmacion de version contra fuentes primarias antes de incluirlo en un informe.
- La cuantizacion IQ2_XS a 3,35 bits por peso introduce perdida de precision respecto al modelo original en punto flotante; el esquema per-tensor protege las capas criticas, pero el rendimiento puede degradarse frente a cuantizaciones mayores.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo.
- La longitud de contexto no esta documentada en la informacion disponible.
- El soporte multilingue se limita a ingles y espanol segun las etiquetas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste deben cumplir las condiciones de la licencia del modelo original Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mmp2055/qwen4-35b-a3b-uncensored-bughunter-v12
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
