# apus-ailab/APUS-Reflex4-GGUF-Q4_K_M

## Resumen

APUS-Reflex4-GGUF-Q4_K_M es la edicion cuantizada en formato GGUF `Q4_K_M` del modelo APUS-Reflex4-10M, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por apus-ailab. La variante principal es un MoE disperso de 35B parametros totales con 3B activos (`35B-A3B`), segun se indica en la model card, y esta pensada para ejecutarse en `llama.cpp` en Linux y macOS con decodificacion de vision mediante un proyector `mmproj` en F16.

El paquete no se limita a los pesos cuantizados: incluye proyecciones de decision en precision completa, una cabeza de decision Transformer de 64M, un bucle latente de seis ranuras (`six-slot latent loop`) y selectores APUS-2KV. La model card describe dos modos de uso: un T1 de decisiones instantaneas (`--depth 1`) y un modo T2/T3 de revision latente de seis ranuras (`--depth 2` o `3`) sobre texto, capturas de pantalla o seis fotogramas ordenados.

Su relevancia ahora radica en que permite ejecutar localmente un modelo multimodal de razonamiento y toma de decisiones sin depender de una GPU de 96 GB, ocupando 37,46 GB en disco y funcionando con 48 GB o mas de RAM mediante `mmap`. La licencia Apache 2.0 y la compatibilidad con `endpoints` facilitan su integracion en entornos de desarrollo y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (`35B-A3B`), etiqueta `qwen4_moe` en los metadatos; multimodal imagen-texto-a-texto con bucle latente de seis ranuras |
| Parametros totales | 55.518.065.792 (~55,5B) segun metadatos del Hub; la model card declara `35B-A3B` |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | No disponible (la interfaz `generate` limita a 4.096 tokens totales como maximo practico) |
| Tipos de cuantizacion | `Q4_K_M` para el backbone y `F16` para el proyector de vision; existe una edicion MLX 4-bit (`g64`) de la misma familia |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`APUS-Reflex4-Q4_K_M.gguf`, `mmproj-Reflex4-F16.gguf`) mas tensores `runtime/apus.safetensors` y `readout.safetensors` en el paquete completo |

## Arquitectura y entrenamiento

La arquitectura es un Transformer MoE disperso de tipo `qwen4_moe`, con 35B parametros totales y 3B activos, al que se anaden componentes propietarios de decision: proyecciones APUS en precision completa, una cabeza Transformer de decision de 64M parametros, un bucle latente de seis ranuras para revisar decisiones y selectores APUS-2KV. El paquete incorpora tambien una memoria experimental (HASA) que puede usar SSD como scratch. El proyector de vision se distribuye en F16 y permite entrada conjunta de texto e imagen.

No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. La model card menciona evaluacion en el modelo base de 115 GB, pero no muestra cifras de benchmarks en esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada multimodal: comprension de imagenes, capturas de pantalla y secuencias de seis fotogramas ordenados.
- Toma de decisiones estructurada con dos modos: T1 instantaneo (`--depth 1`) y T2/T3 con revision latente de seis ranuras.
- Scoring de tareas de decision sobre imagenes sueltas y clips de seis fotogramas.
- Memoria experimental (`memory`) con puente y almacenamiento opcional en SSD.
- Compatibilidad con `endpoints` de Hugging Face y con `llama.cpp` reciente que soporte `qwen4_moe`.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Revision visual automatica de interfaces: el modelo puede analizar una captura de pantalla y decidir si el estado visual cumple una condicion, usando el modo `decide` con `panel.png` y el modo de profundidad 1 para respuestas rapidas.
- Analisis de clips de seis fotogramas: para vigilancia o control de calidad en video, la variante `6-frame` (`clip-01..06.png`) permite evaluar secuencias cortas ordenadas en lugar de decenas de imagenes.
- Toma de decisiones con presupuesto: el ejemplo incluido (`budget 20: A = 18, B = 24 → A`) muestra el uso en tareas de comparacion numerica o seleccion de opciones bajo restricciones, verificable de forma determinista con `check`.
- Asistente conversacional multilingue en ingles y chino: la ventana practica de 4.096 tokens en `generate` es suficiente para dialogos de soporte de corta duracion en entornos de escritorio.
- Inferencia local en portatil o estacion de trabajo: con 48 GB de RAM y `mmap` se puede servir el modelo en CPU o con offload parcial (`-ngl`) sin GPU dedicada, util para prototipado y demos offline.
- Agentes de inspeccion de documentos tecnicos: la combinacion de vision y generacion permite extraer informacion de diagramas o capturas y producir texto estructurado en un pipeline `llama.cpp` con salida limitada a `--max-tokens`.
- Evaluacion de decisiones en entornos de investigacion: los modos T1, T2 y T3 permiten comparar el coste computacional frente a la calidad de la decision, con un bucle latente de seis ranuras configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de evaluacion del modelo base APUS-Reflex4-10M, pero no incluye cifras en esta ficha.

