# carbonidavide/swisspii-baseline-v0.3

## Resumen

SwissPII Baseline v0.3 es un modelo de reconocimiento de entidades nombradas (NER) especializado en detección de información personal identificable (PII) en contextos suizos, desarrollado por carbonidavide. Se trata de un fine-tuning de `FacebookAI/xlm-roberta-base` para clasificación de tokens, con 277 millones de parámetros y soporte para francés, alemán, italiano e inglés.

El modelo cubre 13 categorías de entidades relevantes para el contexto administrativo suizo: PERSON, CITY, EMAIL, AHV_AVS (número de seguro social suizo), ADDRESS, STREET, POSTAL_CODE, CANTON, PHONE, UID, IBAN, ORGANIZATION y DATE. Su relevancia radica en abordar la detección multilingüe de PII en un país con cuatro idiomas oficiales, aunque el propio autor lo etiqueta explícitamente como prototipo de investigación no listo para producción.

El modelo se entrenó sobre un dataset sintético generado por `SyntheticDatasetBuilder.build()` (denominado `build_v6` en los metadatos), con splits de 2.344/784/784 muestras. La evaluación sobre el split sintético muestra F1 de 1.0000 en todos los idiomas, pero el autor advierte que los splits comparten plantillas, por lo que este resultado no demuestra generalización a documentos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 277.473.819 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Frances, aleman, italiano, ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | FacebookAI/xlm-roberta-base |
| Tamano del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa base (277M parámetros), ajustado para clasificación de tokens con etiquetado BIO. La revisión base utilizada fue `e73636d4f797dec63c3081bb6ed5c7b0bb3f2089`. El entrenamiento se realizó durante una época con semilla 42, batch size 4, optimizador AdamW y learning rate 2e-5, alcanzando una pérdida de entrenamiento de 0.2693 y de validación de 0.0051. El entorno registrado fue PyTorch 2.16.0+cpu y Transformers 4.57.6.

Los datos de entrenamiento provienen de un generador sintético (`SyntheticDatasetBuilder.build()`, versión `build_v6`). Los splits son disjuntos por identidad y sus textos exactos no se solapan, pero comparten plantillas y otros valores, lo que limita la validez de la evaluación como medida de generalización. El tokenizador mantiene el comportamiento original `fix_mistral_regex=False`; cambiarlo altera los offsets de tokens y requiere una evaluación de compatibilidad separada. Los metadatos completos (revisión upstream, versiones de dependencias, tamaños de split, configuración y pérdidas) se registran en `training_metadata.json` junto al checkpoint.

## Capacidades

- Detección de entidades nombradas en cuatro idiomas (francés, alemán, italiano, inglés) mediante clasificación de tokens con etiquetado BIO.
- Reconocimiento de 13 categorías de PII: PERSON, CITY, EMAIL, AHV_AVS, ADDRESS, STREET, POSTAL_CODE, CANTON, PHONE, UID, IBAN, ORGANIZATION y DATE.
- Especialización en entidades del contexto administrativo suizo (números AHV/AVS, UID, cantones, códigos postales).
- Capacidad multilingüe nativa gracias al backbone XLM-RoBERTa.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un modelo discriminativo de clasificación de tokens, no generativo.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Anonimización previa de documentos administrativos: el modelo puede etiquetar entidades PII en textos en francés, alemán, italiano o inglés antes de un proceso de redacción, aprovechando su conocimiento de formatos suizos como AHV/AVS, UID e IBAN.
- Cumplimiento normativo en flujos de tratamiento documental: integrado en pipelines de preprocesado para señalar posibles datos personales en documentos antes de almacenarlos o compartirlos, siempre como capa de apoyo y no como único mecanismo.
- Enmascarado de PII en conjuntos de datos de entrenamiento: aplicación en la fase de curación de datasets para reducir la exposición de datos personales antes de publicar o compartir corpus.
- Detección de entidades en correos y formularios multilingües: útil en entornos suizos donde un mismo documento puede mezclar idiomas oficiales, gracias al backbone XLM-RoBERTa compartido entre los cuatro idiomas.
- Prototipado de sistemas de redacción en el sector público: base para experimentos de investigación sobre detección de PII en textos administrativos suizos, con la advertencia de que no está listo para producción.
- Investigación comparativa en NER multilingüe: referencia para estudiar el comportamiento de modelos fine-tuned sobre datos sintéticos frente a datos reales, dado que el autor documenta exhaustivamente las limitaciones de su metodología.
- Extracción estructurada de entidades para indexación: etiquetado de campos como DATE, ORGANIZATION o CITY para construir índices o metadatos sobre corpus documentales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test sintético: F1 exact-span de 1.0000 en cada idioma, sin secuencias BIO inválidas. El autor advierte explícitamente de que este resultado no constituye evidencia de precisión en el mundo real porque los splits comparten plantillas.

