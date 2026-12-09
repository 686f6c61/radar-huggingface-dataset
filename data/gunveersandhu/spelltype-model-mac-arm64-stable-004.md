# gunveersandhu/spelltype-model-mac-arm64-stable-004

## Resumen

SpellType model 004 es un ajuste fino (finetune) del modelo base allenai/OLMo-2-0425-1B, desarrollado por el usuario gunveersandhu como artefacto de inferencia para SpellType, una aplicacion nativa de macOS de codigo abierto que ofrece autocompletado de texto en local sobre Apple Silicon. El modelo no se distribuye como pesos sueltos en formato estandar de Hugging Face, sino como un archivo ZIP de 1,68 GB que contiene los pesos ya convertidos y cuantizados para MLX, junto con la licencia Apache 2.0 y la atribucion correspondiente.

La adaptacion se realizo mediante LoRA sobre el OLMo 2 1B (revision a1847dff35000b4271fa70afc5db10fd29fedbdf), fusionando despues los pesos adaptados en el modelo final y exportandolos con cuantizacion afin de 8 bits y tamano de grupo 64 para el runtime MLX de Apple. El objetivo concreto es la continuacion de texto en crudo mientras el usuario escribe, es decir, prediccion de siguiente fragmento de texto para autocompletado en el propio editor, no un asistente conversacional general.

Su relevancia es acotada pero clara: demuestra un flujo completo de adaptacion de un modelo abierto de 1B parametros a un caso de uso de productividad en escritorio, con despliegue totalmente local en hardware de consumo Apple y licencia permisiva. El repositorio no incluye pipeline declarado, no tiene descargas registradas y la informacion publica sobre entrenamiento, datos y evaluacion es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de OLMo 2 1B), ajustada con LoRA y fusionada |
| Parametros totales | 1B (modelo base allenai/OLMo-2-0425-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (exportacion MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (archivo ZIP con carpeta `model` y checksum SHA-256) |

## Arquitectura y entrenamiento

El modelo parte de OLMo 2 1B de Allen Institute for AI, un transformer decoder-only de aproximadamente mil millones de parametros. Sobre esa base se aplico una adaptacion LoRA entrenada con ejemplos de escritura sintetica redactados por humanos, segun indica la model card. Los pesos de la adaptacion se fusionaron en los pesos del modelo base, de modo que el artefacto final no requiere cargar adaptadores por separado.

La exportacion se realizo para MLX con cuantizacion afin de 8 bits y tamano de grupo 64, un formato pensado para ejecucion eficiente en el framework MLX de Apple sobre chips de la familia M. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifica la longitud de contexto efectiva tras el ajuste.

## Capacidades

- Continuacion de texto en crudo (raw text continuation) orientada a autocompletado mientras el usuario escribe.
- Prediccion de siguiente fragmento de texto en ingles, entrenada con ejemplos de escritura sintetica.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en el editor de macOS: el modelo se integra en la app SpellType para sugerir continuaciones de texto mientras el usuario escribe, aprovechando su naturaleza de modelo de continuacion y su ejecucion local.
- Escritura asistida sin conexion: al ejecutarse en local sobre Apple Silicon, permite sugerencias de texto en entornos sin red o con requisitos de privacidad estrictos, sin enviar contenido a terceros.
- Prototipado de funciones de autocompletado: desarrolladores que quieran experimentar con sugerencias inline en aplicaciones macOS pueden reutilizar el artefacto MLX y el codigo de SpellType como referencia.
- Redaccion de borradores cortos en ingles: la continuacion de texto resulta util para completar frases y parrafos en tareas de escritura rapida donde no se requiere razonamiento complejo.
- Evaluacion de flujos de cuantizacion MLX: sirve como ejemplo practico de exportacion de un modelo de 1B con cuantizacion 8-bit y group size 64 para medir latencia y calidad en hardware Apple.
- Base para ajustes especificos de dominio: al estar bajo Apache 2.0 y derivar de OLMo 2 1B, puede servir como punto de partida para adaptaciones LoRA adicionales en tareas de escritura concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 1B cuantizado a 8 bits con group size 64, el artefacto ocupa aproximadamente 1,68 GB en disco; la memoria unificada necesaria para inferencia es del orden de unos pocos GB, aunque no se publica una cifra exacta.
- GPU recomendadas: Apple Silicon (familia M1, M2, M3, M4) por el uso del runtime MLX; no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU discretas por el formato MLX.
- Opciones de despliegue: MLX y la aplicacion SpellType para macOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| SpellType model 004 | 1B | no disponible | Apache 2.0 | MLX (8-bit) | Finetune de OLMo 2 1B para autocompletado en macOS |
| allenai/OLMo-2-0425-1B | 1B | no disponible en esta ficha | Apache 2.0 | safetensors y otros | Modelo base sin ajuste; uso general |
| Modelos de autocompletado comerciales | no disponible | no disponible | propietaria | API en la nube | No comparables en licencia ni despliegue local |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; el autocompletado en castellano no esta garantizado.
- Entrenado con ejemplos sinteticos de escritura, lo que puede introducir sesgos de estilo y reducir la diversidad de las sugerencias.
- Riesgo de alucinacion y de continuaciones incoherentes, especialmente fuera del dominio de escritura para el que fue ajustado.
- No esta pensado como asistente conversacional ni para razonamiento complejo, codigo o matematicas.
- La longitud de contexto efectiva no esta documentada, lo que dificulta planificar su integracion en flujos con contexto largo.
- El artefacto se distribuye como ZIP con checksum; es necesario verificar el SHA-256 y conservar el recibo de instalacion oculto junto a los archivos del modelo.
- Aunque la licencia es Apache 2.0, conviene revisar la atribucion incluida en el archivo y las condiciones del modelo base OLMo 2.
- Repositorio con cero descargas y muy poca validacion externa: la calidad del ajuste no esta respaldada por evaluaciones publicas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gunveersandhu/spelltype-model-mac-arm64-stable-004
- Descarga del modelo (ZIP): https://huggingface.co/gunveersandhu/spelltype-model-mac-arm64-stable-004/resolve/main/spelltype-model-mac-arm64-stable-004.zip
- Checksum SHA-256: https://huggingface.co/gunveersandhu/spelltype-model-mac-arm64-stable-004/resolve/main/spelltype-model-mac-arm64-stable-004.zip.sha256
- Codigo fuente y guia de configuracion de SpellType: https://github.com/gunveer-sandhu/SpellType-OpenSource/blob/main/docs/model.md
- Release v1.0.20 en GitHub: https://github.com/gunveer-sandhu/SpellType-OpenSource/releases/tag/v1.0.20
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
