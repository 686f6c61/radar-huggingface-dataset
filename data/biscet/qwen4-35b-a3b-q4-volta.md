# biscet/Qwen4-35B-A3B-Q4-VOLTA

## Resumen

Qwen4-35B-A3B-Q4-VOLTA es una cuantizacion GGUF en Q4_K_M de un merge de modelos derivados de Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario biscet en Hugging Face y su proposito concreto es reducir las mezclas involuntarias de idioma (code-switching) entre ingles y ruso durante la generacion, manteniendo la calidad de redaccion en ingles y de generacion de codigo.

El modelo parte de Swift-Qwen4-35B-A3B-GGUF y le aplica dos adaptadores LoRA ya fusionados en los pesos: LangLeak v1 (orientado a corregir fugas de idioma) y Russian Fix (orientado a mejorar el ruso). El resultado es un unico artefacto GGUF de aproximadamente 37,8 GB en el repositorio, con licencia Apache 2.0 y soporte declarado para ingles y ruso. La model card reporta una evaluacion propia de 100 prompts donde la mezcla de idioma en ruso baja de 6/18 a 0/18 respecto al Swift Q4_K_M original.

Su relevancia practica es acotada pero clara: para despliegues en llama.cpp con requisitos bilingues ingles-ruso estrictos, ofrece una alternativa ya cuantizada y con los adaptadores fusionados, evitando tener que aplicar LoRA en tiempo de carga. No es un modelo nuevo desde cero, sino una receta de merge y cuantizacion reproducible sobre una base Qwen4 MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags `qwen4-moe` y `moe`; incluye `mtp` (multi-token prediction) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la nomenclatura del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (segun la denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor indica que el repo contiene la variante Q4 |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard; cargar el primer shard y mantener el segundo en la misma carpeta) |
| Modalidad | Image-text-to-text (pipeline declarado), con tags de razonamiento y conversacional |
| Tamano del repositorio | 37,8 GB |
| Metodo de cuantizacion | imatrix (tag `imatrix`) |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B-GGUF, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA, 0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA (merge) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas de mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Los tags del repositorio mencionan `mtp` (multi-token prediction), un mecanismo de prediccion de varios tokens por paso que puede acelerar la decodificacion. El pipeline declarado es image-text-to-text, aunque la model card no detalla el componente de vision ni su configuracion.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si la base Qwen4 empleo RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se reproducen en esta ficha. Lo que si documenta el autor es el proceso de construccion: se parte de Swift-Qwen4-35B-A3B-GGUF, se le fusionan los adaptadores LangLeak v1 y Russian Fix, y el resultado se cuantiza a Q4_K_M con imatrix. La model card advierte explicitamente de que ambos LoRA ya estan aplicados, por lo que volver a cargarlos duplicaria su efecto. La innovacion principal, por tanto, no es arquitectonica sino de post-procesado de pesos: un merge orientado a suprimir el code-switching ingles-ruso.

## Capacidades

- Generacion de texto conversacional en ingles y ruso, con control mejorado de la mezcla de idiomas.
- Razonamiento y respuestas multi-paso (tags `reasoning`).
- Generacion y explicacion de codigo, con preservacion de mensajes de error e identificadores originales al explicar trazas en otro idioma.
- Capacidad multimodal declarada a traves del pipeline image-text-to-text (entrada de imagen y texto).
- Soporte de conversacion multi-turno (tag `conversational`).
- Capacidad multilingue limitada a ingles y ruso segun la model card.
- No se documenta soporte de tool calling o function calling en la informacion disponible.
- No se documenta modo thinking explicito, aunque los tags de razonamiento estan presentes.

## Casos de uso

- Atencion al cliente bilingue ingles-ruso: el modelo mantiene el idioma de la conversacion sin saltos involuntarios, algo critico cuando el cliente escribe en ruso y recibe respuestas tecnicas con terminos en ingles. La evaluacion del autor muestra 0/18 mezclas en ruso frente a 6/18 del Swift base.
- Soporte tecnico con trazas de error: al explicar un traceback de Python en ruso, el modelo conserva los mensajes de error y los identificadores originales en ingles, tal como describe la model card. Util en equipos de desarrollo con documentacion en ingles y usuarios en ruso.
- Generacion de codigo en pipelines de desarrollo: la evaluacion reporta 19/20 en pruebas de Python en ingles y 14/14 en ruso, lo que lo hace apto para asistencia de codigo en entornos bilingues.
- Despliegue local en llama.cpp: al ser un GGUF Q4_K_M con adaptadores ya fusionados, se integra directamente en llama.cpp, Ollama o servidores compatibles sin necesidad de aplicar LoRA en tiempo de carga.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y resumir texto de capturas o documentos escaneados en ingles o ruso.
- Evaluacion de calidad de traduccion: util como generador de referencia en tareas de traduccion tecnica ingles-ruso, donde la fidelidad de identificadores y mensajes de error es un requisito.
- Investigacion sobre mitigacion de code-switching: el merge y la evaluacion de 100 prompts sirven como punto de partida reproducible para estudiar tecnicas de fusion de LoRA contra fugas de idioma.

