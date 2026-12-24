# goodbadwolf/DeepSeek-V4.1-Flash-1214-UD-IQ3_S.Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ3_S.Basalt es un empaquetado en formato Basalt de una cuantizacion IQ3_S del checkpoint DeepSeek-V4.1-Flash-1214, publicado por el usuario goodbadwolf. No se trata de un modelo entrenado desde cero, sino de una conversion de los shards GGUF producidos por Unsloth al formato nativo de Basalt, un runtime de inferencia open source. El pack integra tres componentes: los pesos del modelo cuantizados a IQ3_S, el borrador DSpark para decodificacion especulativa y el proyector vision en BF16.

El modelo base, DeepSeek-V4.1-Flash-1214, es un checkpoint publicado por DeepSeek orientado a tareas de razonamiento y generacion de texto con soporte multimodal. Esta ficha se centra en el artefacto cuantizado y en su despliegue practico con Basalt, que permite servir el modelo en configuracion multi-GPU heterogenea (una RTX PRO 6000 Blackwell Max-Q junto a una RTX 4090 como GPU peer).

La relevancia de este pack es que reduce un modelo de gran tamano a aproximadamente 433 GB, lo que permite ejecutarlo en hardware de estacion de trabajo con dos GPUs y memoria de sistema, a velocidades de entre 103 y 116 tokens/s segun la longitud del prompt. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de atencion y capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens de ventana configurada en el motor Basalt |
| Tipos de cuantizacion | IQ3_S (pesos principales), Q8_0 (borrador DSpark), BF16 (proyector vision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt (pack unico de 433,21 GB; deriva de shards GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del checkpoint original DeepSeek-V4.1-Flash-1214, mas alla de que es un modelo de DeepSeek con capacidad multimodal. El pack publicado por goodbadwolf contiene tres artefactos convertidos: los ocho shards del GGUF UD-IQ3_S de Unsloth fusionados en un unico archivo Basalt, el borrador `dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf` que habilita decodificacion especulativa, y el proyector multimodal `mmproj-BF16.gguf` que permite lectura de imagenes. Ademas se incluye una tabla Engram dentro del pack.

No se dispone de datos sobre volumen de entrenamiento, composicion del dataset, ni si el modelo original recibio alineamiento mediante RLHF o DPO. Tampoco se detalla la innovacion tecnica interna del modelo base; lo destacable en este artefacto es la integracion de decodificacion especulativa (DSpark) y vision en un unico archivo compatible con el runtime Basalt.

## Capacidades

- Generacion de texto en ventanas de contexto de hasta 1.048.576 tokens.
- Razonamiento configurable: el motor Basalt permite ajustar `reasoning-effort` (en el ejemplo se usa "high").
- Comprension de imagenes mediante el proyector BF16, con el ajuste `"vision": "dynamic"`.
- Decodificacion especulativa mediante el borrador DSpark en Q8_0, que acelera la generacion.
- Concurrencia de hasta 4 peticiones simultaneas (`max-running: 4`) y una cache de conversacion de 8.192 MiB con 16 slots.
- Capacidades de agentes, tool calling o function calling: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo "thinking" explicito o etiquetas think: no disponible.

## Casos de uso

- **Analisis de documentos extensos con imagenes**: con una ventana de hasta 1.048.576 tokens y vision integrada, el modelo puede procesar contratos, informes tecnicos o articulos acompanados de figuras y diagramas en una sola peticion sin fragmentacion previa.
- **Investigacion multimodal en estacion de trabajo**: equipos con una Blackwell Max-Q y una RTX 4090 pueden ejecutar localmente un modelo de gran tamano con vision y razonamiento, evitando depender de APIs externas para datos sensibles.
- **Generacion asistida con razonamiento de alto esfuerzo**: el ajuste `reasoning-effort: high` en Basalt permite configurar tareas de analisis logico o matematico donde interesa mas calidad que latencia, con soporte de hasta 4 peticiones concurrentes.
- **Procesamiento por lotes de textos largos**: con generacion de 103,9 tokens/s a 15k tokens de prompt y 116,5 tokens/s a 64k tokens, el pack es apto para resumen o extraccion de informacion sobre documentos de decenas de miles de tokens.
- **Punto de servicio local con cache de conversacion**: la configuracion de 16 slots de cache de 8192 MiB permite atender sesiones conversacionales multi-turno en un servidor local accesible via HTTP (puerto 8080 en el ejemplo).
- **Integracion en pipelines de conversion de cuantizaciones**: el repositorio incluye el script `tools/basalt_attach_vision.py` y documentacion para reproducir la conversion, util para equipos que generan packs Basalt a partir de GGUF de Unsloth.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son mediciones de velocidad de generacion, realizadas en la version solo texto antes de anadir el proyector:

| Longitud de prompt | Generacion de texto |
|---|---:|
| 15k tokens | 103,9 tokens/s |
| 64k tokens | 116,5 tokens/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **VRAM del pack completo con vision**: aproximadamente 78,9 GiB en la RTX PRO 6000 Blackwell Max-Q, 22,1 GiB en la RTX 4090 y 145,0 GiB de RAM del sistema.
- **GPU recomendadas**: RTX PRO 6000 Blackwell Max-Q como GPU principal y RTX 4090 como peer; el ejemplo usa `--gpu 0,1 --gpu-mode peer`. El max-Q por si sola no puede ejecutar el pack sin spill a NVMe o agotar la RAM disponible.
- **GPU de consumo**: una unica RTX 4090 (24 GB) no puede alojar el pack; solo participa como GPU auxiliar aportando unos 22 GiB.
- **Almacenamiento**: al menos 434 GB de disco para el archivo de 433,21 GB.
- **Despliegue**: runtime Basalt (build Linux con `PEER_ADA=ON`), revision `f5c69f9` del repositorio. La model card no menciona vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: 103,9-116,5 tokens/s con longitud de prompt de 15k-64k; medicion realizada sin proyector vision.

## Comparativa con modelos similares

| Aspecto | DeepSeek-V4.1-Flash-1214-UD-IQ3_S.Basalt | DeepSeek-V4.1-Flash-1214 (original) | Unsloth DeepSeek-V4.1-Flash-1214-GGUF |
|---|---|---|---|
| Formato | Pack Basalt | Checkpoint DeepSeek | GGUF UD-IQ3_S (8 shards) |
| Tamano | 433,21 GB | no disponible | no disponible |
| Vision | Si (proyector BF16) | no disponible | Si (proyector incluido) |
| Decodificacion especulativa | Si (DSpark Q8_0) | no disponible | Si (borrador DSpark) |
| Contexto | 1.048.576 tokens en Basalt | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Runtime | Basalt | no disponible | llama.cpp y derivados |

No hay otros modelos comparables claramente identificados en la informacion disponible.

## Limitaciones y advertencias

- La conversion del proyector de vision no ha sido benchmarking de velocidad; el rendimiento con vision activada no esta medido.
- El max-Q por si sola no ejecuta el pack: se requiere la GPU peer, spill a NVMe o RAM del sistema.
- El script de rollback de vision (`--undo`) queda documentado como no funcional con la revision de Basalt indicada; se debe conservar el pack original solo texto para poder volver.
- El script `basalt_attach_vision.py` edita su entrada in situ; es obligatorio trabajar sobre una copia escribible fuera de la cache de Hugging Face.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados del modelo base.
- No hay datos publicados de benchmarks de calidad que permitan validar el impacto de la cuantizacion IQ3_S frente al modelo original.
- La repeticion de conversion requiere la revision exacta `f5c69f9bddbebbe9815453dbf360bdae56c4b703` del repositorio Basalt y el SHA-256 del proyector; discrepancias invalidan el proceso.
- La licencia MIT se declara con copyright de DeepSeek (2023), pero no se aclaran restricciones adicionales para uso comercial derivadas del checkpoint original.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/goodbadwolf/DeepSeek-V4.1-Flash-1214-UD-IQ3_S.Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion GGUF y proyector de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f
- Notas del borrador DSpark: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/blob/d84dcdef7b153330554f89c54070152486b12b8f/dspark/README.md
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Script original de vision (repositorio Nebulae): https://github.com/goodbadwolf/nebulae/blob/af042c60eab416f399525520626e3659676c27d5/hex/scripts/basalt_attach_vision.py
