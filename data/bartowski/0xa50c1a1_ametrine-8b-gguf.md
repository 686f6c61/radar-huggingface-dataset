# bartowski/0xA50C1A1_Ametrine-8B-GGUF

## Resumen

Ametrine-8B es un ajuste fino (fine-tune) orientado a rol y escritura creativa de Ministral 3 8B Instruct 2512, el modelo de instrucciones de 8B de Mistral AI. El modelo parte de una variante "abliterated" (con los mecanismos de rechazo eliminados) del modelo base y se ha entrenado sobre datos de rol y escritura, lo que da lugar a un modelo de chat vision-lenguaje pensado para conversaciones de rol y chat creativo. Lo publica el usuario 0xA50C1A1 y esta ficha corresponde a la cuantizacion GGUF realizada por bartowski con llama.cpp.

El modelo tiene aproximadamente 8.489.553.920 parametros (unos 8,5B) y soporta entrada de texto e imagen cuando se acompaña del fichero mmproj correspondiente. La cuantizacion se ha generado con llama.cpp release b13501 usando imatrix, y la licencia declarada es Apache 2.0. Su relevancia practica reside en que ofrece un modelo de 8B con capacidades multimodales y de conversacion sin filtros de contenido, ejecutable en GPU de consumo gracias a las cuantizaciones de 4 a 6 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Ministral 3 8B Instruct 2512, variante abliterated) |
| Parametros totales | 8.489.553.920 (~8,5B; la model card indica 9B para el checkpoint fuente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, IQ3_M, Q3_K_L, Q3_K_M (lista truncada en la informacion disponible) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion de bartowski); modelo base en safetensors en el repositorio original |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Ministral 3 8B Instruct 2512, modelo de instrucciones de 8B de Mistral AI. Segun la model card, se construye sobre una variante "abliterated" del base (con los mecanismos de rechazo eliminados) y se entrena sobre datos de rol y escritura. Los datasets referenciados en los metadatos son `0xA50C1A1/MiniMax-M3.1-Flash-WritingPrompts` y `0xA50C1A1/DeepSeek-V4.1-Flash-Charcards-Roleplay`. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

La cuantizacion GGUF se ha generado con llama.cpp release b13501 aplicando imatrix. La model card indica que no se emplea decodificacion especulativa. El soporte multimodal (imagen) requiere el fichero mmproj asociado, que no aparece detallado en la informacion disponible. El formato de prompt documentado es `<s>[SYSTEM_PROMPT]{system_prompt}[/SYSTEM_PROMPT][INST]{prompt}[/INST]`, con una variante que incluye `[AVAILABLE_TOOLS]...[/AVAILABLE_TOOLS]` para definiciones de herramientas.

## Capacidades

- Generacion de texto conversacional orientada a rol y escritura creativa.
- Entrada multimodal de imagen (image-text-to-text) cuando se usa el fichero mmproj.
- Soporte de tool calling / function calling mediante el bloque `[AVAILABLE_TOOLS]` en el prompt.
- Conversacion multi-turno con system prompt configurable.
- Modelo "uncensored" (abliterated): no aplica rechazos de contenido por defecto.
- Capacidad de seguir instrucciones de sistema y de rol definido por el usuario.
- No se documentan capacidades de razonamiento extendido, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Chat de rol interactivo: el modelo esta ajustado especificamente sobre datos de rol y charcards, por lo que mantiene personajes y estilo conversacional en sesiones multi-turno con system prompt.
- Escritura creativa y generacion de ficcion: entrenado sobre WritingPrompts, resulta adecuado para continuar relatos, generar dialogos y desarrollar escenas.
- Asistentes de personaje en aplicaciones de entretenimiento: al ser "uncensored", permite personajes con personalidad sin rechazos por defecto, util en plataformas de rol.
- Prototipado local en GPU de consumo: las cuantizaciones Q4_K_M (5,39 GB) y Q5_K_M (6,45 GB) permiten ejecutar el modelo en tarjetas de 8-12 GB de VRAM con llama.cpp.
- Descripcion de imagenes en contexto conversacional: con el fichero mmproj, puede recibir imagenes como entrada para chat multimodal (image-text-to-text).
- Integracion con herramientas mediante function calling: el formato de prompt con `[AVAILABLE_TOOLS]` permite exponer funciones (por ejemplo, consulta de precios) en el flujo de conversacion.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF ejecutable localmente con llama.cpp, los datos no salen del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del fichero GGUF, sin contar KV cache ni mmproj):
  - bf16: 16,99 GB
  - Q8_0: 9,03 GB
  - Q6_K: 7,42 GB
  - Q5_K_M: 6,45 GB
  - Q4_K_M: 5,39 GB
  - IQ4_XS: 4,83 GB
  - Q3_K_M: 4,16 GB
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, las cuantizaciones Q4-Q5 encajan en GPU de consumo de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y las de mayor precision en GPU de 16-24 GB.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o inferiores (5,39 GB o menos) en tarjetas de 8 GB o mas, dejando margen para contexto y mmproj.
- Opciones de despliegue: llama.cpp (release b13501 usado para cuantizar), y por formato GGUF compatible con Ollama y otros runners basados en llama.cpp. vLLM y TGI no estan confirmados para este GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ametrine-8B (esta ficha) | ~8,5B | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en HF (bartowski), base en 0xA50C1A1/Ametrine-8B |
| Ministral 3 8B Instruct 2512 (base) | ~8B | no disponible | no disponible | no disponible en esta ficha | modelo base de Mistral AI |
| Alternativas de rol de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los datos disponibles.

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): no aplica rechazos de contenido, lo que implica riesgo de generar contenido inapropiado o danino; requiere moderacion externa en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un ajuste fino sobre datos de rol y escritura, puede priorizar coherencia narrativa sobre precision factual.
- Idioma: solo se declara ingles (`en`); el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible; no se debe asumir una ventana concreta sin consultar el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (Ministral 3 8B Instruct 2512) puede tener sus propios terminos; conviene verificar la licencia del base antes de uso comercial.
- Multimodalidad: la entrada de imagen requiere el fichero mmproj, no incluido en la lista de ficheros mostrada; sin el, el modelo funciona solo con texto.
- Datos de entrenamiento y evaluacion escasos: no hay informacion sobre tokens, composicion del dataset ni benchmarks, lo que dificulta estimar calidad en tareas fuera de rol y escritura.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/0xA50C1A1_Ametrine-8B-GGUF
- Modelo base: https://huggingface.co/0xA50C1A1/Ametrine-8B
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/0xA50C1A1_Ametrine-8B-GGUF/blob/main/0xA50C1A1_Ametrine-8B-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usada: https://github.com/ggml-org/llama.cpp/releases/tag/b13501
- Dataset WritingPrompts: https://huggingface.co/datasets/0xA50C1A1/MiniMax-M3.1-Flash-WritingPrompts
- Dataset Charcards-Roleplay: https://huggingface.co/datasets/0xA50C1A1/DeepSeek-V4.1-Flash-Charcards-Roleplay