## Benchmarks y rendimiento

La model card publica una evaluacion propia de 100 prompts ejecutados una vez por configuracion, con 12 muestras de redaccion y seis explicaciones de codigo por idioma. No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la informacion disponible.

| Modelo | RU · mezcla (↓) | EN · cirilico (↓) | Python RU | Python EN | Hechos | Copia |
|---|---|---|---|---|---|---|
| Q4-VOLTA | 0/18 | 0/18 | 14/14 | 19/20 | 20/20 | 8/8 |
| Swift + 2 LoRA | 0/18 | 0/18 | 14/14 | 18/20 | 20/20 | 8/8 |
| Swift Q4_K_M | 6/18 | 0/18 | 14/14 | 18/20 | 20/20 | 8/8 |

La mejora principal de Q4-VOLTA frente al Swift Q4_K_M es la eliminacion de mezclas de idioma en ruso (6/18 a 0/18), con una mejora marginal en Python en ingles (18/20 a 19/20). Frente a Swift con los dos LoRA aplicados por separado, el resultado es equivalente en mezcla y ligeramente mejor en Python en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 37,8 GB en Q4_K_M, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM) para cargar los pesos completos. Con offload parcial a RAM es posible ejecutarlo en equipos con menos VRAM, a costa de latencia.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs profesionales con 40-48 GB o mas para carga completa en VRAM. En consumer, una RTX 4090 (24 GB) no permite cargar todo el modelo en VRAM y requerira offload a RAM del sistema.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB o menos; si es viable con offload parcial usando llama.cpp y RAM suficiente (64 GB o mas recomendable).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF. vLLM y TGI no son opciones directas para este artefacto GGUF sin conversion previa a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con aproximadamente 3B parametros activos, el throughput por token deberia ser favorable frente a un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4-VOLTA | 35B-A3B (56,4B en metadatos) | No disponible | RU mezcla 0/18; EN cirilico 0/18; Python 19/20 y 14/14 | Apache 2.0 | GGUF en Hugging Face |
| Swift-Qwen4-35B-A3B-GGUF | 35B-A3B | No disponible | RU mezcla 6/18; EN cirilico 0/18; Python 18/20 y 14/14 | No disponible en la informacion | GGUF en Hugging Face |
| Swift + LangLeak + Russian Fix (LoRA en carga) | 35B-A3B | No disponible | RU mezcla 0/18; EN cirilico 0/18; Python 18/20 y 14/14 | No disponible en la informacion | Requiere aplicar LoRA en tiempo de carga |

La comparativa se limita a las variantes de la misma familia presentes en la model card; no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada es propia del autor, con 100 prompts y una sola pasada por configuracion; no sustituye a benchmarks estandar y tiene un tamano de muestra reducido.
- El modelo solo declara soporte para ingles y ruso; el comportamiento en otros idiomas, incluido el espanol, no esta documentado.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de veracidad mas alla de la prueba de "Hechos" (20/20) del autor.
- Los adaptadores LangLeak v1 y Russian Fix ya estan fusionados; volver a aplicarlos duplica su efecto y puede degradar el modelo.
- El repositorio es multishard: es obligatorio cargar el primer shard y mantener el segundo en la misma carpeta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales no detallados en la informacion disponible; conviene revisar la licencia del modelo original.
- El pipeline declarado es image-text-to-text, pero no se documenta la arquitectura del componente de vision ni sus limitaciones.
- No hay informacion sobre longitud de contexto, por lo que no se puede garantizar el rendimiento en conversaciones o documentos largos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA
- Perfil del autor: https://huggingface.co/biscet
- SOURCES.md: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA/blob/main/SOURCES.md
- USAGE.md: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA/blob/main/USAGE.md
- Licencia: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA/blob/main/LICENSE
- Licencia del modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Modelo base Swift-Qwen4-35B-A3B-GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA LangLeak fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Russian Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
