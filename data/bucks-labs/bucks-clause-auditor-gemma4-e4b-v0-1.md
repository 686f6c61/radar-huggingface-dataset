# bucks-labs/bucks-clause-auditor-gemma4-e4b-v0.1

## Resumen

Bucks-ClauseAuditor-Gemma4-E4B-v0.1 es un modelo multimodal de auditoría documental desarrollado por Bucks Labs LLC, ajustado mediante LoRA de 16 bits sobre el modelo base `unsloth/gemma-4-E4B-it`. Su propósito es verificar documentos de cumplimiento normativo en entornos aislados (air-gapped): desde notificaciones legales certificadas con códigos QR y zonas de lectura USPS hasta expedientes de contratación pública (GovCon), legales y médicos con datos personales sin redactar.

El modelo resuelve un problema concreto de los flujos documentales regulados: la necesidad de extraer plazos, detectar defectos de formato y señalar información sensible sin enviar documentos a APIs externas. Se entrenó en una NVIDIA DGX Spark (GB10) con LoRA `r=16, alpha=32`, `max_soft_tokens=560`, modo JSON estricto y sin modo de razonamiento activado (etiquetas think desactivadas).

Su relevancia actual radica en que combina salida JSON estricta validada contra esquema, localización de defectos mediante bounding boxes y despliegue local en `llama.cpp` o Apple Silicon, con licencia Apache-2.0 y origen estadounidense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en Gemma 4 E4B (`Gemma4ForConditionalGeneration`) |
| Parametros totales | no disponible (el recuento de parámetros de la etiqueta está sin verificar; tamaño del repo: 22,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue con `llama-server` (`-c 8192`); no se especifica el máximo nativo |
| Tipos de cuantizacion | Q4_K_M (GGUF), BF16 (`merged_16bit` SafeTensors), LoRA de 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`merged_16bit`, LoRA), GGUF (`Q4_K_M.gguf` + `BF16-mmproj.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E4B-it`, un modelo multimodal de la familia Gemma 4 que procesa imagen y texto y genera texto. El ajuste se realizó con LoRA de 16 bits (`r=16, alpha=32`) en precisión `bf16` sobre una NVIDIA DGX Spark (GB10), con `max_soft_tokens=560` para el procesador de imagen y `resize="max"`. El entrenamiento se hizo en modo JSON estricto y con el modo de razonamiento desactivado (`enable_thinking=False`), de modo que el modelo emite directamente el objeto JSON de auditoría sin etiquetas think.

La innovación destacable no es arquitectónica sino de salida estructurada: el modelo se ajusta para producir JSON crudo válido contra `clause_audit_report.schema.json` en el 100 % de los casos evaluados, incluyendo coordenadas de bounding boxes para localizar cada defecto en la imagen del documento. No se especifican el número de tokens de entrenamiento ni la composición del dataset; la evaluación se realizó sobre 60 documentos sintéticos disjuntos (`data/eval.jsonl`).

## Capacidades

- Generación de texto e interpretación de imágenes de documentos (pipeline `image-text-to-text`).
- Salida JSON estricta validada contra esquema (`clause_audit_report.schema.json`), con tasa de validez del 100 % en el conjunto de evaluación.
- Auditoría de notificaciones legales certificadas (`ClauseMail`): verificación de zonas de lectura de dirección USPS y códigos QR/barras, detección de tokens `{PLACEHOLDER}` sin sustituir y de fechas de curación/emisión contradictorias.
- Extracción estructurada de plazos de cumplimiento (deadline extraction).
- Detección de PII en texto plano sin redactar: SSN, fecha de nacimiento, identificadores de cuenta y MRN.
- Detección de firmas de ejecución ausentes y artefactos de escaneo ilegibles.
- Localización de defectos con bounding boxes (IoU medio de 1,000 en el conjunto de evaluación).
- Clasificación del tipo de documento y veredicto pass/fail/warning.
- Modo de razonamiento desactivado por diseño (sin etiquetas think) para minimizar latencia y forzar salida directa.
- Capacidades multilingües: no disponible.

## Casos de uso

- Auditoría de notificaciones legales certificadas: el modelo analiza la imagen del documento, comprueba las zonas de lectura USPS y los códigos QR/barras, y devuelve un JSON con el veredicto y las coordenadas del defecto, lo que permite automatizar la revisión previa al envío en despachos y departamentos legales.
- Redacción de PII en expedientes médicos y legales: en un flujo de admisión, el modelo escanea el documento y señala con bounding boxes los SSN, fechas de nacimiento y MRN sin redactar, de modo que un revisor humano o un pipeline posterior aplique la redacción antes de archivar.
- Cumplimiento en contratación pública (GovCon) en entornos aislados: al ejecutarse en local con `llama.cpp` o `transformers`, permite auditar propuestas y contratos sin egress a APIs externas, requisito habitual en organismos con requisitos de soberanía de datos.
- Verificación de contratos antes de firma: el modelo detecta firmas de ejecución ausentes, tokens de plantilla `{PLACEHOLDER}` sin sustituir y fechas contradictorias, integrándose en un pipeline de control de calidad documental que bloquea el envío hasta corregir los defectos.
- Extracción de plazos para sistemas de gestión de casos: la salida JSON con plazos estructurados alimenta directamente un calendario o sistema de ticketing legal, eliminando la transcripción manual de fechas de curación y vencimiento.
- Control de calidad de digitalizaciones: el modelo marca artefactos de escaneo ilegibles y documentos mal alineados, útil en procesos de digitalización masiva de archivos legales o administrativos donde se necesita un triaje automático antes de la revisión humana.
- Despliegue en portátiles Apple Silicon: la versión `Q4_K_M.gguf` con `BF16-mmproj.gguf` permite auditorías documentales en equipos de campo o en oficinas sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Evaluación sobre 60 documentos sintéticos disjuntos (`data/eval.jsonl`), comparando el modelo ajustado con el base `gemma-4-E4B-it` en `bf16`, `max_soft_tokens=560` y `enable_thinking=False`:

| Metrica | Base `gemma-4-E4B-it` | `Bucks-ClauseAuditor-v0.1` | Delta |
|---|---|---|---|
| Tasa de parseo JSON crudo estricto | 0,0 % | 100,0 % | +100,0 pp |
| Validez de esquema estricta (`clause_audit_report.schema.json`) | 0,0 % | 100,0 % | +100,0 pp |
| Exactitud del tipo de documento | 0,0 % | 100,0 % | +100,0 pp |
| Coincidencia exacta de estado (`pass`/`fail`/`warning`) | 0,0 % | 95,0 % | +95,0 pp |
| Precisión pass/fail | 0,0 % | 100,0 % | +100,0 pp |
| Recall pass/fail | 0,0 % | 100,0 % | +100,0 pp |
| F1 pass/fail | 0,0 % | 100,0 % | +100,0 pp |
| Micro-F1 de categoría de defecto | 0,0 % | 100,0 % | +100,0 pp |
| F1 exacto de extracción de plazos | 0,0 % | 100,0 % | +100,0 pp |
| IoU medio de bounding boxes (categorías emparejadas) | 0,000 | 1,000 | +1,000 |
| Tasa de bounding boxes con `IoU >= 0,50` | 0,0 % | 100,0 % | +100,0 pp |
| Latencia media (s/documento) | 13,55 s | 11,06 s | -2,49 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 22,5 GB e incluye LoRA, `merged_16bit` SafeTensors, `Q4_K_M.gguf` y `BF16-mmproj.gguf`; la cuantización Q4_K_M reduce sustancialmente el requisito frente a `bf16`.
- GPU recomendadas: no se especifican. El ajuste se realizó en una NVIDIA DGX Spark (GB10); el despliegue con `llama-server` usa `-ngl 99` (todas las capas en GPU).
- Cabe en GPU de consumo: la variante `Q4_K_M.gguf` está pensada para `llama.cpp` y portátiles Apple Silicon, según la model card.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--mmproj` y `--jinja`) y `transformers` (`Gemma4ForConditionalGeneration` con `torch_dtype=torch.bfloat16` y `device_map="auto"`).
- Latencia: 11,06 s por documento de media en el conjunto de evaluación (frente a 13,55 s del base). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en auditoría documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bucks-ClauseAuditor-Gemma4-E4B-v0.1 | no disponible (base E4B) | 8192 en ejemplo de despliegue | 100 % JSON estricto, F1 pass/fail 100 % en 60 documentos | Apache-2.0 | Hugging Face, safetensors y GGUF |
| `unsloth/gemma-4-E4B-it` (base) | no disponible (E4B) | no disponible | 0 % JSON estricto en el mismo conjunto | Apache-2.0 (según el ajuste) | Hugging Face |
| Gemma 4 E4B estándar | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

La comparativa se limita al modelo base documentado en la model card; no se dispone de datos de otros auditores documentales comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks se obtuvieron sobre 60 documentos sintéticos; el rendimiento en documentos reales, con escaneos de calidad variable, no está documentado.
- La coincidencia exacta de estado (`pass`/`fail`/`warning`) es del 95,0 %, inferior al resto de métricas: existe un 5 % de casos con veredicto discrepante.
- El modelo está ajustado para un esquema JSON concreto (`clause_audit_report.schema.json`); usarlo fuera de ese esquema o de los tipos documentales previstos puede degradar la salida.
- El modo de razonamiento está desactivado por diseño; no es adecuado para tareas que requieran cadena de pensamiento explícita.
- No se especifican idiomas soportados; la auditoría está orientada a normativa estadounidense (USPS, GovCon), por lo que su aplicabilidad a marcos regulatorios de otros países no está validada.
- Riesgo de alucinación en la extracción de plazos y en la detección de PII no cuantificado fuera del conjunto sintético; en producción conviene mantener revisión humana en documentos críticos.
- El recuento de parámetros de la etiqueta está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Gemma 4.
- No hay información sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/bucks-labs/bucks-clause-auditor-gemma4-e4b-v0.1
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Sitio del autor: https://buckslabs.com
- Los resultados de búsqueda web devueltos corresponden al equipo de baloncesto Milwaukee Bucks y no son relevantes para este modelo.
