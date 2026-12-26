# jamescaden/DudZ-KZ22-Multi-Model-Experimental

## Resumen

DudZ-KZ22-Multi-Model-Experimental es un estudio experimental de compresión sin pérdida publicado por el usuario jamescaden (proyecto DudZ) el 25 de diciembre de 2026. No es un modelo entrenado desde cero, sino un conjunto de nueve archivos de investigación en formato propietario KZ22 que almacenan de forma reversible los pesos GGUF de siete modelos base distintos (Granite 3.3 2B, Qwen3 4B, DeepSeek-R1-0528-Qwen3-8B, Mistral Small 3.2 24B, GPT-OSS 20B y dos variantes de un merge 1.5B DeepSeek x Qwen Math). El objetivo declarado es estudiar el almacenamiento comprimido tipo "archive" con verificación de integridad SHA-256 y un lector autónomo para Windows x64 que restaura el GGUF original sin necesidad de GPU, Python ni conexión a internet durante la restauración.

La relevancia actual es logística más que de modelado: el repositorio pesa 46,6 GB y el estudio demuestra que los archivos KZ22 reducen entre un 4,5 % y un 33,9 % el tamaño del GGUF original según cuantización, manteniendo trazabilidad exacta mediante hashes. No obstante, los propios autores indican que el tiempo de carga empeora (0,559 s a 1,164 s en un test Granite Q4) y que el ahorro de disco no se traduce de forma consistente en menos VRAM o más throughput (461,23 frente a 459,96 tokens/s en una RTX 5090 con una prueba de 513 tokens). Es, por tanto, una pieza experimental de investigación y empaquetado, no un modelo listo para producción.

Adicionalmente, dos de los nueve checkpoints (DudZ DeepSeek x Qwen 1.5B en BF16 y Q8) son merges 50/50 por interpolación de DeepSeek-R1-Distill-Qwen-1.5B y Qwen2.5-Math-1.5B-Instruct. Según la propia model card, ambos obtuvieron 0/32 en la rúbrica estricta de respuestas finales, lo que sugiere una calidad muy limitada para uso real. La licencia es un documento propio (`dudz-research-component-terms`) con componentes Apache 2.0 y avisos MIT de DeepSeek que deben preservarse.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo único: archivos KZ22 (formato propietario de archivo comprimido sin pérdida) que envuelven pesos GGUF de 7 modelos transformer distintos |
| Parámetros totales | No disponible como modelo único. Los componentes base van de 1,5B a 24B (Granite 3.3 2B, Qwen3 4B, DeepSeek-R1-0528-Qwen3-8B, GPT-OSS 20B, Mistral Small 3.2 24B, blend 1.5B) |
| Parámetros activos | No disponible (todos los modelos base son transformer densos; no se indica que el blend o los componentes sean MoE) |
| Longitud de contexto | No disponible (no se especifica; heredada del modelo base que se restaure) |
| Tipos de cuantizacion | Los GGUF contenidos usan BF16, Q4, Q8 y MXFP4 (GPT-OSS 20B); el contenedor KZ22 es un formato de archivo, no una cuantización |
| Idiomas soportados | No disponible |
| Licencia | `dudz-research-component-terms` (con componentes Apache 2.0 y avisos MIT de DeepSeek que hay que preservar; política de uso de GPT-OSS aplicable) |
| Formato de pesos | KZ22 (archivo propietario); al restaurar se obtiene GGUF estándar (restored.gguf) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado con una arquitectura original. Cada uno de los nueve archivos `.kz` es un contenedor de investigación que almacena sin pérdida un GGUF concreto generado por terceros. Los modelos subyacentes son transformers densos estándar: Granite 3.3 2B Instruct (IBM), Qwen3 4B (Alibaba), DeepSeek-R1-0528-Qwen3-8B (DeepSeek sobre base Qwen3), Mistral Small 3.2 24B Instruct 2506, GPT-OSS 20B en MXFP4 (OpenAI), y dos checkpoints de 1,5B obtenidos por el propio autor mediante interpolación lineal 50/50 entre DeepSeek-R1-Distill-Qwen-1.5B y Qwen2.5-Math-1.5B-Instruct (en BF16 y Q8).

No se proporcionan datos de entrenamiento, número de tokens, composición de datasets, RLHF, DPO ni innovaciones de modelado. La única innovación técnica descrita es de empaquetado: un lector ejecutable en Windows x64 (`DudZ-KZ22-Reader.exe`) con verificación de SHA-256 contra una lista cerrada de digests conocidos, restauración reversible verificada contra el hash original y negativa a sobrescribir archivos existentes. El ZIP opcional incluye una firma separada (detached signature) sobre el inventario usando un certificado autofirmado del proyecto, que solo garantiza integridad y no es verificación de publisher de Windows. El loader reconstruye los tensores al arrancar la inferencia, y el runtime original (Kestrel 2.3) solo acepta sus propios archivos de release.

## Capacidades

