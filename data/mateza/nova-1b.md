# mateza/nova-1b

## Resumen

Nova 1B es un modelo de traduccion automatica ingles-kinyarwanda desarrollado por Mateza, publicado bajo licencia Apache 2.0 en Hugging Face. Se trata de un modelo encoder-decoder de arquitectura Marian con 1.015.873.536 parametros, orientado a investigacion en traduccion y evaluacion reproducible, no a produccion. El checkpoint corresponde al candidato "Nova Haiku 0.5", paso 7104.

El modelo se distribuye en dos variantes: FP32 (tres shards safetensors, unos 4,06 GB) e INT8 (unos 1,15 GB, cuantizacion dinamica sobre las capas lineales con embeddings en FP32). La longitud de contexto arquitectonica es de 512 posiciones, aunque el worker de la aplicacion de escritorio de Mateza impone un limite de 256 tokens de entrada y como maximo 256 tokens generados.

La relevancia de esta publicacion es limitada y debe interpretarse con cautela: el autor declara explicitamente que la evidencia de permisos sobre las fuentes de entrenamiento "sigue sin resolver", que el artefacto INT8 marca `native_reviewed: false` y `production_approved: false`, y que el modelo esta pensado unicamente para investigacion en traduccion. Ademas, la aplicacion de escritorio y el editor de Mateza siguen siendo propietarios y quedan fuera de esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian encoder-decoder (6 capas encoder / 6 capas decoder) |
| Parametros totales | 1.015.873.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 posiciones (limite arquitectonico); 256 tokens de entrada y 256 de salida segun el worker de la aplicacion |
| Tipos de cuantizacion | FP32 (original) e INT8 dinamico (capas lineales en INT8, embeddings en FP32, motor FBGEMM) |
| Idiomas soportados | Ingles (en) y kinyarwanda (rw); el tokenizer incluye 384 etiquetas de idioma pero el autor advierte que no implican soporte real de otros pares |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32, tres shards) y PyTorch packed state (INT8, requiere `torch.load(weights_only=False)` con deserializacion confiable) |

Otros datos relevantes: ancho oculto 1024, ancho feed-forward 36.864, 16 cabezas de atencion por capa, vocabulario compartido de 32.000 tokens. Revisiones fuente: FP32 `925490ea07ca02eafa14f4cb2b419313d9bc4693`, INT8 `a853f44c97d9e6f8ba401cca0dc763f993eed0c1`. Tamano del repositorio: 5,9 GB. Descargas registradas: 0; likes: 1.

## Arquitectura y entrenamiento

Arquitectura transformer encoder-decoder de tipo Marian, con 6 capas en el encoder y 6 en el decoder, ancho oculto de 1024, feed-forward de 36.864 y 16 cabezas de atencion por capa. El vocabulario es compartido entre origen y destino con 32.000 tokens y el limite de posiciones es de 512. Las cifras de parametros y dimensiones coinciden con las de un modelo Marian de traduccion de tamano ~1B.

No se han publicado detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor senala explicitamente que la evidencia de permisos de las fuentes de entrenamiento sigue sin resolver y que la publicacion no certifica la limpieza de procedencia, remitiendo a un archivo `PROVENANCE-STATUS.md`. La cuantizacion INT8 se genero con motor FBGEMM a partir de la revision FP32 exacta; el estado INT8 empaquetado pesa 1.152.161.828 bytes con SHA-256 `96278df3d06fa93f78414b18440ef824adeaf51c4b2d5adca8e237ba6f4248ba`.

Existe ademas un drop de investigacion posterior etiquetado `v0.7.3`, con un delta base (`update.safetensors`, 302.554.904 bytes) y cuatro parches acotados de 100.767.352 bytes cada uno, mas seis modulos Python que los aplican. Este drop carga sobre la variante FP32, no tiene exportacion INT8 y no lo usa el runtime de escritorio. El propio autor advierte que las cifras de mejora de ese drop no son reproducibles porque el harness y los corpus de practica no se publican.

## Capacidades

- Traduccion automatica bidireccional ingles-kinyarwanda (en-rw y rw-en).
- Generacion de texto via pipeline de traduccion (`pipeline_tag: translation`).
- Ejecucion en local con `inference.py` proporcionado por el autor para la variante FP32.
- Exportacion INT8 para entornos con menor huella de memoria, con motor FBGEMM (requiere build de PyTorch compatible).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de pensamiento ni capacidades de vision o audio.
- El propio autor advierte que los endpoints de chat de la aplicacion circundante no establecen competencia general de instrucciones, respuesta factual ni conversacion para este checkpoint.

## Casos de uso

