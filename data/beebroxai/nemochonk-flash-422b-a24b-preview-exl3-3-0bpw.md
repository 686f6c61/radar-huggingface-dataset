# BeebroxAI/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw es una cuantizacion de 3.06 bits por peso en formato EXL3 del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo Mixture of Experts (MoE) de 422.000 millones de parametros totales y 24.000 millones de parametros activos, desarrollado por Mistral AI junto con NVIDIA a traves de la Nemotron Coalition. La cuantizacion la realizo Mia's AI Lab (Mia-AiLab) con ExLlamaV3 1.7.1, y esta copia la aloja BeebroxAI tras la caida de la pagina original.

El modelo base resuelve el problema de ejecutar inferencia de un MoE de 422B parametros en entornos con VRAM muy limitada: el repositorio ocupa 172,1 GB en disco, con 36 shards de 154,2 GiB en el modelo de texto y un drafter MTP separado de 6,07 GiB. Ademas de reducir el uso de memoria, la cuantizacion mantiene la fidelidad respecto al modelo nativo en MXFP4, con una divergencia KL media de 0,00274 en tokens de asistente y una perplejidad de 1,7048 frente a 1,7046 del modelo original.

Es relevante ahora porque demuestra que la cuantizacion EXL3 es prácticamente transparente en un MoE de este tamano (98,57% de coincidencia en el top-1 y 100% del top nativo dentro del top-5), y porque existe ademas una variante de 1,75 bpw que reduce aun mas la huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral_large5), con drafter MTP |
| Parametros totales | 422B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 24B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible (evaluacion realizada con conversaciones de hasta mas de 2.048 tokens) |
| Tipos de cuantizacion | EXL3 a 3,06 bits por peso (output head a 6 bits), codebook `mul1`; cadena de cuantizacion: nativo MXFP4/BF16 -> EXL3 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | ExLlamaV3 / EXL3 en safetensors (36 shards, 154,2 GiB), mas `model-mtp.safetensors` en MXFP4/BF16 sin cuantizar |

Detalles adicionales del repositorio: creador BeebroxAI, libreria `exllamav3`, pipeline `text-generation`, tamano del repo 172,1 GB, 0 descargas y 0 likes en el momento de la consulta (modelo creado el 24 de diciembre de 2026).

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de tipo `mistral_large5` con 422B parametros totales y 24B activos por token, lo que permite un coste de computo por token equivalente a un modelo denso de ~24B mientras se dispone de la capacidad de parametros de un 422B. Segun la model card, fue preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition, y la cuantizacion nativa del modelo publicado es MXFP4 con pesos BF16 para componentes no cuantizados. El repositorio incluye un drafter MTP (`model-mtp.safetensors`, 6,07 GiB) que sugiere soporte de decodificacion especulativa multi-token.

No se dispone de datos en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La informacion sobre la cuantizacion EXL3 si es concreta: realizada con ExLlamaV3 1.7.1, codebook `mul1`, 3,06 bits por peso de media y 6 bits para el output head; el drafter MTP se mantuvo en sus pesos originales MXFP4/BF16 sin cuantizar. La configuracion de cuantizacion esta en `config.json` (sin la lista de tensores), ya que `quantization_config.json` no estaba disponible en la copia.

## Capacidades

- Generacion de texto autoregresiva para el modelo de 422B con 24B parametros activos.
- Razonamiento y conversacion multi-turno: la evaluacion de la cuantizacion se hizo sobre 204 conversaciones retenidas y 112 conversaciones de mas de 2.048 tokens.
- Decodificacion especulativa gracias al drafter MTP incluido en el repositorio.
- Soporte de contextos largos: no se especifica la ventana oficial, pero la evaluacion incluye conversaciones largas y mide la divergencia KL mas alla de 2.048 tokens.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes, vision o audio: no disponible.
- Capacidades multilingues: no disponible (los idiomas soportados no aparecen en la model card).

## Casos de uso

- Despliegue de un MoE de 422B en hardware de gama alta con memoria restringida: con 154,2 GiB de pesos en EXL3 3.0 bpw, el modelo cabe en un nodo de 4xH100 80GB (320 GB de VRAM agregada) o 2xH200 141GB, mientras que las versiones nativas en MXFP4/BF16 requieren bastante mas memoria. La divergencia KL de 0,00274 indica que la perdida de calidad es despreciable para tareas de generacion.
- Servicio de chat multi-turno con contextos largos: la evaluacion cubre conversaciones de mas de 2.048 tokens y la perplejidad se mantiene virtualmente identica (1,7048 frente a 1,7046), por lo que es apto para asistentes que mantienen historiales extensos.
- Investigacion sobre cuantizacion de MoE enormes: el repositorio publica cifras detalladas de fidelidad frente al modelo nativo, lo que lo convierte en un punto de referencia para comparar estrategias EXL3 frente a GGUF o AWQ en modelos de mas de 400B parametros.
- Inferencia de baja latencia con ExLlamaV3: el formato EXL3 esta disenado para GPU y se combina con el drafter MTP para decodificacion especulativa, lo que permite servir el modelo con el runtime de turboderp en lugar de vLLM.
- Generacion de codigo y tareas tecnicas: aunque no se documentan benchmarks especificos, un MoE con 24B parametros activos y 422B totales esta pensado para cargas de razonamiento y codigo; conviene validar la calidad en el caso concreto antes de produccion, ya que no hay datos publicados en la informacion disponible.
- Evaluacion comparativa de cuantizaciones a distintas tasas de bits: el mismo modelo existe en EXL3 1,75 bpw, lo que permite al usuario elegir el equilibrio memoria/calidad en funcion de su hardware.
- Reproduccion y auditoria: el repositorio incluye `SHA256SUMS` para verificar integridad y conserva `params.json`, `tekken.json` y `LICENSE.md` del repositorio de Mistral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de la cuantizacion frente al modelo nativo en MXFP4, medidas sobre 204 conversaciones retenidas (747.569 tokens):

