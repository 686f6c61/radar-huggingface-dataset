# L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata

## Resumen
NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata es una cuantización GGUF de 95.192.439.439 parámetros (aproximadamente 95B, con unos 7B activos) derivada de Mistral 5 Nano Preview, un modelo mixto de expertos (MoE) con capacidad de entrada de imagen y texto. La publica L3Digital a partir del modelo editado por synthetic0x (una versión con los rechazos ablacionados, es decir, "uncensored") y de la cuantización IQ3_S de ISTA-DASLab en formato GSQ-RCO. El archivo único ocupa 40,1 GB (37,4 GiB) y está pensado para ejecutarse en el motor Strata con una GPU NVIDIA de 16 GB y 64 GB de RAM.

El modelo resuelve el problema de ejecutar un MoE de 95B en hardware de gama alta para consumidor mediante cuantización agresiva de 3,25 bits y la combinación de pesos de dos fuentes: ISTA-DASLab aporta 995 tensores cuantizados y synthetic0x las 53 matrices modificadas por su edición. La edición cambia únicamente esas 53 matrices (bloques 11 a 31) y se conservan intactos el resto de pesos, el tokenizador y las partes de visión y draft que Strata descarga por separado.

Es relevante ahora por su combinación de ventana de contexto de 131.072 tokens en la configuración documentada (el modelo soporta hasta 1.048.576), soporte de llamadas a herramientas y visión, y un requisito de memoria medido en RTX 4080 SUPER (16 GB) con 64 GB de RAM que deja libres al menos 688 MiB de VRAM y 19.024 MiB de RAM con prompts de hasta 100.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), 40 bloques, 28 con 512 expertos cada uno, con capas de atención y recurrentes; arquitectura base de Mistral 5 Nano Preview |
| Parametros totales | 95.192.439.439 (aproximadamente 95B) |
| Parametros activos | Aproximadamente 7B (A7B) |
| Longitud de contexto | 131.072 tokens en la configuración documentada; el modelo soporta hasta 1.048.576 |
| Tipos de cuantizacion | IQ3_S (3,25 bits) con GSQ (aprendizaje del redondeo) y RCO (selección de formato por tensor); matrices editadas en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (archivo único: `NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-3.25.gguf`, 40.112.565.856 bytes) |

## Arquitectura y entrenamiento
El modelo base es Mistral 5 Nano Preview, un transformer de mezcla de expertos con 40 bloques, de los cuales 28 contienen 512 expertos cada uno, más capas de atención y recurrentes. La versión cuantizada mantiene esa estructura y solo sustituye 53 matrices editadas por synthetic0x, cada una redondeada una sola vez desde los pesos BF16 originales a Q8_0. El resto (995 tensores) son los bytes originales de ISTA-DASLab.

La cuantización emplea GSQ, que aprende el redondeo, y RCO, que elige un formato por tensor; el resultado es una talla IQ3_S de 3,25 bits. La edición de synthetic0x modificó 53 matrices en los bloques 11 a 31 y 20 tablas de escalas que un GGUF no contiene; se verificó que las 995 matrices no editadas coinciden en hash con las de ISTA-DASLab y que las 53 editadas emparejan filas con cosine similarity mínima de 0,987 con los pesos de synthetic0x. No se documentan datos de entrenamiento, composición del dataset, número de tokens ni proceso de RLHF/DPO en la información disponible. El archivo está marcado como "abliterated" y "heretic" por haber reducido la tasa de rechazos del modelo original.

## Capacidades
- Generación de texto y razonamiento previo a la respuesta ("reason before it answers").
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Llamada a herramientas: soporte de una llamada a herramienta verificada en las comprobaciones de configuración.
- Capacidad de visión verificada en las comprobaciones de configuración (una imagen comprobada).
- Modo de esfuerzo configurable (effort `low` en las pruebas).
- Redacción en borrador (drafting) habilitada con un modelo draft de 1,1 GB que descarga Strata.
- Multilingüe: no disponible (no se documentan idiomas).
- Edición con rechazos reducidos ("refusal-ablated"): 9 y 5 rechazos de 100 según dos modelos jueces a effort `low`.