## Requisitos de hardware

- Tamano en disco del paquete completo: 37,46 GB (34,88 GiB); el repo ocupa 37,4 GB.
- RAM recomendada: 48 GB o mas para Linux o macOS usando `mmap`, segun la model card.
- VRAM: no se especifica una cifra de VRAM concreta para la variante cuantizada; el modelo base BF16 ocupa ~115 GB y requiere una GPU NVIDIA de 96 GB o mas.
- GPU recomendadas: no disponibles para la variante GGUF. El modelo base se orienta a GPU de 96 GB o mas (A100/H100 de 80 GB no llegan al BF16 completo; H200 o B200 de 141 GB si).
- Consumer GPU: no se confirma compatibilidad en RTX 4090 (24 GB) ni en tarjetas de 16 GB; el paquete de 37,46 GB excede la VRAM de cualquier GPU de consumo actual y solo es viable con offload parcial o `mmap` desde RAM del sistema.
- Opciones de despliegue: `llama.cpp` (compilacion con soporte `qwen4_moe`), runner incluido `quickstart.sh`, y `endpoints` compatibles de Hugging Face; no se documenta vLLM ni TGI.
- Rendimiento y latencia: no se han publicado cifras de throughput o latencia en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS-Reflex4-10M (BF16) | safetensors | ~115 GB | No disponible | Apache 2.0 | Hugging Face |
| APUS-Reflex4-MLX-4bit | MLX 4-bit (`g64`) | 33,22 GB | No disponible | Apache 2.0 | Hugging Face |
| APUS-Reflex4-GGUF-Q4_K_M (este) | GGUF `Q4_K_M` + `F16` mmproj | 37,46 GB | No disponible | Apache 2.0 | Hugging Face |
| Alternativas externas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la busqueda web modelos comparables de la misma categoria (MoE multimodal con bucle latente de decision). Los resultados de busqueda sobre "Apus" corresponden al genero de aves y a la constelacion, no a modelos de IA.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- El limite de `generate` es de 4.096 tokens totales (con `--max-tokens` de 1 a 4.095), muy inferior a los contextos de 32K o 128K habituales en la categoria; no se declara una longitud de contexto nativa superior.
- Riesgo de alucinacion en tareas visuales y de decision no cuantificado: no hay benchmarks publicados en esta ficha.
- La memoria HASA se etiqueta como experimental y depende de un directorio scratch en SSD.
- El uso completo requiere compilar `llama.cpp` con el commit fijado `ca717f30` y verificar 47 ficheros frente a `SHA256SUMS`; la compilacion necesita red la primera vez.
- Diferencia entre los parametros declarados (35B) y los metadatos del Hub (55,5B): conviene verificar el header GGUF con `doctor` antes de desplegar.
- Aunque la licencia es Apache 2.0, no se documentan terminos adicionales para uso comercial de los componentes APUS (proyecciones de decision, selectores APUS-2KV y cabeza de 64M); se recomienda revisar el fichero `LICENSE` del repositorio.
- La ausencia de datos sobre datos de entrenamiento impide evaluar sesgos conocidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/apus-ailab/APUS-Reflex4-10M
- Edicion MLX 4-bit: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit
- README en chino: https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M/blob/main/README_zh.md
- Checksums: https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M/blob/main/LICENSE
- Ejemplo de decision en texto: https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M/blob/main/examples/smoke.jsonl
- Imagen de portada: https://huggingface.co/apus-ailab/APUS-Reflex4-10M/resolve/main/docs/assets/cover.png
- Resultados de busqueda web no relevantes (genero "Apus" y constelacion): https://fr.wikipedia.org/wiki/Apus, https://en.wikipedia.org/wiki/Apus, https://www.apus-apuces.fr/, https://www.oiseaux.net/oiseaux/martinet.noir.html
