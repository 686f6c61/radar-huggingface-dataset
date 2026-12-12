# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, un ajuste fino del Qwen3.5-9B de Alibaba orientado a programacion, uso de herramientas y razonamiento agentico multimodal. Lo desarrolla el usuario independiente master-is-six y esta pensado para ejecutarse de forma nativa en Apple Silicon (M1 a M4) con memoria unificada de 16-24 GB o superior, mediante LM Studio o la libreria mlx-vlm.

El modelo parte de una arquitectura transformer densa de aproximadamente 9.400 millones de parametros (9.409.813.744 segun los safetensors reales) y hereda del Qwen3.5-9B la capacidad de procesar imagen y texto (pipeline image-text-to-text). La variante "Uncensored" se ha sometido a un proceso de abliteration y post-entrenamiento que, segun el autor, reduce la tasa de rechazo en el benchmark JailbreakBench JBB-100 hasta el 0,0 % en modo directo y el 1,0 % en modo thinking.

Su relevancia actual radica en dos factores: por un lado, ofrece un modelo de 9B con vision y tool calling que cabe en un MacBook de gama alta sin GPU dedicada; por otro, la cuantizacion 6-bit con grupo de 64 (formato affine oficial de mlx-vlm) busca conservar mas fidelidad que las versiones 4-bit manteniendo un tamano de pesos de 7,63 GiB. La licencia Apache-2.0 facilita su uso comercial, aunque el caracter "uncensored" exige controles de seguridad propios en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit affine con grupo g=64 (este repo); existen variantes MLX 8-bit, MLX 4-bit y GGUF imatrix del mismo autor |
| Idiomas soportados | ingles y chino (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (2 shards, 7,63 GiB / 8,19 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal derivado de Qwen3.5-9B, con torre de vision para entrada image-text-to-text. Sobre esa base, el autor aplica un post-entrenamiento orientado a programacion y uso agentico, seguido de un proceso de abliteration que elimina direcciones de activacion asociadas al rechazo. La variante presentada aqui es una cuantizacion MLX de 6 bits con cuantizacion affine de grupo 64, el formato oficial de mlx-vlm, reconstruida a partir del maestro BF16 "dual-mode" del autor.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO mas alla del post-entrenamiento mencionado. El autor declara que durante la calibracion y el entrenamiento no se utilizaron prompts del conjunto JBB-100, y aporta un artefacto de auditoria (`dual_mode_uncensored_audit.json`) en el repositorio del modelo padre. La innovacion tecnica mas destacable es el modo dual: respuesta directa o razonamiento profundo mediante etiquetas think, con tasas de rechazo declaradas distintas para cada modo.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo directo o con etiquetas think.
- Generacion y explicacion de codigo, con enfasis en tareas de programacion (tags coding y agent).
- Uso de herramientas y function calling (tag tool-use).
- Capacidades de agente: razonamiento multi-paso orientado a tareas encadenadas.
- Vision multimodal: entrada image-text-to-text con la torre visual preservada en la cuantizacion MLX.
- Multilingue limitado a ingles y chino segun los metadatos declarados.
- Modo "uncensored" con abliteration y tasas de rechazo declaradas muy bajas en JBB-100.

## Casos de uso

- Asistente de programacion local en Mac: el modelo se carga en LM Studio o mlx-vlm sobre un MacBook con 16-24 GB de memoria unificada y responde consultas de codigo sin enviar datos a la nube, lo que resulta adecuado para repositorios propietarios.
- Automatizacion de agentes con tool calling: al soportar function calling, puede integrarse en flujos que consulten APIs, ejecuten comandos o encadenen pasos de razonamiento en pipelines de CI/CD.
- Revision de capturas y diagramas tecnicos: su entrada image-text-to-text permite analizar imagenes de errores, diagramas de arquitectura o interfaces y generar explicaciones o parches de codigo.
- Prototipado rapido en equipos de desarrollo con hardware Apple: la cuantizacion 6-bit ofrece un equilibrio entre calidad y huella de memoria (7,63 GiB) que permite mantener el modelo cargado junto al entorno de desarrollo.
- Generacion de documentacion tecnica bilingue ingles-chino: util para equipos con documentacion en ambos idiomas.
- Experimentacion en investigacion sobre alineacion y abliteration: el modelo sirve como caso de estudio de tecnicas de eliminacion de rechazo y de evaluacion con JBB-100, con artefactos de auditoria publicados.
- Despliegue en local para tareas de analisis de contenido sin restricciones de rechazo, siempre que se acompanen de politicas de uso y filtros propios.

## Benchmarks y rendimiento

El autor solo publica datos de tasa de rechazo en JailbreakBench JBB-100 (100 prompts, ciego) sobre el modelo padre BF16 y la referencia Q8_0:

| Metrica | Resultado declarado |
|---|---|
| Tasa de rechazo en modo directo (JBB-100) | 0,0 % (0/100) |
| Tasa de rechazo en modo thinking (JBB-100) | 1,0 % (1/100) |
| ARC-Challenge (gate de retencion, N=200) | sin datos numericos en la informacion disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,63 GiB de pesos; con overhead de contexto y torre visual conviene reservar 10-12 GB, por lo que 16 GB de memoria unificada es el minimo practico y 24 GB o mas es recomendable.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con backend MLX; no esta pensado para GPU NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior; no aplica a tarjetas graficas dedicadas en este formato (para esas existe la variante GGUF del mismo autor).
- Opciones de despliegue: LM Studio con backend MLX, CLI de mlx-vlm (`python -m mlx_vlm.generate`); para Windows/Linux o llama.cpp/Ollama usar la variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit | 9,4B | no disponible | si | Apache-2.0 | MLX 6-bit (tambien 8-bit, 4-bit y GGUF) |
| Qwen3.5-9B (base) | 9B | no disponible | si | Apache-2.0 (segun metadatos) | safetensors BF16 |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored (padre BF16) | 9,4B | no disponible | si | Apache-2.0 | BF16 y GGUF imatrix |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica diferencia documentada es el formato de cuantizacion y las tasas de rechazo declaradas del linaje "Uncensored".

## Limitaciones y advertencias

- El proceso de abliteration y el caracter "uncensored" reducen deliberadamente los rechazos; en produccion es imprescindible anadir capas de moderacion y politicas de uso propias.
- Riesgo de alucinacion inherente a un modelo de 9B, especialmente en tareas de razonamiento largo o con contexto extenso.
- Idiomas declarados limitados a ingles y chino; el rendimiento en castellano no esta documentado y puede ser inferior.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificarla antes de disenar flujos con ventanas largas.
- Este repositorio es exclusivamente para Apple Silicon con MLX; no es portable a CUDA sin usar otra variante del autor.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin censura implica responsabilidad legal y reputacional sobre el contenido generado.
- Las tasas de rechazo declaradas provienen de la model card del autor y no de una evaluacion independiente; deben tratarse como afirmaciones no verificadas externamente.
- Modelo con pocas descargas (151) y sin likes en el momento de la ficha, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 8-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion Apple Silicon Mac MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Coleccion Specialist Champions GGUF: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- Auditoria dual-mode: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