- Investigacion academica en traduccion de bajos recursos: evaluacion reproducible del par ingles-kinyarwanda, un idioma con escasos recursos publicos de traduccion, usando las dos variantes publicadas y el `inference.py` incluido.
- Experimentos de cuantizacion: comparar la variante FP32 con la INT8 (cuantizacion dinamica de capas lineales con embeddings en FP32) para medir el impacto en BLEU/COMET en un modelo de ~1B.
- Preprocesado de corpus en pipelines de investigacion: traduccion inicial de documentos en ingles para revision humana posterior, con validacion de cobertura y segmentacion obligatoria por el limite de 256 tokens.
- Evaluacion de riesgos de procedencia: el release incluye un `artifact-manifest.json` con SHA-256 por archivo y una revision fijada, lo que permite estudiar la trazabilidad de pesos en publicaciones de modelos.
- Estudio de fallos conocidos: el autor documenta errores de traduccion, posesivos y detalles omitidos, placeholders malformados, repeticiones y omisiones o distorsiones de frases en entradas largas, lo que lo convierte en un caso de estudio util para metricas de calidad en traduccion de bajos recursos.
- Integracion en un entorno de escritorio controlado: el runtime de Mateza instala los pesos desde este repositorio sin credenciales privadas, util para pruebas de extremo a extremo en un entorno cerrado con segmentacion y revision humana.
- Traduccion asistida con revision humana: cualquier uso en decisiones reales (documentos de identidad, material medico o legal, cifras, fechas y horas) exige revision humana segun el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El drop `v0.7.3` menciona cifras de "score movements" en un archivo `EVALUATION.md`, pero el autor advierte explicitamente que el harness y los corpus de practica detras de esos numeros no estan publicados, por lo que las cifras son reportables pero no reproducibles. No se incluyen en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB para FP32 (pesos) mas overhead de activaciones y tokenizer; aproximadamente 1,2 GB para INT8 mas overhead.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cualquier GPU con al menos ~6 GB de VRAM deberia poder ejecutar la variante FP32 y una con ~3-4 GB la INT8, pero no se documentan GPU concretas.
- Cabe en GPU de consumo: si, presumiblemente en GPUs de gama media con suficiente VRAM; el autor no ofrece lista de GPU verificadas.
- Opciones de despliegue: `inference.py` local con dependencias listadas en su cabecera; la variante INT8 requiere un loader confiable compatible (`torch.load(weights_only=False)`) y un build de PyTorch con FBGEMM. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia estructural, cualquier modelo Marian encoder-decoder de ~1B para lenguas de bajos recursos seria el comparador natural, pero no se dispone de datos verificados de alternativas concretas en esta ficha. Por tanto, los campos de comparativa quedan como no disponibles.

## Limitaciones y advertencias

- Procedencia sin resolver: el autor declara que la evidencia de permisos sobre las fuentes de entrenamiento sigue sin resolver y que la publicacion no certifica la limpieza de procedencia.
- No aprobado para produccion: el artefacto INT8 registra `translation_only: true`, `native_reviewed: false` y `production_approved: false`.
- Revision humana obligatoria: cualquier uso en decisiones reales, especialmente documentos de identidad, material medico o legal, dinero, cantidades, fechas y horas, requiere revision humana.
- Errores documentados: mistranslations, posesivos y detalles omitidos, placeholders malformados, repeticiones y omisiones o distorsiones de frases en entradas largas.
- Limite de contexto restrictivo: 512 posiciones arquitectonicas y 256 tokens de entrada/salida en el worker de la aplicacion; documentos mas largos exigen segmentacion y comprobaciones independientes de omisiones y perdida de contexto.
- Soporte de idiomas acotado: solo ingles y kinyarwanda; las 384 etiquetas del tokenizer no implican soporte de otros pares.
- Carga segura: el estado INT8 empaquetado requiere `torch.load(weights_only=False)` con deserializacion confiable, lo que exige verificar SHA-256 contra `artifact-manifest.json` antes de cargar.
- Cifras no reproducibles: el drop `v0.7.3` publica evaluaciones cuyo harness y corpus no estan disponibles, por lo que no deben tratarse como mejoras verificadas.
- Aplicacion propietaria fuera del release: el editor y la aplicacion de escritorio de Mateza siguen siendo propietarios; solo la actualizacion incremental `v0.7.3` publica los modulos de terminologia y enrutamiento necesarios para cargar sus tensores.
- Sin datos de benchmarks publicados ni de hardware verificado, no es posible validar el rendimiento en produccion ni la latencia de servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mateza/nova-1b
- Archivo de estado de procedencia: https://huggingface.co/mateza/nova-1b/blob/main/PROVENANCE-STATUS.md
- Script de inferencia FP32: https://huggingface.co/mateza/nova-1b/blob/main/inference.py
- Manifest de artefactos con SHA-256: https://huggingface.co/mateza/nova-1b/blob/main/artifact-manifest.json
- Drop incremental v0.7.3: https://huggingface.co/mateza/nova-1b/tree/main/v0.7.3
- Evaluacion v0.7.3 (cifras no reproducibles): https://huggingface.co/mateza/nova-1b/blob/main/v0.7.3/EVALUATION.md
- Hashes v0.7.3: https://huggingface.co/mateza/nova-1b/blob/main/v0.7.3/hashes.json
