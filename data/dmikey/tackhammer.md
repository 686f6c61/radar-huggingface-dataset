# dmikey/tackhammer

## Resumen

Tackhammer es un paquete de modelos y adaptadores para el runtime local homónimo (aplicación de escritorio desarrollada por dmikey), empaquetado en un repositorio de Hugging Face con formato MLX y pesos en safetensors. No es un modelo entrenado desde cero: agrupa checkpoints cuantizados de la familia Qwen (Qwen3.5 0.8B, Qwen3.5 4B, Qwen3 4B Instruct 2507 y Qwen3 0.6B, todos en versión 4 bits de mlx-community) junto con adaptadores LoRA propios de rango 8 para tareas de edición web, selección de herramientas e intentos de reparación de código Python.

El paquete resuelve el problema de despliegue local en Apple Silicon: proporciona una estructura de directorios previsible (`model-q35/0.8B`, `model-q35/4B`, `model-fast`, `model`) y un `coding-model.json` con revisiones originales y digests SHA-256, de modo que la aplicación Tackhammer puede cargar modelos y adaptadores sin descargas manuales. Su relevancia es logística más que algorítmica: demuestra un patrón de distribución reproducible para stacks de inferencia local con modelos de 0.6B a 4B parámetros, orientado a edición de código y flujos de agente.

El repositorio ocupa 6.6 GB y se publica bajo licencia Apache 2.0, heredada de los pesos Qwen subyacentes, con la excepción del tokenizador de características Potion Base 8M, que mantiene licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3 y Qwen3.5, pesos MLX cuantizados) + adaptadores LoRA de rango 8 |
| Parametros totales | Variable segun checkpoint: 0.6B, 0.8B y 4B (Qwen3 / Qwen3.5) |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (checkpoints `-4bit` de mlx-community); adaptadores LoRA en precision original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (Potion Base 8M bajo MIT) |
| Formato de pesos | MLX safetensors; adaptadores LoRA en safetensors (`workbench/lora-web/adapter`) |

## Arquitectura y entrenamiento

Los pesos base son cuantizaciones MLX de 4 bits sin modificar de modelos Qwen3 y Qwen3.5 publicadas por mlx-community: Qwen3.5 0.8B y 4B para los modos Medium y Heavy, y Qwen3 0.6B / 4B Instruct 2507 para los modos Lite y especialistas compatibles. El autor no altera estos checkpoints, solo los reorganiza en rutas que coinciden con las que espera la aplicación Tackhammer (`model-q35/0.8B`, `model-q35/4B`, `model-fast`, `model`).

Los adaptadores propios se entrenaron con MLX en un Apple M1 y usan ejemplos sintéticos. El adaptador de edición web (`workbench/lora-web/adapter`) tiene rango 8, actúa sobre las últimas ocho capas de Qwen3 0.6B, pesa 2.364.381 bytes y tiene SHA-256 `076976c70dac3ec99c72fb66a6823a00868437d2bc5f659616e7bb7c923c4565`. El adaptador de reparación (`workbench/lora-repair`) también es de rango 8 y selecciona una operación de un vocabulario fijo a partir de títulos de issues de Python; no genera funciones completas. Los adaptadores de intención y línea apuntan a Qwen3 0.6B, y los de web y herramientas a Qwen3 4B. No se documentan volúmenes de tokens de entrenamiento, composición del dataset, RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento heredados de los modelos Qwen3 / Qwen3.5 subyacentes.
- Edición de código a nivel de línea mediante el adaptador web sobre Qwen3 0.6B.
- Clasificación de operaciones de reparación de código Python a partir de títulos de issues (vocabulario fijo, rango 8).
- Selección de herramientas y flujo de agente mediante adaptadores específicos sobre Qwen3 4B.
- Ejecución de inferencia totalmente local en Apple Silicon mediante MLX.
- Integración con la aplicación Tackhammer mediante carga de adaptadores compatibles.
- Capacidades multilingües: no disponibles en la documentación del paquete (dependen de los checkpoints Qwen3 base).

## Casos de uso

