# mlx-community/Lumine2-OptiQ-4bit

## Resumen
Lumine2-OptiQ-4bit es una cuantizacion mixta en formato MLX de LumineResearch/Lumine2, un agente generalista para juegos construido sobre Qwen3.5-9B que observa la pantalla y actua mediante teclado y raton. El modelo original combina una torre de vision, un transformador de lenguaje de 9B parametros y una cabeza de especulacion MTP, pensado para tareas de computer use y game agents.

La version publicada por mlx-community aplica la metodologia OptiQ de precision mixta: 116 capas en 4 bits y 134 en 8 bits, con un tamaño total de 8,2 GB en disco. Mantiene la torre de vision en bf16 (optiq_vision.safetensors) y la cabeza MTP en optiq/mtp.safetensors para decodificacion especulativa, junto con un kv_config.json de cache KV en precision mixta para el servidor incluido.

Es relevante ahora porque permite ejecutar un agente multimodal de 9B en Apple Silicon sin PyTorch ni nube, con un endpoint compatible con OpenAI y Anthropic via `optiq serve`. Esta pensado para ser conducido con prompts de sistema, formato de pantalla y formato de accion especificos del entrenamiento, no como chat general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-9B con torre de vision y cabeza MTP de especulacion |
| Parametros totales | no disponible (etiqueta de familia "9B", no verificado en esta ficha) |
| Parametros activos | no aplica (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits y 8 bits en precision mixta por capa (OptiQ); torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con archivos sidecar optiq_vision.safetensors, optiq/mtp.safetensors y kv_config.json |

## Arquitectura y entrenamiento
El modelo fuente, LumineResearch/Lumine2, se construye sobre Qwen3.5-9B y amplia su backbone con percepcion visual (image-text-to-text) y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. La cuantizacion OptiQ decide el ancho de bits por capa; la asignacion concreta (116 capas a 4 bits, 134 capas a 8 bits) se reutiliza de Qwen3.5-9B-OptiQ-4bit, que comparte arquitectura y tamanos de capa, y no se ha medido de nuevo sobre este modelo.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre fases de RLHF o DPO en la informacion proporcionada. Si se documenta que el modelo fue entrenado con un prompt de sistema, un formato de pantalla y un formato de accion especificos para juegos, y que debe invocarse mediante esos formatos.

## Capacidades
- Percepcion visual de pantalla y generacion de acciones de teclado y raton (game agent / computer use).
- Generacion de texto y razonamiento multimodal con entrada de imagen y texto (pipeline image-text-to-text).
- Decodificacion especulativa gracias a la cabeza MTP empaquetada en `optiq/mtp.safetensors`.
- Formato de pesos MLX para ejecucion nativa en Apple Silicon, con libreria `mlx` y soporte `mlx-lm`.
- Servidor local con API compatible OpenAI y Anthropic via `optiq serve`.
- Cache KV en precision mixta configurada mediante `kv_config.json`.
- Soporte de tool calling y capacidades de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades: no disponible en la informacion proporcionada.

## Casos de uso
- Agente de juego automatizado en local: conectar el modelo a un emulador o juego por captura de pantalla y reenviar las acciones teclado/raton generadas; la inclusion de la cabeza MTP reduce latencia por token en Apple Silicon.
- Computer use en automatizacion de escritorio: usar la entrada de imagen de la torre de vision para navegar aplicaciones y ejecutar acciones; es adecuado porque el entrenamiento del modelo fuente esta orientado a pantalla y acciones.
- Prototipado offline de agentes en Mac: servir el modelo con `optiq serve` y consumirlo desde un cliente compatible con OpenAI o Anthropic sin depender de la nube ni de PyTorch.
- Investigacion sobre cuantizacion OptiQ: evaluar el efecto de la precision mixta por capa y de la torre de vision en bf16 sobre tareas visuales, comparando contra el modelo base no cuantizado.
- Entrenamiento y ajuste local de politicas de juego: usar el checkpoint MLX como base para fine-tuning propio en Apple Silicon antes de integrarlo en un pipeline de evaluacion.
- Demos y evaluacion de agentes in-browser: exponer el servidor local como backend de un entorno de demo con capturas de pantalla como entrada y acciones JSON como salida.
- Despliegue en entornos con restricciones de privacidad: todo el flujo de vision y accion se ejecuta en el dispositivo, lo que evita enviar capturas de pantalla a servicios externos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks sobre este checkpoint en la informacion proporcionada. La model card incluye una tabla de "Family score" medida sobre Qwen3.5-9B-OptiQ-4bit, no sobre Lumine2-OptiQ-4bit:

| Metrica (Qwen3.5-9B-OptiQ-4bit) | Resultado |
|---|---:|
| MMLU (5-shot, 1000 muestras) | 69,1% |
| GSM8K (1000 muestras, 3-shot CoT) | 81,7% |
| IFEval (set completo, estricto) | 71,2% |
| BFCL-V3 simple (200 llamadas) | 91,0% |
| HumanEval (164 problemas, pass@1) | 81,1% |
| HashHop (recuperacion en contexto largo) | 25,0% |
| Capability Score (media de 6) | 69,85 |

## Requisitos de hardware
- VRAM/unificada estimada: 8,2 GB en disco para los pesos; el modelo esta preparado para memoria unificada de Apple Silicon, no para GPU NVIDIA.
- GPU recomendadas: chips Apple Silicon (serie M completa la arquitectura); no aplica a A100, H100 ni RTX 4090 porque el formato es MLX.
- Cabe en consumer GPU: no en el sentido habitual de GPU discreta; por memoria cabe en Macs con 16 GB unificados o mas.
- Opciones de despliegue: `mlx-lm` (Python) y `optiq serve` (API compatible OpenAI y Anthropic). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Nota de despliegue: el descargador de LM Studio aplana la carpeta `optiq/`; hay que devolver `mtp.safetensors` a esa carpeta o la cabeza de especulacion no se encuentra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| mlx-community/Lumine2-OptiQ-4bit (este) | 9B (etiqueta de familia) | no disponible | 4 y 8 bits mixta + vision bf16 | apache-2.0 | safetensors MLX | Agente multimodal de pantalla, MTP incluido |
| LumineResearch/Lumine2 | 9B (etiqueta de familia) | no disponible | sin cuantizar (no disponible) | no disponible | safetensors | Modelo fuente completo |
| mlx-community/Qwen3.5-9B-OptiQ-4bit | 9B | no disponible | 4 y 8 bits mixta | no disponible | safetensors MLX | Misma asignacion de bits; sin vision ni MTP de juego |
| Qwen/Qwen3.5-9B | 9B | no disponible | sin cuantizar | no disponible | safetensors | Base textual del modelo |

## Limitaciones y advertencias
- El modelo esta disenado para ser conducido con el prompt de sistema, el formato de pantalla y el formato de accion del entrenamiento; usarlo como chat general puede degradar la salida.
- La etiqueta "4bit" identifica la familia de cuantizacion, no una media de bits: hay 134 capas en 8 bits.
- La asignacion de bits se reutiliza de Qwen3.5-9B-OptiQ-4bit sin medirse de nuevo sobre Lumine2; el rendimiento real de esta cuantizacion no esta verificado.
- Los benchmarks publicados pertenecen a otro checkpoint (Qwen3.5-9B-OptiQ-4bit) y no deben atribuirse a Lumine2.
- No hay datos publicados de sesgos, alucinacion, idiomas ni longitud de contexto en la informacion disponible.
- Licencia apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero no se documentan condiciones especificas del modelo fuente en esta ficha.
- Restriccion practica de formato: solo ejecutable en ecosistema MLX (Apple Silicon); no hay pesos GGUF indicados.
- Caveat de instalacion: con LM Studio hay que recolocar manualmente `mtp.safetensors` en `optiq/` para mantener la decodificacion especulativa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/mlx-community/Lumine2-OptiQ-4bit
- Modelo fuente: https://huggingface.co/LumineResearch/Lumine2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizacion de referencia: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
- Web del proyecto: https://mlx-optiq.com/
- Listado de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentacion: https://mlx-optiq.com/docs/