| Medida | Resultado |
|---|---:|
| Divergencia KL media, tokens de asistente | 0,00274 |
| Mismo token top-1 que el nativo | 98,57% |
| Token top nativo dentro del top-5 | 100,00% |
| Perplejidad nativo -> EXL3 | 1,7046 -> 1,7048 |
| Divergencia KL media mas alla de 2.048 tokens (112 conversaciones) | 0,00241 |

Estas cifras son las publicadas por Mia's AI Lab en la model card original y no han sido verificadas de nuevo por el alojador BeebroxAI. No hay comparativa con modelos de otros autores en la informacion disponible.

## Requisitos de hardware

- Almacenamiento en disco: 172,1 GB en total para el repositorio, de los cuales 154,2 GiB corresponden a los 36 shards del modelo de texto y 6,07 GiB al drafter MTP.
- VRAM para inferencia: los pesos del modelo de texto ocupan 154,2 GiB, a los que hay que sumar el drafter MTP (6,07 GiB) si se usa decodificacion especulativa, el estado KV y los buffers de trabajo. Conviene planificar un margen adicional sobre esos ~160 GiB efectivos.
- Multi-GPU necesaria: el modelo no cabe en una unica GPU de 80 GB. Requiere al menos 2xA100/H100 80GB (160 GB, muy justo) o, preferiblemente, 4xH100/A100 80GB. Tambien puede caber en 2xH200 141GB.
- GPU consumer: no cabe en ninguna GPU de consumo actual (ni 24 GB ni 32 GB ni 48 GB). La variante EXL3 1,75 bpw reduce mucho el peso, pero sigue requiriendo reparto multi-GPU o memoria del sistema con offloading.
- Opciones de despliegue: ExLlamaV3 (runtime nativo recomendado por el formato), con soporte multi-GPU y drafter MTP. No se mencionan otros backends en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota sobre cuantizacion: el aviso del repositorio indica que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM; las cifras validas para memoria son las del repo (154,2 GiB + 6,07 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en reposo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BeebroxAI/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw | 422B totales / 24B activos (no verificado) | EXL3 3,06 bpw | 172,1 GB | no disponible | Mistral 5 Ecosystem Open-Weight | Copia de BeebroxAI, pagina original de Mia-AiLab caida |
| Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw | 422B totales / 24B activos (no verificado) | EXL3 1,75 bpw | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | Anunciada como disponible por Mia-AiLab |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos (no verificado) | MXFP4 / BF16 nativo | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | Repositorio oficial de Mistral AI |

No hay datos de rendimiento comparativos entre estas versiones distintas de la cuantizacion mas alla de las metricas de fidelidad citadas. En la informacion disponible no se describen modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- No existen datos publicados de benchmarks de capacidades (razonamiento, codigo, matematicas, multilingue) para este modelo en la informacion proporcionada: cualquier afirmacion de calidad fuera de las metricas de fidelidad seria especulativa.
- Riesgo de alucinacion: no cuantificado en la documentacion; se trata de un modelo base de generacion de texto sin documentacion de fases de alineacion o RLHF, por lo que conviene aplicar filtros y verificacion en produccion.
- La cuantizacion a 3,06 bpw es muy agresiva en terminos absolutos: aunque la divergencia KL es baja en las conversaciones evaluadas (0,00274), no hay evaluacion en tareas de razonamiento profundo ni en contextos muy largos, y la mayoria de las conversaciones evaluadas estan por debajo de 2.048 tokens.
- El repositorio esta incompleto: falta `quantization_config.json` (incluida la lista de tensores) y las imagenes de la pagina original; la configuracion de cuantizacion solo esta en `config.json`.
- La autoria de la cuantizacion no es de BeebroxAI: la model card aclara que la cuantizacion y su evaluacion son de Mia's AI Lab y que esta es una copia no oficial. El repositorio original `Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw` no abria el 24 de diciembre de 2026.
- Licencia: Mistral 5 Ecosystem Open-Weight License. Las condiciones de uso comercial exigen una licencia separada de Mistral para empresas que ofrezcan el modelo como servicio o que tengan mas de 1.000 millones de dolares de ingresos en 12 meses. Es necesario revisar `LICENSE.md`.
- Idiomas soportados no disponibles: no hay garantia documentada de calidad en castellano u otros idiomas distintos del ingles.
- Contexto maximo no disponible: no debe asumirse una ventana concreta sin consultar la documentacion de Mistral.
- Coste de hardware muy alto: ~160 GiB solo en pesos, lo que excluye GPU de consumo y obliga a despliegue multi-GPU.
- Recuento de parametros sin verificar segun el propio aviso del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeebroxAI/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantizacion original: `Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw` (no accesible el 24 de diciembre de 2026)
- Variante de menor precision: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw
- Organizacion Mia-AiLab: https://huggingface.co/Mia-AiLab
- Organizacion Mistral AI: https://huggingface.co/mistralai
- Organizacion NVIDIA: https://huggingface.co/nvidia
- Implementacion de referencia: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Formato EXL3 y cuantizador (ExLlamaV3, MIT): https://github.com/turboderp-org/exllamav3
- Perfil de turboderp: https://github.com/turboderp-org
- Perfil de BeebroxAI: https://huggingface.co/BeebroxAI
- Descarga: `hf download BeebroxAI/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw --local-dir NemoChonk-Flash-422B-EXL3-3.0bpw`
