# haowu11/Looped-Delta-Ngram

## Resumen

Looped Delta N-gram es un conjunto de checkpoints de investigación publicados por haowu11 (Hao Wu, 2026) asociados al artículo *Looped Delta N-gram: Recitation as the Address of a Forward-Written N-gram Memory* (arXiv 2612.24932). No es un modelo autónomo: se trata de pesos de un "escritor" (*writer*) que lee un pasaje por bloques y almacena actualizaciones en una tabla dispersa de N-gramas, junto con los artefactos de calibración necesarios para reproducir la evaluación.

El sistema resultante permite a un modelo de lenguaje congelado (Qwen3-8B o Qwen3.8-Flash-Next) consultar esa memoria durante la generación sin incluir el pasaje original en el prompt. La escritura se realiza únicamente con pasadas hacia delante (*forward passes*), y bajo la modalidad de lectura "recite-then-answer" las palabras que el modelo recita se convierten en las claves de sus búsquedas posteriores. El repositorio ocupa 3,2 GB e incluye checkpoints, registros de entrenamiento y calibraciones, pero ninguna de las ponderaciones del modelo base.

Es relevante ahora porque propone una alternativa a la ventana de contexto extensa y al RAG clásico para "memorizar" documentos privados: la información se escribe en una tabla exterior y se recupera por dirección N-grama, con un coste de entrenamiento modesto (una sola RTX 4090 para los runs de 8B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Escritor de N-gramas sobre backbone congelado (Qwen3-8B / Qwen3.8-Flash-Next); memoria dispersa externa tipo tabla de N-gramas |
| Parametros totales | No disponible (los checkpoints `final.pt` de 8B pesan entre 70,4 y 75,8 MB; el de Qwen3.8, 414,7 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `final.pt` (PyTorch), `step_024161.pt`, `expert.pt`; artefactos JSON y PT de calibración |

## Arquitectura y entrenamiento

El sistema separa escritura y lectura. Un escritor pequeño procesa un pasaje por bloques y genera actualizaciones que se insertan en una tabla dispersa de N-gramas; el modelo de lenguaje base permanece congelado y lee esa tabla mientras genera. Existen dos variantes de memoria: **Mean-Slot**, que promedia las actualizaciones escritas a cada clave exacta a lo largo de los bloques, y **Bucket-Delta**, que usa actualizaciones rápidas y lentas para separar contextos que comparten una misma clave. La variante **Native Mean-Slot** (sobre Qwen3.8-Flash-Next) actualiza la tabla de N-gramas preentrenada del propio modelo mediante residuos dispersos y añade un banco de unigramas. Hay dos modalidades de lectura entrenadas por separado sobre el mismo calendario de actualizaciones: **R** (recite-then-answer: el modelo reformula los hechos almacenados y luego responde) y **X** (respuesta directa y corta). Ambas devuelven *unknown* cuando un hecho privado no está en memoria.

Cada run sobre Qwen3-8B se entrenó con AdamW (learning rate 3e-4, weight decay 0,01, gradient clip 1,0, semilla 17) durante 48.322 actualizaciones (38.657 de QA y 9.665 de texto crudo) en una única RTX 4090. El run sobre Qwen3.8-Flash-Next se entrenó en cuatro H200 con paralelismo experto 4 durante 24.161 actualizaciones. Los checkpoints son el punto final fijo de su currículo: no hay `best.pt` ni `selection.json`. Los cuatro runs de 8B comparten los artefactos de calibración (`pool_calibration.pt`, `cap_calibration.json`, tablas de frecuencia de claves, verificación de tokenizador).

## Capacidades

- Escritura de pasajes en memoria externa mediante pasadas hacia delante, sin actualizar los pesos del modelo base.
- Consulta de hechos privados almacenados sin incluir el pasaje en el prompt.
- Modalidad de lectura "recite-then-answer" (R) con recitación previa como mecanismo de direccionamiento de búsquedas N-grama.
- Modalidad de respuesta directa corta (X) entrenada específicamente para respuestas breves.
- Abstención explícita: devuelve *unknown* cuando el hecho solicitado no existe en memoria.
- Generación de texto y respuesta a preguntas sobre contenido almacenado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: manipulación de la tabla de N-gramas preentrenada del backbone (variante Native Mean-Slot) y banca de unigramas.

## Casos de uso

- **Asistente sobre documentación privada**: el escritor ingiere manuales o contratos por bloques, los almacena como N-gramas y el modelo responde preguntas sin incluir el documento completo en cada prompt. Es adecuado porque elimina la necesidad de repetir el contexto en cada consulta y devuelve *unknown* cuando la respuesta no está almacenada.
- **Q&A sobre expedientes largos con coste de contexto acotado**: se escriben los documentos una vez y se consultan muchas veces, lo que resulta más económico que reinyectar el texto en cada llamada al backbone congelado.
- **Evaluación de agentes de memoria en investigación**: los checkpoints incluyen protocolo congelado, registros de ejecución y verificación SHA-256, lo que facilita reproducir experimentos de memoria externa frente a ventana de contexto o RAG.
- **Recuperación por recitación en entornos de auditoría**: la modalidad R muestra los hechos recitados antes de la respuesta, lo que permite inspeccionar las claves utilizadas en las búsquedas N-grama durante una atención al cliente.
- **Integración en pipelines de clasificación o resumen con conocimiento de dominio**: el modelo puede almacenar un glosario o base de conocimiento del sector y usarlo como sustrato para tareas de extracción sin modificar el backbone.
- **Prototipado de memoria persistente en aplicaciones locales**: los 8B se entrenan y ejecutan en una sola RTX 4090, por lo que es viable probar el esquema en hardware de consumo para experimentos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los checkpoints de escritor son ligeros (70,4-75,8 MB para 8B y 414,7 MB para Qwen3.8), pero la inferencia requiere cargar el backbone completo: Qwen3-8B (pesos de ~8.000 millones de parámetros) o Qwen3.8-Flash-Next.
- VRAM orientativa para el backbone Qwen3-8B: aproximadamente 16 GB en fp16/bfloat16, por debajo de 8 GB con cuantización de 4 bits si el loader lo permite (los formatos de cuantización no están documentados).
- GPU recomendadas para evaluación: RTX 4090 (valorada en el entrenamiento de los runs de 8B); para Qwen3.8-Flash-Next se emplearon cuatro H200 en entrenamiento, lo que sugiere necesidades de VRAM mucho mayores.
- Caben en GPU de consumo: los runs de 8B están pensados para una RTX 4090 con 24 GB.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible; el repositorio depende de código personalizado (`looped-delta-ngram`, rama `master`) y de scripts propios (`verify_release.py`, `link_original_paths.py`).
- Latencia y throughput estimados: no disponibles.
- Advertencia de carga: descargar los archivos reales, no enlaces simbólicos de la caché del Hub; verificar el release en CPU con `python Looped-Delta-Ngram/verify_release.py`.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas con modelos alternativos de la misma categoría (memoria externa de N-gramas), y los checkpoints no son directamente comparables con modelos base estándar como Qwen3-8B porque no son modelos autónomos.

## Limitaciones y advertencias

- **No es un modelo autónomo**: contiene checkpoints de escritor y artefactos de calibración; no incluye los pesos de Qwen3-8B ni de Qwen3.8-Flash-Next, y no es un adaptador PEFT/LoRA. Hay que cargar el backbone por separado en las revisiones indicadas.
- **Código personalizado**: los tags incluyen `custom-code`, y los nombres de directorio dependen de los paquetes de la rama `master` (`looped_delta_ngram.qwen8b.mean_slot`, etc.).
- **Idioma**: los tags declaran únicamente inglés; no hay garantía de comportamiento en otros idiomas.
- **Checkpoint único**: cada `final.pt` es el punto final del currículo, sin selección de mejor checkpoint; no se dispone de `best.pt` ni `selection.json`, lo que limita el ajuste en producción.
- **Riesgo de alucinación**: los propios checkpoints incluyen una salida *unknown* para hechos ausentes, lo que indica que sin ese control el modelo podría responder sin fundamento; se recomienda mantener la comprobación de memoria antes de usar la respuesta.
- **Licencia**: Apache 2.0 en el repositorio, pero el uso depende también de las licencias y repositorios de los backbones (Qwen3-8B y Qwen3.8-Flash-Next) y de la revisión concreta descargada.
- **Limitaciones de contexto**: no se documenta la longitud de contexto efectiva del esquema, por lo que no puede asumirse la del backbone sin medirla.
- **Reproducibilidad**: los SHA-256 de los archivos están en `release_manifest.json`; cualquier conversión de pesos o reempaquetado invalidará la verificación.

## Enlaces

- Hugging Face: https://huggingface.co/haowu11/Looped-Delta-Ngram
- Artículo (arXiv): https://arxiv.org/abs/2612.24932
- Página del paper en HF: https://huggingface.co/papers/2612.24932
- Repositorio de código: https://github.com/af-74413592/looped-delta-ngram (rama `master`)
- Dataset: https://huggingface.co/datasets/haowu11/Looped-Delta-Ngram
- Demo (Space): https://huggingface.co/spaces/haowu11/Looped-Delta-Ngram
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`)
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next (revisión `de4b8e4d43b917e7706784d8bb445c9af86a3540`)
