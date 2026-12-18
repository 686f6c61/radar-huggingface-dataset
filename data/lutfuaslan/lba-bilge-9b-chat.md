# lutfuaslan/LBA-Bilge-9B-Chat

## Resumen
LBA-Bilge-9B-Chat es un modelo de chat en turco derivado mediante fine-tuning de Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Lo publica el usuario lutfuaslan como un trabajo independiente, sin revisión ni respaldo oficial de TÜBİTAK BİLGEM. Resuelve la ausencia de una versión conversacional oficial de Bilge-9B, ofreciendo pesos BF16 para Transformers y cinco cuantizaciones GGUF para llama.cpp.

El modelo cuenta con 9.031.693.312 parámetros y está orientado exclusivamente al idioma turco (`tr`). La versión actual documentada es v2, con una v3 en fase de medición. Se distribuye bajo la licencia `bilge-community-1.0`, que el autor referencia como "other" en los metadatos del Hub.

Su relevancia actual radica en ser una alternativa conversacional en turco con instrucciones de despliegue sencillas (llama-server compatible con la API de OpenAI), métricas de cuantización publicadas y verificaciones específicas del turco, como el uso correcto del apóstrofo en sufijos de nombres propios (99,4% en Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3` en el Hub; arquitectura base no detallada en la model card) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q4_K_S, IQ4_XS (GGUF). No hay F16 (conversión con pérdida, KLD 0,097) |
| Idiomas soportados | turco (`tr`) |
| Licencia | bilge-community-1.0 (`license: other`) |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base más allá de la etiqueta `qwen3` presente en los metadatos del Hub. El modelo es un fine-tuning de `BILGEM-AI/Bilge-9B-base` con relación `finetune`, entrenado para comportamiento conversacional con plantilla ChatML almacenada en el propio modelo.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Sí se documenta que la v1 respondía "I am DeepSeek" a preguntas de identidad, mientras que la v2 corrige este comportamiento y proporciona su propio nombre y origen. La v3 está en medición con nuevos datos orientados a mejorar la respuesta sobre documentos y las pruebas de conocimiento general.

## Capacidades
- Generación de texto conversacional en turco con plantilla ChatML.
- Finalización fiable de respuestas: 30 de 30 prompts completados en v2 (frente a 7 de 30 del modelo base).
- Respuestas concisas: longitud media de 343 caracteres en v2 (frente a 3.249 del base).
- Identidad propia: 9 de 10 respuestas correctas sobre su nombre en v2.
- Manejo correcto de apóstrofos en sufijos turcos: 100% en la prueba de 200 prompts (v2) y 99,4% en Q8_0.
- Razonamiento matemático básico: GSM8K-TR con 61,3% en 5-shot.
- Capacidad de rechazar preguntas sin respuesta en documentos: 68,0% en v2 (frente a 15,0% del base).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Asistente conversacional en turco: el modelo mantiene respuestas cortas y completas (343 caracteres de media, 30/30 finalizadas), adecuado para interfaces de chat con usuarios turcófonos.
- Atención al cliente automatizada en turco: su capacidad de identidad propia y respuestas concisas permite integrarlo como primer nivel de soporte sin confundirse con otros asistentes.
- Generación de contenido con corrección ortográfica turca: el 99,4% de acierto en apóstrofos de sufijos lo hace útil para redacción de textos que requieren nombres propios con sufijos (por ejemplo, *Ankara'da*, *Zeynep'in*).
- Resolución de problemas matemáticos elementales en turco: con 61,3% en GSM8K-TR en 5-shot, puede emplearse en herramientas educativas de apoyo, ajustando explícitamente la penalización de repetición.
- Despliegue local en equipos con GPU de consumo: la cuantización Q4_K_M (5,53 GB, 90 tok/s) permite ejecutarlo en GPU de 8 GB mediante llama.cpp.
- Filtrado de preguntas no respondibles sobre documentación: con un 68,0% de rechazo cuando la respuesta no está en el documento, puede usarse como capa de verificación previa en pipelines de QA documental.
- Integración vía API compatible con OpenAI: el servidor `llama-server` expone `/v1/chat/completions`, lo que facilita sustituir otros backends en aplicaciones existentes.

## Benchmarks y rendimiento

Resultados publicados por el autor con GGUF Q8_0, mismo harness de llama.cpp y misma máquina. Las pruebas de opción múltiple se puntúan sobre texto bruto; GSM8K-TR es 5-shot.

| Test | Bilge-9B-base | LBA v2 | LBA v3 |
|---|---:|---:|---:|
| ARC-TR (1.172) | 46,1 | 48,0 | en progreso |
| HellaSwag-TR (1.554) | 73,0 | 64,3 | en progreso |
| PIQA-TR (1.838) | 74,3 | 73,4 | en progreso |
| TurkishMMLU (900) | 40,9 | 39,0 | en progreso |
| ARC-TR, formato BİLGEM | 73,0 | 73,0 | en progreso |
| TurkishMMLU, formato letra | 38,2 | 35,9 | en progreso |
| GSM8K-TR (1.319) | 59,7% | 61,3% | en progreso |
| Documentos: encuentra la respuesta | 48,0% | 33,5% | en progreso |
| Documentos: cita el pasaje | 39,2% | 1,5% | en progreso |
| Documentos: rechaza si falta la respuesta | 15,0% | 68,0% | en progreso |

Comportamiento de chat (30 prompts escritos a mano, preguntas de identidad y 200 prompts con apóstrofo; Transformers, 4 bits, una semilla):

| Métrica | Bilge-9B-base | LBA v1 | LBA v2 |
|---|---:|---:|---:|
| Finaliza la respuesta | 7 de 30 | 30 de 30 | 30 de 30 |
| Longitud media de respuesta | 3.249 caracteres | 488 | 343 |
| Da su propio nombre | 0 de 5 | 0 de 5 | 9 de 10 |
| Apóstrofo de sufijo correcto | 97,5% | 98,3% | 100% |

Pérdida por cuantización (KLD frente a BF16) y velocidad:

| Archivo | Tamaño (GB) | KLD vs BF16 | Velocidad (tok/s) |
|---|---:|---:|---:|
| BF16 | 18,07 | 0 | no disponible |
| Q8_0 | 9,60 | 0,0015 | 58 |
| Q4_K_M | 5,53 | 0,0156 | 90 |
| Q4_K_S | 5,27 | 0,0172 | 93 |
| IQ4_XS | 5,00 | 0,0184 | 102 |

Nota del autor: ninguna de las cuatro cuantizaciones pierde de forma medible en los benchmarks. La conversión F16 es con pérdida (KLD 0,097) y no se publica.

## Requisitos de hardware
- VRAM estimada: 18,07 GB para BF16; 9,60 GB para Q8_0; 5,53 GB para Q4_K_M; 5,27 GB para Q4_K_S; 5,00 GB para IQ4_XS.
- GPU recomendadas: 24 GB o más para BF16; 12-16 GB para Q8_0; 8 GB para Q4_K_M o Q4_K_S; 6 GB para IQ4_XS.
- Cabe en GPU de consumo: probado en un portátil con RTX 4090 de 16 GB; también cabe en GPU de 8 GB con Q4_K_M y de 6 GB con IQ4_XS.
- Opciones de despliegue: llama.cpp (build b13267 o superior) mediante `llama-server`, Transformers 5, y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). El repositorio del autor incluye scripts para Windows y Linux en la carpeta `run/`.
- Throughput estimado: 58 tok/s con Q8_0, 90 tok/s con Q4_K_M, 93 tok/s con Q4_K_S y 102 tok/s con IQ4_XS (según la tabla del autor).
- Ejemplo de arranque: `llama-server -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99 -c 8192`, con interfaz web en `http://localhost:8080` y endpoint `/v1/chat/completions`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LBA-Bilge-9B-Chat v2 | 9,03B | no disponible | bilge-community-1.0 | Fine-tuning conversacional en turco; ARC-TR 48,0; GSM8K-TR 61,3% |
| Bilge-9B-base | 9B (aprox.) | no disponible | bilge-community-1.0 | Modelo base sin entrenamiento de chat; mejor en HellaSwag-TR (73,0), TurkishMMLU (40,9) y PIQA-TR (74,3) |
| LBA-Bilge-9B-Chat v1 | 9B (aprox.) | no disponible | bilge-community-1.0 | Primera versión de chat, no publicada como GGUF; respuestas más largas (488 caracteres) y problemas de identidad |

No se dispone en la información proporcionada de comparativas con otros modelos turcos de tamaño similar.

## Limitaciones y advertencias
- Respuesta sobre documentos débil: encuentra la respuesta en un 33,5% de los casos (frente a 48,0% del base) y cita el pasaje solo en un 1,5% (frente a 39,2%). Es un área reconocida como pendiente por el autor.
- Regresión en pruebas de conocimiento general: HellaSwag-TR (64,3 frente a 73,0), TurkishMMLU (39,0 frente a 40,9) y PIQA-TR (73,4 frente a 74,3) son inferiores al modelo base.
- Riesgo de alucinación en preguntas sobre documentos: aunque rechaza el 68,0% de preguntas no respondibles, aún responde incorrectamente en el 32% restante.
- Solo turco: no se documenta soporte multilingüe; el uso en otros idiomas no está validado.
- Penalización de repetición: el GGUF base almacena un valor por defecto de 1,1 que penaliza los números repetidos en soluciones matemáticas; debe ajustarse explícitamente (el autor midió GSM8K-TR con penalización 1,0).
- Licencia `bilge-community-1.0`: conviene revisar sus términos antes de uso comercial; el Hub la marca como `license: other`.
- No es un modelo oficial de TÜBİTAK BİLGEM: el autor declara que BİLGEM no lo desarrolló, revisó, probó ni respaldó.
- No hay archivo F16: la conversión F16 es con pérdida (KLD 0,097, peor que una cuantización de 3 bits); BF16 es la referencia.
- Versión v3 en progreso: las métricas pueden cambiar y las tablas se actualizarán cuando finalice la medición.
- Repositorio de 61,5 GB: el tamaño total incluye todas las cuantizaciones y pesos BF16; conviene descargar solo el archivo necesario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat
- Repositorio GitHub (código, informe y ejemplos): https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat
- Changelog: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/CHANGELOG.md
- Documentación de uso: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/docs/usage.md
- Scripts de ejecución: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/tree/main/run
- Resultados de cuantización: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/results/quantization.csv
- Verificaciones del turco: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/results/turkish-checks.csv
- Ejemplos de respuestas: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/examples/answers.md
- README en turco: https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat/blob/main/README_tr.md
- Licencia Bilge: https://bilge.gov.tr/license
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
