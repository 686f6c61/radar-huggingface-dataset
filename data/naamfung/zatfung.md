# NaamFung/ZatFung

## Resumen

ZatFung es una familia de cuantizaciones GGUF derivadas de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de aproximadamente 101.400 millones de parametros totales, publicada por el usuario NaamFung en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada para inferencia local: toma dos linajes de cuantizacion ya existentes (Swift-1.5 con base IQ3_S y Unsloth Dynamic 3.1 con base UD-IQ3_XXS) y aplica una poda selectiva de expertos, reduciendo los 512 expertos originales a entre 192 y 384 por capa segun la variante. El objetivo declarado es preservar la calidad en cargas de trabajo de chino long-form y codigo real (Zig, Go, Rust, C++), a costa de un tamano de repositorio muy elevado (400,4 GB en total, con variantes individuales de 48 a 66 GiB).

La relevancia de esta publicacion es practica: ofrece un abanico de compromisos calidad/tamano medidos con una metrica explicita de "desviacion en conjunto de retencion" (holdout deviation), que cuantifica el porcentaje de rutas de salida alteradas respecto al modelo original de 512 expertos. La variante UD 384E alcanza un 1,44 % de desviacion con 66,12 GiB, mientras que la Swift 192E sube al 8,59 % con 48,39 GiB. El modelo incluye ademas un codificador visual BF16 (0,85 GiB), plantillas de chat con prefijo de razonamiento en chino simplificado y tradicional, y cabezas MTP opcionales para decodificacion especulativa.

El contexto, la licencia exacta mas alla de la etiqueta "qwen" y los detalles de entrenamiento original no estan documentados en la informacion disponible; esta ficha se limita a lo que la model card y los metadatos declaran.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM y atencion (por los nombres de tensores: attention, SSM, router, expertos) y tabla PLE (per-layer token embedding) |
| Parametros totales | 101.407.105.920 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (serie Swift), UD-IQ3_XXS con mezcla por capa IQ2_S / IQ3_XXS / IQ3_S / IQ4_XS / IQ4_NL / Q2_0 (serie Unsloth Dynamic) |
| Idiomas soportados | chino (zh), ingles (en), codigo |
| Licencia | "other" con license_name "qwen" |
| Formato de pesos | GGUF (multi-shard, 2 o 3 ficheros por variante) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 48 capas y 512 expertos por capa en el modelo original, segun se deduce de la descripcion de la poda ("48 capas, cada una con 384 expertos distintos"). Los nombres de tensores mencionados en la model card (attention, SSM, router, expertos, PLE) sugieren una topologia hibrida que combina atencion con capas de espacio de estados, aunque no se detalla la proporcion ni el mecanismo exacto. Destaca una tabla de embedding por capa (PLE, `per_layer_token_embd.weight`) de 160 x 320.001.536 elementos, que ocupa 26,82 GiB y es identica en todas las variantes, lo que impone un suelo de ~48 GiB al modelo mas pequeno.

No hay informacion sobre el entrenamiento original de Qwen3.8-Flash-Next: no se documentan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o fases de alineamiento. La model card indica que el linaje pasa por una variante "abliterated" (SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF), es decir, con las direcciones de rechazo suprimidas mediante ablation, lo que afecta al comportamiento del modelo en dominios sensibles. La innovacion tecnica de esta publicacion es la poda de expertos con preservacion byte a byte de los bloques supervivientes (sin recuantizar) y la medicion de la desviacion resultante en un conjunto de retencion, ademas de la inclusion de cabezas MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta "conversational").
- Razonamiento con modo de pensamiento: las plantillas incluyen prefijo de razonamiento ("思考过程：" en simplificado, "思考過程：" en tradicional).
- Generacion de codigo en lenguajes de sistemas: la model card cita explicitamente Zig, Go, Rust y C++ como cargas objetivo.
- Resolucion de problemas algoritmicos y tareas de nivel de repositorio.
- Escritura creativa long-form en chino (novela, con enfasis en estabilidad de estilo y coherencia de contexto largo).
- Entrada de imagenes mediante el codificador visual `mmproj-Qwen3.8-Flash-Next-BF16.gguf` (0,85 GiB), que se empareja con el modelo principal.
- Decodificacion especulativa opcional mediante cabezas MTP independientes (5 variantes, 0,4-3,9 GiB).
- Capacidades multilingues limitadas a chino, ingles y codigo segun los metadatos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Desarrollo de codigo en lenguajes de sistemas: el modelo esta ajustado en la seleccion de expertos hacia Zig, Go, Rust y C++, por lo que se usaria como asistente de completado y refactorizacion en proyectos con esos lenguajes, donde la preservacion de sintaxis estricta y semantica de ownership (Rust) o gestion manual de memoria (C++, Zig) es critica.
- Tareas de nivel de repositorio: con una variante de 66 GiB y contexto largo (longitud no documentada), puede mantener coherencia entre multiples ficheros en tareas de migracion o analisis de dependencias, aunque requiere verificar la ventana real de contexto antes de desplegar.
- Generacion de novelas y ficcion long-form en chino: la model card declara ajuste especifico para "chino long-form, novela, estilo estable y contexto coherente", lo que lo hace adecuado para generacion por capitulos con continuidad de personajes y trama.
- Resolucion de problemas algoritmicos: uso como generador de soluciones en plataformas de practica o evaluacion interna, con la salvedad de que la variante "abliterated" puede reducir la fiabilidad de los rechazos en enunciados sensibles.
- Procesamiento de documentos con imagenes: combinando el modelo principal con el mmproj BF16, se pueden extraer y razonar sobre diagramas, capturas de codigo o esquemas tecnicos en flujos de documentacion.
- Inferencia local en estaciones de trabajo con mucha memoria: las variantes de 48-66 GiB estan pensadas para equipos con 64-96 GB de RAM o VRAM unificada, donde llama.cpp puede cargar los shards y servir un asistente privado sin dependencia de la nube.
- Aceleracion con decodificacion especulativa: en despliegues con latencia critica, se pueden acoplar las cabezas MTP para reducir el coste por token, a cambio de gestionar ficheros adicionales de 0,4-3,9 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa aportada es la desviacion en conjunto de retencion respecto al modelo original de 512 expertos:

