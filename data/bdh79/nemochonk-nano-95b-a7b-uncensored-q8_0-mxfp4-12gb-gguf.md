# bdh79/NemoChonk-Nano-95B-A7B-Uncensored-Q8_0-MXFP4-12GB-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Q8_0-MXFP4-12GB-GGUF es una cuantización GGUF publicada por el usuario bdh79 del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 95,2 mil millones de parámetros totales y aproximadamente 6,7 mil millones activos, pensado para ejecutarse en una única GPU de 12 GB de VRAM junto con 64 GB de RAM del sistema.

El paquete conserva los 512 expertos por capa en su formato MXFP4 original de Mistral (sin recuantizar) y cuantiza el resto del modelo (atención, expertos compartidos, router, embeddings y salida) a Q8_0, con normas y sesgos en F32. El resultado es un archivo de 53,4 GB que, según el autor, alcanza 34-37 tokens/s de generación y unos 785 tokens/s de lectura de prompt con 100K tokens de contexto en una RTX 5070 de 12 GB.

Su relevancia radica en que demuestra que un MoE de casi 100B parámetros puede desplegarse en hardware de consumo con un contexto nativo de 128K (el modelo base declara 1M), manteniendo todos los expertos y sin colapsar el rendimiento. Incluye además una edición de "abliteration" publicada por OpenUncensored que elimina las restricciones de contenido del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 28 capas MoE con 512 expertos enrutados (top-10) más un experto compartido |
| Parametros totales | 95,2B |
| Parametros activos | ~6,7B |
| Longitud de contexto | 128K en esta cuantización (1M nativo en el modelo base) |
| Tipos de cuantizacion | Q8_0 (atención, expertos compartidos, router, embeddings y salida), MXFP4 (expertos), F32 (normas y sesgos) |
| Idiomas soportados | Inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (53,4 GB: tronco 4,9 GiB + expertos 44,6 GiB) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer MoE con 95,2B parámetros totales y ~6,7B activos, compuesto por 28 capas MoE con 512 expertos enrutados (top-10) más un experto compartido. El modelo base declara un contexto nativo de 1M tokens. Sobre él, OpenUncensored aplicó una edición de abliteration publicada (ablación direccional de 72 tensores densos "residual-writer" en los bloques 8-35) que se mantiene sin cambios en esta cuantización.

La cuantización de bdh79 no recuantiza los expertos: conserva los bytes MXFP4 originales de Mistral y aplica Q8_0 al resto del modelo, con normas y sesgos en F32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés con razonamiento y soporte de modo de razonamiento configurable mediante `reasoning_effort` (el autor usa `low` en su configuración recomendada).
- Generación y edición de código: los benchmarks del autor incluyen tareas de código nuevo y edición de código de 8K tokens.
- Contexto largo: 128K tokens en esta cuantización, con prueba de "needle" superada en 100K tokens de código.
- Soporte de chat multi-turno mediante plantilla Jinja (`--jinja`) y múltiples slots de conversación (`-np 3` con KV unificado).
- Capacidades multilingües limitadas: el modelo solo declara inglés.
- No se documentan tool calling, function calling ni capacidades de visión o audio en la información disponible.
- Modelo "uncensored": la edición de abliteration elimina las restricciones de contenido del modelo base.

## Casos de uso

- Asistente de código en local: el modelo puede editar archivos de código de 8K tokens con ~36 tokens/s de generación y ~850 tokens/s de lectura de prompt, adecuado para integrarse en un IDE o flujo de revisión de código sin salir a la nube.
- Análisis de repositorios grandes: con 128K de contexto y la prueba de needle superada en 100K tokens de código Go, sirve para localizar información enterrada en bases de código extensas o resumir archivos largos.
- Chat multi-turno con contexto compartido: la configuración `-np 3 --kv-unified` permite tres slots de conversación que comparten los 128K de contexto, útil para sesiones paralelas en un servidor local.
- Despliegue en estación de trabajo con GPU de consumo: con una RTX 5070 de 12 GB y 64 GB de RAM se obtiene un asistente de ~95B parámetros que convive con el escritorio (navegador, chat, streaming) sin paginación significativa.
- Generación de contenido sin filtros: la edición abliterated permite usos creativos o de investigación donde las restricciones del modelo base resultan limitantes, siempre bajo la licencia del ecosistema Mistral.
- Prototipado de agentes y pipelines de texto: el modelo puede servir como backend de `llama-server` para experimentos de razonamiento multi-paso, aunque sin tool calling documentado.
- Evaluación de técnicas de cuantización MoE: el paquete documenta el efecto de la colocación de expertos (memoria mapeada frente a bloqueada, número de capas en GPU) y sirve como referencia reproducible para estudios de rendimiento.

## Benchmarks y rendimiento

