# 1of2/Qwen4-35B-A3B-Uncensored-slip

## Resumen
Qwen4-35B-A3B-Uncensored-slip es un paquete de pesos en formato Slipstream (`.slip` v2) pensado para ejecución local en Apple Silicon, preparado por el usuario 1of2 a partir del checkpoint modificado OpenUncensored/Qwen4-35B-A3B-Uncensored. El modelo subyacente es una variante de Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos (la nomenclatura A3B indica arquitectura Mixture of Experts), heredada de la familia Qwen4 del equipo Qwen. La modificación de OpenUncensored altera el comportamiento de rechazo del modelo base, orientándolo a un modo sin filtros.

El paquete está diseñado específicamente para Macs con Apple Silicon: usa decodificación especulativa (MTP) junto con RadixArk DFlash2 y selector F7, e incluye el codificador de visión para entrada de texto e imagen con pipeline `image-text-to-text`. La aportación técnica más relevante es su perfil de cuantización SLIP-T346 Q2, que reduce los expertos enrutados a unos 2,55 bits por peso y deja el paquete en 27,00 GiB en disco, con una parte fija en GPU de 1,57 GiB y 14,31 GiB de PLE (Probabilistic/Layer-wise Experts, según la terminología del autor) transmitidos por SSD.

Es relevante ahora porque demuestra un patrón de despliegue local de modelos MoE de 35B en hardware de consumo con memoria unificada limitada, delegando el almacenamiento de pesos en el SSD y manteniendo solo una fracción caliente en GPU, algo poco habitual frente a los flujos estándar de llama.cpp, MLX o vLLM sobre GPUs dedicadas. Aun así, el repositorio tiene 0 descargas y 0 likes, lo que indica que es un artefacto recién publicado y de bajo rodaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con codificador de visión; nomenclatura base Qwen4-35B-A3B. Detalles de atención y capas: no disponibles |
| Parametros totales | ~35.000 millones (35B, según nombre) |
| Parametros activos | ~3.000 millones (A3B, según nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SLIP-T346 Q2 (perfil único): ~2,55 bits por peso en expertos enrutados; PLE cuantizado Q5_1 transmitido por SSD; 27,00 GiB en disco |
| Idiomas soportados | No disponibles (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete `.slip` v2 de Slipstream, con sidecars `.prior.json` y `.fgates`, y `manifest.json` con SHA-256 y `content_id` |

Desglose de memoria del perfil `t346-q2`: 9,56 GiB de expertos enrutados, 1,57 GiB fijos en GPU, 14,31 GiB de PLE transmitidos y RAM recomendada ≥ 16 GiB.

## Arquitectura y entrenamiento
El modelo base es un Qwen4-35B-A3B, es decir, un transformer con capas de expertos (Mixture of Experts) en las que solo se activa una fracción de los ~35B parámetros totales, aproximadamente 3B por token. El paquete incluye además el codificador de visión, por lo que el pipeline declarado es `image-text-to-text`. Sobre esa base, OpenUncensored aplica un ajuste fino orientado a modificar el comportamiento de rechazo, del que no se especifican datos de entrenamiento, dataset, número de tokens ni si hubo RLHF o DPO.

La innovación técnica del paquete no está en el entrenamiento sino en el runtime: Slipstream v2 con decodificación especulativa mediante MTP (multi-token prediction) y RadixArk DFlash2 con selector F7. El perfil SLIP-T346 Q2 comprime los expertos enrutados a ~2,55 bits por peso y mantiene los PLE en Q5_1 fuera de la GPU, paginándolos desde el SSD con los sidecars `expert_prior` y `forecast_gates` para anticipar qué expertos se necesitan. No se han publicado detalles sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación ni innovaciones de atención.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno sobre el modelo base Qwen4.
- Código y matemáticas: capacidad esperable en la familia Qwen4, sin resultados de benchmark publicados para esta variante.
- Visión: entrada de imágenes mediante el codificador de visión incluido en el paquete (pipeline `image-text-to-text`).
- Tool calling / function calling: no confirmado explícitamente en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card; no disponible.
- Capacidades multilingües: no especificadas; la card no enumera idiomas.
- Modo de razonamiento explícito (etiquetas think): no mencionado en la información disponible.
- Comportamiento sin rechazos: el ajuste de OpenUncensored modifica la conducta de negativa del checkpoint original.
- Decodificación especulativa (MTP + DFlash2 con selector F7) para reducir latencia en Apple Silicon.

## Casos de uso
- Inferencia local en Mac: ejecutar un MoE de 35B con ~3B activos en un Mac con 16 GiB o más de memoria unificada, usando el perfil Q2 y el paginado de PLE desde SSD. Encaja porque el paquete está optimizado para Metal y ANE y la RAM recomendada es ≥ 16 GiB.
- Asistentes conversacionales sin filtros de rechazo: escenarios de red teaming, evaluación de seguridad o generación creativa donde se necesita medir la respuesta del modelo sin capas de negativa. El ajuste de OpenUncensored elimina parcialmente los rechazos.
- Análisis de documentos con imagen: extracción y descripción de contenido visual (capturas, diagramas, documentos escaneados) combinada con generación de texto, gracias al codificador de visión incluido.
- Prototipado de aplicaciones multimodales offline: desarrollo de prototipos `image-text-to-text` en entornos sin GPU dedicada ni conexión a servicios en la nube.
- Investigación sobre cuantización extrema y offloading: el perfil T346 Q2 con expertos enrutados a ~2,55 bits y PLE Q5_1 por SSD sirve como caso de estudio para medir impacto de la compresión y del paging en calidad y latencia.
- Evaluación comparativa de decodificación especulativa: comparar MTP y DFlash2 frente a generación estándar en Apple Silicon para cuantificar speedups en modelos MoE.
- Generación de código asistida en local: uso de un modelo de 35B con solo 3B activos para autocompletado o revisión en equipos Apple, si el framework cliente soporta el formato `.slip`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni de otras pruebas, ni comparativas de calidad entre el perfil Q2 y el modelo base. Tam

## Requisitos de hardware
- RAM: ≥ 16 GiB recomendados por el autor para el perfil `t346-q2`; el paquete ocupa 27,00 GiB en disco.
- Memoria en GPU: 1,57 GiB fijos en GPU para el perfil Q2; expertos enrutados (9,56 GiB) y PLE (14,31 GiB) se gestionan con el esquema de paging y transmisión por SSD de Slipstream.
- Hardware objetivo: Apple Silicon (Macs con Metal y Neural Engine en la etiqueta). No se declara soporte para GPU NVIDIA o AMD.
- GPU dedicadas: no aplica por diseño; no disponible ningún requisito de A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? El modelo está pensado para memoria unificada de Macs, no para GPUs de consumo con VRAM discreta.
- Despliegue: requiere `slipstream >= 0.2.0` en Apple Silicon (`slipstream pull 1of2/Qwen4-35B-A3B-Uncensored-slip`); descarga alternativa con `hf download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El uso de MTP y DFlash2 supone una mejora esperada de latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1of2/Qwen4-35B-A3B-Uncensored-slip | ~35B totales / ~3B activos | No disponible | `.slip` v2 (Slipstream) | Apache 2.0 | Apple Silicon, Slipstream ≥ 0.2.0 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B totales / ~3B activos | No disponible | Checkpoint de Hugging Face | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | ~35B totales / ~3B activos | No disponible | DFlash2 | No disponible | Hugging Face |
| Qwen4-35B-A3B (Qwen team, original) | ~35B totales / ~3B activos | No disponible | Pesos Qwen | No disponible | No disponible en la información |

La comparativa se limita al linaje declarado: el paquete deriva de OpenUncensored, incorpora DFlash2 de RadixArk y los pesos originales de Qwen. No hay datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de otra familia.

## Limitaciones y advertencias
- Sesgos: el ajuste fino de OpenUncensored modifica la conducta de rechazo; no se documenta si introduce sesgos adicionales o degrada capacidades de seguridad.
- Riesgo de alucinación: no evaluado; sin benchmarks publicados no hay evidencia de calidad tras la cuantización a 2,55 bits en expertos enrutados.
- Idiomas: no disponibles; no se puede garantizar cobertura multilingüe específica.
- Contexto: longitud no declarada; la memoria disponible limita de forma práctica el contexto en Macs de 16 GiB.
- Licencia: Apache 2.0 declarada, pero los pesos base y el ajuste de OpenUncensored pueden tener términos propios no verificados en esta ficha.
- Dependencia de runtime: requiere Apple Silicon y Slipstream ≥ 0.2.0; el formato `.slip` no es compatible con herramientas estándar estándar como llama.cpp, vLLM o TGI.
- Sidecars obligatorios: los archivos `.prior.json` y `.fgates` deben mantenerse junto al `.slip`; si faltan, el paging de expertos falla.
- Repositorio sin tracción: 0 descargas y 0 likes el día de publicación, sin validación comunitaria de que el paquete funcione correctamente.
- Uso en producción: sin cifras de latencia ni de calidad, y con un comportamiento deliberadamente sin filtros de rechazo, no es recomendable para productos expuestos a usuarios finales sin filtrado externo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/1of2/Qwen4-35B-A3B-Uncensored-slip
- Modelo base de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revisión concreta del base model: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache 2.0: https://huggingface.co/1of2/Qwen4-35B-A3B-Uncensored-slip/blob/main/LICENSE
- Manifiesto del paquete: https://huggingface.co/1of2/Qwen4-35B-A3B-Uncensored-slip/blob/main/manifest.json
