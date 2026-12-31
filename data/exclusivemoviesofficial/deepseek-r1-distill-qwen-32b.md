# ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B

## Resumen

`ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B` es una redistribución no oficial, publicada por EXCLUSIVE MOVIES LTD, de los pesos del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` de DeepSeek. El autor declara que la organización no ha entrenado, ajustado ni modificado el modelo: se trata de una copia de los pesos originales (revisión `711ad2ea6aa40cfca18895e8aca02ab92df1a746`) bajo una licencia declarada como `proprietary-exclusive-movies-ltd` en los metadatos del Hub, aunque la model card reproduce la licencia `mit` del modelo fuente.

El modelo subyacente es un Qwen2 de 32.763.876.352 parámetros destilado a partir de DeepSeek-R1, orientado a generación de texto y conversación con razonamiento paso a paso mediante etiquetas think. Su relevancia práctica es que ofrece capacidades de razonamiento de la familia R1 en un tamaño de 32B, desplegable en GPUs de gama alta para consumo (por ejemplo, una RTX 4090 con cuantización de 4 bits) o en nodos con 65 GB de RAM en precisión completa.

**Advertencia crítica:** la model card documenta que el archivo `model-00008-of-00008.safetensors` de este repositorio sirve bytes incorrectos (28.879.938 bytes distintos en el rango 48.000.000–111.999.999, sha256 `edd785e4da57fb38ce1005f7490b779e665dff01cc3f0f8a46d5b1e5573b6e35`). El modelo carga sin errores pero produce resultados erróneos sin señal visible. El autor publica una versión troceada correcta en `sharded/` como reemplazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun el tag `qwen2` del Hub) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo solo publica safetensors en precision completa) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Metadatos del Hub: `proprietary-exclusive-movies-ltd`; la model card declara `mit` para el modelo fuente |
| Formato de pesos | safetensors (8 shards, 69,6 GB; shard 8 afectado por corrupcion, con reemplazo troceado en `sharded/`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 32.763.876.352 parámetros, derivado por destilación de razonamiento desde DeepSeek-R1. La model card de este repositorio reproduce íntegramente la model card de los autores originales de DeepSeek-R1 y no aporta detalles propios adicionales sobre la arquitectura ni sobre el entrenamiento; la información sobre datos de entrenamiento, número de tokens, composición del dataset o uso de RLHF/DPO no está disponible en la información proporcionada.

EXCLUSIVE MOVIES LTD declara explícitamente que no ha entrenado, ajustado ni evaluado el modelo, y que los archivos compartidos con el repositorio de origen eran idénticos byte a byte según sha256 en la comprobación del 2026-12-09. La corrección del 2026-12-16 documenta un defecto de bytes en el shard 8: el id LFS registrado apunta a los bytes correctos, pero lo servido desde esa ruta difiere. El encabezado safetensors está intacto y solo cambian datos de tensores, por lo que el cargador carga el modelo sin error y este ejecuta salidas incorrectas. El reemplazo `sharded/` contiene cuatro objetos safetensors que reconstruyen los mismos 30 tensores del shard 8, verificados byte a byte frente al repositorio upstream, pero no han sido probados en carga por limitaciones de memoria del host (65 GB de RAM requeridos frente a 1 GB disponible).

## Capacidades

- Generación de texto y conversacional multirregla, con soporte de razonamiento paso a paso mediante etiquetas think (heredado de la familia DeepSeek-R1).
- Destilación de capacidades de razonamiento de DeepSeek-R1 en un modelo base Qwen2 de 32B.
- Tag `text-generation-inference` y `endpoints_compatible`, lo que indica compatibilidad con TGI y endpoints del Hub.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada, aunque las etiquetas think implican cadenas de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada (el campo de idiomas del Hub está vacío).
- Capacidades especiales (visión, audio, modo thinking documentado por este repositorio): no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento matemático y resolución de problemas: el modelo puede generar cadenas de razonamiento largas en etiquetas think antes de dar la respuesta final, adecuado para problemas de aritmética, álgebra y lógica que requieren pasos intermedios verificables.
- Generación y revisión de código en pipelines de desarrollo: al ser un modelo de 32B basado en Qwen2, puede integrarse en flujos de revisión de código o generación de tests, aunque su uso en producción requiere la cuantización y el ensamblado correcto de los shards.
- Despliegue self-hosted como asistente conversacional: con cuantización de 4 bits cabe en una GPU de consumo de 24 GB como la RTX 4090, lo que permite un asistente interno sin dependencia de APIs externas.
- Evaluación de destilación de razonamiento: investigadores que estudian la destilación de DeepSeek-R1 sobre bases Qwen2 pueden usar los pesos como referencia, siempre que no se utilice el shard 8 original.
- Fine-tuning sobre dominio específico: al ser un modelo pequeño frente a las variantes de 671B de R1, se presta a ajuste fino supervisado con LoRA/QLoRA para tareas verticales.
- Prototipado en entornos con RAM abundante: con 65 GB de RAM se puede cargar en float16 sin cuantización en una estación de trabajo o en un nodo CPU con suficiente memoria.
- Advertencia de uso: cualquier caso de uso en producción debe usar la versión `sharded/` del shard 8 o los pesos upstream de `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B`, nunca el archivo original defectuoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~65 GB en float16 (32.763.876.352 parámetros × 2 bytes), ~32-35 GB en int8 o cuantización de 8 bits, ~18-20 GB en 4 bits, ~12-15 GB en cuantización de 3 bits o menor.
- GPU recomendadas: A100 80GB, H100 80GB o dos A100 40GB para precisión completa; L40S o RTX 6000 Ada (48 GB) para 8 bits.
- GPU de consumo: cabe en una RTX 4090 (24 GB) con cuantización de 4 bits; no cabe en una RTX 3090 24GB sin cuantización; modelos de 12 GB requieren cuantizaciones más agresivas.
- RAM del host: la model card indica que la carga completa del modelo de 32B requiere aproximadamente 65 GB de RAM.
- Opciones de despliegue: transformers (librería declarada en el Hub), vLLM, llama.cpp, Ollama y TGI (tag `text-generation-inference` presente); `endpoints_compatible` sugiere compatibilidad con los endpoints gestionados del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B` (este repo) | 32.763.876.352 | no disponible | metadatos: `proprietary-exclusive-movies-ltd`; model card: `mit` | Hub, 446 descargas | Redistribucion no oficial con shard 8 corrupto; usar `sharded/` como reemplazo |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` | 32.763.876.352 | no disponible | `mit` segun la model card | Hub oficial | Repositorio upstream; pesos correctos |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B` | no disponible | no disponible | `mit` segun la familia R1 | Hub oficial | Menor tamaño, menor huella de memoria |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | no disponible | no disponible | `mit` segun la familia R1 | Hub oficial | Variante mínima para entornos restringidos |

