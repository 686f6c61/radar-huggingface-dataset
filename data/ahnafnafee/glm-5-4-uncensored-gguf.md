# ahnafnafee/GLM-5.4-Uncensored-GGUF

## Resumen

GLM-5.4 Uncensored GGUF es una conversión a formato GGUF del modelo GLM-5.4-Uncensored, un modelo multimodal image-text-to-text de la familia GLM desarrollada por Z.AI y redistribuida sin censura por OpenUncensored. Los pesos han sido cuantizados y publicados por el usuario ahnafnafee en Hugging Face en dos variantes de precisión mixta (Q3_K_S y Q4_K_S), pensadas para ejecutarse en llama.cpp con un parche específico del proyecto.

El modelo es un transformer MoE de gran escala, con 743.377.032.194 parámetros totales según los metadatos del Hub, y una ventana de contexto declarada de 1.048.576 tokens (1M). La conversión presiona el tamaño del checkpoint original (en MXFP8) hasta 303 GiB en Q3_K_S y 346 GiB en Q4_K_S, lo que permite servir el modelo en infraestructura de varios nodos o en estaciones de trabajo con múltiples GPUs de gama alta.

Es relevante ahora porque combina tres factores poco frecuentes en el ecosistema abierto: contexto de un millón de tokens, capacidad de visión (vía un proyector FP16 separado) y soporte de decodificación especulativa con un draft head MTP opcional. Todo ello bajo una licencia "other" basada en la licencia de GLM-5.4, no bajo una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con "loop" (GLM Loop), con proyector de visión separado y draft head MTP opcional |
| Parametros totales | 743.377.032.194 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (metadato preservado; el contexto usable depende de la memoria de caché) |
| Tipos de cuantizacion | Q3_K_S (3,5003 bits/peso, ~303 GiB, 18 shards) y Q4_K_S (4,0002 bits/peso, ~346 GiB, 20 shards); proyector de visión en FP16; draft head MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | other (glm-5.4); el parche del motor tiene licencia separada (LICENSE.llama.cpp) |
| Formato de pesos | GGUF (shards múltiples), más mmproj-GLM-5.4-F16.gguf y mtp-GLM-5.4-Q8_0.gguf |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de referenciarla como "GLM Loop" y de distinguir routers en FP32 y puertas de bucle aprendidas (learned loop gates) que se conservan sin cuantizar en ambas conversiones. Las cuantizaciones son mixtas: el modelo más pequeño usa Q5_K para la mayoría de matrices y Q3_K para los expertos enrutados; el mayor usa Q6_K para la mayoría y Q4_K para las proyecciones down y gate de los expertos enrutados en las capas repetidas 26-53, con Q3_K en el resto. Ambos se convirtieron directamente desde el checkpoint MXFP8 fijado por hash.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de post-entrenamiento (RLHF, DPO u otros) ni las innovaciones técnicas más allá de los componentes mencionados (MTP para predicción multi-token, proyector de visión separado). El modelo base GLM-5.4 es una obra de Z.AI, y esta publicación es una redistribución "uncensored" y cuantizada.

## Capacidades

- Generación de texto en modo chat conversacional, con soporte de modo razonamiento mediante etiquetas think (el ejemplo de la model card usa `--reasoning-budget 0` para desactivarlo).
- Comprensión de imágenes (image-text-to-text) mediante el proyector de visión `mmproj-GLM-5.4-F16.gguf`; permite pasar una o varias imágenes en una misma petición.
- Decodificación especulativa con un draft head MTP (`mtp-GLM-5.4-Q8_0.gguf`), configurable con `--spec-type draft-mtp`.
- Contexto declarado de hasta 1.048.576 tokens (el contexto efectivo depende de la memoria de caché disponible).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- Plantillas de chat vía `--jinja` en llama-server.

No se declara soporte de tool calling, function calling, agentes multi-paso ni capacidades de audio en la información disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: con 1M de tokens de contexto declarados y soporte de imagen, el modelo puede ingerir manuales técnicos, informes o expedientes con figuras y responder preguntas sobre todo el conjunto sin troceado.
- Procesamiento de lotes de facturas o formularios escaneados: el proyector de visión FP16 permite pasar imágenes por turno y el modo chat devuelve respuestas estructuradas; en una infraestructura con VRAM suficiente sirve como motor OCR razonado.
- Revisión de código en repositorios largos: el contexto de 1M tokens permite cargar ficheros completos o una porción amplia de un repo en una sola llamada para explicar diffs, detectar errores o proponer refactors.
- Generación creativa sin filtros: al ser una variante "uncensored" del modelo base y permitir desactivar el modo razonamiento con `--reasoning-budget 0`, se puede usar para redacción libre (ficción, guiones) donde se quiere evitar negativas del alineamiento estándar.
- Servidor local multimodal de uso interno: llama-server con `-np 1`, `-c 4096` y `--flash-attn on` ofrece una API HTTP compatible con endpoints de Hugging Face, útil para prototipar en una estación de trabajo sin depender de servicios externos.
- Evaluación de cuantizaciones y del parche GLM Loop: el repo incluye checksums SHA256 y un parche reproducible de llama.cpp, lo que lo convierte en un punto de partida práctico para investigar la interacción entre cuantización mixta, visión y decodificación especulativa.
- Pre-rellenado offline de corpus: aunque el tamaño es enorme, la variante Q3_K_S (~303 GiB) es la más pequeña disponible y puede desplegarse en un nodo con varias GPUs de 80 GB para experimentos de resumen sobre textos muy largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una matriz de pruebas limitada: ambas variantes se probaron en CPU con una y dos imágenes con texto, incluido orden inverso de entrada, y aceptaron borradores MTP. Las imágenes de color sólido dieron respuestas poco fiables. Las compilaciones CUDA se compilaron para SM90, pero el autor indica explícitamente que el throughput en GPU y el comportamiento a contexto completo no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: 303 GiB (Q3_K_S) y 346 GiB (Q4_K_S) solo para pesos; hay que sumar la caché KV para el contexto efectivo, el proyector de visión (1,22 GiB) y, si se usa, el draft head MTP (11,75 GiB). Con 1M tokens de contexto activos, la caché KV puede dominar el consumo; no hay cifras publicadas.
- GPU recomendadas: no hay datos medidos. Dado el tamaño de los pesos, se necesita multi-GPU de gama alta (por ejemplo, varios nodos con GPUs de 80 GB en clases H100 o A100) o desplegar en CPU con mucha RAM.
- Cabe en GPU de consumo: no. Los pesos mínimos rondan los 303 GiB, muy por encima de una RTX 4090 (24 GB) o similar.
- Opciones de despliegue: llama-server (llama.cpp) parcheado con el PR 35707 y el parche `glm-loop-vision.patch`. Se debe compilar con `GGML_CUDA=ON` para GPU o `GGML_CUDA=OFF` para CPU. vLLM, Ollama y TGI no aparecen como opciones en la documentación disponible.
- Latencia y throughput estimados: no disponibles; el autor no midió el rendimiento en CUDA y solo realizó pruebas funcionales en CPU.