| Variante | Expertos | Desviacion holdout | Tamano total |
|---|---|---|---|
| ZatFung-Swift-384E-v5 | 384 | 0,88 % | 66,05 GiB |
| ZatFung-Swift-320E-v5 | 320 | 2,27 % | 60,16 GiB |
| ZatFung-Swift-288E-v5 | 288 | 3,18 % | 57,22 GiB |
| ZatFung-Swift-256E-v5 | 256 | 4,55 % | 54,27 GiB |
| ZatFung-Swift-192E-v5 | 192 | 8,59 % | 48,39 GiB |
| ZatFung-Unsloth-Dynamic-3-1-IQ3_XXS-384E-v5 | 384 | 1,44 % | 66,12 GiB |
| ZatFung-Unsloth-Dynamic-3-1-IQ3_XXS-320E-v5 | 320 | no disponible | 60,23 GiB |
| ZatFung-Unsloth-Dynamic-3-1-IQ3_XXS-288E-v5 | 288 | no disponible | 57,29 GiB |

## Requisitos de hardware

- VRAM/RAM estimada: entre 48,39 GiB (Swift 192E) y 66,12 GiB (UD 384E) solo para pesos; hay que sumar la cache KV, el buffer de prefill y, si se usa vision, 0,85 GiB del mmproj.
- GPU recomendadas: no hay datos oficiales. Por tamano, requiere GPU con 80 GB (A100 80GB, H100 80GB) o configuraciones multi-GPU; las variantes de 48-57 GiB podrian caber en una unica A100 80GB dejando margen para KV.
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar ninguna variante completa en VRAM. Es viable el offload parcial a RAM del sistema con llama.cpp, siempre que se disponga de 64-96 GB de RAM y se acepte una penalizacion de latencia.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de shards `-0000N-of-0000M`), y por extension cualquier frontend compatible como Ollama o LM Studio. vLLM y TGI no se mencionan en la informacion disponible para este formato.
- Latencia y throughput: no disponibles. La model card indica cualitativamente que la serie Unsloth Dynamic es mas lenta que la Swift por la fragmentacion de kernels (mezcla IQ2_S/IQ3_XXS/IQ3_S/IQ4_XS/IQ4_NL/Q2_0), y que la latencia depende del motor, longitud de contexto, configuracion de KV y uso de decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZatFung (UD 384E) | 101,4 B totales (MoE, 384 expertos) | no disponible | GGUF IQ3_XXS mixto | "other" (qwen) | Hugging Face, 10.678 descargas |
| SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF (base) | 101,4 B (MoE, 512 expertos) | no disponible | GGUF UD | "other" (qwen) | Hugging Face |
| SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF (base) | 101,4 B (MoE, 512 expertos) | no disponible | GGUF IQ3_S | "other" (qwen) | Hugging Face |
| Qwen3.8-Flash-Next original | no disponible | no disponible | safetensors/BF16 | qwen | Hugging Face |

La comparacion relevante es interna: ZatFung sacrifica entre el 25 % y el 62,5 % de los expertos por capa para reducir el peso de 512 expertos a 192-384, con desviaciones medidas de 0,88 % a 8,59 %. Frente a los repositorios base de SC117, la ventaja es el menor tamano y la seleccion de expertos orientada a chino y codigo; la desventaja es la perdida de rutas y la ausencia de benchmarks de calidad absoluta (MMLU, HumanEval, GSM8K) que permitan comparar con otros modelos de 100 B.

## Limitaciones y advertencias

- El linaje "abliterated" suprime las direcciones de rechazo del modelo original; esto puede degradar la seguridad en produccion y aumentar la probabilidad de contenido no deseado en dominios sensibles.
- La poda de expertos es irreversible: la model card advierte explicitamente que los expertos eliminados no se recuperan ajustando contexto o KV, por lo que elegir una variante pequena penaliza permanentemente la calidad.
- Desviacion medible en las variantes agresivas: 8,59 % en Swift 192E y 3,18 % en 288E, lo que se traduce en degradacion perceptible en uso diario segun el propio autor.
- La serie Unsloth Dynamic es mas lenta que la Swift por la fragmentacion de kernels; no es adecuada si la latencia es un requisito estricto.
- El repositorio pesa 400,4 GB en total; descargar todas las variantes es impractical y hay que seleccionar una sola. Ademas, los shards deben descargarse completos: en la variante 384E la tabla PLE (26,82 GiB) esta en el segundo fichero, lo que rompe la intuicion de "el primer shard es el grande".
- Idiomas: solo chino, ingles y codigo; no hay soporte documentado de castellano ni de otras lenguas.
- Longitud de contexto no documentada: no se puede planificar un despliegue de contexto largo sin verificarla empiricamente.
- Licencia "other" con nombre "qwen": no se detallan terminos de uso comercial en la informacion disponible; hay que consultar la licencia Qwen subyacente antes de desplegar en produccion.
- No hay benchmarks publicados (MMLU, HumanEval, GSM8K) que permitan validar las afirmaciones cualitativas de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NaamFung/ZatFung
- Modelo base Unsloth Dynamic: https://huggingface.co/SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF
- Modelo base Swift-1.5: https://huggingface.co/SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Modelo base adicional citado en metadatos: https://huggingface.co/SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
