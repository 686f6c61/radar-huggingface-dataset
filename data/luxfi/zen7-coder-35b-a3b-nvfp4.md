# luxfi/zen7-coder-35b-a3b-nvfp4

## Resumen
Zen 7 Coder 35B-A3B NVFP4 es una variante cuantizada en NVFP4 de un modelo de mezcla de expertos (MoE) especializado en ingenieria de software y programacion agentica, dentro de la familia Zen 7 de Zen LM. El modelo declara 35.000 millones de parametros totales con 3.000 millones activos por token, y esta derivado de `zenlm/zen7-35b-a3b-nvfp4` mediante la fusion de 57 tensores densos especialistas sobre el backbone MoE compartido. La edicion publicada por `luxfi` se presenta como "Lux Network Edition", una distribucion derivada del maestro canonico `zenlm/zen7-coder-35b-a3b-nvfp4` orientada a nodos L0/L1 de Lux Network, atestacion post-cuantica e inferencia verificable on-chain.

El modelo se distribuye exclusivamente en pesos NVFP4 (formato FP4 de NVIDIA) en `safetensors`, con un repositorio de 46,9 GB repartido en ocho ficheros (siete shards de pesos y un fichero de pesos de recurrencia complementario). La longitud de contexto declarada en la configuracion es de 1.048.576 posiciones. Su relevancia actual radica en combinar un MoE de gran ventana con cuantizacion FP4 nativa, lo que reduce el coste de despliegue en inferencia respecto a un modelo denso equivalente y facilita su integracion en pipelines de agentes de codigo con llamadas a herramientas (MCP) y flujos multi-paso.

La licencia es Apache 2.0 y el pipeline declarado en Hugging Face es `image-text-to-text`, aunque la model card se centra en capacidades de codigo y agentes. El modelo esta etiquetado como multilingue con ingles como idioma principal declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | 35 000 millones (35B), segun la denominacion del modelo |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | 1 048 576 posiciones (segun `config.json`) |
| Tipos de cuantizacion | NVFP4 / FP4 (cuantizacion con ModelOpt); pesos almacenados en 4 bits con escalas |
| Idiomas soportados | Ingles y multilingue (sin listado cerrado de idiomas en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (7 shards cuantizados en NVFP4 + `extras/zen7_loop_weights.safetensors`) |
| Tamano del repositorio | 46,9 GB (46 902 465 956 bytes en 8 ficheros) |
| Tensores en los shards | 124 267 tensores |
| Pipeline declarado | `image-text-to-text` |
| Modelo base | `zenlm/zen7-coder-35b-a3b-nvfp4` (finetune) |
| Derivado de | `zenlm/zen7-35b-a3b-nvfp4` |

## Arquitectura y entrenamiento
La arquitectura es una mezcla de expertos hibrida de 40 capas con 256 expertos enrutados y 8 activos por token, lo que da lugar a una relacion de activacion de aproximadamente 3B sobre 35B parametros. La configuracion incluye `ple_layer_ids = [2]`, lo que indica la presencia de capas de embedding posicional o de proyeccion adicionales en la capa 2, y una ventana maxima de 1.048.576 posiciones. Sobre el backbone MoE compartido se han fusionado 57 tensores densos especialistas ("specialist delta") que adaptan el modelo generalista al dominio de ingenieria de software.

Los pesos se cuantizan a NVFP4 con NVIDIA ModelOpt, un esquema de 4 bits con escalas de bloque pensado para aceleracion en GPUs NVIDIA de ultima generacion. El repositorio incluye ademas un fichero de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24 549 824 bytes) que sugiere un mecanismo de reutilizacion de capas o estado recurrente complementario al transformer MoE; la model card no detalla su funcion operativa. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles del proceso de ajuste especialista.

## Capacidades
- Generacion de codigo y asistencia a la programacion: el modelo esta etiquetado como especialista en `coding` y `software-engineering`.
- Razonamiento agentico multi-paso: orientado a flujos de agentes que requieren planificacion y ejecucion iterativa.
- Soporte de llamadas a herramientas y MCP: la etiqueta `mcp` indica integracion con Model Context Protocol para function calling y acceso a herramientas externas.
- Conversacion multi-turno: pipeline `conversational` declarado en las etiquetas.
- Capacidad multimodal de entrada: el pipeline `image-text-to-text` sugiere procesamiento conjunto de imagen y texto, aunque la model card no detalla el alcance de la vision.
- Capacidad multilingue: etiqueta `multilingual`, con ingles como idioma principal.
- Pesos de recurrencia complementarios: fichero `zen7_loop_weights.safetensors` incluido en el repositorio.
- Atestacion e inferencia verificable: la edicion Lux Network menciona atestacion post-cuantica e inferencia verificable on-chain para nodos L0/L1.