Ejemplo de arranque de llama-server según la model card (sirve solo el primer shard y aplica el proyector y el draft head opcionales):

```bash
Q=Q3_K_S
build/bin/llama-server -m glm54/"$Q"/*-00001-of-*.gguf \
  --alias glm54 --host 127.0.0.1 --port 8080 -np 1 -c 4096 \
  -b 256 -ub 256 --jinja --flash-attn on --reasoning-budget 0 \
  --mmproj glm54/mmproj-GLM-5.4-F16.gguf \
  -md glm54/mtp-GLM-5.4-Q8_0.gguf --spec-type draft-mtp --spec-draft-n-max 2
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 Uncensored GGUF (este) | 743,4 B (metadatos) | 1.048.576 tokens | Sí (proyector FP16) | other (glm-5.4) | GGUF, 303/346 GiB, llama.cpp parcheado |
| OpenUncensored/GLM-5.4-Uncensored (base) | no disponible | no disponible | no disponible | other (glm-5.4) | Pesos originales en MXFP8; formatos no detallados en la información |
| Otros modelos de la familia GLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento comparativo en la información disponible para contrastar con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia es "other" basada en la licencia de GLM-5.4; el uso comercial requiere revisar los términos de esa licencia. El parche de llama.cpp tiene una licencia separada (`LICENSE.llama.cpp`).
- La variante "uncensored" implica que el modelo ha sido liberado sin las salvaguardas habituales de alineamiento; hay que asumir riesgo de contenido sensible y validar en producción.
- Riesgo de alucinación: como cualquier modelo de lenguaje grande, no emite garantías sobre la factualidad de sus respuestas; no se han publicado evaluaciones de fiabilidad.
- El contexto declarado de 1.048.576 tokens es el metadato preservado del modelo original; el contexto realmente usable depende de la memoria de caché. La model card avisa de ello.
- El comportamiento de visión no es fiable para imágenes de color sólido (reportado por el autor), y el parche de llama.cpp es necesario para que las posiciones espaciales de las imágenes se interpreten correctamente; sin él, las posiciones pueden ser incorrectas aunque el modelo acepte imágenes.
- El repo ocupa 710,9 GB; descargar una sola cuantización exige seleccionar la carpeta correcta (`Q3_K_S/*` o `Q4_K_S/*`) y conservar todos los shards.
- Riesgo de compatibilidad: la implementación requiere un PR específico de llama.cpp y un parche propio; versiones actualizadas de llama.cpp pueden requerir reaplicar cambios.
- El autor no ha medido throughput en GPU ni comportamiento a contexto completo, por lo que las cifras de producción son desconocidas.
- Los idiomas soportados no están disponibles; no se debe asumir cobertura multilingüe fiable sin evaluarla.
- El modelo es una conversión por terceros (ahnafnafee) de una redistribución por terceros (OpenUncensored) del modelo de Z.AI: hay una cadena de transformaciones que conviene revisar en entornos sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ahnafnafee/GLM-5.4-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored
- Revisión fijada del modelo base: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored/tree/8d1876f7d50a1fd6bc989d3e51c818c6f7ce47e1
- Proyector de visión FP16: https://huggingface.co/ahnafnafee/GLM-5.4-Uncensored-GGUF/resolve/main/mmproj-GLM-5.4-F16.gguf
- Carpeta Q3_K_S: https://huggingface.co/ahnafnafee/GLM-5.4-Uncensored-GGUF/tree/main/Q3_K_S
- Carpeta Q4_K_S: https://huggingface.co/ahnafnafee/GLM-5.4-Uncensored-GGUF/tree/main/Q4_K_S
- PR de implementación de GLM Loop en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35707
- Tarball de llama.cpp referenciado: https://codeload.github.com/ggml-org/llama.cpp/tar.gz/2f8813fff5d54c2c8fbf736daddb16d0b0650890
