# mas-rdt/Qwen3.5-9B-Roblox-Luau-v1-GGUF

## Resumen

Qwen3.5-9B-Roblox-Luau-v1-GGUF es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B especializado en programación en Luau para Roblox Studio. Lo publica el usuario mas-rdt en Hugging Face y se distribuye en formato GGUF, listo para ejecutarse localmente con llama.cpp en una única GPU de 8 a 24 GB. El modelo cubre guiones de gameplay, redes con autoridad de servidor, APIs modernas de Roblox (`task`, `workspace:Raycast`, Attributes, CollectionService), construcción procedural de mapas y uso de herramientas de Roblox Studio mediante llamadas a funciones estilo MCP (`execute_luau`, `search_game_tree`, `multi_edit`).

El modelo base es Qwen3.5-9B, una arquitectura híbrida Gated DeltaNet más atención con aproximadamente 9.197 millones de parámetros. La versión más reciente del repositorio (v3) se entrenó con LoRA en bf16 sobre 11.109 conversaciones y unos 10,4 millones de tokens, e incluye soporte nativo de tool calling y un proyector de visión (mmproj) para enviar capturas de Studio. La licencia es Apache-2.0, la misma que el modelo base, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que el ecosistema de Roblox carece de modelos especializados con tool calling nativo y visión integrada; este ajuste ofrece una mejora medida de +0,51 puntos sobre el modelo base en una evaluación de 23 tareas de Luau, y puede desplegarse íntegramente en local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención (transformer con atención lineal) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de llama.cpp) |
| Tipos de cuantizacion | Q5_K_M (6,68 GB); el repositorio incluye también un proyector de visión BF16 |
| Idiomas soportados | Inglés (según la model card: `language: [en]`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención estándar. En el GGUF, los tensores de atención lineal se almacenan fusionados (`ssm_beta_alpha`, `attn_qkv_gate`), por lo que se requiere una versión reciente de llama.cpp (conversión con el commit `221f47f` del 14 de diciembre de 2026) para cargarlo correctamente; compilaciones anteriores fallan con el error `ssm_beta.weight not found`.

El ajuste fino se realizó con LoRA en bf16 (r=64, α=64) usando Unsloth, aplicando el adaptador tanto a las capas de atención y MLP como a las capas de atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`). El entrenamiento duró 2 épocas con tasa de aprendizaje 0,0001 y decaimiento coseno, secuencia de 8192 tokens, y una única GPU NVIDIA A100 de 40 GB durante aproximadamente 93 minutos. La pérdida final de validación fue de 0,417, calculada solo sobre las respuestas del asistente. Los datos provienen de 11.109 conversaciones (~10,4 millones de tokens) de seis fuentes: TorpedoSoftware/Roblox-Luau-Reasoning-v1.0 (3.484 filas), LuauLeetcode (1.500), RobloxQA-v2.0 (3.000), the-luau-stack (1.498), roblox-info-dump (1.161) y NousResearch/hermes-function-calling-v1 (466). El conjunto se filtró con `luau-analyze` para validar sintaxis y con reglas contra APIs obsoletas; las muestras de tool calling se renderizaron con la plantilla de chat nativa de Qwen.

## Capacidades

- Generación de código Luau tipado para Roblox Studio, con APIs modernas (`task`, `workspace:Raycast`, Attributes, CollectionService) y sin uso de funciones obsoletas como `wait()` o `spawn()`.
- Construcción procedural de mapas y entornos mediante código (partes, terreno, matemáticas de CFrame).
- Programación de sistemas de gameplay y redes con autoridad de servidor (RemoteEvents, validación de seguridad en remotes).
- Tool calling nativo en formato OpenAI: el modelo emite llamadas de herramienta que llama.cpp parsea a `tool_calls`, compatible con agentes que hablan MCP como el servidor MCP integrado de Roblox Studio (`execute_luau`, `search_game_tree`, `multi_edit`).
- Capacidad de visión: con el proyector `Qwen3.5-9B.BF16-mmproj.gguf` puede procesar capturas de pantalla de Studio (pipeline `image-text-to-text`).
- Modo de razonamiento (etiquetas think) activable por petición mediante `chat_template_kwargs.enable_thinking`; se puede desactivar para respuestas cortas y directas.
- Generación de interfaces de usuario en código (puntuación de 0,99 en la evaluación del autor).
- Conversación multi-turno con 32.768 tokens de contexto.

## Casos de uso

- **Generación de scripts de gameplay en Roblox Studio**: el modelo produce código Luau tipado y válido sintácticamente (verificado con `luau-analyze`), con APIs modernas y sin funciones obsoletas, lo que reduce el tiempo de iteración en el desarrollo de mecánicas de juego.
- **Automatización de Roblox Studio mediante MCP**: integrado como servidor llama.cpp con `--jinja`, el modelo emite llamadas nativas a herramientas como `execute_luau` o `multi_edit`, permitiendo a un agente crear y modificar objetos directamente en la sesión abierta de Studio a partir de instrucciones en lenguaje natural.
- **Construcción procedural de mapas**: el modelo genera código que crea partes, terreno y geometría mediante CFrame; su puntuación de 0,73 en construcción de mapas (frente a 0,00 del base) lo hace adecuado para prototipado rápido de niveles, aunque el resultado debe revisarse en Studio.
- **Auditoría de seguridad en remotes**: con una puntuación de 0,83 en seguridad de remotes, el modelo puede revisar y reescribir código de red para garantizar validación en el servidor y evitar exploits en RemoteEvents.
- **Generación de interfaces de usuario en código**: con 0,99 en UI en código, es útil para crear menús, HUD y pantallas de juego mediante scripts de Luau sin editor visual.
- **Asistente de documentación y preguntas sobre Roblox**: el modelo responde preguntas técnicas sobre la API de Roblox (76,5 % en RobloxQA-v1 MCQ, 200 preguntas retenidas), útil como asistente local para consultas de desarrollo.
- **Revisión de capturas de Studio con visión**: enviando capturas de pantalla junto con el prompt, el modelo puede analizar el estado visual de una escena y proponer cambios de código o ajustes de layout.

## Benchmarks y rendimiento

Evaluación del autor (v3 frente al modelo base), 23 tareas escritas a mano, decodificación greedy, modo de razonamiento desactivado. Puntuación de 0 a 1 por tarea: sintaxis válida (`luau-analyze`), APIs requeridas presentes, calidad de código (sin `wait()`/`spawn()`, sin errores de tipo o lint con `luau-lsp` y `selene`, partes ancladas y con padre en construcciones).

| Categoría | Qwen3.5-9B base | v3 | Δ |
|---|---|---|---|
| Construcción de mapas / entornos | 0,00 | 0,73 | +0,73 |
| Luau puro (tipado) | 0,15 | 0,80 | +0,65 |
| Seguridad de remotes | 0,15 | 0,83 | +0,68 |
| Sistemas de gameplay | 0,39 | 0,60 | +0,21 |
| Tool calling en Studio | 1,00 | 1,00 | +0,00 |
| UI en código | 0,00 | 0,99 | +0,99 |
| **Global** | 0,26 | 0,77 | +0,51 |
| RobloxQA-v1 MCQ (200, retenido) | 73,0 % | 76,5 % | +3,5 % |

Notas del autor: parte de la baja puntuación del modelo base se debe a que responde en prosa sin bloque de código; las tareas de tool calling solo comprueban que se invoque la herramienta correcta, por lo que ambos modelos obtienen 1,0. Probado en llama.cpp: las llamadas de herramienta se parsean a `tool_calls` con Luau válido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB con la cuantización Q5_K_M (6,68 GB de pesos) más overhead de contexto; el autor indica que funciona en una única GPU de 8 a 24 GB.
- GPU recomendadas: NVIDIA A100 40 GB (usada para el entrenamiento), H100, RTX 4090, RTX 3090; cualquier GPU con al menos 8 GB de VRAM para la cuantización Q5_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con Q5_K_M; la versión v1 (QLoRA 4-bit) puede requerir menos.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `-ngl 99`, `-fa on`), API compatible con OpenAI en el puerto 8080; soporte de visión con `--mmproj Qwen3.5-9B.BF16-mmproj.gguf`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.
- Requisito crítico: versión reciente de llama.cpp (commit `221f47f` o posterior) por los tensores fusionados de atención lineal.
- Parámetros de muestreo sugeridos: `--temp 0.6 --top-p 0.95 --top-k 20 --min-p 0 --reasoning-format deepseek`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Roblox-Luau (este) | ~9,2 B | 32.768 tokens | Luau / Roblox Studio, tool calling, visión | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9,2 B | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| Qwen3.5-9B-Roblox-Luau v1 (archivo) | ~9,2 B | no disponible | Luau / Roblox (QLoRA 4-bit) | Apache-2.0 | `archive/v1/` en el mismo repo |

No se dispone de información sobre otros modelos especializados en Luau o Roblox con los que comparar directamente; los datos de la tabla se limitan a lo publicado en la model card.

## Limitaciones y advertencias

- Modelo de 9B: adecuado para scripts y funcionalidades individuales, pero los sistemas multiarchivo extensos requieren revisión humana.
- La construcción de mapas es código procedural (partes, terreno, matemáticas de CFrame); siempre hay que comprobar el resultado en Studio, ya que la colisión y el layout pueden ser incorrectos.
- El conocimiento refleja los datos de entrenamiento; las APIs nuevas de Roblox pueden faltar. Conviene combinarlo con recuperación de documentación para información actualizada.
- Riesgo de alucinación en APIs o comportamientos de Roblox no cubiertos por el entrenamiento; revisar el código generado antes de publicar un juego (seguridad, rendimiento, términos de servicio de Roblox).
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales; los datasets de terceros (TorpedoSoftware, NousResearch) tienen sus propias licencias permisivas según el autor.
- Dependencia de una versión reciente de llama.cpp para cargar los tensores de atención lineal fusionados.
- El idioma principal es el inglés; el soporte multilingüe no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mas-rdt/Qwen3.5-9B-Roblox-Luau-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset TorpedoSoftware/Roblox-Luau-Reasoning-v1.0: https://huggingface.co/datasets/TorpedoSoftware/Roblox-Luau-Reasoning-v1.0
- Dataset TorpedoSoftware/LuauLeetcode: https://huggingface.co/datasets/TorpedoSoftware/LuauLeetcode
- Dataset TorpedoSoftware/RobloxQA-v2.0: https://huggingface.co/datasets/TorpedoSoftware/RobloxQA-v2.0
- Dataset TorpedoSoftware/the-luau-stack: https://huggingface.co/datasets/TorpedoSoftware/the-luau-stack
- Dataset TorpedoSoftware/roblox-info-dump: https://huggingface.co/datasets/TorpedoSoftware/roblox-info-dump
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
