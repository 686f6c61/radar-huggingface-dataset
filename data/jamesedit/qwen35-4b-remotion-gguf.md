# jamesedit/qwen35-4b-remotion-GGUF

## Resumen

`jamesedit/qwen35-4b-remotion-GGUF` es un fine-tuning del modelo multimodal Qwen3.5-4B (4.326.350.848 parámetros de peso completo) especializado en la generación de código TSX para Remotion y en tareas de agente de programación con tool calling, con soporte bilingüe inglés-thai. Lo publica el usuario `jamesedit` bajo licencia Apache 2.0 y lo distribuye en formato GGUF cuantizado (Q4_K_M de 2,62 GiB y Q6_K de 3,32 GiB), conservando la cabeza de decodificación especulativa MTP de 15 tensores (`blk.32.*`) y un proyector de visión `mmproj` separado de 641 MiB.

El ajuste se realizó mediante corrección de errores on-policy con LoRA+ (escalado 4x) y destilación desde `meta-models/Muse-Glimmer-1.5-30B`, partiendo de `Qwen/Qwen3.5-4B`. El autor reporta mejoras medibles frente al modelo base en la generación de TSX de Remotion (puntuación 0,867 frente a 0,667 en modo greedy, con 5,7 veces menos tiempo) y en una batería de 12 tareas de agente (12/12 frente a 11/12).

Su relevancia práctica es que ofrece un agente de código y generación de vídeo programático ejecutable en GPU de consumo de 6 GB de VRAM (RTX 4050 Laptop), manteniendo modo de razonamiento opcional (etiquetas think) y capacidad multimodal a través del proyector de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5 / Qwen3-VL merger para visión), con cabeza de decodificación especulativa MTP (`nextn_predict_layers = 1`) |
| Parámetros totales | 4.326.350.848 (metadatos del Hub) |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (2,62 GiB) y Q6_K (3,32 GiB); proyector de visión `mmproj` en f16 (641 MiB). Otros repositorios del autor ofrecen UD-IQ4_XS, MLX 4-bit y MLX 6-bit |
| Idiomas soportados | Inglés (en) y tailandés (th), según los metadatos; bilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el proyecto fuente también en safetensors bf16 (9,32 GB) y MLX |
| Tensores | 393 tensores en los GGUF de texto (`qwen35`) + 298 tensores de visión en el `mmproj` |
| Pipeline | image-text-to-text |
| Biblioteca | llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de ~4,33 mil millones de parámetros con soporte de visión a través de un módulo merger tipo Qwen3-VL (`qwen3vl_merger`, 298 tensores de visión) que se exporta como `mmproj` independiente en los GGUF. Los ficheros cuantizados conservan la cabeza MTP completa de 15 tensores (`blk.32.*`, con `nextn_predict_layers = 1`), lo que permite decodificación especulativa multi-token en llama.cpp y explica las ganancias de velocidad reportadas frente al modelo base.

El ajuste fino corresponde a la ronda 8 ("Round 8 Flagship `r8-soup50`"), una mezcla 0,50 × `r7-soup35` + 0,50 × `r8-epoch1`. Se entrenó con LoRA+ (`lr_A = 4e-5`, `lr_B = 1.6e-4`) en bf16 completo sobre A100, con corrección de errores on-policy (24 × 2 correcciones de puntos ciegos del modelo de 4B) y destilación desde `meta-models/Muse-Glimmer-1.5-30B`. El conjunto de entrenamiento de esta ronda consta de 186 filas: 15 continuaciones de TSX verificadas con `esbuild`, 50 de replay de la ronda 7, 69 de TSX de Remotion y 4 de comportamiento. La selección del checkpoint se hizo sobre tres conjuntos de validación disjuntos (0 % de solapamiento con entrenamiento) mediante curvas de `val_loss` y barrido de muestras (soup).

## Capacidades

