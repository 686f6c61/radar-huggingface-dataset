# Enndeee/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4-Dense8-Infernix

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4-Dense8-Infernix es un artefacto de pesos cuantizados en formato nativo Infernix, derivado del modelo Qwen4 de 35B parametros totales con arquitectura MoE (35B-A3B, es decir, aproximadamente 3B parametros activos por token). Lo publica el usuario Enndeee y se distribuye bajo licencia Apache 2.0. No es un checkpoint de Transformers, ni un directorio GGUF, ni pesos para vLLM o SGLang: es un unico fichero `.infernix` pensado para el motor C++/CUDA propietario Infernix.

La cadena de derivacion es explicita: parte de `ukisai/Swift-Qwen4-35B-A3B`, pasa por la variante sin censura `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` y culmina en esta conversion NVFP4 Dense8 orientada a GPUs NVIDIA Blackwell. El artefacto incluye los componentes nativos de vision y MTP (multi-token prediction) del modelo original, y declara una configuracion que anuncia hasta 1.048.576 posiciones de contexto, si bien el contexto utilizable dependera de la VRAM disponible y del plan de residencia de expertos.

Su relevancia es doble: por un lado demuestra el pipeline de cuantizacion NVFP4 para modelos MoE grandes en hardware Blackwell; por otro, ilustra el ecosistema de variantes "uncensored/heretic" que eliminan los rechazos del modelo base. El repositorio pesa 23,6 GB y no incluye la tabla Engram/PLE, que se distribuye como volumen separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con vision y MTP, formato Infernix |
| Parametros totales | 35B (segun denominacion del modelo; no disponible el desglose exacto) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | Hasta 1.048.576 posiciones anunciadas; el contexto util depende de VRAM, formato KV y residencia de expertos |
| Tipos de cuantizacion | NVFP4 Dense8 (unica variante publicada en este repo) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` nativo (23.562.877.184 bytes / 21,95 GiB); tabla Engram/PLE separada en `.ngram` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con aproximadamente 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un denso del mismo tamano. Esta version concreta no introduce un fine-tune nuevo: segun la model card, el artefacto solo aplica la representacion cuantizada NVFP4 Dense8 y las ediciones upstream de la variante Heretic. Incorpora de forma nativa los componentes de vision (pipeline image-text-to-text) y de prediccion multi-token (MTP), que el motor Infernix puede usar como backend especulativo para decodificacion acelerada.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo original. La innovacion tecnica destacable es la cuantizacion NVFP4 (formato de 4 bits con escala por bloque) optimizada para las unidades tensor de NVIDIA Blackwell, junto con el esquema Dense8 y la separacion de la tabla Engram/PLE en un volumen externo que puede residir en RAM del sistema o transmitirse desde disco mediante una cache acotada.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Procesamiento de imagenes: pipeline image-text-to-text con ruta de vision nativa activable mediante `--vision`.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Variante sin censura (Heretic): comportamiento alineado para reducir rechazos en contenido que el modelo base filtraria.
- Servidor compatible con API OpenAI: expone `/v1/models` y `/v1/chat/completions`.
- Gestion de memoria en reposo: liberacion de VRAM entre peticiones configurable.
- Soporte de contexto largo segun configuracion (hasta 1.048.576 posiciones anunciadas, sujeto a VRAM).
- No se documenta soporte explicito de tool calling ni de razonamiento multi-paso con agentes en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones con GPU Blackwell: el formato NVFP4 Dense8 esta disenado para aprovechar las unidades tensor de cuarta generacion, permitiendo servir un MoE de 35B en una sola GPU de gama alta con residencia de expertos planificada por el motor.
- Asistentes conversacionales multilingues EN/ZH: el modelo cubre ambos idiomas de forma nativa, adecuado para atencion al cliente o soporte tecnico bilingue con contexto largo.
- Procesamiento de documentos con imagenes: la ruta de vision permite extraer informacion de capturas, diagramas o formularios en flujos de digitalizacion.
- Generacion creativa sin filtros: la variante Heretic esta pensada para escritura de ficcion, guiones o contenido donde el modelo base aplicaria rechazos, siempre bajo responsabilidad del operador.
- Investigacion sobre cuantizacion NVFP4: util como referencia para medir el impacto de la cuantizacion de 4 bits en modelos MoE con vision y MTP.
- Servicio local con API OpenAI: integrable en herramientas que ya consumen el estandar `/v1/chat/completions`, con liberacion de VRAM entre peticiones para compartir GPU con otras cargas.
- Experimentacion con decodificacion especulativa MTP: permite evaluar ganancias de throughput frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA Blackwell (el artefacto NVFP4 requiere soporte de ese formato; la model card cita CUDA 13.4 o superior).
- VRAM estimada: el fichero de pesos ocupa 21,95 GiB, por lo que se necesita al menos esa capacidad mas el espacio para cache KV (formato int8 recomendado), residencia de expertos y margen de trabajo; el total real depende del contexto planificado.
- Componente adicional: la tabla Engram/PLE en FP8 ocupa 20,48 GB (19,08 GiB) y puede residir en RAM del sistema o transmitirse desde disco.
- No cabe en GPUs de consumo convencionales de gama media; se orienta a aceleradores Blackwell de gama alta o profesional.
- Opciones de despliegue: exclusivamente el motor Infernix (`infernix-serve.exe`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Parametros de ejecucion relevantes: `--max-context auto`, `--kv-dtype int8`, `--spec mtp`, `--draft-tokens auto`, `--vision`, `--ngram-residency ram|volume`.
- Latencia y throughput: no disponibles; dependen de la build de Infernix y de la GPU concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Infernix NVFP4) | 35B totales, ~3B activos | Hasta 1.048.576 anunciado | `.infernix` / Infernix | Apache 2.0 | Solo Blackwell, requiere volumen Engram separado |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Checkpoint original | No disponible en la informacion | Modelo fuente sin cuantizar |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales, ~3B activos | No disponible | No disponible | No disponible en la informacion | Variante sin censura intermedia |
| yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix | 35B totales, ~3B activos | No disponible | `.infernix` / Infernix | No disponible en la informacion | Release hermana que aporta la tabla Engram compartida |

## Limitaciones y advertencias

- Dependencia total del motor Infernix: no funciona con Transformers, vLLM, llama.cpp, Ollama ni TGI, lo que limita portabilidad y soporte comunitario.
- Requiere hardware NVIDIA Blackwell y CUDA 13.4 o superior; no hay ruta para GPUs anteriores.
- El contexto maximo anunciado (1.048.576) es teorico: el contexto real depende de VRAM, formato KV y residencia de expertos.
- La tabla Engram/PLE no esta incluida; sin el volumen `.ngram` compatible el modelo no funciona, y hay que descargarlo de otro repositorio.
- Variante "uncensored/heretic": elimina rechazos de seguridad, con el riesgo asociado de generar contenido danino, sesgado o inexacto; el operador asume la responsabilidad del filtrado posterior.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Solo ingles y chino documentados; el rendimiento en castellano no esta verificado.
- Repositorio sin descargas ni likes en el momento de la consulta, sin benchmarks publicados ni validacion externa.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar las condiciones de las variantes intermedias antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enndeee/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4-Dense8-Infernix
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic intermedia: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Release hermana con tabla Engram: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix
- Tabla Engram en FP8 (`.ngram`): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix/blob/main/Qwen4-35B-A3B-NVFP4-Infernix.ngram
- Tabla Engram BF16 en GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/engram/Qwen4-35B-A3B-engram-BF16.gguf_file
- Repositorio del motor Infernix: https://github.com/Enndee/Infernix-sleep-reseed/tree/codex/qwen4-idle-offload-release
- Guia de servido de Infernix: https://github.com/Enndee/Infernix-sleep-reseed/blob/codex/qwen4-idle-offload-release/docs/serving.md