## Casos de uso
- Asistentes de programacion en IDE: el modelo puede completar y refactorizar codigo con contexto de hasta 1.048.576 posiciones, lo que permite incluir repositorios completos o multiples ficheros en la ventana sin truncar.
- Agentes autonomos de ingenieria de software: con soporte de MCP y function calling, puede orquestar herramientas (ejecucion de tests, lectura de ficheros, llamadas a APIs) en bucles multi-paso para tareas como correccion de bugs o generacion de parches.
- Revision de codigo automatizada en CI/CD: integrado como servicio via vLLM o Hanzo Engine, puede analizar diffs y PRs, ejecutar comprobaciones con herramientas y emitir comentarios estructurados antes del merge.
- Generacion de codigo en produccion: la cuantizacion NVFP4 reduce el coste por token y el consumo de memoria, lo que hace viable servir el modelo en GPUs NVIDIA con soporte FP4 para cargas de autocompletado y generacion bajo demanda.
- Atencion al cliente tecnica especializada: la ventana larga y la capacidad conversacional permiten mantener historiales extensos de incidencias, documentacion y registro de errores en un mismo contexto.
- Migracion y modernizacion de bases de codigo legacy: el contexto de un millon de tokens facilita analizar repositorios grandes y proponer transformaciones coherentes entre modulos.
- Inferencia verificable en redes distribuidas: la edicion Lux Network esta pensada para nodos L0/L1 con atestacion post-cuantica, util en escenarios que requieren trazabilidad del calculo.
- Procesamiento de documentacion tecnica con imagenes: el pipeline `image-text-to-text` permite incorporar diagramas de arquitectura o capturas de errores junto al texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench), `zenlm.io/witness` (diagnosticos `Cl(4,1)` y Cayley-Dickson) y `proofs.hanzo.ai` (pruebas formales verificadas por maquina), pero no incluye cifras en el repositorio.

| Benchmark | Resultado | Notas |
|---|---|---|
| HIP-0311 SEI v1.0 | no disponible | Enlace externo en la model card |
| RSI Bench | no disponible | Enlace externo en la model card |
| MMLU | no disponible | — |
| HumanEval | no disponible | — |
| GSM8K | no disponible | — |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 46,9 GB en disco en NVFP4; el requisito real de VRAM depende del runtime, del tamano de lote y del uso de KV cache. La informacion proporcionada no permite calcularlo con rigor.
- GPU recomendadas: el formato NVFP4 requiere GPUs NVIDIA con soporte nativo FP4 (generacion Blackwell); no se especifican modelos concretos en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible. La cuantizacion FP4 limita la ejecucion nativa a GPUs NVIDIA compatibles; las tarjetas consumer sin soporte FP4 requeririan de-cuantizacion o conversiones no documentadas.
- Opciones de despliegue: Hanzo Engine (`hanzo-engine serve -m luxfi/zen7-coder-35b-a3b-nvfp4 --port 36905`) y vLLM (`vllm serve luxfi/zen7-coder-35b-a3b-nvfp4 --trust-remote-code`). No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Verificacion de integridad: el repositorio incluye `SHA256SUMS` y recomienda fijar la revision con `--revision <full-commit-sha>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| luxfi/zen7-coder-35b-a3b-nvfp4 | 35B totales / 3B activos | 1.048.576 | NVFP4 | Apache 2.0 | Edicion Lux Network, derivada de `zenlm/zen7-coder-35b-a3b-nvfp4` |
| zenlm/zen7-coder-35b-a3b-nvfp4 | 35B totales / 3B activos | no disponible | NVFP4 | no disponible | Maestro canonico del que deriva esta edicion |
| zenlm/zen7-35b-a3b-nvfp4 | 35B totales / 3B activos | no disponible | NVFP4 | no disponible | Modelo generalista del que deriva el coder |
| Otras alternativas MoE coder | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; no hay evaluacion publicada de sesgos.
- Riesgo de alucinacion: no cuantificado. Al ser un modelo orientado a codigo, existe riesgo de generar APIs, funciones o dependencias inexistentes.
- Limitaciones de idioma: el ingles es el unico idioma declarado explicitamente; la etiqueta `multilingual` no viene acompanada de un listado de idiomas ni de evaluacion por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a `NOTICE` para atribuciones de terceros y exige conservar avisos; conviene revisar `NOTICE` antes de redistribuir.
- Cuantizacion NVFP4: la perdida de precision frente al modelo en BF16 no esta documentada con evaluaciones comparativas, por lo que no se puede garantizar paridad de calidad en tareas sensibles.
- Soporte de hardware restringido: NVFP4 requiere GPUs NVIDIA compatibles con FP4, lo que limita el despliegue en flotas heterogeneas.
- Dependencia de codigo remoto: los comandos de despliegue usan `--trust-remote-code`; esto implica ejecutar codigo del repositorio, con el riesgo que conlleva.
- Alcance de parametros no verificado: el aviso de Hugging Face indica que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Madurez y adopcion: el modelo figura con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicacion muy reciente y sin validacion de la comunidad.
- Detalles de entrenamiento ausentes: no se documentan datos, proceso de entrenamiento ni evaluacion independiente; las afirmaciones sobre atestacion post-cuantica y pruebas formales dependen de enlaces externos no verificados en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/luxfi/zen7-coder-35b-a3b-nvfp4
- Modelo base canonico: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Modelo generalista de origen: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- SHA256SUMS: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/NOTICE
- Licencia: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/LICENSE
- Benchmarks: https://zenlm.io/benchmarks
- Diagnosticos y witness: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Lux Network: https://lux.network
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