Resultados en el reto diagnóstico de 12 ejemplos (3 por idioma; en cada idioma un ejemplo tenía secuencia BIO inválida y fue excluido de las métricas de span):

| Idioma | Evaluados / total | Precision | Recall | F1 | BIO invalido |
|---|---:|---:|---:|---:|---:|
| Frances | 2 / 3 | 0.6667 | 1.0000 | 0.8000 | 1 |
| Aleman | 2 / 3 | 0.6667 | 1.0000 | 0.8000 | 1 |
| Italiano | 2 / 3 | 0.6667 | 1.0000 | 0.8000 | 1 |
| Ingles | 2 / 3 | 0.2500 | 0.5000 | 0.3333 | 1 |

Estas puntuaciones condicionales omiten un tercio de los ejemplos de cada idioma y no deben interpretarse como rendimiento global. El conjunto diagnóstico en inglés es demasiado pequeño para establecer una detección fiable en ese idioma.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos (277M parámetros), más overhead de activaciones; en fp16/bf16 alrededor de 0,55 GB.
- Cabe en cualquier GPU de consumo con al menos 2-4 GB de VRAM (por ejemplo, GTX 1660, RTX 3060, RTX 4090) para inferencia en precisión reducida.
- GPU de centro de datos (A100, H100) no son necesarias para inferencia; son útiles para entrenamiento o fine-tuning adicional.
- Opciones de despliegue: `transformers` (pipeline `token-classification`) de forma nativa; también es compatible con endpoints de Hugging Face (`endpoints_compatible`). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SwissPII Baseline v0.3 | 277M | No disponible | fr, de, it, en | MIT | Fine-tuning de XLM-R base sobre datos sintéticos; experimental |
| FacebookAI/xlm-roberta-base | 277M | No disponible | 100 idiomas | MIT | Modelo base sin fine-tuning para PII |
| Modelos NER multilingües tipo XLM-R fine-tuned en CoNLL/WikiNER | ~277M | No disponible | Multilingüe | Variable | Entidades genéricas (PER, LOC, ORG), no específicas de PII suiza |

No se dispone de datos comparativos de benchmarks frente a alternativas específicas de detección de PII suiza en la información proporcionada.

## Limitaciones y advertencias

- El autor lo declara explícitamente como prototipo de investigación no listo para producción ("Research prototype. Not production-ready").
- Los datos de entrenamiento son sintéticos y repetitivos; la evaluación no demuestra precisión en documentos reales suizos ni en inglés.
- Posibles falsos positivos, falsos negativos, secuencias BIO inválidas y spans incompletos.
- La validación de formato y checksum no establece titularidad ni asignación real de los identificadores.
- Los splits de entrenamiento, validación y test comparten plantillas, por lo que el F1 de 1.0000 en test sintético no es evidencia de generalización.
- Los identificadores sintéticos pueden coincidir con identificadores reales asignados y deben manejarse con cuidado.
- El conjunto diagnóstico en inglés es demasiado pequeño para establecer detección fiable en ese idioma.
- No debe usarse como único mecanismo para anonimización, cumplimiento regulatorio, control de acceso ni protección de información personal sensible.
- Restricciones de licencia: MIT, pero debe conservarse la atribución y los términos upstream de XLM-RoBERTa.
- El tokenizador depende de `fix_mistral_regex=False`; cambiarlo altera los offsets de tokens y requiere evaluación de compatibilidad separada.
- La API HTTP experimental incluida en el repositorio de código usa detección por regex por defecto y no carga este modelo neural salvo configuración explícita; no redacta ni anonimiza PDFs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carbonidavide/swisspii-baseline-v0.3
- Repositorio de codigo fuente SwissPII: https://github.com/CarboniDavide/SwissPII
- Guia de la API de documentos: https://github.com/CarboniDavide/SwissPII/blob/main/docs/document_api.md
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
