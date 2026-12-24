# firelzrd/Muse-Glimmer-1.5-30B-Q8-HIA

## Resumen

Muse-Glimmer-1.5-30B-Q8-HIA es un paquete de pesos cuantizados en 8 bits (formato Q8_0) del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario firelzrd. No se trata de un modelo nuevo: los pesos son copias exactas del GGUF publicado por unsloth y de los ficheros INT4 y del drafter de meta-models, empaquetados para ejecutarse con HIA (Hierarchical Indexed Attention), una técnica de atención dispersa sin entrenamiento que acelera los contextos largos.

La relevancia del repositorio está en el motor, no en los pesos. HIA se aplica en vLLM y permite ejecutar el modelo en dos RTX 3090 con NVLink hasta 1.048.576 tokens de contexto manteniendo parte del KV cache en RAM (hasta 3 GiB por GPU en el ejemplo del autor). El pipeline declarado es image-text-to-text, con una ventana de contexto muy amplia y soporte de decodificación especulativa mediante el drafter DFlash-2.

El repositorio ocupa 47,4 GB e incluye el GGUF Q8_0, los ficheros de configuración, tokenizador y codificador de visión para la conversión, y el drafter assistant. La licencia es Apache 2.0, aunque se acompaña de la política de uso de Meta en `INT4/USAGE_POLICY.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; el repositorio solo aporta cuantización Q8_0 y configuración HIA) |
| Parametros totales | no disponible (denominación 30B en el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens con HIA en vLLM (según la model card) |
| Tipos de cuantizacion | Q8_0 (GGUF); el repositorio incluye además ficheros INT4 para la conversión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con política de uso de Meta en `INT4/USAGE_POLICY.md`) |
| Formato de pesos | GGUF (Q8_0) y safetensors (configuración, tokenizador, codificador de visión) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base, los datos de entrenamiento ni el proceso de alineación. Lo que sí se detalla es el mecanismo que acompaña a los pesos: HIA (Hierarchical Indexed Attention) es una atención dispersa enmarcada como *training-free*, es decir, no requiere reentrenar ni modificar los pesos. Los ficheros del repositorio son copias exactas: el GGUF Q8_0 proviene de la revisión `3fd47b6` de `unsloth/Muse-Glimmer-1.5-30B-GGUF`; la carpeta `INT4` (configuración, tokenizador y codificador de visión) proviene de la revisión `a40eef9` de `meta-models/Muse-Glimmer-1.5-30B-INT4`; y `INT4-assistant` (drafter DFlash-2) de la revisión `1966a87` de `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`.

El flujo de uso pasa por clonar la rama `hia-vllm` del repositorio `firelzrd/hiattn`, ejecutar `scripts/convert.sh` y `convert_q8.py` para adaptar los códigos y escalas Q8_0 al formato del servidor (sin recuantizar, pero necesitando unos 30 GB adicionales de disco y Python con `numpy`, `torch`, `gguf` y `safetensors`), y arrancar el servidor con `HIA=1`, `HIA_RAM=3` y `MAXLEN=1048576`. La decodificación especulativa se apoya en el drafter incluido. Las versiones de HIA para llama.cpp y Gufo no aplican HIA a este GGUF.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es `image-text-to-text`, por lo que el modelo base maneja entradas de imagen y texto.
- Contexto muy largo: configurado hasta 1.048.576 tokens en vLLM con HIA.
- Atención dispersa jerárquica (HIA): reduce el coste de atención en contextos largos sin modificar los pesos.
- Decodificación especulativa mediante el drafter DFlash-2 incluido en el repositorio.
- Recuperación en contextos masivos: en las pruebas del autor sobre un prompt de 1.039.000 tokens, HIA encontró 60/60 códigos ocultos frente a 58/60 con atención completa.
- Tool calling, agentes, razonamiento o soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con hasta 1.048.576 tokens de contexto, el modelo puede ingerir un árbol de código extenso en una sola petición y responder preguntas sobre él sin troceado manual.
- Procesamiento de corpus documentales masivos: informes legales, expedientes administrativos o auditorías de decenas de miles de páginas, donde la ventaja de HIA reduce el tiempo de lectura del prompt (495 s frente a 1.211 s para 1.039k tokens según el autor).
- Búsqueda de agujas en pajares sobre contextos millonarios: la prueba de recuperación de códigos ocultos (60/60) valida el uso en tareas de localización de información concreta dentro de material muy extenso.
- Atención al cliente con memoria prolongada: conversaciones multi-turno con historial largo y documentos adjuntos, siempre que el despliegue disponga de dos GPU con NVLink como en la configuración medida.
- Descripción y análisis de imagen junto a texto largo: al ser un modelo image-text-to-text, puede describir figuras en informes, capturas de interfaz o diagramas dentro de un contexto documental amplio.
- Evaluación de pipelines de RAG a escala: como el modelo soporta prompts de más de un millón de tokens, sirve como referencia para comparar enfoques de recuperación frente a ventana completa.
- Despliegue en hardware de consumo profesional: la configuración de referencia son dos RTX 3090 con 3 GiB por GPU de KV cache en RAM, lo que interesa a equipos con GPU de 24 GB que no pueden pagar aceleradores de centro de datos.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a dos RTX 3090 con NVLink, decodificación especulativa y mediciones reales. La atención completa mantenía todo el KV cache en VRAM; HIA dejaba 3 GiB por GPU en RAM.

| Contexto | Paso, atención completa | Paso, HIA |
|---|---|---|
| 130k | 35,2 ms | 33,4 ms |
| 523k | 52,8 ms | 34,4 ms |
| 1.039k | 75,7 ms | 40,7 ms |

| Prompt de 1.039k tokens | Atención completa | HIA |
|---|---|---|
| Tiempo de lectura | 1.211 s | 495 s |
| Códigos ocultos encontrados | 58/60 | 60/60 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Configuración de referencia: dos NVIDIA RTX 3090 (24 GB cada una) con NVLink, según las mediciones del autor.
- VRAM: los pesos Q8_0 de un modelo de 30B rondan los 32 GB, por lo que se reparten entre dos GPU; además, el ejemplo reserva hasta 3 GiB por GPU de KV cache en RAM (`HIA_RAM=3`). El GGUF ocupa 47,4 GB en disco y la conversión añade unos 30 GB temporales.
- GPU recomendadas: RTX 3090 en par con NVLink es la única configuración validada en la model card; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con cuantización Q8_0 únicamente en configuración multi-GPU; para una sola tarjeta de 24 GB no hay datos, pero el tamaño de los pesos lo hace improbable sin cuantizar a INT4 (el autor publica `Muse-Glimmer-1.5-30B-INT4-HIA` como alternativa más pequeña).
- Despliegue: vLLM (rama `hia-vllm` de `firelzrd/hiattn`) con el script `scripts/start.sh`; llama.cpp y Gufo están excluidos explícitamente para HIA con este GGUF.
- Latencia y throughput: según la tabla de resultados, 40,7 ms por paso a 1.039k tokens con HIA y 495 s de lectura de un prompt de 1.039k tokens; con `MAX_SEQS=4` en el ejemplo de arranque.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia |
|---|---|---|---|---|
| firelzrd/Muse-Glimmer-1.5-30B-Q8-HIA | no disponible (denominación 30B) | hasta 1.048.576 con HIA | Q8_0 GGUF + INT4 para conversión | Apache 2.0 |
| firelzrd/Muse-Glimmer-1.5-30B-INT4-HIA | no disponible | no disponible | INT4 | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | original | Apache 2.0 con política de uso de Meta |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | GGUF múltiples | no disponible |

No disponible para comparativas de rendimiento con modelos de terceros: la información proporcionada no incluye benchmarks de otros modelos de la misma categoría.

## Limitaciones y advertencias

- HIA es una aproximación: la propia model card advierte de que las respuestas pueden diferir de las obtenidas con atención completa.
- Las pruebas de rendimiento y recuperación se hicieron solo con texto; no hay validación publicada con entradas de imagen pese al pipeline image-text-to-text.
- El proceso de conversión necesita unos 30 GB extra de disco y Python con `numpy`, `torch`, `gguf` y `safetensors`; sin ese paso no funciona el servidor Q8.
- HIA no está soportado para este GGUF en llama.cpp ni en Gufo.
- El repositorio no modifica los pesos: cualquier problema de calidad, sesgo o alucinación proviene del modelo base y del drafter originales, no de esta publicación.
- La licencia es Apache 2.0, pero se incluye la política de uso de Meta en `INT4/USAGE_POLICY.md`, que conviene revisar antes de un uso comercial.
- Los datos de idiomas, benchmarks estándar y arquitectura interna no están disponibles en la información proporcionada.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe todavía validación comunitaria del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Muse-Glimmer-1.5-30B-Q8-HIA
- Motor HIA (rama `hia-vllm`): https://github.com/firelzrd/hiattn
- Documentación de HIA: https://github.com/firelzrd/hiattn/blob/hia-vllm/docs/HIA.md
- Variante INT4: https://huggingface.co/firelzrd/Muse-Glimmer-1.5-30B-INT4-HIA
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de origen: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Ficheros INT4 de origen: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter de origen: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