Los datos provienen de mediciones del autor en una RTX 5070 de 12 GB (Blackwell, PCIe 4.0 x16), 64 GB DDR5, Windows 11 y llama.cpp `80ca635e` con CUDA 13.0, `sm_120` y FP4 nativo. Los resultados son tokens/s (generación primero, lectura de prompt entre paréntesis).

| Configuración | chat | code-new | code-edit (8K) | long (100K) |
|---|---|---|---|---|
| Expertos mapeados en memoria (por defecto), 0 en GPU | 25,1 (12) | 27,2 (5) | 33,9 (306) | no disponible |
| Expertos bloqueados (`--load-mode none`), 0 en GPU | 33,3 (67) | 34,4 (69) | 33,6 (834) | no disponible |
| Bloqueados + 1 capa de expertos en GPU | 36,4 (74) | 36,7 (73) | 36,0 (854) | no disponible |
| Bloqueados + 2 capas de expertos en GPU | 36,3 (74) | 36,6 (76) | 36,0 (873) | no disponible |
| Bloqueados + 3 capas de expertos en GPU | 37,3 (76) | 37,1 (77) | 37,2 (891) | no disponible |
| Bloqueados + 9-10 capas en GPU (desbordamiento) | 3,9 | 3,9 | 3,9 (230) | no disponible |
| 128K, 0 capas de expertos en GPU | 35,7 | no disponible | 35,3 (836) | 33,3 (757) |
| 128K, 2 capas de expertos en GPU (recomendado) | 36 | no disponible | 36 | 34,4 (785) |

Datos adicionales: un prompt de ~100K tokens se lee en aproximadamente 2 minutos 7 segundos; tras la petición de 100K, la VRAM quedó en 11,34 GB usados y 0,61 GB libres; a 32K de contexto con 0 capas de expertos en GPU, el uso de VRAM es de 6,7 GB.

Decodificación especulativa (probada, no recomendada): con los expertos en CPU, todos los drafters probados hicieron la generación más lenta. N-gram (`--spec-type ngram-simple`) dio 35,1 / 35,3 / 26,7 tokens/s con 27% de aceptación; MTP con 3 drafts dio 23,7 / 23,2 / 25,8 tokens/s con 43-54% de aceptación, frente a 33-36 tokens/s sin drafter.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,0 GB usados con 3,9 GB libres a 128K y 0 capas de expertos en GPU; 11,3 GB usados con 0,6 GB libres a 128K y 2 capas de expertos en GPU; 6,7 GB a 32K sin capas de expertos en GPU.
- RAM del sistema: ~44 GB de expertos bloqueados más ~2 GB del servidor; el autor recomienda 64 GB de RAM, dejando 16-18 GB para Windows y aplicaciones.
- GPU recomendadas: RTX 5070 de 12 GB (hardware probado); cualquier GPU con 12 GB o más de VRAM y soporte CUDA debería ser viable, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB con 64 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp / llama-server (probado con CUDA 13.0 y `sm_120`); no se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: 34-37 tokens/s de generación y ~785 tokens/s de lectura de prompt a 100K tokens; la carga tarda unos 3 minutos porque se leen y bloquean ~44 GB de expertos.
- Advertencia de VRAM: mantener ~0,5 GB de VRAM libre; Windows desborda silenciosamente a memoria compartida y la generación cae a ~4 tokens/s sin error.
- Configuración recomendada: `-ngl 99 --n-cpu-moe 36 --load-mode none -c 131072 -np 3 --kv-unified --cache-ram 0 -b 2048 -ub 2048 -t 16 -fa on --jinja`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored Q8_0-MXFP4 (este) | 95,2B totales / ~6,7B activos | 128K (1M nativo) | mistral-5-ecosystem-open-weight-license | GGUF en HF | 34-37 tok/s en RTX 5070 12 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / ~6,7B activos | 1M nativo | no disponible | HF | no disponible |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B totales / ~6,7B activos | no disponible | no disponible | HF | no disponible |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación no evaluado en la información disponible; el modelo base no tiene benchmarks de calidad publicados en esta ficha.
- La edición abliterated elimina restricciones de contenido: puede generar texto sensible o inapropiado sin filtros, lo que exige controles adicionales en producción.
- Licencia "mistral-5-ecosystem-open-weight-license" (etiquetada como "other"): es necesario revisar los términos del archivo LICENSE.md antes de cualquier uso comercial.
- La cuantización Q8_0-MXFP4 exige 64 GB de RAM del sistema y bloquea ~44 GB de memoria que no puede paginarse; en máquinas con menos RAM el rendimiento se degrada o falla.
- El desbordamiento de VRAM en Windows es silencioso y reduce la generación a ~4 tokens/s sin error; hay que vigilar el margen de VRAM.
- La decodificación especulativa no aporta mejoras en esta configuración (los expertos están en CPU).
- No se documentan tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bdh79/NemoChonk-Nano-95B-A7B-Uncensored-Q8_0-MXFP4-12GB-GGUF
- Modelo base (cuantizado): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
