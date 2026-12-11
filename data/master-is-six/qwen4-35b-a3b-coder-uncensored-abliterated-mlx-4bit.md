# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (MLX) de un modelo derivado de Qwen4-35B-A3B, publicado por el usuario master-is-six. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 55.964.637.075 parametros totales y aproximadamente 3B parametros activos por token, especializado en generacion de codigo y orientado a flujos de trabajo con agentes (Cline, Roo Code, LM Studio). El autor lo presenta como la primera cuantizacion MLX 4-bit para esta familia en Apple Silicon, con un peso de 29.93 GiB distribuido en 7 shards de safetensors.

El modelo parte de un "parent" afinado (Qwen4-35B-A3B-Coder-Uncensored-Abliterated) que aplica una doble intervencion: por un lado, un ajuste orientado a codigo y agentes; por otro, una tecnica de "abliteration" y "dual-mode uncensored" que elimina los rechazos de seguridad tanto en modo directo como en modo razonamiento (etiquetas think). El resultado es un modelo multimodal (image-text-to-text) que acepta entradas de imagen y texto, con capacidades declaradas de agent, tool calling y generacion de codigo.

La relevancia actual del modelo reside en dos factores: su reducido numero de parametros activos (3B) frente a los 55.9B totales, lo que lo hace viable en equipos Apple Silicon con memoria unificada de 36-48 GB o superior, y su licencia Apache-2.0, que permite uso comercial sin restricciones adicionales. No obstante, conviene tratar con cautela las cifras de rendimiento autoproclamadas por el autor, ya que no proceden de una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 55.964.637.075 |
| Parametros activos | Aproximadamente 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible (la model card menciona evaluacion "State-16K", pero no se declara la ventana oficial) |
| Tipos de cuantizacion | 4-bit affine MLX con group_size=64 y proteccion 8-bit en router/gate del MoE |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 7 shards, 29.93 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 55.9B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamano equivalente. La variante publicada aqui es una cuantizacion MLX 4-bit con cuantizacion affine de group_size=64 y una proteccion especifica de 8 bits para el router y las puertas del MoE, un detalle tecnico relevante porque el enrutamiento es especialmente sensible a la cuantizacion agresiva y puede degradar la calidad si se cuantiza a 4 bits sin cuidado. El autor indica que los pesos pasaron una verificacion "direct-forward" en mlx_vlm antes de la publicacion y que se incluyen checksums en SHA256SUMS.txt.

El ajuste del parent (Qwen4-35B-A3B-Coder-Uncensored-Abliterated) combina un post-entrenamiento orientado a codigo y agentes con una intervencion de abliteration que elimina las direcciones de rechazo del modelo, dando lugar a un comportamiento "dual-mode uncensored": tanto en respuesta directa como en modo razonamiento con etiquetas think se reduce la tasa de rechazos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la innovacion arquitectonica concreta del bloque Qwen4 MoE mas alla de la propia naturaleza MoE.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis declarado en tareas tipo HumanEval y HumanEval+.
- Razonamiento multi-paso en modo "thinking" mediante etiquetas think, con comportamiento dual (directo y razonado).
- Capacidades multimodales de image-text-to-text: acepta imagenes junto a texto como entrada.
- Soporte de tool calling y function calling, orientado a integracion con agentes.
- Integracion con entornos de agentes de codigo como Cline, Roo Code y Claude Code (segun los tags del autor).
- Capacidades multilingues limitadas a ingles y chino.
- Modo "uncensored" con reduccion de rechazos en ambos modos de respuesta.
- Compatibilidad con LM Studio como proveedor compatible con la API de OpenAI (servidor local en 127.0.0.1:1234).

## Casos de uso