- Restauración sin pérdida de pesos GGUF: cada archivo KZ22 se descomprime a un GGUF que coincide bit a bit con el hash SHA-256 del original (verificado en los 9 archivos).
- Verificación de integridad sin escribir salida: el lector dispone de un modo `--check` para validar el archivo antes de restaurar.
- Funcionamiento offline en Windows x64: el restaurador es un ejecutable autocontenido; no requiere GPU, Python ni internet durante la restauración.
- Protección frente a sobrescrituras: el lector se niega a escribir sobre archivos existentes (probado explícitamente).
- Detección de entrada corrupta: los tests incluyeron entradas dañadas y validación contra digests soportados.
- Firma separada del inventario del ZIP mediante certificado autofirmado del proyecto.
- Capacidades de generación de texto y razonamiento: heredadas del modelo base que se restaure, no del contenedor KZ22. No hay tool calling, visión, audio ni modo thinking documentados en la ficha.

## Casos de uso

- Distribución reproducible de pesos GGUF verificables: publicar un único archivo KZ22 acompañado de su SHA-256 y un lector, de modo que un equipo de investigación pueda comprobar la integridad del GGUF antes de ejecutarlo. Aplica porque el estudio demuestra 9/9 reconstrucciones con hash coincidente.
- Almacenamiento en frío de modelos locales: reducir entre un 4,5 % y un 33,9 % el espacio en disco de checkpoints GGUF guardados para uso ocasional. Especialmente útil en BF16 (Granite 2B: 5,069 GB a 3,371 GB; Qwen3 4B: 8,051 GB a 5,401 GB; blend 1.5B: 3,560 GB a 2,353 GB), donde el ahorro supera el 30 %.
- Auditoría de procedencia de modelos: usar el lector en un equipo aislado (sin GPU ni internet) para verificar que un archivo GGUF coincide con el original publicado, útil en pipelines de cumplimiento de procedencia.
- Reproducción de experimentos de merge: los dos checkpoints 1.5B son merges 50/50 de DeepSeek-R1-Distill-Qwen-1.5B y Qwen2.5-Math-1.5B; los archivos KZ22 permiten archivar y comparar ambas precisiones (BF16 y Q8) manteniendo la trazabilidad.
- Empaquetado de modelos para entornos con espacio limitado: entregar un único archivo `.kz` y un lector a un analista que reconstruye el GGUF en su máquina Windows y lo carga en su cliente habitual (llama.cpp u otro compatible con la arquitectura y cuantización del GGUF restaurado).
- Sujeto experimental para investigación de compresión de tensores: sirve como banco de pruebas de hasta 24B (Mistral Small 3.2 Q4, 13,633 GB tras comprimir desde 14,334 GB) y 20B (GPT-OSS MXFP4, 11,408 GB desde 12,110 GB) para medir el impacto de la descompresión en el arranque (readiness 0,559 s a 1,164 s en Granite Q4).
- NO se recomienda como caso de uso la generación de respuestas de calidad: los dos merges 1.5B obtuvieron 0/32 en la rúbrica estricta de respuestas finales, y los modelos cuantizados en Q4 mostraron fallos de generación incompleta en uno de los pares DeepSeek 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de almacenamiento e inferencia del estudio original:

| Métrica | Valor |
|---|---|
| Reconstrucción con hash coincidente | 9/9 archivos KZ22 |
| Ahorro máximo en disco | 33,91 % (blend 1.5B BF16: 3,560 GB a 2,353 GB) |
| Ahorro mínimo en disco | 4,51 % (Qwen3 4B Q4: 2,497 GB a 2,385 GB) |
| Tiempo de readiness (Granite Q4) | 0,559 s (original) a 1,164 s (restaurado) |
| Throughput (prueba de 513 tokens, RTX 5090) | 459,96 tokens/s (original) frente a 461,23 tokens/s (restaurado) |
| Reproducción de respuestas (Granite, dos variantes) | 32/32 respuestas y motivos de parada |
| Reproducción de respuestas (siete ensayos posteriores) | 32/32 tras reintentos por generaciones incompletas |
| Par DeepSeek 8B | Una de las parejas quedó incompleta en ambos lados |
| Rúbrica estricta de respuesta final (blend 1.5B, ambas variantes) | 0/32 |

No hay datos de MMLU, HumanEval, GSM8K ni similares. No se inventan números.

## Requisitos de hardware

- VRAM de inferencia: no disponible como dato propio. Depende del GGUF restaurado: los Q4 de 2B a 8B caben típicamente en 4-8 GB, GPT-OSS 20B MXFP4 en torno a 12 GB y Mistral 24B Q4 en torno a 14 GB de pesos, pero el estudio no publica cifras de VRAM por modelo.
- GPU recomendadas por el autor: no disponibles. La única GPU citada en el estudio es una RTX 5090, usada para la prueba de throughput de 513 tokens. No se mencionan A100, H100, RTX 4090 ni otras.
- GPU de consumo: el blend 1.5B (BF16 y Q8), Granite 2B y Qwen3 4B son candidatos razonables para GPU de consumo por tamaño, pero no figura confirmación en la información proporcionada.
- Opciones de despliegue: el runtime original es Kestrel 2.3 (la model card indica que solo acepta sus propios archivos de release). El restaurador es un ejecutable Windows x64 independiente; el GGUF restaurado se abre en cualquier cliente que soporte su arquitectura y cuantización. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: readiness 0,559 s a 1,164 s y 459,96 a 461,23 tokens/s en RTX 5090 para Granite Q4. El autor advierte que los archivos más pequeños no redujeron de forma consistente ni el tiempo de inferencia ni la VRAM.
- Interpretación: el contenedor KZ22 ahorra disco, no VRAM ni compute. El coste se paga en el arranque al reconstruir los tensores.

