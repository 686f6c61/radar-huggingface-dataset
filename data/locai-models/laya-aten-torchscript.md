# locai-models/laya-aten-torchscript

## Resumen

`laya-aten-torchscript` es una conversión de formato del modelo base `convaiinnovations/laya`, publicada por LocAI. No se trata de un modelo nuevo ni de un fine-tuning: es el encoder en inglés de Laya trazado a TorchScript y comprimido con Zstandard, junto con los pesos F32 de la cabeza de decisión y acción, empaquetados para la ruta de inferencia ATen CPU de LocAI. El repositorio contiene únicamente los ficheros derivados; el resto de artefactos del publicador original se descargan desde el repositorio upstream en una revisión fijada.

El modelo base Laya pertenece a la familia de agentes de decisión de ConvAI Innovations, orientada a la selección de acciones en entornos interactivos. Por los artefactos que expone (`encoder/config.json`, `rl_agent_config.json`, `tokenizer/`, `head.safetensors`), la arquitectura combina un encoder textual con una cabeza de política/acción, en la línea de los agentes de reinforcement learning guiados por lenguaje. El repositorio derivado ocupa 1,0 GB: 934.637.941 bytes para `encoder.pt.zst` y 106.051.868 bytes para `head.safetensors`.

La relevancia de esta ficha es acotada y conviene subrayarla: es un artefacto de despliegue, no un modelo evaluado. La propia model card declara explícitamente que es "una conversión de formato sin ninguna pretensión de calidad" y que no se ejecutó ninguna evaluación para producirlo. Su interés práctico está en servir como pieza reproducible de dos perfiles de despliegue concretos de LocAI sobre CPU Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (texto, inglés) + cabeza de decisión y acción F32; artefacto TorchScript para ruta ATen CPU |
| Parametros totales | no disponible (el tamaño del repo, 1,0 GB, incluye el grafo trazado y la cabeza, no un recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos de la cabeza se distribuyen en F32 y el encoder se empaqueta con compresión Zstandard (`zstd -3 -T1`), que es compresión de fichero, no cuantización |
| Idiomas soportados | inglés (el nombre del perfil es `laya-english-aten-*`; la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 (la del modelo base) |
| Formato de pesos | `encoder.pt.zst` (TorchScript comprimido con Zstandard) y `head.safetensors` (safetensors F32) |

## Arquitectura y entrenamiento

El artefacto se compone de dos piezas. La primera es el encoder de Laya trazado a TorchScript mediante `torch.jit.trace`, lo que produce un grafo estático con registros `code` y `debug_pkl` que embeben rutas absolutas del sistema de origen (prefijo del intérprete y ruta del script exportador, con números de línea). La segunda es la cabeza de decisión y acción en F32, distribuida en safetensors. El pipeline de preparación (`prepare_laya_aten.py`) también invoca `optimize_laya_aten_graph.py` para optimizar el grafo antes del empaquetado.

No hay información sobre el entrenamiento del modelo base en la documentación disponible: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO o un pipeline de RL clásico, aunque la presencia de `rl_agent_config.json` sugiere un agente de política entrenado por refuerzo. La receta de exportación sí está documentada con precisión: Python 3.14.6, torch 2.13.0, transformers 5.12.1, tokenizers 0.22.2, safetensors 0.8.0, numpy 2.5.0 y huggingface-hub 1.21.0, todo fijado en `laya-aten-requirements.lock`.

Un detalle técnico relevante es la no reproducibilidad byte a byte: el trazado embebe rutas absolutas y nombra la raíz del archivo según el nombre del fichero fuente, de modo que el grafo trazado de 1.579.767.082 bytes que requiere el optimizador depende de dónde se ejecutó la exportación original del 23 de septiembre de 2026. Cuatro exportaciones offline en un MacBookPro18,2 pasaron 14/14 de paridad de logits brutos y reprodujeron `head.safetensors` con el mismo SHA-256, pero generaron grafos distintos (`c4f93a71`, `c04fdf38`, `42baaa97`). Los ficheros publicados son las salidas originales, verificadas contra los SHA-256 que fijan los perfiles de LocAI.

## Capacidades

- Codificación de texto en inglés: el encoder procesa entradas textuales y produce representaciones internas; es la única función verificable a partir de los artefactos.
- Selección de acciones en entornos de agente: la cabeza de decisión y acción emite acciones a partir de la representación del encoder, según el esquema de `rl_agent_config.json`.
- Inferencia en CPU vía ATen: el artefacto está optimizado para la ruta ATen CPU de LocAI, no para GPU.
- Paridad numérica verificada: 14/14 pruebas de paridad de logits brutos frente a la exportación de referencia.
- Generación de texto libre: no disponible; no hay evidencia de que el artefacto incluya un decodificador de lenguaje.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo thinking: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Multilingüismo: no disponible; el perfil se denomina explícitamente inglés.

## Casos de uso

- Despliegue de agentes de decisión en CPU sin GPU: el artefacto está pensado para la ruta ATen CPU de LocAI, de modo que permite servir la política de Laya en máquinas sin acelerador, usando los perfiles `laya-english-aten-apple-cpu-choice2510-local-v1` y `-v2`.
- Reproducción de pipelines de cualificación: los SHA-256 fijados y los ficheros de fixtures (`inputs.json`, `preprocessing.json`, `outputs.json`) permiten montar una verificación de integridad y paridad de logits en CI antes de desplegar una nueva build.
- Integración en aplicaciones de escritorio en macOS: el perfil está validado en Apple Silicon (MacBookPro18,2), lo que encaja con asistentes locales que necesitan inferencia offline sin depender de servicios remotos.
- Investigación en agentes guiados por lenguaje: al estar el encoder separado de la cabeza, se puede sustituir o reentrenar la cabeza manteniendo el encoder congelado, útil para experimentos de transferencia en tareas de decisión.
- Auditoría de artefactos de terceros: la receta con versiones bloqueadas y hashes por fichero permite reconstruir el entorno exacto de exportación y comprobar que los bytes servidos coinciden con los esperados.
- Archivado y distribución reproducible: la compresión Zstandard reduce el peso del encoder a 934 MB y facilita su transporte en entornos con ancho de banda limitado, manteniendo la verificación por SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ejecutó ninguna evaluación para producir esta conversión y que no se emite ninguna pretensión de calidad. El único dato de rendimiento reportado es la paridad numérica: 14/14 pruebas de logits brutos idénticos a la exportación de referencia.

## Requisitos de hardware

- VRAM: no aplica; el artefacto está orientado a CPU. El tamaño en disco es de aproximadamente 1,0 GB (934 MB del encoder comprimido más 106 MB de la cabeza en F32).
- RAM estimada: no disponible con precisión; el grafo trazado descomprimido ocupa 1.579.767.082 bytes, por lo que conviene prever al menos 2 GB de memoria libre durante la carga, además del espacio de trabajo del runtime.
- GPU recomendadas: no disponibles; el perfil es CPU Apple. No hay evidencia de soporte CUDA.
- GPU de consumo: no aplica para esta ruta; no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Plataforma validada: macOS sobre Apple Silicon (MacBookPro18,2), con Python 3.14.6 y torch 2.13.0.
- Opciones de despliegue: runtime propio de LocAI sobre ATen CPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y ninguno de ellos carga grafos TorchScript de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (encoders de agente con cabeza de política empaquetados para CPU), ni se dispone de datos de rendimiento del modelo base que permitan una comparación fundamentada.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo evaluado: no se ejecutó ninguna evaluación de calidad y la model card lo declara de forma explícita.
- No reproducible byte a byte: el trazado TorchScript embebe rutas absolutas del sistema de origen, por lo que cuatro exportaciones con el mismo entorno produjeron tres grafos distintos. Solo los bytes originales del 23 de septiembre de 2026 están verificados.
- Dependencia de ficheros upstream: el repositorio solo contiene dos ficheros derivados; el tokenizador, la configuración y los pesos base se descargan de `convaiinnovations/laya` en la revisión `1c5edc17a7acd8701df6fc341c0d179f1c62c982`. Si ese repositorio cambia o desaparece, el artefacto queda incompleto.
- Ámbito lingüístico restringido: el perfil se denomina inglés y no se declara soporte de otros idiomas.
- Sin evidencia de generación de lenguaje: no hay decodificador documentado; usar este artefacto como modelo conversacional sería un error de expectativa.
- Riesgo de alucinación y sesgos: no evaluados ni documentados; al tratarse de una política de decisión, los sesgos del dataset de entrenamiento del modelo base se trasladarían a las acciones seleccionadas sin que exista un análisis publicado.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero conviene revisar `NOTICE` y el `LICENSE` del repositorio upstream, que se incluyen por referencia.
- Madurez del artefacto: cero descargas y cero likes en el momento de la consulta, publicado y actualizado el mismo día (18 de noviembre de 2026), sin historial de uso en producción.
- Fecha de creación anómala: el campo de creación del repositorio indica 2026, lo que conviene verificar antes de integrarlo en un pipeline con requisitos de trazabilidad temporal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/locai-models/laya-aten-torchscript
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio del modelo base (código fuente): https://github.com/NandhaKishorM/laya
- Licencia del modelo base: https://raw.githubusercontent.com/NandhaKishorM/laya/573e5b62696ba441230cd6be71d593331b5d23af/LICENSE