No se dispone de datos de benchmarks en la información proporcionada para comparar el rendimiento numérico frente a estas alternativas.

## Limitaciones y advertencias

- **Archivo corrupto en el repositorio:** `model-00008-of-00008.safetensors` sirve bytes incorrectos (28.879.938 bytes distintos en el rango 48.000.000–111.999.999). El modelo carga y ejecuta sin errores visibles pero produce salidas erróneas. No usar este archivo; usar `sharded/` o el repositorio upstream.
- **Ensamblado no probado en carga:** el autor declara que la versión `sharded/` no ha sido probada en carga en ese host por falta de RAM (1 GB frente a 65 GB necesarios). Solo se ha verificado la integridad de los bytes.
- **Licencia contradictoria:** los metadatos del Hub declaran `proprietary-exclusive-movies-ltd`, mientras que la model card reproduce la licencia `mit` del modelo fuente. Antes de cualquier uso comercial es necesario aclarar qué licencia aplica, y en particular si la redistribución de EXCLUSIVE MOVIES LTD añade restricciones.
- **Sesgos conocidos:** no disponibles en la información proporcionada.
- **Riesgo de alucinación:** no disponible en la información proporcionada; los modelos de razonamiento con etiquetas think pueden producir cadenas de pensamiento verosímiles con errores intermedios.
- **Limitaciones de contexto e idioma:** el campo de idiomas está vacío y no hay información sobre longitud de contexto.
- **Uso en producción:** no usar este repositorio como fuente de pesos para producción sin verificación de integridad propia (sha256 de cada shard) y sin resolver la ambigüedad de licencia.
- **Carga de shard 8:** la model card describe que el reemplazo exige descargar los cuatro objetos de `sharded/` y colocarlos según el índice `sharded/model-00008-of-00008.safetensors.index.json`.

## Enlaces

- [Hugging Face: ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B](https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B)
- [Modelo base oficial: deepseek-ai/DeepSeek-R1-Distill-Qwen-32B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B)
- [Paper de DeepSeek-R1 (arXiv:2501.12948)](https://arxiv.org/abs/2501.12948)
- [Organización DeepSeek en Hugging Face](https://huggingface.co/deepseek-ai)
- [Sitio web de DeepSeek](https://www.deepseek.com/)
- [Chat de DeepSeek](https://chat.deepseek.com/)
- [Repositorio GitHub de DeepSeek-V2 (usado para los badges de la model card)](https://github.com/deepseek-ai/DeepSeek-V2)
