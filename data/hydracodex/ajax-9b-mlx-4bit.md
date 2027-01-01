# HYDRACODEX/Ajax-9B-MLX-4bit

## Resumen

Ajax 9B MLX 4-bit es una cuantización en 4 bits para Apple silicon del modelo Ajax-9B, desarrollado por HYDRACODEX sobre la base de Qwen/Qwen3.5-9B. Está empaquetado en formato MLX (safetensors) y pensado para ejecutarse en Macs con chips de Apple mediante la librería `mlx-vlm`. El modelo se distribuye junto a un adaptador (`ajax-adapter`) que la model card describe como de uso obligatorio.

Su enfoque principal es el uso de herramientas y agentes: los tags de la ficha incluyen `agent` y `tool-use`, y el autor indica que el ajuste se realizó específicamente para las herramientas de la aplicación Odysseus. Por ello, la ficha recomienda no emplearlo fuera de ese entorno. El repositorio ocupa 8,5 GB e incluye un `model.safetensors` de 7,5 GB (4 bits) y un adaptador de 0,35 GB. La licencia es Apache 2.0.

La relevancia de esta ficha es limitada por ahora: el repositorio no tiene descargas ni likes, no se declaran idiomas soportados y no se aportan datos de arquitectura interna, entrenamiento ni benchmarks al margen de una cifra de GAIA (48,3 en una pasada) mencionada en la tabla de archivos de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base etiquetado como `qwen3_5`; detalles de arquitectura no publicados en la ficha) |
| Parametros totales | No disponible (el nombre comercial indica 9B, pero no se verifica en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); el tag de la ficha indica `8-bit`, lo que contradice el nombre del repositorio y la tabla de archivos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con adaptador separado en `ajax-adapter` |

## Arquitectura y entrenamiento

No se publican detalles sobre la arquitectura interna, el número de capas, el mecanismo de atención ni la composición del dataset de entrenamiento. La única información estructural disponible es que se trata de una cuantización MLX en 4 bits del modelo base Qwen/Qwen3.5-9B, con una relación `quantized` declarada en los metadatos, y que se acompaña de un adaptador LoRA-like (`ajax-adapter`) descrito como necesario en todo momento.

La model card indica que el modelo fue entrenado específicamente para las herramientas de Odysseus, lo que sugiere un ajuste orientado a llamadas a funciones y flujos de agente. No se indica si hubo RLHF, DPO u otras etapas de alineamiento, ni el número de tokens de entrenamiento. Tampoco se documenta ninguna innovación técnica más allá del uso de decodificación especulativa con un modelo borrador MTP (`--draft-kind mtp --draft-block-size 3`) en el script de servicio.

## Capacidades

- Generación de texto en el marco de `mlx-vlm`, con soporte de adaptador.
- Uso de herramientas y function calling, según los tags `agent` y `tool-use`.
- Ejecución de flujos de agente multi-paso, orientada a las herramientas de Odysseus.
- Decodificación especulativa con modelo borrador MTP (factor de bloque 3) para acelerar la inferencia.
- Capacidades multilingües: no disponible.
- Visión: el uso de `mlx-vlm` sugiere soporte de entrada visual, pero no se documenta explícitamente en la ficha.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Automatización de tareas en macOS con Apple silicon: el modelo se sirve localmente con `mlx-vlm` y un endpoint HTTP (`serve_ajax.py`), lo que permite integrarlo en flujos de trabajo de escritorio sin depender de la nube.
- Agente de herramientas dentro de Odysseus: es el escenario para el que el autor lo diseñó, con el adaptador `ajax-adapter` cargado y el enrutado gestionado por Ajax Router.
- Asistente local con llamadas a funciones: los tags `agent` y `tool-use` indican que el ajuste cubre la selección y ejecución de herramientas, adecuado para prototipos de agentes en entorno personal.
- Evaluación de cuantización 4-bit en MLX: útil para medir la degradación de calidad frente al modelo base Qwen/Qwen3.5-9B en tareas de agente (la ficha cita GAIA 48,3 en una pasada).
- Pruebas de decodificación especulativa: el script de servicio permite experimentar con MTP y tamaño de bloque 3 para medir latencia en chips Apple.
- Desarrollo de recetas de despliegue local: el repositorio sirve como ejemplo de empaquetado MLX con adaptador separado y servidor HTTP incluido.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GAIA | 48,3 | Una pasada, según la tabla de archivos de la model card |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 8,5 GB; el archivo `model.safetensors` pesa 7,5 GB y el adaptador 0,35 GB. Se recomienda al menos 10-12 GB de memoria unificada para cargar pesos y contexto.
- GPU recomendadas: chips Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. No está pensado para GPU NVIDIA.
- Compatibilidad con GPU de consumo: sí, en Macs con Apple silicon; no aplica a RTX 4090 ni similares.
- Opciones de despliegue: `mlx-vlm==0.8.6` con `serve_ajax.py` y endpoint HTTP en `127.0.0.1:8080`. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El script habilita decodificación especulativa (`--draft-kind mtp --draft-block-size 3`) para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ajax 9B MLX 4-bit | No disponible (nombre indica 9B) | No disponible | Apache 2.0 | Hugging Face, formato MLX | Cuantización 4-bit con adaptador obligatorio |
| Qwen/Qwen3.5-9B (modelo base) | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face | Base declarada del modelo |
| Ajax-9B (original) | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face | Versión sin cuantizar MLX a la que enlaza la model card |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El autor recomienda no usar Ajax fuera de Odysseus, ya que el ajuste se hizo para las herramientas de esa aplicación; el rendimiento en otros entornos puede degradarse.
- El adaptador `ajax-adapter` es obligatorio según la model card; cargar solo `model.safetensors` puede producir resultados incorrectos.
- Inconsistencia en la cuantización: el nombre del repositorio y la tabla de archivos indican 4 bits, pero los tags de la ficha incluyen `8-bit`. Conviene verificar la configuración antes de desplegar.
- No se documentan idiomas soportados, sesgos, tasa de alucinación ni contexto máximo.
- El modelo base Qwen/Qwen3.5-9B y el propio Ajax-9B no tienen datos verificados en esta ficha; conviene consultar sus páginas.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero las herramientas de Odysseus y el enrutado Ajax Router pueden tener sus propias condiciones que deben revisarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HYDRACODEX/Ajax-9B-MLX-4bit
- Modelo original Ajax-9B: https://huggingface.co/pewdsiepie/Ajax-9B
- Repositorio de Odysseus: https://github.com/odysseus-dev/odysseus
- Ajax Router: https://huggingface.co/pewdsiepie/Ajax-Router
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
