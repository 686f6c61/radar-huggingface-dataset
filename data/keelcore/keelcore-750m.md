# KeelCore/KeelCore-750M

## Resumen

KeelCore-750M es un modelo base de tipo encoder-decoder (seq2seq) de 751.889.408 parámetros, publicado por el autor KeelCore. El repositorio de Hugging Face se presenta bajo el identificador `KeelCore/KeelCore-750M`, aunque la model card y los enlaces internos hacen referencia al proyecto con el nombre "Thelivu-750M" y a su autor, Saravanan Arjuna Ravi. El nombre "Thelivu" (தெளிவு) significa "claridad" en tamil.

El modelo se ha preentrenado desde cero sobre prosa en inglés, código fuente y texto de línea de comandos, con una mezcla de denoisingadores UL2. Su propósito principal no es el uso directo como asistente, sino servir de base para adaptadores LoRA: cada capacidad nueva se añade mediante un adaptador pequeño en lugar de entrenar un modelo completo. Un adaptador de rango 16 sobre cada capa lineal entrena 18.287.616 parámetros, el 2,4% del total, manteniendo congelados los pesos base.

La relevancia actual del modelo radica en su enfoque de eficiencia: 752M de parámetros, contexto de 2.048 tokens de entrada y 2.048 de salida, exportación ONNX en int8 para ejecución en dispositivo y navegador, y una arquitectura que permite copiar literalmente fragmentos del texto de entrada (URLs, código, números y nombres) gracias a la atención cruzada del decoder sobre el encoder bidireccional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), base model |
| Parámetros totales | 751.889.408 (embeddings de entrada y salida atados) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada, 2.048 tokens de salida |
| Tipos de cuantización | int8 (exportación ONNX); checkpoint en fp32, entrenado en bf16 mixed precision |
| Idiomas soportados | inglés, código fuente y texto de línea de comandos |
| Licencia | Thelivu License, Version 1.0 (license:other) |
| Formato de pesos | safetensors, ONNX (int8) |
| Capas | 24 encoder + 24 decoder |
| Dimensión del modelo (d_model) | 1.024 |
| Cabezas de atención | 16 cabezas × 64 |
| Feed-forward | 2.816 (GELU con compuerta) |
| Normalización y posiciones | RMSNorm (pre-norm), sesgo de posición relativa con 32 buckets y distancia máxima 128 |
| Vocabulario | 33.728 piezas SentencePiece con byte fallback |
| Checkpoint | Paso 90.000 de 90.000 (el mejor de la ejecución) |
| Fecha de publicación | Octubre de 2026 |

## Arquitectura y entrenamiento

El modelo es un Transformer encoder-decoder clásico. El encoder es bidireccional y lee toda la entrada antes de que empiece la generación; el decoder atiende al encoder mediante atención cruzada en cada paso, lo que permite que una tarea de transformación de texto copie un fragmento de forma literal y preserve URLs, código, números y nombres tal como aparecen escritos. La normalización es RMSNorm en configuración pre-norm, y las posiciones se codifican con sesgo relativo de 32 buckets y distancia máxima de 128.

El preentrenamiento se realizó una sola vez, desde cero, sobre prosa en inglés, código fuente y texto de línea de comandos, con una mezcla de denoisingadores UL2. El modelo se entrena con tres modos de entrada, seleccionados mediante un token de modo: `[S]` para continuar texto, `[R]` para rellenar fragmentos cortos y `[X]` para reconstruir fragmentos largos. En los modos `[R]` y `[X]`, los fragmentos rellenados se marcan con centinelas `<extra_id_N>`. El checkpoint final corresponde al paso 90.000 de 90.000. No se menciona en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; al ser un modelo base, no se ha aplicado ajuste por instrucciones.

## Capacidades

- Generación y continuación de texto en inglés mediante el modo `[S]`.
- Relleno de fragmentos cortos (`[R]`) y reconstrucción de fragmentos largos (`[X]`) con centinelas `<extra_id_N>`.
- Preservación literal de URLs, código, números y nombres en tareas de transformación de texto, gracias a la atención cruzada sobre el encoder bidireccional.
- Procesamiento de código fuente y texto de línea de comandos como parte de su dominio de entrenamiento.
- Base para adaptadores LoRA: un adaptador de rango 16 sobre cada capa lineal entrena 18.287.616 parámetros (2,4% del modelo) con los pesos base congelados.
- Inferencia en dispositivo y en navegador mediante la exportación ONNX en int8.
- No es un modelo de chat ni está ajustado por instrucciones; no soporta tool calling, agentes ni razonamiento multi-paso de forma nativa.
- Capacidades multilingües limitadas al inglés (más código y línea de comandos); no se declaran otros idiomas.

## Casos de uso

