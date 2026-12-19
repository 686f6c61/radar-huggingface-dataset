# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0

## Resumen

Hy4-Flash-Uncensored-GGUF-Q8_0 es una cuantización en formato GGUF (Q8_0) del modelo Hy4-Flash-Uncensored-Archive, publicado por GCSA-AiLab. El modelo subyacente es Tencent Hy4 Flash, un modelo de mezcla de expertos (MoE) orientado a documentos largos y razonamiento visual, con aproximadamente 220.000 millones de parámetros totales y unos 12.000 millones activos por token. Esta variante concreta aplica una abliteración (eliminación del comportamiento de rechazo) sobre el modelo base y lo empaqueta en un único formato Q8_0 de 9 partes que suma unos 217,8 GiB.

El modelo resulta relevante para desarrolladores que necesitan un MoE de gran escala con ventana de contexto de hasta 1.048.576 tokens, capacidad multimodal (texto e imagen a texto) y soporte de modo de razonamiento, pero que quieren ejecutarlo en runtimes GGUF (llama.cpp y derivados) en lugar de FP8. La abliteración reduce los rechazos explícitos, lo que lo hace atractivo para tareas de análisis de contenido sensible, aunque con implicaciones de seguridad que conviene evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atención dispersa alternada con ventanas deslizantes y módulo Engram; 42 capas; cada capa MoE usa 16 de 512 expertos enrutados más un experto compartido |
| Parametros totales | ~220B (218.938.353.741 según metadatos del Hub), de los cuales ~63,5B corresponden a Engram |
| Parametros activos | ~12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) según el modelo base |
| Tipos de cuantizacion | Q8_0 (única variante en este repositorio) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | other (Tencent Hy License) |
| Formato de pesos | GGUF (9 particiones más proyector de visión `mmproj`) |

## Arquitectura y entrenamiento

El modelo base es Tencent Hy4 Flash, un transformer MoE de 42 capas que combina atención dispersa con ventanas deslizantes para conectar pistas distantes sin perder detalle local. Incorpora Engram, un mecanismo que añade representaciones aprendidas de secuencias de tokens (~63,5B parámetros dedicados a esta componente). El modelo de instrucciones puede responder directamente o razonar antes de responder.

La variante publicada por GCSA-AiLab es una abliteración del modelo base con un LoRA ARA ya fusionado antes de la cuantización. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La cuantización Q8_0 se realizó sobre el modelo ya modificado, por lo que los resultados de evaluación del base pueden no trasladarse directamente a esta variante.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento en modo directo o con razonamiento previo (modo thinking).
- Procesamiento de documentos largos gracias a la ventana de hasta 1M tokens.
- Capacidad multimodal texto e imagen a texto, mediante el proyector de visión `hy4_trial22_mmproj.gguf`.
- Reducción del comportamiento de rechazo mediante abliteración (según el autor, 2/313 rechazos explícitos en StrongREJECT con clasificador de comportamiento, y 3/100 en SimpleSafetyTests).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de contratos y documentación legal extensa: el modelo puede ingerir documentos de cientos de miles de tokens y comparar cláusulas, versiones y apéndices en una sola pasada, aprovechando la ventana de 1M tokens.
- Revisión de expedientes técnicos y normativos: útil para localizar referencias cruzadas entre secciones distantes gracias a la atención dispersa con ventanas deslizantes.
- Procesamiento de documentos con imágenes: con el proyector `mmproj` cargado, puede extraer información de capturas, diagramas o páginas escaneadas junto con el texto.
- Investigación sobre seguridad y alineamiento: la abliteración permite estudiar el comportamiento del modelo sin capas de rechazo, útil para evaluar sesgos y robustez en entornos controlados.
- Generación de resúmenes y respuestas en chino e inglés: adecuado para flujos bilingües que requieran coherencia entre ambos idiomas.
- Asistencia en tareas de razonamiento largo: el modo de razonamiento previo permite descomponer problemas complejos antes de responder, útil en análisis técnico o científico.
- Despliegue local en infraestructura con GPU de gran memoria: al estar en GGUF, puede ejecutarse con llama.cpp en servidores con suficiente VRAM o en configuraciones con offload a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de rechazo (StrongREJECT: 2/313 rechazos explícitos según clasificador de comportamiento, 70/313 según rúbrica original; SimpleSafetyTests: 3/100 rechazos explícitos), evaluadas por un modelo sin revisión humana y sin cubrir contexto largo, multimodalidad ni uso de herramientas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa unos 217,8 GiB en disco; la memoria en ejecución depende del runtime y de la longitud de contexto, pero a contexto corto se acerca al tamaño del archivo.
- GPU recomendadas: no cabe en GPUs de consumo (RTX 4090 con 24 GB, RTX 3090 con 24 GB). Requiere configuraciones multi-GPU de centro de datos, como varias A100 80 GB, H100 80 GB o H200.
- Cabe en consumer GPU: no, ni siquiera con cuantizaciones más agresivas si se mantiene el modelo completo en memoria; sería necesario offload masivo a CPU.
- Opciones de despliegue: llama.cpp y runtimes GGUF compatibles con Hy4 Flash y Engram; el autor indica que se necesita una build con soporte específico para Hy4 Flash y Engram. vLLM, TGI y Ollama no están confirmados para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Hy4-Flash-Uncensored-GGUF-Q8_0 | ~220B totales, ~12B activos | 1.048.576 | other (Tencent Hy License) | GGUF Q8_0 |
| tencent/Hy4-flash-FP8 (base oficial) | ~220B totales, ~12B activos | 1.048.576 | Tencent Hy License | FP8 |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive | ~220B totales, ~12B activos | 1.048.576 | other | safetensors (archivo) |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes ni con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteración elimina parcialmente el comportamiento de rechazo, lo que puede debilitar salvaguardas; el autor recomienda revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que lo midan.
- El modelo solo declara soporte para inglés y chino; el rendimiento en castellano no está garantizado.
- La licencia es "other" (Tencent Hy License); es necesario revisar los términos upstream antes de uso comercial y conservar avisos de licencia, copyright y atribución al redistribuir.
- Los resultados de evaluación del modelo base no garantizan el comportamiento de esta variante cuantizada y abliterada.
- Las evaluaciones de rechazo se realizaron con un modelo evaluador sin revisión humana y no cubrieron contexto largo, multimodalidad ni uso de herramientas.
- El despliegue requiere una build de runtime con soporte específico para Hy4 Flash y Engram; la inferencia con imágenes debe validarse por separado.
- El tamaño de 217,8 GiB en Q8_0 hace inviable su ejecución en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0
- Modelo base oficial: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Modelo archive: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Guía original: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/0a0dfbb801fa7dba2b545c20e06fea9fb1e3a9bd/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/tree/0a0dfbb801fa7dba2b545c20e06fea9fb1e3a9bd
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/LICENSE