- Generación de código TypeScript/TSX especializado en Remotion (composiciones de vídeo programático).
- Tool calling y function calling orientado a agentes de programación (integrado con OpenCode).
- Razonamiento de varios pasos en tareas de agente; modo de razonamiento conmutables mediante etiquetas think (desactivado por defecto, activable para depuración de git o TSX complejo a mitad de archivo).
- Capacidades multimodales de imagen a texto mediante el proyector de visión `mmproj` (pipeline image-text-to-text).
- Soporte bilingüe inglés y tailandés.
- Decodificación especulativa MTP integrada en los pesos GGUF.
- Generación de código Python en tareas tipo TDD, manejo de diffs de git y flujos de dos pasos con herramientas web (según las evaluaciones reportadas).

## Casos de uso

- **Generación de vídeo programático con Remotion**: el modelo produce composiciones TSX listas para compilar con `esbuild`, reduciendo el número de bucles de corrección; según el autor, 0/5 bucles en la evaluación greedy.
- **Agente de programación en editor integrado (OpenCode)**: gestiona tareas de varias fases con tool calling —búsqueda en código, edición, ejecución de comandos, revisión de diffs de git— con una puntuación de 12/12 en la batería de tareas duras del autor.
- **Asistente de desarrollo en equipos con tailandés**: el bilingüe EN/TH permite atender comentarios, commits y documentación en tailandés y responder en inglés o tailandés dentro del mismo flujo.
- **Depuración de tests guiados por TDD**: en la tarea `h04` de Python TDD en tailandés el modelo completó correctamente el ciclo test-fallo-corrección en 22,7 segundos.
- **Generación y revisión de diffs** (`h06`, Git Diff en tailandés): el modelo analiza un diff y produce explicaciones o correcciones, útil en revisiones automáticas de pull requests.
- **Flujos de dos pasos con herramientas web** (`h12`, Web 2-Step en inglés): combina una consulta de herramienta con la generación de código resultante, como documentación de API seguida de un snippet.
- **Captura de requisitos desde imágenes**: gracias al proyector de visión, puede interpretar capturas de interfaces o diagramas y traducirlos a componentes TSX o a tareas de agente.
- **Despliegue en portátiles de gama media**: con Q6_K (3,32 GiB) o Q4_K_M (2,62 GiB) cabe en 6 GB de VRAM, lo que permite asistencia de código local sin enviar código a la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 4050 Laptop (6 GB), Q4_K_M con MTP de 15 tensores.

Generación de TSX de Remotion sobre 5 casos retenidos:

| Modelo (Q4_K_M) | TSX Greedy | Tiempo Greedy | Bucles Greedy | TSX Preset B | Tiempo Preset B | Bucles Preset B |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B base | 0,667 | 248,9 s | truncado | 0,733 | 214,1 s | truncado |
| Round 5 | 0,733 | 95,7 s | 1/5 | 0,867 | 60,3 s | 0/5 |
| Round 6 (`r6-epoch2`) | 0,733 | 67,0 s | 1/5 | 0,867 | 48,5 s | 0/5 |
| Round 7 (`r7-soup35`) | 0,667 | 82,4 s | 1/5 | 0,867 | 58,4 s | 0/5 |
| Round 7 (`r7-epoch1`) | 0,867 | 43,1 s | 0/5 | 0,867 | 52,3 s | 0/5 |
| Round 8 (`r8-soup50`, este modelo) | **0,867** | **43,8 s** | **0/5** | **0,867** | **46,0 s** | **0/5** |

Batería Hard 12 de agente OpenCode:

| Modelo (Q4_K_M) | Hard-12 | Tiempo total | `h04` Python TDD (TH) | `h06` Git Diff (TH) | `h12` Web 2 pasos (EN) |
|---|---:|---:|---|---|---|
| Qwen3.5-4B base | 11/12 | 298,3 s | fallo | correcto | correcto (104,3 s) |
| Round 7 (`r7-epoch1`) | 11/12 | 229,4 s | correcto (22,7 s) | correcto | fallo |
| Round 8 (`r8-soup50`) | 12/12 | 171,0 s | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

En el modo de razonamiento activable, el autor reporta una mejora de 0/6 a 3/6 en un conjunto de casos ciegos "super-hard"; los datos completos no están disponibles en el extracto.

## Requisitos de hardware