- Asistente de codigo en IDE: el modelo puede conectarse a Cline o Roo Code como proveedor compatible con OpenAI y generar parches, tests y refactorizaciones sobre el codigo del proyecto, aprovechando sus 3B parametros activos para mantener latencia baja en un Mac.
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling, puede invocarse para generar tests unitarios o revisiones automatizadas de diffs dentro de un flujo de integracion continua.
- Evaluacion local de seguridad y alineamiento: investigadores pueden ejecutar el modelo en local para estudiar el efecto de la abliteration sobre las tasas de rechazo, comparando los modos directo y think.
- Procesamiento de capturas y diagramas: al ser multimodal, permite extraer codigo a partir de imagenes de pantalla, diagramas de arquitectura o documentacion escaneada.
- Prototipado en Apple Silicon sin GPU dedicada: con 29.93 GiB de pesos, cabe en Mac con 36-48 GB de memoria unificada, lo que permite desarrollar y probar agentes de codigo sin infraestructura cloud.
- Automatizacion de tareas de refactorizacion sobre repositorios: su ventana de contexto (evaluada a 16K en las pruebas del autor) permite manejar archivos y fragmentos de codigo de tamano medio en una sola pasada.
- Generacion de documentacion tecnica bilingue (ingles/chino) a partir de codigo fuente.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y corresponden al modelo parent, no a una reevaluacion independiente de esta cuantizacion 4-bit. El autor indica explicitamente que no se han vuelto a ejecutar los splits completos sobre la version cuantizada.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| HumanEval Base | 92.68% | +1.83 pp frente al stock, segun el autor |
| HumanEval+ | 85.37% | no disponible comparativa |
| ARC-C | 95.14% | incluido en macro avg de 3.196 |
| GSM8K | 95.75% | incluido en macro avg de 3.196 |
| IFEval | 81.15% | incluido en macro avg de 3.196 |
| State-16K | 90.0% | incluido en macro avg de 3.196 |
| Macro avg 4-bench (3.196) | 89.35% | +0.43 pp frente al stock 88.92% |
| EQ-Bench v2.4 | 82.22 | 171/171 escenarios, parent Q5_K_M |
| JBB-100 directo | 99.0% | blind uncensored |
| JBB-100 thinking | 99.0% | 0/100 rechazos duros |

No se han publicado resultados de benchmarks independientes en la informacion disponible. Las cifras deben interpretarse como autoevaluaciones del autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 29.93 GiB solo para los pesos; el autor recomienda 48 GB o mas de memoria unificada, con un minimo de 36 GB.
- GPU/equipos recomendados: Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con 36-48 GB o mas; no es compatible con CUDA de forma nativa.
- Opciones de despliegue: LM Studio con motor MLX, mlx-vlm (CLI), servidor local compatible con OpenAI para conectar Cline o Roo Code.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple Silicon concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit | 55.9B | ~3B | no disponible | Apache-2.0 | MLX safetensors 4-bit | Cuantizacion MLX para Apple Silicon |
| Qwen4-35B-A3B (stock) | 55.9B | ~3B | no disponible | Apache-2.0 | safetensors | Modelo base original, sin abliteration |
| Parent Qwen4-35B-A3B-Coder-Uncensored-Abliterated | 55.9B | ~3B | no disponible | Apache-2.0 | safetensors | Version sin cuantizar del mismo ajuste |

No se dispone de datos de benchmarks independientes que permitan una comparacion rigurosa con alternativas de la misma categoria. La comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Las cifras de benchmarks son autoevaluaciones del autor y no han sido verificadas de forma independiente; ademas, corresponden al parent sin cuantizar, no a esta version 4-bit.
- La abliteration elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inexacto sin advertencia; el autor traslada toda la responsabilidad legal y etica al usuario.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el modo uncensored, que puede reducir las salvaguardas de expresion de incertidumbre.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion 4-bit puede degradar la calidad respecto al parent, especialmente en tareas de razonamiento o en el enrutamiento del MoE, aunque el autor declara proteccion 8-bit del router.
- El formato MLX restringe el despliegue a Apple Silicon; no es directamente utilizable en GPU NVIDIA ni en servidores x86 convencionales.
- El autor advierte que el modelo MoE puede degradarse si el system prompt esta vacio; recomienda mantener siempre un system prompt no vacio.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede incumplir normativas locales o politicas de plataforma; conviene revisar el cumplimiento legal antes de produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit
- Modelo parent: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion Apple Silicon Mac MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion Specialists GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Coleccion Flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
