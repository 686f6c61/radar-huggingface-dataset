# Feleir/chamfer-qwen3.5-4b-reasoner-v1

## Resumen

`Feleir/chamfer-qwen3.5-4b-reasoner-v1` es un ajuste fino del modelo Qwen3.5-4B en formato MLX cuantizado a 4 bits, publicado por el usuario Feleir y orientado a tareas de programacion agentica. Se trata de un especialista de texto (sin torre de vision, que ha sido eliminada) pensado para ejecutarse en Apple Silicon mediante `mlx-lm` y `vllm-mlx`, y para integrarse en el arnes de codificacion en Rust llamado Chamfer.

El modelo parte de `mlx-community/Qwen3.5-4B-MLX-4bit` y aplica un LoRA post-entrenado con ORPO (`Feleir/chamfer-qwen3.5-4b-reasoner-lora`) sobre 180 trayectorias contrastivas verificadas por compilador y tests unitarios. El objetivo es producir ediciones quirurgicas en formato `SEARCH/REPLACE` sobre fragmentos de repositorio con AST elidido, sondear contexto con `NEED_CONTEXT:` y `READ_SYMBOL:`, y reparar errores de compilacion o de tests en un unico turno de razonamiento.

Su relevancia actual es practica: reduce el tamano del repositorio en 645 MB (22,6 %) respecto al modelo base al eliminar los pesos de vision, y ofrece una alternativa local de coste cero para tareas de reparacion de codigo, con la posibilidad de derivar a un modelo remoto solo cuando falla la verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino con LoRA fusionado y re-cuantizado a 4 bits; torre de vision eliminada |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); KV cache en 8-bit segun la model card |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`), tamano de repo 2,4 GB (pesos citados de 2,21 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B en su variante MLX 4-bit. El autor elimina los pesos `vision_tower.*` en BF16 y las claves de configuracion multimodal, de modo que el motor de inferencia (`vllm-mlx`) enruta directamente al motor de texto puro (`Model route: LLM`). Sobre esa base se fusiona el LoRA `Feleir/chamfer-qwen3.5-4b-reasoner-lora`, que afecta a 66 modulos lineales re-cuantizados a 4 bits.

El post-entrenamiento utiliza ORPO (Odds Ratio Preference Optimization) sobre 180 trayectorias contrastivas verificadas por compilador y tests unitarios, procedentes del dataset `Feleir/chamfer-code-patch-orpo`. La model card declara cero fuga de benchmarks y una deriva KL de anclaje de 0,0. El entrenamiento esta orientado a tres comportamientos concretos: ediciones `SEARCH/REPLACE` sobre slices de repositorio con AST elidido, sondeos de contexto (`NEED_CONTEXT:`, `READ_SYMBOL:`) y reparacion concisa en un unico turno con etiquetas think preservadas.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think preservadas (modo razonador).
- Edicion de codigo en formato `SEARCH/REPLACE` sobre fragmentos de repositorio con AST elidido.
- Sondeo de contexto mediante `NEED_CONTEXT:` y `READ_SYMBOL:` para solicitar informacion adicional antes de editar.
- Reparacion de errores de compilacion y de tests unitarios en un solo turno.
- Soporte de lenguajes orientados a sistemas y scripting: Rust y Python aparecen explicitamente en los tags y en los benchmarks (Aider Polyglot, CRUST-Bench, BigCodeBench-Hard).
- Integracion con un arnes agentico (Chamfer) y con subagentes autonomos en enjambre (la model card reporta 5/5 repos resueltos).
- Capacidad de routing hibrido: el arnes puede derivar a un modelo remoto (Gemini 3.1 Flash-Lite) cuando falla la verificacion local.
- Capacidades de vision: no disponibles (torre de vision eliminada).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reparacion automatica de errores de compilacion en CI: el modelo recibe el fragmento de codigo con AST elidido y el mensaje del compilador, y devuelve una edicion `SEARCH/REPLACE` en un unico turno. Su entrenamiento especifico en reparacion de Turn-1 lo hace adecuado para pipelines donde el coste de un ciclo de compilacion es alto.
- Agente de codificacion local en Apple Silicon: mediante `chamfer --model vllm/Feleir/chamfer-qwen3.5-4b-reasoner-v1` se ejecuta un flujo agentico completo con coste cero, usando el routing hibrido solo si un test unitario falla.
- Refactorizacion asistida sobre repositorios Rust: el modelo esta ajustado para editar slices con AST elidido, lo que reduce el contexto necesario y evita enviar el repositorio completo al modelo.
- Generacion y reparacion de tests unitarios: la model card reporta mejoras en BigCodeBench-Hard (40,0 % frente a 24,0 % del modelo sin modo razonador), lo que lo hace util para generar codigo de bibliotecas multiples con verificacion posterior.
- Migracion de C a Rust seguro (CRUST-Bench): aunque los resultados de tests unitarios son 0 %, el modelo reduce las advertencias de Clippy respecto a la variante sin razonamiento (32 frente a 27 en la variante patch), por lo que puede usarse como primer borrador sujeto a revision humana.
- Servidor OpenAI-compatible en local: con `vllm-mlx serve ... --continuous-batching --enable-prefix-cache --reasoning-parser qwen3` se expone el modelo como endpoint para herramientas de desarrollo internas.
- Enjambre de subagentes: la model card reporta 100 % (5/5) en la prueba de subagentes autonomos sobre cinco repositorios, lo que permite desplegarlo como trabajador en pipelines multiagente.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en un Apple M2 de 16 GB:

| Benchmark | Qwen3.5-4B-MLX-4bit (stock) | chamfer-qwen3.5-4b-patch-v1 (sin razonamiento) | chamfer-qwen3.5-4b-reasoner-v1 (con etiquetas think) | reasoner-v1 + Gemini 3.1 Flash-Lite (hibrido) |
|---|---|---|---|---|
| Aider Polyglot (6 tareas Py+Rust) | 0,0 % (883 s) | 16,7 % (657 s, -25,6 % de tiempo) | 0,0 % (898 s) | 83,3 % (5/6, 96,9/100 de calidad, 268 s) |
| BigCodeBench-Hard (25 tareas multi-lib) | 44,0 % (11/25) | 24,0 % (6/25, 0 etiquetas think) | 40,0 % (10/25, +16 puntos frente a patch-v1) | 48,0 % (12/25; 58 % resuelto en local a coste 0, 0,033 USD total) |
| Offline Dreaming A/B (H1..H3) | +33,3 % | 0,0 % | +33,3 % (0 % a 33,3 % en primer intento en 17 s) | — |
| Subagent Swarm autonomo (5 repos) | 100,0 % (5/5) | 100,0 % (5/5) | 100,0 % (5/5) | — |
| CRUST-Bench (C a Rust seguro) | 0 % UT (33 avisos Clippy) | 0 % UT (27 avisos Clippy, `CircularBuffer` 0) | 0 % UT (32 avisos Clippy) | — |

## Requisitos de hardware

- VRAM/RAM unificada estimada: la model card indica aproximadamente 3,6 GB de RAM activa en Metal, incluyendo KV cache en 8-bit y el embedder `bge-small-en-v1.5-4bit` co-servido.
- GPU recomendadas: Apple Silicon; las mediciones se realizaron en un Apple M2 de 16 GB. No hay datos para GPU NVIDIA o AMD.
- Encaje en GPU de consumo: si, en equipos Apple Silicon con al menos 8-16 GB de memoria unificada; no hay datos para GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: `mlx-lm`, `vllm-mlx` (servidor OpenAI-compatible con continuous batching y prefix cache), y el arnes Chamfer CLI/TUI. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma agregada; los benchmarks reportan tiempos totales por suite (por ejemplo, 898 s en Aider Polyglot y 17 s en el primer intento de Offline Dreaming).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chamfer-qwen3.5-4b-reasoner-v1 | No disponible (base Qwen3.5-4B, 4-bit) | No disponible | BigCodeBench-Hard 40,0 %; Aider Polyglot 0,0 % en solitario | Apache 2.0 | Hugging Face, formato MLX |
| mlx-community/Qwen3.5-4B-MLX-4bit (base) | 4B (segun nombre) | No disponible | BigCodeBench-Hard 44,0 %; Aider Polyglot 0,0 % | Apache 2.0 (heredada) | Hugging Face, MLX |
| chamfer-qwen3.5-4b-patch-v1 (variante sin razonamiento) | No disponible | No disponible | Aider Polyglot 16,7 %; BigCodeBench-Hard 24,0 % | Apache 2.0 | Hugging Face, MLX |
| reasoner-v1 + Gemini 3.1 Flash-Lite (hibrido) | No disponible | No disponible | Aider Polyglot 83,3 %; BigCodeBench-Hard 48,0 % | Depende del proveedor remoto | Requiere acceso a Gemini |

## Limitaciones y advertencias

- El modelo es exclusivamente de texto: la torre de vision ha sido eliminada, por lo que no admite entradas de imagen.
- Los resultados en Aider Polyglot en solitario son 0,0 %, lo que indica que el modelo no resuelve tareas complejas de edicion multiarchivo sin el routing hibrido.
- En CRUST-Bench (migracion de C a Rust seguro) no pasa tests unitarios (0 %) y mantiene 32 avisos de Clippy; no es apto como generador autonomo de Rust seguro sin revision humana.
- El ajuste se realizo sobre 180 trayectorias, un volumen pequeno; el riesgo de sobreajuste al formato `SEARCH/REPLACE` y a los sondeos `NEED_CONTEXT:`/`READ_SYMBOL:` es alto fuera de ese flujo.
- La lista de idiomas soportados no esta declarada; no hay garantia de comportamiento multilingue.
- La longitud de contexto no esta documentada.
- El modelo depende de MLX y Apple Silicon; no hay pesos GGUF ni safetensors estandar para despliegue en GPU NVIDIA.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el LoRA deben cumplir tambien sus respectivas licencias.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de memoria a partir del mismo.
- Riesgo de alucinacion en ediciones de codigo: las metricas de verificacion por compilador y tests unitarios son la salvaguarda recomendada antes de aplicar cambios.

## Enlaces

- Hugging Face: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-reasoner-v1
- LoRA base: https://huggingface.co/Feleir/chamfer-qwen3.5-4b-reasoner-lora
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/Feleir/chamfer-code-patch-orpo
- Repositorio Chamfer: https://github.com/feleir/chamfer
