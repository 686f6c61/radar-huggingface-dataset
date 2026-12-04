# CallMitraAI/Mitra-0.6B-GGUF

## Resumen

Mitra-0.6B-GGUF es la distribucion en formato GGUF del modelo CallMitraAI/Mitra-0.6B, un modelo de lenguaje de 574,7 millones de parametros desarrollado por CallMitraAI y orientado a generacion de texto multilingue con enfasis en ingles y diez lenguas indias (hindi, bengali, marati, telugu, tamil, gujarati, kannada, malayalam, oriya y punyabi). Esta publicacion concreta no contiene pesos nuevos: es una conversion del modelo base a cuantizaciones GGUF para su uso con llama.cpp, Ollama, LM Studio e inferencia en CPU o dispositivos de borde.

El modelo se presenta como una variante de la familia Qwen3 (la model card menciona un pre-tokenizador nativo "qwen35" consciente de lenguas indias) con capacidades declaradas de razonamiento, tool use y conversacion multi-turno, y una ventana de contexto de 32.768 tokens. Su tamano reducido y su licencia Apache 2.0 lo hacen relevante para escenarios de despliegue con recursos limitados donde se necesita cobertura de idiomas del subcontinente indio sin depender de APIs externas.

La relevancia actual del artefacto es practica: ofrece tres cuantizaciones listas para usar (Q4_K_M de 381 MB, Q8_0 de 619 MB y bf16 de 1,16 GB) con la plantilla de chat, tool calling y etiquetas think embebidas, lo que simplifica la integracion en pipelines locales. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun la model card) |
| Parametros totales | 574.685.184 (574,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (4 bits K-quant), Q8_0 (8 bits), bf16 |
| Idiomas soportados | Ingles, hindi, bengali, marati, telugu, tamil, gujarati, kannada, malayalam, oriya, punyabi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como perteneciente a la familia Qwen3, con arquitectura transformer decoder-only de 574,7 millones de parametros y una ventana de contexto de 32.768 tokens. La model card del GGUF menciona un pre-tokenizador nativo "qwen35" adaptado a lenguas indias, lo que sugiere una tokenizacion optimizada para escrituras brahmicas y una menor fragmentacion de tokens en esos idiomas frente a tokenizadores genericos.

No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se especifican innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La publicacion GGUF si documenta dos detalles de inferencia relevantes: la plantilla Jinja de chat/tool/thinking esta embebida en cada archivo y el modelo usa `add_bos_token=false` con `<|im_end|>` como token de parada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y diez lenguas indias.
- Razonamiento explicito mediante etiquetas think, segun la plantilla de chat embebida.
- Soporte de tool calling / function calling a traves de la plantilla Jinja incluida.
- Capacidades multilingues centradas en el subcontinente indio (hindi, bengali, marati, telugu, tamil, gujarati, kannada, malayalam, oriya, punyabi) ademas de ingles.
- Compatibilidad con endpoints OpenAI a traves de `llama-server`.
- Inferencia en CPU y dispositivos de borde gracias a las cuantizaciones de 4 y 8 bits.
- No se documentan capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Atencion al cliente en lenguas indias: el modelo puede gestionar conversaciones multi-turno en hindi, bengali, tamil u otras lenguas soportadas con una ventana de 32.768 tokens, adecuada para historiales largos de soporte sin truncar contexto.
- Asistentes de voz integrados en telefonia (el nombre CallMitra sugiere este enfoque): la cuantizacion Q4_K_M de 381 MB permite ejecutar el modelo en servidores modestos o en el borde junto a pipelines de ASR/TTS para atender llamadas en varios idiomas.
- Traduccion y localizacion entre ingles y lenguas indias: el pre-tokenizador adaptado reduce la fragmentacion y mejora la eficiencia en la generacion de contenido localizado para productos y documentacion.
- Clasificacion y enrutamiento de consultas: con tool calling se puede usar el modelo para decidir a que servicio o departamento derivar una consulta entrante en cualquiera de los idiomas soportados.
- Despliegue en dispositivos de borde o sin GPU: las cuantizaciones Q4_K_M y Q8_0 caben en memoria de portatiles y mini-PC, permitiendo inferencia offline en entornos con conectividad limitada.
- Prototipado rapido de agentes con razonamiento: las etiquetas think y la plantilla de tool use embebidas permiten construir flujos multi-paso en llama.cpp u Ollama sin configuracion adicional de plantillas.
- Generacion de resumenes y respuestas en centros de contacto: el contexto de 32.768 tokens permite procesar transcripciones completas de llamadas y generar resumenes o respuestas sugeridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB con Q4_K_M, 0,6 GB con Q8_0 y 1,2 GB con bf16, sin contar el espacio de cache KV para el contexto.
- La cache KV para 32.768 tokens incrementa el consumo de memoria de forma notable; conviene reducir `-c` si la memoria es limitada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones sin problema; en A100/H100 el modelo queda infrautilizado pero funciona.
- Cabe en GPU consumer y en CPU: es viable en portatiles, Raspberry Pi de gama alta y mini-PC.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja`), Ollama, LM Studio y cualquier runtime compatible con GGUF y plantillas Jinja.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mitra-0.6B-GGUF | 574,7 M | 32.768 | Ingles + 10 lenguas indias | Apache 2.0 | GGUF |
| Qwen3-0.6B | ~0,6 B | 32.768 (segun familia) | Multilingue amplio | Apache 2.0 | safetensors, GGUF |
| Gemma 3 270M | 270 M | no disponible | Multilingue | Gemma license | safetensors, GGUF |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks de Mitra-0.6B para contrastar rendimiento frente a estas alternativas. La ventaja diferencial declarada de Mitra es su especializacion en lenguas indias mediante tokenizador y datos, frente a modelos generalistas de tamano similar.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion en la informacion disponible; en produccion conviene validar estos aspectos con datos propios.
- El modelo tiene 574,7 M de parametros, por lo que su capacidad de razonamiento complejo y su fiabilidad en tool calling son limitadas en comparacion con modelos de mayor tamano.
- La cobertura linguistica se centra en ingles y diez lenguas indias; el rendimiento en castellano u otras lenguas no esta documentado y probablemente sea deficiente.
- El contexto de 32.768 tokens exige memoria adicional para la cache KV; en entornos con poca RAM puede ser necesario reducirlo.
- Aunque la licencia es Apache 2.0, conviene revisar los avisos de licencia upstream del modelo base antes de un uso comercial a gran escala.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Las fechas de creacion y actualizacion del repositorio (diciembre de 2026) son posteriores a la fecha habitual de referencia; verificar su coherencia antes de citar el artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/CallMitraAI/Mitra-0.6B-GGUF
- Modelo base: https://huggingface.co/CallMitraAI/Mitra-0.6B