- **VRAM estimada**: Q4_K_M ocupa 2,62 GiB (2,82 GB) de pesos; con el proyector de visión f16 (641 MiB) y la caché KV el consumo efectivo ronda los 3,5–4,5 GB. Q6_K añade 3,32 GiB (3,56 GB) más el `mmproj`.
- **GPU validadas por el autor**: RTX 4050 Laptop de 6 GB funcionando con Q4_K_M y MTP; Q6_K orientado a 8 GB o más.
- **GPU recomendadas**: cualquier GPU con 6 GB o más (RTX 3060, RTX 4050/4060/4070, A100/H100 no son necesarias pero soportan mayor paralelismo y contexto).
- **GPU de consumo**: sí, cabe en RTX 4050/3060 de 6 GB en Q4_K_M; Q6_K requiere 8 GB o más. Para Apple Silicon existen variantes MLX de 4 y 6 bits en repositorios hermanos.
- **Opciones de despliegue**: llama.cpp y LM Studio para GGUF; los repositorios hermanos cubren vLLM/SGLang (safetensors bf16), MLX (Apple Silicon) y un build para PocketPal AI (UD-IQ4_XS) en móvil.
- **Latencia y throughput**: los tiempos de generación medidos en RTX 4050 Laptop son 43,8 s para 5 tareas TSX en greedy y 171,0 s para las 12 tareas de agente; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Contexto/rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jamesedit/qwen35-4b-remotion-GGUF` (este) | 4,33 mil millones | no disponible | TSX Remotion 0,867 greedy; Hard-12 12/12; 43,8 s / 171 s en RTX 4050 | Apache 2.0 | GGUF + repos hermanos bf16/MLX |
| `Qwen/Qwen3.5-4B` (base) | misma arquitectura | no disponible | TSX Remotion 0,667 greedy; Hard-12 11/12; 248,9 s / 298,3 s | Apache 2.0 (heredada) | safetensors, u otros GGUF de terceros |
| `jamesedit/qwen3.5-4b-opencode-agent-GGUF` (variante móvil) | misma base | no disponible | Mismos pesos `r8-soup50`, build de 426 tensores para PocketPal AI | Apache 2.0 | GGUF UD-IQ4_XS (2,41 GiB) |

Otros modelos de 4B orientados a agentes de código (por ejemplo, variantes de la familia Qwen-Coder o modelos de tipo 4B de otros fabricantes) no tienen datos comparativos en la información disponible.

## Limitaciones y advertencias

- Los benchmarks son del propio autor sobre conjuntos pequeños (5 casos de TSX, 12 tareas de agente) y sin evaluación pública independiente; las cifras de tiempo son específicas de una RTX 4050 Laptop y no deben extrapolarse.
- El modelo está fuertemente especializado en Remotion y TypeScript; en otros lenguajes o dominios es probable que ofrezca un rendimiento inferior a otros modelos de su tamaño en tareas generales.
- Los idiomas declarados son solo inglés y tailandés; el castellano no está entre la cobertura declarada y su rendimiento en él no está verificado.
- Riesgo de alucinación en APIs o versiones de librerías: TSX de Remotion compilable no garantiza un comportamiento funcional en tiempo de ejecución ni el uso correcto de la API real.
- El autor indica que las tareas ciegas "super-hard" requieren activar el modo de razonamiento (etiquetas think), que aumenta latencia; con razonamiento desactivado se reportaron 0/6 en ese conjunto.
- Los metadatos del Hub indican 0 "likes" y 2.701 descargas con creado el 28-11-2026 y actualizado el 26-12-2026; el ecosistema de usuarios es todavía limitado y no hay foro de soporte observado.
- Aunque la licencia Apache 2.0 (heredada de Qwen3.5-4B) permite uso comercial, el repositorio no detalla condiciones adicionales del propio autor; conviene verificar el repositorio fuente antes de redistribuir.
- La longitud de contexto no está documentada en la información disponible; si las tareas de agente exigen ventanas largas, debe validarse en la práctica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jamesedit/qwen35-4b-remotion-GGUF
- Pesos fuente bf16 (safetensors): https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent
- GGUF de agente (incluye build móvil UD-IQ4_XS): https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- MLX 4-bit: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-MLX-4bit
- MLX 6-bit: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo destilado: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card; no se proporciona enlace)
