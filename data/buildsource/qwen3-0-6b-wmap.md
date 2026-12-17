# buildsource/Qwen3-0.6B-WMap

## Resumen

Qwen3-0.6B-WMap es un empaquetado sin pérdida del modelo Qwen3-0.6B de Alibaba Cloud (Qwen Team) en el formato propietario `.wmap` (codec WXE1), desarrollado por buildsource. No es un modelo nuevo ni un ajuste fino: los pesos son bit a bit idénticos a los originales en BF16, pero se almacenan en un único fichero autocontenido de 815,20 MiB frente a los 1.433,66 MiB del repositorio safetensors original, lo que supone una reducción del 43,14 % en disco.

La relevancia de esta ficha radica en que combina un modelo base pequeño (0,6B parámetros, arquitectura transformer densa de la familia Qwen3) con un runtime alternativo escrito en Rust y CUDA que no requiere Python. El formato permite verificación SHA-256 y restauración exacta a safetensors, lo que lo hace adecuado para despliegues embebidos, entornos con espacio limitado y pipelines donde el tamaño del artefacto importa.

El modelo base Qwen3-0.6B está orientado a generación de texto multilingüe (inglés, portugués y chino según los metadatos del repo) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, modelo base Qwen/Qwen3-0.6B) |
| Parametros totales | 0,6B (aproximado, segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de `wmap serve` usa `--max-seq 4096`) |
| Tipos de cuantizacion | BF16 sin perdida (lossless); no se documentan otras cuantizaciones en este repo |
| Idiomas soportados | Ingles (en), portugues (pt), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (codec WXE1, fichero unico); restaurable a safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3 de Alibaba Cloud. Este repositorio no aporta informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO); esos datos corresponden a la model card original de Qwen/Qwen3-0.6B y no estan incluidos en la informacion proporcionada.

La innovacion tecnica de este repositorio es el formato `.wmap` con codec WXE1: un empaquetado reversible que aplica compresion por empaquetado de exponentes sobre los pesos BF16 sin modificar ningun valor. Segun la model card, la restauracion produce un safetensors con SHA-256 identico al original (0 diferencias de bits). El bundle contiene 311 tensores y 7 recursos en un unico fichero, y se ejecuta mediante kernels fusionados de Rust y CUDA sobre GPU NVIDIA.

## Capacidades

- Generacion de texto en ingles, portugues y chino (segun metadatos del repo).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-0.6B.
- Ejecucion sin runtime Python: el binario `wmap` (Linux y Windows) sirve el modelo directamente.
- Servidor compatible con APIs de Ollama y OpenAI en el puerto configurado (ejemplo: `http://127.0.0.1:11434/`).
- Interfaz web WMap Studio incluida en el binario `wmap serve`.
- Verificacion de integridad SHA-256 (`wmap verify`) y restauracion a safetensors (`wmap restore`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido para este empaquetado concreto.

## Casos de uso

- Despliegue en entornos sin Python: el binario `wmap` elimina la dependencia de Python, PyTorch y transformers, lo que simplifica la distribucion en contenedores minimos o sistemas embebidos con GPU NVIDIA.
- Almacenamiento y distribucion de modelos con espacio limitado: el fichero unico de 815,20 MiB frente a 1.433,66 MiB reduce el coste de transferencia y almacenamiento en registros de artefactos o CDN.
- Verificacion de integridad en pipelines de CI/CD: `wmap verify` permite comprobar con SHA-256 que los pesos desplegados coinciden bit a bit con los originales antes de servir el modelo.
- Prototipado local con API compatible con OpenAI: `wmap serve` expone un endpoint compatible con OpenAI y Ollama, lo que permite sustituir clientes existentes sin reescribir codigo de integracion.
- Restauracion a safetensors para flujos existentes: `wmap restore` devuelve un safetensors identico al original, de modo que el modelo puede seguir usandose con vLLM, TGI o transformers cuando se necesite.
- Generacion de texto multilingue ligera: el modelo base de 0,6B es adecuado para tareas de generacion de texto en ingles, portugues y chino en escenarios con recursos de computo reducidos.
- Educacion e investigacion sobre formatos de compresion lossless: el repositorio sirve como caso de estudio de empaquetado reversible de pesos BF16 con codec WXE1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano y fidelidad del empaquetado:

| Metrica | BF16 original (safetensors) | WMap `.wmap` |
|---|---:|---:|
| Tamano en disco | 1.433,66 MiB (~1,40 GiB) | 815,20 MiB (-43,14 %) |
| Precision | BF16 | BF16 sin perdida (0 diferencias de bits) |
| Restauracion bit-exacta | — | SHA-256 identico al safetensors original |
| Layout | Directorio multifichro | Fichero unico (311 tensores + 7 recursos) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base de 0,6B en BF16 ocupa aproximadamente 1,2-1,4 GB de pesos; el formato `.wmap` reduce el almacenamiento en disco, pero la model card no especifica el consumo en VRAM durante la ejecucion.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA, segun la model card ("any NVIDIA GPU via fused Rust + CUDA kernels"). No se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible en la informacion proporcionada, aunque el tamano del modelo base (0,6B) sugiere que si en GPUs de consumo con suficiente VRAM; no se confirma en la documentacion.
- Opciones de despliegue: binario `wmap` (Linux y Windows) con `wmap serve`, que expone WMap Studio Web UI, API compatible con Ollama y API compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama nativo ni TGI en este repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-WMap (este repo) | 0,6B | No disponible (ejemplo con `--max-seq 4096`) | `.wmap` (WXE1, lossless) | Apache-2.0 | Hugging Face + binario `wmap` |
| Qwen/Qwen3-0.6B (original) | 0,6B | No disponible en la informacion proporcionada | safetensors (BF16) | Apache-2.0 | Hugging Face |
| Alternativas de 0,6B de otras familias | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo original y a este empaquetado, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria. La diferencia clave frente al original es el formato y el runtime (`.wmap` con Rust + CUDA, 43,14 % menos en disco, fichero unico), manteniendo pesos bit a bit identicos.

## Limitaciones y advertencias

- El modelo base de 0,6B tiene capacidad limitada para razonamiento complejo, matematicas avanzadas y tareas de codigo extensas en comparacion con modelos de mayor tamano; no se aportan benchmarks que cuantifiquen esto.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada, pero es inherente a los modelos de generacion de texto de este tamano.
- Idiomas: los metadatos declaran solo ingles, portugues y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Dependencia del binario `wmap`: el despliegue requiere descargar el binario desde GitHub Releases; no se documenta soporte en vLLM, llama.cpp, Ollama nativo ni TGI para el formato `.wmap`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de atribucion del modelo original (Alibaba Cloud / Qwen Team) y la licencia incluida en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-16; se trata de un empaquetado reciente sin validacion comunitaria documentada.
- La model card no documenta el consumo de VRAM, la latencia ni el throughput del runtime `wmap`, por lo que no se pueden garantizar prestaciones en produccion sin medirlas.
- La longitud de contexto del modelo base no se especifica en la informacion proporcionada; el ejemplo de servicio usa `--max-seq 4096`, pero no se confirma como limite oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/buildsource/Qwen3-0.6B-WMap
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del runtime `wmap`: https://github.com/build-source/wmap
- Binarios precompilados (Linux y Windows): https://github.com/build-source/wmap/releases