- Edición asistida de código en el editor: el adaptador web sobre Qwen3 0.6B aplica cambios de una sola línea sobre fragmentos propuestos por el usuario, con coste de cómputo mínimo en un Mac con chip Apple.
- Clasificación de issues para triaje automático: el adaptador de reparación mapea el título de un issue Python a una operación predefinida (añadir import, renombrar, eliminar línea, etc.) y permite encaminar el ticket al operador adecuado.
- Entorno de desarrollo sin conexión: todo el stack de 0.6B a 4B se ejecuta en local con MLX, apto para equipos con requisitos de confidencialidad que no pueden enviar código a APIs externas.
- Evaluación de agentes de código: el repositorio incluye un runner de SWE-bench (`workbench/swe`) que evalúa el conjunto de operadores y un fallback de 4B, útil para reproducir experimentos de edición sobre issues reales.
- Selección de herramientas en un asistente personal: los adaptadores sobre Qwen3 4B permiten decidir entre buscar en la web, invocar una herramienta o responder directamente, dentro de la aplicación Tackhammer.
- Reproducibilidad de entornos de inferencia: `coding-model.json` con revisiones originales y SHA-256 permite fijar versiones de modelos y adaptadores en pipelines internos, evitando deriva por actualizaciones ascendentes de los checkpoints de mlx-community.
- Prototipado de fine-tuning en Apple Silicon: los scripts de `setup_models.py` y las recetas de entrenamiento en `workbench/lora-web/README.md` sirven como plantilla para entrenar adaptadores de rango 8 sobre modelos Qwen cuantizados en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un runner de evaluación sobre SWE-bench (`workbench/swe`) para el adaptador de reparación y un fallback de 4B, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM/unified memory estimada en inferencia: alrededor de 0.4 GB para Qwen3 0.6B en 4 bits, 0.6 GB para Qwen3.5 0.8B en 4 bits y 2.5-3 GB para los checkpoints de 4B en 4 bits, más overhead de MLX y del runtime (~1-2 GB).
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El autor entrenó los adaptadores en un M1; no se documenta soporte CUDA.
- Cabe en equipos consumer: sí, en cualquier Mac con al menos 8 GB de memoria unificada para los modelos de 0.6B-0.8B y 16 GB para los de 4B.
- Opciones de despliegue: librería `mlx` de Apple, aplicación Tackhammer (carga y selección de adaptadores), y `setup_models.py` para preparar el entorno de modelos. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dmikey/tackhammer | 0.6B / 0.8B / 4B (bundle) | No disponible | MLX safetensors + LoRA | Apache 2.0 (MIT en Potion) | Hugging Face, GitHub del author |
| Qwen3-0.6B | 0.6B | No disponible | safetensors / GGUF / MLX | Apache 2.0 | Hugging Face oficial y mlx-community |
| Qwen3.5-4B | 4B | No disponible | safetensors / MLX | Apache 2.0 | Hugging Face (mlx-community) |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | safetensors / GGUF / MLX | Apache 2.0 | Hugging Face (Qwen y mlx-community) |

Tackhammer no introduce pesos nuevos de gran tamaño: es un empaquetado con adaptadores específicos sobre esos modelos Qwen, por lo que la comparación relevante es entre el bundle y los checkpoints base individuales. La principal diferencia es la organización de rutas, los adaptadores de tarea y el runner de evaluación, no la calidad del modelo base.

## Limitaciones y advertencias

- Los adaptadores se entrenaron con ejemplos sintéticos y el propio autor los califica de experimentales; los cambios propuestos deben revisarse antes de aplicarlos.
- El adaptador de reparación solo selecciona operaciones de un vocabulario fijo y no genera funciones completas; no sirve para reparaciones fuera de ese vocabulario.
- No hay datos de benchmarks ni de contexto en la documentación del paquete; el rendimiento real depende íntegramente de los modelos Qwen cuantizados subyacentes.
- La cuantización de 4 bits introduce degradación frente a los checkpoints originales en precisión BF16/FP16, especialmente en tareas de razonamiento y código.
- El repositorio es MLX, por lo que el despliegue queda limitado a Apple Silicon; no se documenta compatibilidad con GPUs NVIDIA o AMD.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay señales de uso en producción ni de mantenimiento a medio plazo.
- Los checkpoints Qwen base pueden actualizarse aguas arriba; el archivo `coding-model.json` con SHA-256 es la única garantía de reproducibilidad, por lo que conviene verificar los digests al cargar.
- Clasificación de intención y selección de herramientas con modelos de 0.6B y 4B en 4 bits limitan la fiabilidad en diálogos largos o ambiguos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dmikey/tackhammer
- Adaptador de edición web: https://huggingface.co/dmikey/tackhammer/tree/110812e9926b3a82d50dcadba7315806bda0a3b8/workbench/lora-web/adapter
- Aplicación Tackhammer: https://github.com/dmikey/tackhammer
- Guía de evaluación SWE: https://github.com/dmikey/tackhammer/tree/main/workbench/swe
- Checkpoint Qwen3.5 0.8B 4bits (MLX): https://huggingface.co/mlx-community/Qwen3.5-0.8B-4bit/tree/da28692b5f139cb0ec58a356b437486b7dac7462
- Checkpoint Qwen3.5 4B 4bits (MLX): https://huggingface.co/mlx-community/Qwen3.5-4B-4bit/tree/0e7ffd5c629ef7719d4cbc04069232580bfa9d9c
- Checkpoint Qwen3-4B-Instruct-2507 4bits (MLX): https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Checkpoint Qwen3-0.6B 4bits (MLX): https://huggingface.co/mlx-community/Qwen3-0.6B-4bit
- Potion Base 8M (tokenizador de características): https://huggingface.co/minishlab/potion-base-8M
