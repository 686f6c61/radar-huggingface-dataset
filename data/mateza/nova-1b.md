# mateza/nova-1b

## Resumen

Nova 1B es un modelo de traduccion automatica ingles-kinyarwanda desarrollado por Mateza, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un checkpoint de investigacion (denominado internamente Nova Haiku 0.5, paso 7104) basado en la arquitectura Marian encoder-decoder, con 1.015.873.536 parametros canonicos. El modelo se distribuye en dos variantes: FP32 (tres shards safetensors, ~4,06 GB) e INT8 (state packed de PyTorch, ~1,15 GB).

El modelo resuelve la traduccion bidireccional entre ingles y kinyarwanda, un par de idiomas con escasez de recursos. Es relevante por su tamano compacto (1B), que permite inferencia en CPU y en hardware consumer, y por su enfoque en un idioma de bajos recursos. Sin embargo, la propia model card advierte que se trata de un candidato de investigacion sin aprobacion para produccion, con problemas observados de mistraduccion, omision de posesivos y detalles, repeticion y distorsiones en entradas largas.

La publicacion incluye advertencias explicitas sobre procedencia: la cadena de permisos de las fuentes de entrenamiento upstream no esta resuelta, y la licencia Apache 2.0 solo cubre los derechos que Mateza puede otorgar. El editor y la aplicacion de escritorio de Nova siguen siendo propietarios y quedan fuera de esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian encoder-decoder |
| Parametros totales | 1.015.873.536 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 posiciones (limite arquitectonico); el worker de la aplicacion impone 256 tokens de entrada y maximo 256 tokens generados |
| Tipos de cuantizacion | FP32 (original) e INT8 dinamica (pesos lineales; embeddings en FP32) |
| Idiomas soportados | Ingles (en) y kinyarwanda (rw) |
| Licencia | Apache 2.0 (con reservas de procedencia indicadas por el autor) |
| Formato de pesos | safetensors (FP32, tres shards); PyTorch packed state (INT8) |

Otros datos tecnicos: 6 capas de encoder y 6 de decoder, ancho oculto de 1024, ancho feed-forward de 36.864, 16 cabezas de atencion por capa, vocabulario compartido de 32.000 tokens. El tokenizer lista metadatos de 384 tokens. Revision FP32: `925490ea07ca02eafa14f4cb2b419313d9bc4693`; revision INT8: `a853f44c97d9e6f8ba401cca0dc763f993eed0c1`. SHA-256 de los pesos INT8: `96278df3d06fa93f78414b18440ef824adeaf51c4b2d5adca8e237ba6f4248ba`. Motor de creacion del export INT8: FBGEMM.

## Arquitectura y entrenamiento

Nova 1B es un transformer encoder-decoder de tipo Marian, la arquitectura clasica de traduccion automatica neuronal. Segun informes anteriores del repositorio, el modelo se obtuvo expandiendo una inicializacion Marian de 210M a aproximadamente 1B parametros mediante el ensanchamiento de las capas feed-forward, manteniendo el tokenizer compartido y la profundidad de encoder/decoder (6+6 capas). La model card advierte explicitamente que el ensanchamiento por si solo no aporta evidencia de mejor traduccion.

La informacion sobre el entrenamiento es incompleta y el propio autor la marca como no verificada: la cadena completa de inicializacion upstream, los derechos del tokenizer, la mezcla de entrenamiento especifica del checkpoint, las fechas de entrenamiento, la receta de optimizador, las licencias de datos y el consentimiento de release requieren una auditoria de procedencia. Los recuentos reportados para etapas anteriores de Haiku no deben tratarse como corpus de entrenamiento verificado para el paso 7104. No se documenta uso de RLHF, DPO ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica bidireccional ingles-kinyarwanda (pipeline `translation`).
- Inferencia local en CPU y GPU, con variante FP32 y variante INT8 cuantizada dinamicamente.
- Ejecucion mediante un script de inferencia separado (`inference.py`) que carga la subcarpeta `float32/` solo con ficheros locales.
- No se certifica soporte de instrucciones generales, question answering factual ni competencia conversacional: los endpoints de chat de la aplicacion circundante no establecen esas capacidades para este checkpoint.
- No se certifica soporte de otros pares de idiomas aunque el tokenizer incluya otras etiquetas de idioma.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Traduccion de documentos tecnicos del ingles al kinyarwanda con revision humana posterior: el modelo procesa segmentos de hasta 256 tokens, por lo que documentos largos requieren segmentacion y comprobaciones independientes de omision de frases y perdida de contexto.
- Evaluacion reproducible de investigacion en traduccion de bajos recursos: el checkpoint y las revisiones identificadas permiten reproducir experimentos y comparar FP32 frente a INT8 con checksums verificables.
- Creacion de corpus paralelos asistidos: util para generar borradores de traduccion que hablantes nativos de kinyarwanda revisan y corrigen, dado que la model card exige revision humana antes de cualquier decision real.
- Experimentos de cuantizacion en CPU: la variante INT8 (1,15 GB) permite medir la consistencia de cuantizacion frente a FP32 (9 de 10 salidas coincidentes en la evaluacion sintetica del autor).
- Traduccion de material divulgativo o educativo no critico: con segmentacion previa y revision, para contenidos donde un error no tenga consecuencias legales, medicas o financieras.
- Prototipado de interfaces de traduccion locales: el modelo cabe en hardware modesto y puede integrarse en herramientas de escritorio o pipelines offline sin dependencia de APIs externas.
- Investigacion sobre sesgos y calidad en idiomas de bajos recursos: el checkpoint sirve como base para estudiar mistraducciones, omisiones y preservacion de terminos de identificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible. La unica evaluacion reportada es una prueba sintetica en CPU sobre Apple ARM64 con diez sondas por variante:

| Prueba | Resultado |
|---|---|
| Sondas con fragmentos posesivos esperados | 5 de 5 |
| Sondas con fragmentos de terminos de identificacion esperados | 0 de 5 |
| Coincidencia de salidas FP32 vs INT8 | 9 de 10 |
| Adjudicacion bilingue independiente | no realizada |

El autor advierte que estas sondas son pruebas pequenas y automatizadas de comprobacion de fragmentos, sin adjudicacion bilingue independiente, y que no establecen precision semantica de traduccion. No se reclama ninguna puntuacion de calidad revisada por nativos, aprobacion de produccion, evaluacion de sesgos ni certificacion de seguridad.

## Requisitos de hardware

- VRAM estimada: la variante FP32 (~4,06 GB de pesos) requiere aproximadamente 5-6 GB de VRAM o RAM para inferencia; la variante INT8 (~1,15 GB) requiere aproximadamente 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP32 (RTX 3060, RTX 4060, etc.); la variante INT8 cabe en GPUs de 2 GB o incluso en inferencia solo CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, especialmente con la variante INT8.
- Opciones de despliegue: el autor proporciona `inference.py` para carga local de FP32; la variante INT8 requiere un loader de confianza compatible con `torch.load(weights_only=False)`. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI para esta arquitectura Marian.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de Nova 1B que permitan una comparacion cuantitativa fiable con alternativas. A continuacion se comparan caracteristicas estructurales con modelos de traduccion de tamano y proposito similares, sin datos de rendimiento:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nova 1B (mateza) | 1,02B | 512 posiciones | en, rw | Apache 2.0 (con reservas) | safetensors, PyTorch INT8 |
| Helsinki-NLP opus-mt-en-rw | no disponible | no disponible | en, rw | no disponible | no disponible |
| NLLB-200 distilled 600M | 600M | 512 tokens | 200 idiomas | CC-BY-NC 4.0 | safetensors, PyTorch |
| M2M-100 418M | 418M | 1024 tokens | 100 idiomas | MIT | PyTorch |

La comparacion de rendimiento con estos modelos no esta disponible en la informacion proporcionada. Destaca que NLLB-200 incluye kinyarwanda entre sus 200 idiomas y que su licencia CC-BY-NC restringe el uso comercial, mientras que Nova 1B se publica como Apache 2.0 aunque con advertencias de procedencia.

## Limitaciones y advertencias

- Procedencia no resuelta: la cadena de permisos de las fuentes de entrenamiento upstream, los derechos del tokenizer y el consentimiento de release requieren auditoria; la publicacion no certifica limpieza de procedencia.
- No aprobado para produccion: el artefacto INT8 registra explicitamente `translation_only: true`, `native_reviewed: false` y `production_approved: false`.
- Problemas observados: mistraducciones, omision de posesivos y detalles, placeholders malformados, repeticion y omisiones o distorsiones de frases en entradas largas.
- Terminos de identificacion: en la evaluacion del autor, ninguno de los cinco fragmentos esperados de terminos de identificacion aparecio, lo que desaconseja su uso en documentos de identidad, material medico, legal, dinero, cantidades, fechas y horas sin revision humana.
- Limite de contexto: 512 posiciones arquitectonicas y 256 tokens de entrada/salida en el worker de la aplicacion; documentos largos exigen segmentacion con comprobaciones de cobertura.
- Carga INT8 insegura por defecto: requiere deserializacion de confianza con `torch.load(weights_only=False)`; solo deben usarse artefactos con origen y checksum verificados.
- Sin evaluacion de sesgos ni certificacion de seguridad: no se reclama ninguna puntuacion de calidad revisada por nativos.
- Restricciones de licencia: Apache 2.0 cubre solo los derechos que Mateza puede otorgar; el editor y la aplicacion de escritorio de Nova siguen siendo propietarios y quedan fuera de la release.
- Capacidades no certificadas: no se garantiza instruction-following, question answering factual ni soporte de otros pares de idiomas aunque el tokenizer liste otras etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/mateza/nova-1b
- Estado de procedencia: https://huggingface.co/mateza/nova-1b/blob/main/PROVENANCE-STATUS.md
- Evaluacion: https://huggingface.co/mateza/nova-1b/blob/main/EVALUATION.md
- Script de inferencia: https://huggingface.co/mateza/nova-1b/blob/main/inference.py
- Repositorio FP32 de origen (privado en el momento de la release): `mateza/nova-haiku-0-5-20261207`
- Repositorio INT8 de origen (privado en el momento de la release): `mateza/nova-haiku-0-5-20261208-cpu-int8`
