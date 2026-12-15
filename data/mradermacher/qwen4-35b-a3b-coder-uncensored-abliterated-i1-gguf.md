# mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF (método i1/imatrix) del modelo `master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated`, un modelo de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE) de 35B de parámetros totales y 3B activos, especializado en generación de código y flujos de agentes. El autor de las cuantizaciones es mradermacher; el modelo base ha sido publicado por el usuario `master-is-six`.

El modelo base es una variante "uncensored/abliterated" del Qwen4-35B-A3B-Coder: se ha aplicado ablación de direcciones de rechazo (abliteration) para reducir la tasa de negativas del modelo ante peticiones legítimas, con etiquetas que mencionan "zero-refusal" y "dual-mode-uncensored". Además, las etiquetas indican capacidades multimodales (VLM), MTP (multi-token prediction) y soporte para agentes de código (cline, roo-code, claude-code).

Este repositorio es relevante para desarrolladores que quieran ejecutar el modelo en local con llama.cpp u Ollama mediante cuantizaciones de 2 a 6 bits, con tamaños desde ~20 GB (IQ1_S) hasta ~35-40 GB (Q4/Q5), y con licencia Apache 2.0. La información disponible en la model card es escasa en cuanto a datos de entrenamiento, benchmarks y contexto, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; etiquetas adicionales: multimodal (VLM), MTP (multi-token prediction) |
| Parametros totales | 56.376.690.560 (~56,4B según metadatos del Hub; el nombre indica 35B) |
| Parametros activos | 3B (según el nombre A3B; dato no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1/imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (también versión estática en repo separado) |
| Idiomas soportados | en, zh (según metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |
| Tamano del repositorio | 687,6 GB (todas las cuantizaciones) |
| Modelo base | master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de tipo Qwen4, con 35B parámetros totales y 3B activos por token (según el nombre). Las etiquetas del repositorio indican que es un modelo multimodal (VLM) con soporte de MTP (multi-token prediction), orientado a tareas de código y uso como agente. El modelo ha sido "post-trained" y posteriormente sometido a abliteration para eliminar direcciones de rechazo, lo que da lugar a la variante "uncensored" con etiquetas "zero-refusal" y "dual-mode-uncensored".

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO, ni detalles de la técnica de abliteration aplicada. Tampoco se especifica si la ablación se aplicó sobre todas las capas o solo algunas, ni el impacto medido en benchmarks de seguridad. Las cuantizaciones i1 se generan con el método imatrix de mradermacher, que usa un fichero `.imatrix.gguf` de 0,5 GB para ponderar la cuantización por importancia de los tensores.

## Capacidades

- Generación de código y asistencia de programación (etiquetas "coding", "coder", "code").
- Uso como agente de código con integración en herramientas tipo cline, roo-code y claude-code.
- Capacidades multimodales (VLM) según etiquetas; los ficheros mmproj, si existen, están en el repositorio estático de cuantizaciones.
- MTP (multi-token prediction) según etiquetas, que puede acelerar la decodificación.
- Modo "sin rechazo" (zero-refusal / dual-mode-uncensored) gracias a la abliteration.
- Multilingüe limitado a inglés y chino.
- Soporte de conversación multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Tool calling / function calling: no confirmado explícitamente en la información disponible, aunque el enfoque agente lo sugiere.

## Casos de uso

- Asistente de programación en IDE: el modelo puede integrarse en extensiones tipo cline o roo-code para autocompletar, refactorizar y explicar código, aprovechando su especialización en código y su naturaleza MoE con solo 3B activos, que reduce el coste por token en comparación con un modelo denso de 35B.
- Agente autónomo de resolución de issues: con soporte de tool calling (si se confirma en la plantilla del modelo base), puede leer repositorios, ejecutar comandos y proponer parches en pipelines de CI/CD, usando el modo conversacional multi-turno.
- Generación de código sin restricciones de contenido para investigación en seguridad: la variante abliterated permite estudiar comportamiento de modelos sin las capas de rechazo, útil en evaluación de robustez y red-teaming.
- Despliegue local en estaciones de trabajo con GPU consumer: las cuantizaciones IQ4_XS (~31,6 GB) o Q4_K_S (~35,3 GB) permiten ejecutar el modelo en GPUs de 24-48 GB con llama.cpp u Ollama, manteniendo calidad razonable.
- Procesamiento de documentación técnica en inglés y chino: el modelo soporta ambos idiomas y puede resumir o traducir documentación de proyectos, aunque no se especifica la calidad multilingüe.
- Análisis de capturas o diagramas de arquitectura (si se usa el mmproj del repo estático): al ser un VLM, puede describir diagramas o interfaces en flujos de desarrollo, siempre que se disponga del proyector multimodal.
- Prototipado de asistentes conversacionales sin filtros: para entornos de investigación donde se necesita estudiar respuestas sin rechazo, con la advertencia de los riesgos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaños de fichero GGUF):
  - IQ1_S / IQ1_M: ~20-21 GB.
  - IQ2_XXS a IQ2_M: ~22-25 GB.
  - Q2_K_S / Q2_K: ~25-26 GB.
  - IQ3_XXS a Q3_K_L: ~26-31 GB.
  - IQ4_XS: ~31,6 GB; Q4_0: ~32,7 GB; Q4_K_S: ~35,3 GB; Q4_1: ~36 GB.
  - Q5_K_S / Q5_K_M y Q6_K: no se muestran tamaños completos en la información, pero serían superiores a 36 GB.
- GPU recomendadas: para cuantizaciones Q4_K_S (~35 GB) se necesita una GPU de 48 GB (A6000, L40S, A100 40/80 GB) o repartir entre varias GPUs; para IQ4_XS (~31,6 GB) cabe en GPUs de 32-40 GB; para IQ2/IQ3 (~22-28 GB) cabe en RTX 3090/4090 de 24 GB con margen ajustado o en A100 40 GB.
- Cabe en consumer GPU: sí, en RTX 3090/4090 (24 GB) con cuantizaciones IQ2_M (~24,4 GB) o IQ3_XXS (~26,4 GB, requiere offload parcial a RAM/CPU). En GPUs de 16 GB no cabe salvo con cuantizaciones IQ1 (~20 GB) y offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. La etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay cifras publicadas en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated (este, GGUF i1) | 35B totales / 3B activos (según nombre) | no disponible | Apache 2.0 | GGUF en HF (mradermacher) | Variante abliterated, multimodal, MTP |
| Modelo base master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated | 35B / 3B | no disponible | Apache 2.0 | HF (safetensors) | Sin cuantizar; referencia para comparar calidad |
| Qwen4-35B-A3B-Coder (oficial, si existe) | 35B / 3B | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |
| Otras variantes GGUF de mradermacher (estáticas) | 35B / 3B | no disponible | Apache 2.0 | HF | Mismo modelo con cuantizaciones estáticas sin imatrix |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada; la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no es apto para producción sin filtros adicionales.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificar la configuración del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la abliteration pueden tener implicaciones legales o éticas que el usuario debe evaluar.
- Los metadatos del Hub indican 56,4B parámetros totales, mientras que el nombre indica 35B; existe una discrepancia que conviene verificar antes de dimensionar hardware.
- Las cuantizaciones IQ1/IQ2 tienen calidad muy reducida (la propia model card indica "for the desperate", "very low quality"); para uso serio se recomienda Q4_K_S o superior.
- El repositorio ocupa 687,6 GB; la descarga de todas las cuantizaciones no es práctica, hay que seleccionar un fichero concreto.
- Al ser un modelo multimodal, si se necesita la parte de visión hay que descargar los ficheros mmproj del repositorio estático, no de este.
- No se especifica si el modelo soporta tool calling de forma nativa; verificar la plantilla de chat del modelo base antes de usarlo en agentes.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Qwen4-35B-A3B-Coder-Uncensored-Abliterated-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
