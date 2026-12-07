# joelhagvall/maskera-sv-ner

## Resumen

maskera-sv-ner es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto libre en sueco. Lo desarrolla joelhagvall como componente del proyecto de código abierto maskera, una herramienta de anonimización que combina reglas deterministas para identificadores estructurados (personnummer, IBAN, teléfono, correo electrónico) con este modelo neuronal para capturar entidades en texto libre como nombres de personas, lugares, organizaciones y direcciones postales.

El modelo parte de KB-BERT (KBLab/bert-base-swedish-cased), un transformer BERT de 12 capas con vocabulario WordPiece sueco de 32k tokens, al que se aplican embeddings factorizados de rango 384 y un proceso de destilación mediante Model Soup de 7 semillas, destilado a su vez de un ensemble de 3 semillas de KB-BERT y 5 semillas de un RoBERTa-large sueco de 355M parámetros y 24 capas. El resultado se distribuye en formato ONNX y está pensado para ejecutarse directamente en el dispositivo mediante Transformers.js, tanto en navegador (WebGPU/WASM) como en Node.js.

Su relevancia actual radica en que ofrece detección de PII en sueco sin enviar datos a un servidor, con un artefacto cuantizado de unos 68 MB, lo que lo hace viable para cumplimiento del RGPD en aplicaciones cliente y para procesamiento de texto sensible en local. La versión publicada es la v25 (2026-12-04), con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT de 12 capas (KB-BERT) con embeddings factorizados de rango 384 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (~68 MB), q8/int8 (~100 MB), fp32 (~392 MB) |
| Idiomas soportados | sueco (sv) |
| Licencia | MIT |
| Formato de pesos | ONNX (transformers.js) |
| Vocabulario | WordPiece sueco de 32k tokens |
| Etiquetas | BIO: O, PER, LOC, ORG, ADR |
| Modelo base | KBLab/bert-base-swedish-cased (CC0) |
| Tamano del repo | 5.4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT de 12 capas inicializado desde KB-BERT, con embeddings factorizados de rango 384 y un vocabulario WordPiece sueco de 32k tokens. Sobre esa base se realiza una clasificación de tokens en esquema BIO con cuatro tipos de entidad: PER (nombre de persona), LOC (lugar), ORG (organización) y ADR (dirección postal). El modelo es robusto tanto a minúsculas como a mayúsculas sostenidas.

El entrenamiento de la v25 combina ajuste fino de la tarea y destilación a partir de un Model Soup de 7 semillas, calentado (warm-started) desde un ensemble de 3 semillas de KB-BERT y 5 semillas de AI-Sweden-Models/roberta-large-1160k (355M parámetros, 24 capas, licencia MIT). El conjunto de datos de ajuste fino y destilación consta de 253.600 filas de entrenamiento generadas y 18.820 filas de validación disjuntas, producidas por el script training/generate_data.mjs. No se detalla en la información disponible la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Detección de PII en texto libre sueco: nombres de persona (PER), lugares (LOC), organizaciones (ORG) y direcciones postales (ADR).
- Clasificación de tokens en formato BIO, con robustez ante minúsculas y mayúsculas sostenidas.
- Ejecución en el dispositivo mediante Transformers.js, en navegador (WebGPU/WASM) o Node.js.
- Integración con reglas deterministas para identificadores estructurados suecos (personnummer, IBAN, teléfono, correo electrónico) a través de la librería maskera.
- Perfil clínico opcional (profile: "clinical") que conserva medidas, dosis de medicamentos y términos asistenciales mientras mantiene las reglas de identificadores.
- Sustitución de entidades por marcadores tipados ([NAMN_1], [PLATS_1], [ORGANISATION_1], [ADRESS_1]) con función de restauración del texto original.
- No soporta tool calling, function calling, agentes ni capacidades multimodales según la información disponible.

## Casos de uso

- Anonimización de textos en el navegador: el modelo se ejecuta vía Transformers.js con WebGPU/WASM, de modo que el texto del usuario nunca abandona el dispositivo; adecuado para formularios web que recogen datos personales en sueco.
- Cumplimiento del RGPD en aplicaciones cliente: al combinar reglas deterministas para personnummer e IBAN con la detección neuronal de nombres y direcciones, se puede redactar texto antes de almacenarlo o enviarlo a un backend.
- Preprocesamiento de historiales clínicos: con el perfil clínico se conservan dosis y medidas mientras se enmascaran nombres, lugares y organizaciones, facilitando la desidentificación previa a análisis secundarios.
- Limpieza de corpus para investigación: procesamiento por lotes de textos suecos (blogs, artículos, redes sociales) para eliminar PII antes de publicar datasets o entrenar otros modelos.
- Redacción de documentos corporativos: integración en pipelines de Node.js para enmascarar nombres de empleados, empresas y direcciones en informes internos antes de compartirlos externamente.
- Moderación y revisión de contenido generado por usuarios: detección en tiempo real de datos personales en comentarios o mensajes antes de su publicación en foros y plataformas suecas.
- Enmascarado en herramientas de soporte al cliente: redacción automática de conversaciones multi-turno que contienen nombres y direcciones antes de archivarlas o analizarlas.

## Benchmarks y rendimiento