## Comparativa con modelos similares

No es comparable a un modelo de generación de texto estándar, sino a un formato de archivo comprimido de GGUF. Comparativas disponibles con lo que el propio estudio cita:

| Aspecto | KZ22 (este repo) | GGUF sin compresión | Otros contenedores tipo archivo |
|---|---|---|---|
| Ahorro de disco | 4,5 % a 33,9 % según archivo | 0 % | No disponible |
| Reversibilidad | Verificada por SHA-256 en 9/9 archivos | N/A | No disponible |
| Requisito en inferencia | Descompresión al cargar; readiness empeora ~2x en Granite Q4 | Carga directa | No disponible |
| Impacto en VRAM | No reducido según el autor | N/A | No disponible |
| Portabilidad | Lector nativo Windows x64; GGUF resultante usable en clientes GGUF | Multiplataforma | No disponible |
| Licencia | `dudz-research-component-terms` + Apache 2.0 / MIT de componentes | Según el modelo | No disponible |

Respecto a modelos concretos, el único dato comparativo entre los propios checkpoints es el tamaño en disco y los ahorros porcentuales recogidos en la tabla de specs. No hay comparativa de calidad frente a los modelos base originales sin merge, salvo el 0/32 del blend 1.5B en la rúbrica estricta.

## Limitaciones y advertencias

- No es un modelo utilizable directamente: es un conjunto de archivos contenedores experimentales. La inferencia está deshabilitada en la model card (`inference: false`) y el runtime original (Kestrel 2.3) solo acepta sus propios archivos.
- La licencia `dudz-research-component-terms` es un documento propio del autor, no una licencia estándar OSI; para uso comercial hay que revisar los términos y respetar las obligaciones Apache 2.0 de los componentes Qwen, Granite y Mistral, los avisos MIT de DeepSeek y la política de uso de GPT-OSS.
- El formato KZ22 es propietario y el lector solo se distribuye para Windows x64. No se documenta soporte para Linux o macOS.
- La firma del ZIP usa un certificado autofirmado: garantiza integridad pero no identidad del publisher. No sustituye a la verificación de publisher de Windows.
- El ahorro de disco no se traduce en ahorro de VRAM ni en mayor throughput: en la prueba con Granite Q4 el readiness pasó de 0,559 s a 1,164 s y la velocidad fue ligeramente inferior.
- Riesgo de calidad en los merges: los dos checkpoints 1.5B (DeepSeek x Qwen, BF16 y Q8) obtuvieron 0/32 en la rúbrica estricta de respuesta final pese a reproducir exactamente las salidas del origen.
- En uno de los pares DeepSeek 8B persistieron generaciones incompletas en ambos lados, lo que indica inestabilidad en la generación con ese GGUF.
- Los tests de salida se hicieron con una GPU Windows local y un lector modificado; el autor limita expresamente la validez de las cifras a ese setup.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinación específicos; todo ello queda delegado al modelo base que se restaure.
- El repositorio pesa 46,6 GB y las descargas y likes figuran a 0, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jamescaden/DudZ-KZ22-Multi-Model-Experimental
- Términos de componentes: https://huggingface.co/jamescaden/DudZ-KZ22-Multi-Model-Experimental/blob/main/Reader-terms.md
- Granite 3.3 2B Instruct (base): https://huggingface.co/ibm-granite/granite-3.3-2b-instruct/tree/707f574c62054322f6b5b04b6d075f0a8f05e0f0
- Granite 3.3 2B Instruct GGUF: https://huggingface.co/ibm-granite/granite-3.3-2b-instruct-GGUF/tree/7cdf86ccd1f1bb3491c9b7017b033f2e51367397
- Qwen3 4B: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Qwen3 4B GGUF (bartowski): https://huggingface.co/bartowski/Qwen_Qwen3-4B-GGUF/tree/cb76885dc66d50759b207c5a48c4e78dfa00c638
- DeepSeek-R1-0528-Qwen3-8B: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B/tree/6e8885a6ff5c1dc5201574c8fd700323f23c25fa
- DeepSeek-R1-0528-Qwen3-8B GGUF (LM Studio): https://huggingface.co/lmstudio-community/DeepSeek-R1-0528-Qwen3-8B-GGUF/tree/335076f2c9044728bd2d906527150757e03ba35e
- Mistral Small 3.2 24B Instruct 2506 GGUF (LM Studio): https://huggingface.co/lmstudio-community/Mistral-Small-3.2-24B-Instruct-2506-GGUF (enlace truncado en la model card)
- Qwen2.5-Math-1.5B-Instruct (base declarado en tags): https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base declarado en tags): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
