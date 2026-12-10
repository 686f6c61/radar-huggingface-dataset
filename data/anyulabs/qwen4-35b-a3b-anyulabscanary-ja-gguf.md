# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF es una compilación en formato GGUF de un ajuste fino en japonés sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por AnyuLabs. Se trata de un canal de validación rodante ("canary") cuyo objetivo es publicar de forma continua checkpoints intermedios del post-entrenamiento japonés (registro literario, conversación cotidiana, keigo empresarial, explicación técnica y salida de razonamiento) antes de que estos se promocionen a los canales estables Preview o Mainline.

El modelo conserva la arquitectura del base: un transformer de tipo MoE con 35.896.231.808 parámetros totales, capacidades multimodales (pipeline image-text-to-text) y soporte de tool calling, codificación y conversación. La cuantización empleada es AnyuLabs-KLC (calibración por divergencia KL), que preserva la precisión de las rutas de inferencia críticas, y se distribuye en dos variantes de pesos principales más un fichero de embeddings por capa (PLE) y un proyector multimodal BF16.

Su relevancia es doble: por un lado, ofrece a la comunidad hispanohablante y a los desarrolladores que trabajan con japonés un punto de acceso temprano a un modelo MoE grande con licencia Apache 2.0 y sin restricciones adicionales; por otro, su naturaleza experimental exige tratarlo como material de evaluación, no como componente de producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con capas Per-Layer Embedding (PLE) y proyector multimodal |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 32768`) |
| Tipos de cuantizacion | KLC-Ultra IQ3_S (17,2 GiB), KLC-Ultra IQ2_XS (13,1 GiB); PLE en IQ4_NL (11,0 GiB); proyector multimodal en BF16 (861 MiB) |
| Idiomas soportados | japonés (ja); el modelo base es multilingüe pero la model card solo declara ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de aproximadamente 35,9 mil millones de parámetros. Una particularidad arquitectónica relevante es la separación entre los pesos del núcleo (Core) y las capas Per-Layer Embedding (PLE), que se distribuyen como un fichero GGUF independiente y deben cargarse explícitamente con `--ple`; además, para evitar OOM se recomienda forzar `per_layer_token_embd.weight` a CPU mediante `-ot`. La multimodalidad se resuelve con un proyector BF16 separado (`mmproj`) que se activa solo cuando se introduce imagen.

El post-entrenamiento japonés lo realiza AnyuLabs sobre el checkpoint base, e incluye datos de conversación cotidiana, registro literario, keigo empresarial, explicación técnica y salida de razonamiento. La cuantización KLC (Kullback-Leibler Calibration) es una innovación propia del autor orientada a conservar la fidelidad de las rutas de inferencia más sensibles. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO. El desarrollo y la validación se llevaron a cabo sobre NVIDIA Blackwell y Apple GPU Family 9/10 (Metal/MLX).

## Capacidades

- Generación de texto conversacional multi-turno en japonés, con registro cotidiano, literario y empresarial (keigo).
- Razonamiento con modo de pensamiento activable (Thinking-ON) y desactivable (Thinking-OFF), con parámetros de muestreo distintos recomendados para cada modo.
- Codificación y explicación técnica en japonés, según declara el autor en el alcance del post-entrenamiento.
- Tool calling / function calling, indicado por la etiqueta `tool-use`.
- Capacidades multimodales de entrada imagen-texto mediante el proyector `mmproj` en BF16.
- Integración con llama.cpp, Ollama y LM Studio gracias al formato GGUF.
- Capacidades multilingües heredadas del modelo base, aunque la model card solo declara japonés y advierte de posible contaminación de caracteres de otros idiomas.

## Casos de uso

- Evaluación temprana de calidad en japonés: usar el checkpoint para medir la naturalidad del tono, la continuidad en diálogos largos y la precisión de explicaciones técnicas antes de adoptar la versión Mainline.
- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno con registro formal (keigo) y mantener contexto dentro de la ventana configurada (el ejemplo de arranque usa 32.768 tokens), lo que encaja en escenarios de soporte con historial extenso.
- Asistencia a la redacción técnica: generación y revisión de documentación y explicaciones de código en japonés, aprovechando el modo Thinking-ON para tareas que requieren verificación lógica.
- Prototipado de agentes con tool calling: integración en flujos multi-paso donde el modelo decide invocar funciones, adecuado para pruebas de concepto en local con llama.cpp u Ollama.
- Procesamiento de documentos con imagen: extracción y descripción de contenido a partir de capturas o escaneos mediante el proyector multimodal, útil en tareas de digitalización con salida en japonés.
- Investigación sobre cuantización: el par KLC-Ultra IQ3_S / IQ2_XS permite estudiar la degradación de calidad frente al tamaño en un MoE grande, comparando ambos ficheros sobre el mismo conjunto de evaluación.
- Despliegue en hardware de gama alta para consumo: la variante IQ2_XS (13,1 GiB) más PLE en CPU permite ejecutar el modelo en equipos con 16-24 GB de memoria, lo que facilita pruebas locales sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante KLC-Ultra IQ3_S ocupa 17,2 GiB y está pensada para 24 GB o más de VRAM o memoria unificada; la IQ2_XS ocupa 13,1 GiB y apunta a equipos de 16-24 GB.
- El fichero PLE (11,0 GiB) se recomienda offloadear a CPU; el proyector multimodal añade 861 MiB solo si se usa entrada de imagen.
- GPU recomendadas: el autor cita NVIDIA Blackwell y Apple GPU Family 9/10 (Metal/MLX) como entornos de desarrollo y validación. No se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo con memoria suficiente: la IQ2_XS más PLE en CPU es la opción para equipos de 16-24 GB; la IQ3_S requiere 24 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y LM Studio. No se mencionan vLLM ni TGI para esta variante GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF | 35,9 B (MoE) | no disponible | Apache 2.0 | GGUF | Canal canary, ajuste japonés, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35,9 B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo base sin post-entrenamiento japonés |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 | 35,9 B (MoE) | no disponible | Apache 2.0 | BF16 | Canal estable Mainline del mismo autor |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 35,9 B (MoE) | no disponible | Apache 2.0 | GGUF | Canal estable en GGUF, recomendado para uso continuado |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor advierte de variaciones de calidad entre snapshots e incluso de retrocesos puntuales respecto al snapshot anterior; para uso estable recomienda la edición Mainline.
- No apto para producción: la model card desaconseja explícitamente su integración en entornos de producción, ámbitos médico, legal, financiero o de seguridad crítica, y en sistemas automatizados sin verificación humana.
- Riesgo de alucinación y de código defectuoso o vulnerable, según la cláusula de exención de responsabilidad del autor.
- Posible contaminación de caracteres de otros idiomas en la salida japonesa, señalada como área de feedback abierta.
- Idiomas declarados limitados a japonés; el rendimiento en castellano no está documentado.
- Licencia Apache 2.0 sin restricciones adicionales de uso comercial ni obligación de atribución más allá de la propia licencia, pero con exención total de garantías por parte de AnyuLabs.
- La longitud de contexto no se declara formalmente; el valor de 32.768 del ejemplo de arranque es una configuración de servidor, no una especificación confirmada.
- El uso de imagen requiere cargar el proyector `mmproj`; sin él, el modelo opera solo con texto.

## Enlaces

- Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Canal Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Canal Mainline GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