## Casos de uso
- Asistente conversacional multimodal en local: el modelo acepta imagen y texto y un contexto documentado de 131.072 tokens (hasta 1.048.576 según el modelo base), adecuado para conversaciones largas con imágenes incrustadas.
- Automatización de atención al cliente con recuperación de contexto largo: los prompts de hasta 100.000 tokens verificados permiten pegar manuales o historiales extensos sin fragmentar.
- Agente con llamadas a herramientas: el soporte de una llamada a herramienta y un modo de effort configurable permite integrarlo en flujos de trabajo con APIs externas.
- Análisis de documentos e imágenes en estación de trabajo: con 16 GB de VRAM y 64 GB de RAM se procesan prompts de hasta 100.000 tokens, viable para revisar capturas, diagramas o páginas escaneadas junto con texto.
- Prototipado de modelos con rechazos reducidos: al estar ablacionado, sirve para investigar comportamientos sin filtros de seguridad en un entorno controlado; útil para estudios de robustez y evaluación de sesgos.
- Investigación de cuantización e ingeniería de pesos: el repositorio documenta hashes, comparativas de tensores y procedimientos de redondeo, útil como referencia para replicar pipelines GSQ/RCO.
- Ejecución en portátiles o PCs con GPU de 16 GB: el requisito medido (688 MiB de VRAM y 19.024 MiB de RAM libres en RTX 4080 SUPER con 64 GB de RAM) permite desplegar un 95B MoE en hardware no profesional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas en la información disponible. Las pruebas documentadas son de configuración (setup checks: respuestas correctas con prompts de hasta 99.990 tokens) y de rechazos (9 y 5 de 100 según dos jueces a effort `low`). La model card indica explícitamente que la exactitud de tareas, las llamadas a herramientas y los benchmarks de velocidad no se han ejecutado.

| Benchmark | Resultado |
|---|---|
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |
| GPQA Diamond | No disponible (sí se prueba en el pack Basalt, no en este archivo) |
| Rechazos (100 prompts, juez 1 / juez 2, effort low) | 9 / 5 |
| Setup checks con prompts de hasta 99.990 tokens | Todas las respuestas correctas |

## Requisitos de hardware
- VRAM: GPU NVIDIA de 16 GB con al menos 688 MiB libres; el archivo GGUF ocupa 40,1 GB y Strata añade 2,9 GB (draft de 1,1 GB, visión de 1,7 GB, tokenizador de 56 MB).
- RAM: 64 GB documentados; 19.024 MiB libres como mínimo con prompts de hasta 100.000 tokens. Menos RAM no ha sido probado.
- GPU recomendada: RTX 4080 SUPER (medida); cualquier NVIDIA con 16 GB compatible con Strata 0.2.44.
- Opciones de despliegue: motor Strata 0.2.44 o superior (0.2.42 es la primera versión que lee este tipo de archivo); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Cabe en GPU de consumidor: sí, en tarjetas de 16 GB con 64 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata (este) | 95B totales, ~7B activos | 131.072 documentado; hasta 1.048.576 | IQ3_S 3,25 bits | mistral-5-ecosystem-open-weight-license | Build de 40,1 GB para Strata en GPU de 16 GB |
| NemoChonk-Nano-95B-A7B-Heretic-Basalt (L3Digital) | 95B totales, ~7B activos | No disponible | Experts en 4 bits | Mistral 5 ecosystem | ~1,5 veces más grande; más pruebas (GPQA Diamond, tool calling); 7 y 4 rechazos de 100 |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95B totales, ~7B activos | No disponible | Cinco tallas GSQ-RCO (incluida IQ3_S) | Mistral 5 ecosystem | Modelo original sin editar; fuente de 995 tensores |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B totales, ~7B activos | No disponible | BF16 (base para cuantizar) | No disponible | Modelo editado sin cuantizar; base de este build |

## Limitaciones y advertencias
- La edición "abliterated"/"heretic" elimina rechazos de forma deliberada; el modelo puede generar contenido dañino o no filtrado. No debe desplegarse en productos orientados al público sin capas de moderación y un análisis de uso previo.
- Sesgos conocidos: no disponibles en la documentación.
- Riesgo de alucinación: no cuantificado; no se han ejecutado benchmarks de exactitud de tareas ni evaluaciones de fiabilidad.
- La cuantización IQ3_S (3,25 bits) degrada la precisión frente al modelo en BF16; los resultados de este archivo no reflejan lo que puede hacer el modelo editado original.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license; es necesario revisar `LICENSE` antes de cualquier uso comercial.
- El nombre del archivo debe conservar el sufijo .gguf: Strata 0.2.44 deduce la talla del archivo a partir del nombre; cambiarlo rompe la carga.
- Requiere Strata 0.2.44 o superior y conexión para descargar las partes (draft, visión, tokenizador) desde el repositorio de Strata; sin ellas el modelo no funciona completo.
- Sin soporte documentado para vLLM, llama.cpp, Ollama o TGI; la portabilidad a otros motores no está verificada.
- Este build no es oficial de Mistral AI, synthetic0x, ISTA-DASLab ni de los autores de Strata.
- Diálogo multilingüe no documentado; no hay lista de idiomas soportados.

## Enlaces
- Hugging Face: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata
- Modelo base editado: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Repositorio de partes de Strata: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Motor Strata (versión 0.2.44): https://github.com/Niko1221/Strata/releases/tag/v0.2.44
- Repositorio Strata: https://github.com/Niko1221/Strata
- Pack Basalt del mismo edit: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Colección 16 GB GPU Builds: https://huggingface.co/collections/L3Digital/l3digital-16-gb-gpu-builds
- Referencia arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Referencia arXiv 2605.00649: https://arxiv.org/abs/2605.00649
