# kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4

## Resumen

Qwen4-35B-A3B-exlr8-k2-k3-k4 es una cuantización multi-ancho del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por kindlingai mediante su formato propietario exlr8 v4 (trellis) y la librería de inferencia tessera. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de imagen-texto, y esta versión empaqueta los 10.240 slots de expertos enrutados (256 expertos en 40 capas MoE) en cuatro anchos de trellis (`k2`, `k3`, `k4`, `k4.5`), lo que expone una escala completa de 11 niveles de precisión entre 2,00 y 4,50 bits por peso seleccionables en tiempo de carga mediante `--manifest <tier>`.

La relevancia de esta ficha radica en su enfoque de despliegue: separa los pesos GPU de la tabla PLE (host) y ofrece dos ediciones del repositorio. La rama `main` incluye una PLE completa en BF16 de 40,96 GB que no consume VRAM de GPU, mientras que la rama `small` sustituye esa tabla por una versión compacta de 10,56 GB en 4 bits (`nf4_row`), reduciendo el espacio en disco y la RAM de host en 30,40 GB (-74,2 %) sin alterar un solo bit de los pesos GPU. Esto permite servir un MoE multimodal de 35B con 3B activos en GPUs de consumo desde 16 GB de VRAM.

El modelo está pensado para desarrolladores que necesitan ejecutar un MoE multimodal grande en hardware limitado, con control fino del compromiso calidad/memoria mediante los distintos manifiestos de cuantización. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con decodificación especulativa MTP; cuantización trellis exlr8 v4 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, 256 expertos enrutados en 40 capas, 10.240 slots) |
| Longitud de contexto | hasta 256K con el manifiesto `bit250` (256K + MTP-2); no disponible para el resto de tiers |
| Tipos de cuantizacion | 11 tiers trellis de 2,00 a 4,50 bpw (`k2`, `k3`, `k4`, `k4.5`, `bit250`, `bit375`, `bit425`, etc.); PLE en BF16 (rama `main`) o `nf4_row` 4-bit (rama `small`) |
| Idiomas soportados | inglés (`en`), chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | tessera (trellis exlr8 v4); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, con 40 capas MoE y 256 expertos enrutados por capa (10.240 slots en total). Incluye una torre de visión para entrada image-text-to-text y un módulo MTP (multi-token prediction) que habilita decodificación especulativa. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; esa información no está disponible en el material proporcionado.

La contribución de kindlingai es una cuantización trellis multi-ancho (exlr8 v4) que almacena todos los expertos enrutados en cuatro anchos simultáneos, generando una escala de 11 manifiestos entre 2,00 y 4,50 bpw. La tabla PLE (probablemente positional/lookup embedding) se mantiene fuera de la GPU: en la rama `main` en BF16 (40,96 GB, 0 B de VRAM) y en la rama `small` en `nf4_row` de 4 bits (10,56 GB), con pesos GPU idénticos bit a bit entre ambas ediciones (mismos `dense/`, `experts/` y los 11 manifiestos). La evaluación de calidad se reporta como KL exacta sobre vocabulario completo (V = 248.320) frente al BF16 original.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 256K en el tier `bit250`).
- Procesamiento multimodal image-text-to-text: entrada de imágenes junto con texto.
- Decodificación especulativa mediante MTP (multi-token prediction), con variante MTP-2 en el tier `bit250`.
- Soporte multilingüe limitado a inglés y chino.
- Selección de precisión en tiempo de carga entre 11 manifiestos, permitiendo ajustar calidad frente a memoria.
- Despliegue en GPU de consumo desde 16 GB de VRAM (tier `k2`) y en Apple Silicon vía Metal.
- Compatibilidad con el stack tessera/tesserax para serving con correspondencia automática de hardware.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente multimodal en GPU de consumo: con el tier `k2` (13,90 GB de pesos GPU de texto, 16,53 GB con visión y MTP) el modelo cabe en una RTX 4080 o 5080 de 16 GB, permitiendo conversaciones con imágenes en equipos de escritorio sin servidor dedicado.
- Despliegue en estación de trabajo de 24 GB: los tiers `k3` (17,93 GB) o `bit250` (15,92 GB) encajan en RTX 3090 o 4090, ofreciendo contexto de 256K con `bit250` para análisis de documentos largos o conversaciones extensas.
- Servicio de mayor calidad en RTX 5090: el tier `k4` flagship (21,96 GB) o `k4.5` (23,97 GB) aprovechan los 32 GB de la GPU con KL de 0,06138 y 0,05490 respectivamente, adecuados para tareas que requieren mayor fidelidad al modelo original.
- Inferencia en Apple Silicon: la receta `kindling:qwen4-35b-a3b` sobre Metal permite ejecutar los tiers `k2`, `k3` o `k4` en Macs con memoria unificada de 24 a 64 GB o más, útil para desarrollo local sin GPU dedicada.
- Nodos con memoria unificada grande (DGX Spark GB10, 128 GB): la rama `main` con PLE BF16 completa y tier `k4`/`k4.5` permite servir el modelo con la máxima calidad de tabla PLE sin consumir VRAM de GPU para ella.
- Entornos con RAM de host limitada: la rama `small` reduce el repositorio a 76,57 GB y permite tiers como `k2` con solo 24,78 GB de disco para texto, facilitando el despliegue en máquinas con menos de 64 GB de RAM.
- Evaluación comparativa de cuantizaciones: los 11 manifiestos con KL reportada permiten medir empíricamente el impacto de la precisión en tareas propias antes de fijar un tier en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización (KL de vocabulario completo frente al BF16) por tier:

| Tier | bpw | Pesos GPU texto (GB) | Pesos GPU +Vision+MTP (GB) | KL Top-1 | Top-1 match |
|---|---:|---:|---:|---:|---:|
| `k2` | 2,00 | 13,90 | 16,53 | 0,16832 | 85,06 % |
| `bit250` | 2,50 | 15,92 | 18,55 | no disponible | no disponible |
| `k3` | 3,00 | 17,93 | 20,56 | 0,08787 | 89,75 % |
| `k4` | 4,00 | 21,96 | 24,59 | 0,06138 | 92,47 % |
| `k4.5` | 4,50 | 23,97 | 26,60 | 0,05490 | 93,16 % |

En la rama `small`, los valores KL son ligeramente superiores (`k2`: 0,16956 / 85,25 %; `k3`: 0,09175 / 89,95 %; `k4`: 0,06840 / 92,04 %; `k4.5`: 0,06392 / 92,71 %). Nota: los tiers `k2`, `bit250` y `k3` de `main` se evaluaron con pesos dense/embeddings/head en 8 bits (Q8_0), no en BF16.

## Requisitos de hardware

- VRAM de inferencia (pesos GPU de texto): 13,90 GB (`k2`), 15,92 GB (`bit250`), 17,93 GB (`k3`), 21,96 GB (`k4`), 23,97 GB (`k4.5`). Con visión y MTP: 16,53 / 18,55 / 20,56 / 24,59 / 26,60 GB respectivamente.
- GPU de 16 GB: RTX 4080, RTX 5080, con tier `k2`.
- GPU de 24 GB: RTX 3090, RTX 4090, con tier `k3` o `bit250` (este último con 256K de contexto y MTP-2).
- GPU de 32 GB: RTX 5090, con tier `k4` o `k4.5`; verificado en vivo para `k4`, `k3` y `k2`.
- Memoria unificada: DGX Spark GB10 (128 GB) con `k4`/`k4.5`; Apple Silicon con 24 GB (`k2`), 32-48 GB (`k3`) o 64 GB+ (`k4`).
- RAM de host: la rama `main` requiere al menos 64 GB (PLE BF16 de 40,96 GB); la rama `small` reduce el requisito con PLE de 10,56 GB y es apta para hosts con menos de 64 GB.
- Almacenamiento: repositorio completo de 117,5 GB; rama `main` 106,98 GB, rama `small` 76,57 GB; por variante de texto, desde 24,78 GB (`small`, `k2`) hasta 65,24 GB (`main`, `k4.5`).
- Despliegue: exclusivamente mediante la librería tessera/tesserax (CLI `tesserax`, selección con `--model hf:kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4[@small]` y `--manifest <tier>`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de versión: `tesserax v0.6.4` para `k2`-`bit375`; `tesserax >= v0.6.0` para `k4`; build K4.5 (`bit425`, `k4.5`); la rama `small` exige `tesserax main >= a23b8f727` (PR #2455).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-exlr8 (este) | 35B | 3B | hasta 256K (`bit250`) | Apache 2.0 | tessera exlr8 | 11 tiers 2,00-4,50 bpw, multimodal, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors BF16 | Referencia de calidad; requiere mucho más espacio |
| Alternativas de cuantización estándar (GGUF/AWQ) | no disponible | no disponible | no disponible | no disponible | GGUF / safetensors | No se dispone de datos concretos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en el material proporcionado.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente al modelo base; la cuantización trellis introduce además una pérdida de fidelidad medible (KL de 0,055 a 0,169 según tier), mayor en los tiers bajos.
- Los tiers `k2`, `bit250` y `k3` de la rama `main` se evaluaron con pesos dense/embeddings/head en Q8_0, no en BF16, por lo que sus métricas no son directamente comparables con `k4`/`k4.5`.
- Dependencia total del stack tessera/tesserax: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración con infraestructura existente.
- Requisitos de versión estrictos de tesserax; la rama `small` exige una revisión concreta (`a23b8f727`) y el tier `k4.5` requiere un build específico.
- La rama `small` no se ha probado en hosts de 16 GB, 24 GB ni en GB10; solo está verificada en RTX 5090, según la model card.
- El repositorio completo ocupa 117,5 GB, lo que exige planificación de almacenamiento incluso usando una sola variante.
- No se documenta soporte de tool calling, function calling ni flujos agénticos; conviene validarlo empíricamente antes de usarlo en pipelines de producción.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.

## Enlaces

- Hugging Face (rama `main`): https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4
- Rama `small`: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4/tree/small
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio exlr8: https://github.com/kindlingai/exlr8
