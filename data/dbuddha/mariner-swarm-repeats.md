# dbuddha/mariner-swarm-repeats

## Resumen

MARINER Swarm Proportional Repeats es un repositorio espejo (mirror) que agrupa 30 checkpoints de modelos de lenguaje de pequeno tamano entrenados dentro del proyecto MARINER Swarm. El autor del repositorio es dbuddha, mientras que el desarrollo original corresponde a Pinlin (Calvin) Xu, Suhas Kotha, Kaiyue Wen, William Held, Percy Liang y la comunidad Marin. El repositorio no introduce un modelo nuevo, sino que consolida en un unico punto los resultados de tres familias de modelos con variantes de repeticion proporcional de datos de entrenamiento.

Los modelos subyacentes son tres arquitecturas de escala reducida: una basada en Llama de 160M de parametros entrenada sobre 1.2B tokens, otra basada en Llama de 200M entrenada sobre 6B tokens, y una basada en Qwen3 de 360M entrenada sobre 1.6B tokens. Cada familia incluye diez checkpoints etiquetados como `proportional_repeat_00` a `proportional_repeat_09`, lo que sugiere un barrido experimental sobre la proporcion de repeticion de datos durante el preentrenamiento.

La relevancia de este repositorio es principalmente de investigacion: facilita el estudio de como la repeticion proporcional de datos afecta al entrenamiento de modelos pequenos, y permite reproducir o comparar los checkpoints sin depender de los repositorios upstream. El tamano total del repositorio es de 28.7 GB en formato safetensors y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (variantes Llama y Qwen3) |
| Parametros totales | 160M, 200M y 360M segun la familia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio agrupa tres familias de modelos decoder-only de tipo transformer. Dos de ellas siguen la arquitectura Llama (160M y 200M de parametros) y la tercera sigue la arquitectura Qwen3 (360M de parametros). Los nombres de los checkpoints (`proportional_repeat_00` a `proportional_repeat_09`) indican un barrido experimental sobre la proporcion de repeticion de datos: cada checkpoint corresponde presumiblemente a una configuracion distinta de repeticion proporcional dentro del mismo presupuesto de entrenamiento.

Los volumenes de entrenamiento declarados en los nombres de los repositorios upstream son 1.2B tokens para el modelo Llama de 160M, 6B tokens para el Llama de 200M y 1.6B tokens para el Qwen3 de 360M. No se dispone de informacion sobre la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales. El repositorio incluye un archivo `manifest_pins.json` con los SHAs exactos de los commits upstream, lo que garantiza la trazabilidad de cada checkpoint.

## Capacidades

- Generacion de texto autoregresiva basica, propia de modelos decoder-only de escala reducida.
- Razonamiento limitado y tareas de conocimiento general acotadas por el tamano del modelo (160M a 360M parametros).
- Capacidad de continuacion de texto y modelado de lenguaje.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre repeticion de datos: los 30 checkpoints permiten estudiar el efecto de la repeticion proporcional en la curva de aprendizaje de modelos pequenos, comparando configuraciones con el mismo presupuesto de tokens.
- Reproducibilidad de experimentos: el `manifest_pins.json` con los SHAs upstream permite reproducir exactamente los resultados publicados por el equipo de Marin.
- Baseline para ablaciones: servir como punto de partida controlado en experimentos de scaling laws a escala reducida.
- Pruebas de pipelines de entrenamiento: el tamano manejable (160M a 360M) permite validar infraestructura de entrenamiento y evaluacion sin grandes costes de computo.
- Educacion y divulgacion: modelos pequenos utiles para demostrar conceptos de preentrenamiento y repeticion de datos en entornos docentes.
- Inferencia en hardware muy limitado: los checkpoints de 160M pueden ejecutarse en CPU o GPUs de gama baja para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0.6 GB para el modelo de 160M, 0.8 GB para el de 200M y 1.4 GB para el de 360M.
- VRAM estimada en fp16/bf16: aproximadamente 0.3 GB, 0.4 GB y 0.7 GB respectivamente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU para los modelos de 160M y 200M.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: llama.cpp, Ollama (previa conversion a GGUF), transformers con PyTorch, vLLM para los modelos de mayor tamano.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MARINER Swarm Llama 160M | 160M | no disponible | Apache-2.0 | Hugging Face (mirror) |
| MARINER Swarm Llama 200M | 200M | no disponible | Apache-2.0 | Hugging Face (mirror) |
| MARINER Swarm Qwen3 360M | 360M | no disponible | Apache-2.0 | Hugging Face (mirror) |
| SmolLM-135M (HuggingFaceTB) | 135M | 2K | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32K | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelos de escala muy reducida (160M a 360M): capacidad limitada de razonamiento, conocimiento factual y coherencia en contextos largos.
- Riesgo elevado de alucinacion en tareas de conocimiento general.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Longitud de contexto no documentada; no se debe asumir soporte de ventanas largas.
- Idiomas soportados no documentados; el entrenamiento podria estar centrado en ingles.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la atribucion upstream requerida por los autores originales.
- Repositorio espejo sin mantenimiento declarado por el autor original; posibles divergencias con los repositorios upstream.
- No apto para produccion en tareas de alta exigencia sin evaluacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dbuddha/mariner-swarm-repeats
- Upstream Llama 160M: https://huggingface.co/Calvin-Xu/mariner-swarm-llama-160m-1p2b
- Upstream Llama 200M: https://huggingface.co/Calvin-Xu/mariner-swarm-llama-200m-6b
- Upstream Qwen3 360M: https://huggingface.co/Calvin-Xu/mariner-swarm-qwen3-360m-1p6b