Benchmark independiente sueco (23.980 textos, 0 filas del entrenamiento de Maskera), medido el 2026-12-04 sobre el artefacto q4 (~68 MB):

| Categoría | Resultado |
|---|---|
| Nombres | 97,1% (12.208/12.570) |
| Nombres en minúsculas | 93,6% (4.520/4.829) |
| Lugares | 97,6% (5.611/5.749) |
| Direcciones postales y códigos postales | 95,6% (5.240/5.482) |
| Frases sin entidades con falso positivo (SUC + SIC2) | 4,3% (462/10.800; reducción del 65,0% frente al 12,3% de v21) |

Puertas de release sobre conjuntos sintéticos suecos:

| Dataset | Span F1 | Fugas | Notas |
|---|---:|---:|---|
| Curado (149 docs / 205 entidades) | 100,0% | 0/205 | Span exacto, incluye minúsculas y mayúsculas; F1 etiquetado 100,0% |
| Sintético ADR revisado (41 docs / 57 entidades) | 100,0% | 0/57 | Recall y precisión 100,0%; F1 etiquetado 100,0% |
| Estilo LinkedIn (32 docs / 53 entidades) | 99,1% | 0/53 | Span exacto; F1 etiquetado 97,2% |
| Apellidos raros descomponibles (294 entidades) | no disponible | 3/294 | Recall de enmascarado 98,98% (291/294), 98,98% tipado PER |

Comparativa v25 q4 frente a KBLab/bert-base-swedish-lowermix-reallysimple-ner fp32 (496 MB), sobre 121 textos sintéticos suecos (211 entidades PER/LOC/ORG):

| Casing | Modelo | Enmascarado | F1 tipado |
|---|---|---:|---:|
| original | maskera-sv-ner v25 q4 | 100,0% (211/211) | 92,5% |
| original | KBLab lowermix fp32 | 97,2% (205/211) | 89,4% |
| minúsculas | maskera-sv-ner v25 q4 | 99,1% (209/211) | 92,4% |
| minúsculas | KBLab lowermix fp32 | 88,6% (187/211) | 83,2% |

El autor advierte que los conjuntos de las puertas de release y de la comparativa con KBLab son sintéticos y están acoplados al autor, por lo que deben interpretarse como evidencia direccional de regresión y no como un ranking universal independiente.

## Requisitos de hardware

- VRAM estimada: el artefacto q4 ocupa ~68 MB, el q8 ~100 MB y el fp32 ~392 MB; la huella en memoria es reducida y apta para entornos con recursos limitados.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecución en dispositivo, no requiere GPU dedicada de centro de datos.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna y en CPU; en navegador puede acelerarse con WebGPU.
- Opciones de despliegue: Transformers.js (navegador con WebGPU/WASM, o Node.js), y la librería maskera que orquesta reglas y NER. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enmascarado (texto original) | F1 tipado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| maskera-sv-ner v25 q4 | no disponible (68 MB q4) | no disponible | 100,0% | 92,5% | MIT | Hugging Face, npm (maskera) |
| KBLab/bert-base-swedish-lowermix-reallysimple-ner fp32 | no disponible (496 MB fp32) | no disponible | 97,2% | 89,4% | no disponible | Hugging Face |
| AI-Sweden-Models/roberta-large-1160k | 355M | no disponible | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita a modelos con soporte explícito de sueco. Los datos de KBLab corresponden a la revisión 007c6b26e6418574c494791f036d5dfa34a558da, medidos el 2026-12-04.

## Limitaciones y advertencias

- Ámbito lingüístico restringido al sueco; no se ha evaluado su comportamiento en otros idiomas.
- Solo cubre cuatro tipos de entidad (PER, LOC, ORG, ADR); los identificadores estructurados como personnummer, IBAN, teléfono o correo dependen de las reglas deterministas de maskera, no del modelo.
- Riesgo de falsos positivos: un 4,3% de frases sin entidades en SUC y SIC2 produjeron alguna detección.
- Los conjuntos de evaluación de las puertas de release y de la comparativa con KBLab son sintéticos y acoplados al autor, por lo que no constituyen una validación independiente universal.
- El rendimiento en nombres en minúsculas (93,6%) es inferior al de nombres con capitalización normal (97,1%), lo que puede afectar a texto informal.
- No se dispone de información sobre sesgos demográficos ni sobre el rendimiento en dominios especializados distintos del clínico.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea de tokens como entidades.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y revisar las licencias de los modelos base (KB-BERT es CC0; RoBERTa-large sueco es MIT).
- El tamaño del repositorio (5,4 GB) incluye múltiples artefactos; para producción conviene descargar solo la variante cuantizada necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joelhagvall/maskera-sv-ner
- Repositorio maskera: https://github.com/joelhagvall/maskera
- Documentación de benchmarks: https://github.com/joelhagvall/maskera/blob/main/docs/BENCHMARKS.md
- Demo en vivo: https://maskera.dev
- Modelo base KB-BERT: https://huggingface.co/KBLab/bert-base-swedish-cased
- RoBERTa-large sueco: https://huggingface.co/AI-Sweden-Models/roberta-large-1160k
- Modelo comparable KBLab lowermix NER: https://huggingface.co/KBLab/bert-base-swedish-lowermix-reallysimple-ner
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