- **Reescritura de texto en el navegador**: el modelo es la base de la extensión EchoMeBetter, que ejecuta adaptadores de reescritura de texto en el dispositivo del usuario mediante la exportación ONNX int8, sin enviar datos a un servidor.
- **Relleno de plantillas y documentos**: con el modo `[R]` y centinelas `<extra_id_N>`, se pueden completar huecos cortos en contratos, formularios o textos técnicos preservando literalmente los datos ya presentes (números, nombres, referencias).
- **Reconstrucción de fragmentos largos**: el modo `[X]` permite regenerar secciones extensas de un documento a partir del contexto, útil en tareas de limpieza o reparación de texto corrupto.
- **Continuación de código y comandos**: al haberse entrenado con código fuente y texto de línea de comandos, puede continuar fragmentos de scripts o comandos de shell en flujos de documentación técnica.
- **Investigación sobre modelos pequeños con adaptadores**: sirve como banco de pruebas para estudiar cómo distintas capacidades se añaden mediante LoRA sin reentrenar el modelo base, con un coste de entrenamiento de solo el 2,4% de los parámetros.
- **Procesamiento por lotes en CPU o dispositivos de borde**: la exportación ONNX int8 y el tamaño de 752M permiten desplegar tareas de transformación de texto en entornos sin GPU dedicada, como servidores modestos o dispositivos integrados.
- **Generación aumentada por recuperación con copia literal**: en pipelines donde se necesita que el modelo reproduzca pasajes recuperados sin alterarlos, la arquitectura encoder-decoder con atención cruzada reduce el riesgo de parafraseo no deseado de URLs o identificadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en fp32, el checkpoint de 751.889.408 parámetros ocupa aproximadamente 3 GB; en bf16, alrededor de 1,5 GB; la exportación ONNX int8 reduce el peso a menos de 1 GB.
- **GPU recomendadas**: para inferencia en fp32, una GPU con al menos 4 GB de VRAM (por ejemplo, RTX 3050 o superior); en bf16 o int8, cabe en GPUs de gama media e incluso en iGPU con memoria compartida.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo con 4 GB o más de VRAM; en int8 puede ejecutarse en CPU y en navegador.
- **Opciones de despliegue**: transformers con `AutoModelForSeq2SeqLM`, ONNX Runtime para la exportación int8, y text-generation-inference según las etiquetas del repositorio. No se mencionan vLLM, llama.cpp u Ollama en la información disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| KeelCore-750M (Thelivu-750M) | 751.889.408 | 2.048 entrada / 2.048 salida | Thelivu License 1.0 | Hugging Face, ONNX int8 | Base para adaptadores LoRA, seq2seq |
| T5-base | 220M | 512 | Apache 2.0 | Hugging Face | Seq2seq generalista |
| T5-large | 770M | 512 | Apache 2.0 | Hugging Face | Seq2seq generalista |
| FLAN-T5-base | 220M | 512 | Apache 2.0 | Hugging Face | Seq2seq ajustado por instrucciones |

La comparación con T5-large es la más directa por tamaño (770M frente a 752M), aunque KeelCore-750M ofrece el doble de contexto (2.048 frente a 512) y una licencia propia más restrictiva. No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- **No es un asistente ni un modelo de chat**: no está ajustado por instrucciones; sin un adaptador LoRA, no sigue instrucciones ni mantiene conversaciones.
- **Riesgo de bucles de repetición**: bajo decodificación greedy simple, un modelo base puede caer en bucles; la model card recomienda mantener `no_repeat_ngram_size` configurado.
- **Idioma limitado**: solo inglés, código fuente y texto de línea de comandos; no se declaran capacidades en otros idiomas.
- **Contexto limitado**: 2.048 tokens de entrada y 2.048 de salida, insuficiente para documentos largos o conversaciones multi-turno extensas.
- **Riesgo de alucinación**: como modelo base sin ajuste, puede generar contenido plausible pero incorrecto, especialmente en continuaciones libres.
- **Licencia restrictiva**: la Thelivu License, Version 1.0, es una licencia propia (license:other); es necesario revisar sus términos antes de cualquier uso comercial.
- **No apto para decisiones críticas**: la model card excluye explícitamente su uso en decisiones sanitarias, legales o financieras y en cualquier aplicación fuera de los términos de la licencia.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible, pero al entrenarse sobre prosa en inglés y código, puede reflejar los sesgos de esas fuentes.

## Enlaces

- [Hugging Face: KeelCore/KeelCore-750M](https://huggingface.co/KeelCore/KeelCore-750M)
- [Informe técnico](https://saravanan-a-r.github.io/Thelivu/)
- [Repositorio GitHub](https://github.com/saravanan-a-r/Thelivu)
- [Licencia Thelivu, Version 1.0](https://huggingface.co/Thelivu/Thelivu-750M/blob/main/LICENSE)
- [Perfil del autor en LinkedIn](https://www.linkedin.com/in/saravanan-a-r/)
