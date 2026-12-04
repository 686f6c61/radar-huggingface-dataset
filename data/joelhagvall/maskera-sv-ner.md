# joelhagvall/maskera-sv-ner

## Resumen

maskera-sv-ner es un modelo de clasificación de tokens (NER) especializado en la detección de información personal identificable (PII) en texto libre en sueco. Lo desarrolla joelhagvall como componente del proyecto maskera, una herramienta de anonimización que combina reglas deterministas para identificadores estructurados (personnummer, IBAN, teléfono, email) con esta capa neuronal para capturar entidades de texto libre como nombres de personas, lugares, organizaciones y direcciones postales.

El modelo parte de KB-BERT (KBLab/bert-base-swedish-cased, CC0), un transformer BERT de 12 capas con vocabulario WordPiece sueco de 32k tokens. Sobre esa base se aplican embeddings factorizados de rango 384 y un proceso de destilación con Model Soup de 3 semillas a partir de un ensemble de KB-BERT y un RoBERTa-large sueco de 24 capas. El resultado se distribuye en formato ONNX y está pensado para ejecutarse íntegramente en el dispositivo mediante Transformers.js, tanto en navegador (WebGPU/WASM) como en Node.js.

Su relevancia actual radica en que permite anonimizar texto sueco sin enviar datos a un servidor externo, lo que encaja con requisitos de cumplimiento del RGPD en sectores como sanidad, legal o atención al cliente. La versión publicada (v24, noviembre de 2026) ocupa unos 68 MB en cuantización q4 y declara métricas de detección de nombres del 97,0% sobre un benchmark independiente de 23.980 textos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (12 capas) inicializado desde KBLab/bert-base-swedish-cased, con embeddings factorizados de rango 384 y vocabulario WordPiece sueco de 32k |
| Parametros totales | no disponible (repo de 4,8 GB; artefacto q4 de ~68 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (derivada de KB-BERT; el autor no la declara) |
| Tipos de cuantizacion | q4 (~68 MB), q8/int8 (~100 MB), fp32 (~392 MB) |
| Idiomas soportados | sueco (sv) |
| Licencia | MIT |
| Formato de pesos | ONNX (model_q4.onnx, model_quantized.onnx, model.onnx); librería transformers.js |

## Arquitectura y entrenamiento

El modelo es un transformer encoder tipo BERT de 12 capas, inicializado desde KB-BERT (KBLab/bert-base-swedish-cased, licencia CC0). Sobre esa base se introducen embeddings factorizados de rango 384, lo que reduce el tamaño del artefacto manteniendo el vocabulario WordPiece sueco de 32k tokens. La cabeza de clasificación resuelve etiquetado BIO con cuatro tipos de entidad: PER (nombre de persona), LOC (lugar), ORG (organización) y ADR (dirección postal).

El entrenamiento combina ajuste fino y destilación: un Model Soup de 3 semillas, inicializado en caliente, destilado desde un ensemble de 3 semillas de KB-BERT más AI-Sweden-Models/roberta-large-1160k (24 capas, 355M, licencia MIT). El conjunto de datos de la v24 consta de 219.100 filas de entrenamiento generadas y 15.560 filas de validación disjuntas, producidas por el script `training/generate_data.mjs`, que combina textos multi-frase. El modelo es robusto a minúsculas y a mayúsculas sostenidas (ALL CAPS), una decisión de diseño relevante para texto real de formularios y redes sociales.

## Capacidades

- Clasificación de tokens BIO para cuatro tipos de PII: nombres de persona, lugares, organizaciones y direcciones postales (incluidos códigos postales).
- Detección robusta en texto en minúsculas y en mayúsculas sostenidas.
- Ejecución on-device en navegador (WebGPU/WASM) y en Node.js mediante Transformers.js, sin llamadas a servidor.
- Integración con la librería maskera, que añade reglas deterministas para identificadores estructurados suecos (personnummer, IBAN, teléfono, email) y resuelve solapamientos priorizando las reglas.
- Perfil clínico (`profile: "clinical"`) que conserva medidas, dosis de medicación y terminología asistencial mientras mantiene activas las reglas de identificadores.
- Reemplazo de entidades por marcadores tipados y numerados (`[NAMN_1]`, `[PLATS_1]`, `[ORGANISATION_1]`, `[ADRESS_1]`) con función de restauración del texto original.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un modelo de etiquetado de tokens.

## Casos de uso

- Anonimización de historiales clínicos en sueco: el modelo detecta nombres de pacientes, profesionales y centros en notas de texto libre, y con el perfil clínico preserva dosis y medidas para no degradar la información asistencial. Al ejecutarse on-device, los datos no salen del entorno del hospital.
- Cumplimiento del RGPD en atención al cliente: integrado en un pipeline de preprocesado, redacta nombres, empresas y direcciones de las transcripciones de chat o correo antes de almacenarlas o enviarlas a un sistema analítico.
- Redacción de documentos legales y contratos: elimina datos personales de borradores y expedientes antes de compartirlos con terceros o de usarlos como material de ejemplo.
- Publicación de datasets abiertos: limpia corpus suecos de blogs, foros o redes sociales antes de liberarlos, reduciendo el riesgo de exponer PII inadvertida en conjuntos de entrenamiento.
- Procesamiento por lotes en Node.js: al distribuirse como ONNX y funcionar con Transformers.js, se puede ejecutar en un servicio backend sin GPU dedicada para anonimizar grandes volúmenes de texto con la cuantización q4.
- Extensiones de navegador y herramientas de escritorio: al caber en ~68 MB y ejecutarse con WebGPU/WASM, permite ofrecer redacción de PII en el propio cliente sin infraestructura de servidor.
- Enmascarado previo a la inferencia de LLM: como paso de saneamiento antes de enviar prompts a modelos generativos alojados en la nube, reduciendo la exposición de datos personales en la cadena de proveedores.

## Benchmarks y rendimiento

Benchmark independiente sueco (23.980 textos, 0 filas del entrenamiento de maskera; agregado de SUC 3.0 test, SIC2 blogs suecos, MultiCoNER v2 sueco test y ai4privacy openpii validación sueca), medido el 2026-11-30 sobre el artefacto q4:

| Categoría | Resultado |
|---|---:|
| Nombres | 97,0% (12.198/12.570) |
| Nombres en minúsculas | 92,8% (4.480/4.829) |
| Lugares | 97,3% (5.592/5.749) |
| Direcciones postales + códigos postales | 95,2% (5.221/5.482) |
| Frases sin entidades con falso positivo (SUC + SIC2) | 4,4% (473/10.800; 64,2% menos que el 12,3% de la v21) |

Puertas de release sobre conjuntos sintéticos suecos:

| Dataset | Span F1 | Fugas | Notas |
|---|---:|---:|---|
| Curado (149 docs / 205 entidades) | 100,0% | 0/205 | Span exacto, incluye minúsculas y ALL CAPS; F1 etiquetado 100,0% |
| Sintético ADR revisado (41 docs / 57 entidades) | 99,1% | 0/57 | Recall 100,0%, precisión 98,3% |
| Estilo LinkedIn (32 docs / 53 entidades) | 99,1% | 0/53 | Span exacto |
| Apellidos raros descomponibles (294 entidades) | no disponible | 5/294 | Recall de enmascarado 98,30% (289/294), PER tipado 93,54% |

Comparativa v24 q4 frente a KBLab/bert-base-swedish-lowermix-reallysimple-ner fp32 (496 MB), sobre 121 textos sintéticos suecos con 211 entidades PER/LOC/ORG, emparejamiento por solapamiento:

| Casing | Modelo | Enmascarado | F1 tipado |
|---|---|---:|---:|
| original | maskera-sv-ner v24 q4 | 99,1% (209/211) | 92,0% |
| original | KBLab lowermix fp32 | 97,2% (205/211) | 89,4% |
| minúsculas | maskera-sv-ner v24 q4 | 98,6% (208/211) | 92,0% |
| minúsculas | KBLab lowermix fp32 | 88,6% (187/211) | 83,2% |

El autor advierte que los conjuntos de release y de comparación con KBLab son sintéticos y están acoplados a su autoría, por lo que deben interpretarse como evidencia direccional de regresión y no como un ranking universal independiente.

## Requisitos de hardware

- VRAM estimada: el artefacto q4 (~68 MB) cabe holgadamente en cualquier GPU consumer; el fp32 (~392 MB) también se ejecuta sin problemas en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para navegador; en servidor, GPUs modestas tipo T4 o incluso CPU son suficientes dada la carga.
- Cabe en GPU consumer: sí, en cualquier RTX o GPU integrada moderna; también funciona en CPU mediante WASM.
- Opciones de despliegue: Transformers.js (WebGPU/WASM en navegador, Node.js en backend), ONNX Runtime; la librería maskera como capa de orquestación con reglas deterministas.
- Latencia y throughput: no disponibles en la información proporcionada. El autor solo indica que q4 es la variante "más rápida y pequeña" por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Enmascarado (original / minúsculas) | F1 tipado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| maskera-sv-ner v24 q4 | ~68 MB (ONNX q4) | no disponible | 99,1% / 98,6% | 92,0% | MIT | Hugging Face, npm (maskera) |
| KBLab/bert-base-swedish-lowermix-reallysimple-ner fp32 | 496 MB | no disponible | 97,2% / 88,6% | 89,4% / 83,2% | no disponible | Hugging Face |
| AI-Sweden-Models/roberta-large-1160k | 355M (24 capas) | no disponible | no disponible | no disponible | MIT | Hugging Face |

La comparación directa publicada por el autor se limita a KBLab lowermix; el RoBERTa-large sueco figura como fuente de destilación, no como baseline evaluado en la model card.

## Limitaciones y advertencias

- Solo cubre sueco: no está entrenado ni evaluado para otros idiomas, incluido el castellano.
- El alcance de entidades se limita a PER, LOC, ORG y ADR; identificadores estructurados como personnummer, IBAN, teléfono o email dependen de las reglas deterministas de maskera, no del modelo neuronal.
- Tasa de falsos positivos del 4,4% en frases sin entidades (SUC + SIC2): en producción conviene revisar el enmascarado en textos densos en nombres propios no personales.
- Los benchmarks de release y la comparación con KBLab se basan en conjuntos sintéticos acoplados al autor; deben tratarse como evidencia direccional, no como ranking independiente.
- Riesgo de fuga residual: en apellidos raros descomponibles se detectaron 5 entidades sin enmascarar de 294 (recall 98,30%).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de errores de clasificación (falsos negativos y positivos) que deben gestionarse con validación humana en flujos sensibles.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías sobre exactitud ni idoneidad para cumplimiento normativo; la responsabilidad del tratamiento de datos recae en el integrador.
- La fecha de creación del repositorio (2026-06-30) y la de actualización (2026-11-30) son posteriores a la fecha actual, dato a tener en cuenta al evaluar la madurez del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joelhagvall/maskera-sv-ner
- Repositorio del proyecto maskera: https://github.com/joelhagvall/maskera
- Documentación de benchmarks: https://github.com/joelhagvall/maskera/blob/main/docs/BENCHMARKS.md
- Demo en vivo: https://maskera.dev
- Modelo base KB-BERT: https://huggingface.co/KBLab/bert-base-swedish-cased
- Modelo de destilación RoBERTa-large sueco: https://huggingface.co/AI-Sweden-Models/roberta-large-1160k
- Baseline de comparación KBLab lowermix: https://huggingface.co/KBLab/bert-base-swedish-lowermix-reallysimple-ner
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
