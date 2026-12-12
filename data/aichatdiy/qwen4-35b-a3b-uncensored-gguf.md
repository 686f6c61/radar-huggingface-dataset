# aichatdiy/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen4-35B-A3B-uncensored, una variante sin censura (edición de ablación direccional, atribuida a Shrike) derivada de la familia Qwen4. El repositorio lo publica el usuario aichatdiy y está pensado para ejecución local mediante llama.cpp, LM Studio u otros motores compatibles con GGUF, con una tabla de recomendaciones por VRAM que va desde 8 GB hasta configuraciones de CPU pura.

El modelo es de tipo MoE (mezcla de expertos) con 35B de parámetros nominales y 3B activos por token, según la nomenclatura A3B del nombre. El dato real de parámetros en safetensors asciende a 56.376.690.560 (unos 56,4B), lo que sugiere que el total del modelo base es mayor que el indicado en el nombre; conviene tratar esa discrepancia con cautela. La licencia declarada es Apache 2.0.

Su relevancia actual radica en que ofrece pesos cuantizados listos para consumo con decodificación especulativa mediante cabezas MTP (multi-token prediction), soporte de visión a través de un proyector multimodal y una familia paralela con tabla n-gram a precisión q8_0. Está orientado a desarrolladores que quieren desplegar un modelo conversacional grande en hardware de consumo o en servidores modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (35B totales, 3B activos según nomenclatura A3B); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (dato real en safetensors); nombre comercial indica 35B |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible (la model card menciona duplicar la capacidad de contexto con KV cache q8_0, pero no cifra el máximo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS; familia engram_Q8 con tabla n-gram q8_0 |
| Idiomas soportados | no disponible (la model card incluye sección en chino, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; cabezas draft MTP Q8_0 y Q4_0; proyector mmproj para visión |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo MoE con 35B de parámetros totales y 3B activos, aunque el recuento real en safetensors (56,4B) no coincide con esa cifra, por lo que la arquitectura exacta y el reparto de expertos no pueden confirmarse. El modelo base es una edición "uncensored" mediante ablación direccional, una técnica de modificación de pesos orientada a eliminar direcciones de activación asociadas a rechazos, atribuida a Shrike.

El repositorio incluye cabezas MTP para decodificación especulativa, lo que implica que el modelo base fue entrenado con objetivos de predicción multi-token. También incluye un proyector multimodal (mmproj, ~1 GB) que habilita entrada de imágenes. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, con formato compatible con endpoints de chat.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4.
- Entrada de imágenes mediante el proyector mmproj incluido en el repositorio.
- Decodificación especulativa con cabezas MTP, que según la model card aporta aproximadamente 1,3x de velocidad con profundidad 2.
- Cuantización de KV cache a q8_0 para duplicar la capacidad de contexto con pérdida de calidad calificada como insignificante.
- Comportamiento sin censura por ablación direccional, orientado a reducir rechazos en dominios restringidos.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con 16-24 GB de VRAM: con Q4_K_M o Q5_K_M y KV cache q8_0 se obtienen entre 30 y 70 tok/s según la tabla del autor, suficiente para chat interactivo multi-turno.
- Despliegue en portátiles con GPU de 8-12 GB y 32 GB de RAM: la variante IQ4_XS de la familia engram permite 15-35 tok/s, viable para prototipado y uso personal.
- Procesamiento por lotes en CPU: con IQ4_XS o Q4_K_M y 64 GB de RAM se alcanzan 8-15 tok/s, adecuado para tareas asíncronas de generación o resumen donde la latencia no es crítica.
- Análisis de imágenes con el proyector mmproj: descripción de capturas, extracción de texto de documentos escaneados o asistencia sobre diagramas, siempre que el motor GGUF soporte entrada multimodal.
- Investigación sobre alineación y censura: la edición por ablación direccional permite estudiar cómo se comporta el modelo ante prompts que el base rechazaría, en entornos controlados de evaluación.
- Servicio de inferencia con decodificación especulativa: integración en llama.cpp con las cabezas draft para reducir latencia en aplicaciones de chat de baja concurrencia.
- Fine-tuning o evaluación comparativa de cuantizaciones: el repositorio ofrece cinco niveles de cuantización más la familia engram, útil para medir el impacto de la compresión en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta cifras de throughput estimado por configuración de hardware:

| Configuración | Cuantización recomendada | Rendimiento esperado |
|---|---|---|
| 8 GB VRAM + 32 GB RAM | IQ4_XS engram_Q8 | 15-25 tok/s |
| 12 GB VRAM + 32 GB RAM | IQ4_XS engram_Q8 | 20-35 tok/s |
| 16 GB VRAM + 32 GB RAM | Q4_K_M engram_Q8 | 30-50 tok/s |
| 24 GB VRAM + 32 GB RAM | Q5_K_M engram_Q8 | 45-70 tok/s |
| 32 GB+ VRAM + 64 GB RAM | Q6_K | 50-80 tok/s |
| Solo CPU, 64 GB+ RAM | IQ4_XS o Q4_K_M | 8-15 tok/s |

## Requisitos de hardware

- VRAM estimada: desde 8 GB con IQ4_XS (31,2 GB de fichero, con descarga parcial a RAM) hasta 32 GB o más con Q6_K (51,3 GB) o Q8_0 (60 GB).
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M; A100 o H100 para Q8_0 y despliegues con concurrencia; GPUs de 16 GB como RTX 4080 para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q5_K_M y en GPUs de 16 GB con Q4_K_M; en 8-12 GB requiere offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp, LM Studio (con KV Cache Quantization), y cualquier runtime compatible con GGUF y cabezas MTP; no se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: ver tabla de la sección anterior; la decodificación especulativa con `--spec-draft-n-max 2` añade aproximadamente 1,3x de velocidad según el autor.
- Recomendación del autor: activar siempre KV cache q8_0 (`-ctk q8_0 -ctv q8_0`) para duplicar contexto con pérdida mínima.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-GGUF | 35B nominales (56,4B reales en safetensors) | 3B | no disponible | Apache 2.0 | GGUF | Variante sin censura con MTP y visión |
| Qwen4-35B-A3B-uncensored-engram-GGUF | mismos | 3B | no disponible | Apache 2.0 | GGUF | Misma base con tabla n-gram q8_0; recomendada por el autor |
| Qwen4-35B-A3B-uncensored (base) | 35B nominales | 3B | no disponible | Apache 2.0 | safetensors | Pesos sin cuantizar del que derivan ambas |
| Otros modelos MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks para comparar rendimiento |

## Limitaciones y advertencias

- La edición "uncensored" por ablación direccional elimina rechazos de forma deliberada; el modelo puede generar contenido dañino, ilegal o inseguro sin filtros. No es apto para aplicaciones de cara al público sin capas de moderación adicionales.
- Riesgo elevado de alucinación y de afirmaciones no verificadas, agravado por la modificación de pesos, que puede degradar la calibración del modelo base.
- Discrepancia entre el nombre (35B) y el recuento real de parámetros (56,4B); conviene verificar el tamaño efectivo antes de planificar hardware.
- No se declara la longitud máxima de contexto ni la lista de idiomas soportados; el rendimiento multilingüe es incierto.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza sin censura traslada al desplegador toda la responsabilidad legal y de cumplimiento.
- El repositorio ocupa 360,8 GB; la descarga de cuantizaciones individuales va de 31,2 GB (IQ4_XS) a 60 GB (Q8_0).
- El autor recomienda la familia engram_Q8 sobre las variantes base de este repositorio, lo que sugiere que estas últimas pueden tener menor fidelidad en la tabla n-gram.
- No hay resultados de benchmarks publicados, por lo que la calidad real frente al modelo base no está cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored
- Familia engram_Q8: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-engram-GGUF
- llama.cpp (motor de inferencia GGUF): no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
