# kataguru/Muse-Glimmer-1.5-30B-QuantWise-v4.1-GGUF

## Resumen

Muse-Glimmer-1.5-30B QuantWise v4.1 es una cuantizacion GGUF del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (Apache-2.0) publicada por el usuario kataguru. El modelo es denso, de arquitectura transformer con soporte de vision (pipeline `image-text-to-text`) y 27.854.794.240 parametros en los metadatos del Hub, lo que corresponde a un modelo de entorno a 30B. La cuantizacion se distribuye en tres niveles (Good, Medium y Small) con tamanos de 14,55 GiB, 11,69 GiB y 9,52 GiB respectivamente, mas dos proyectores de vision opcionales (`mmproj`) en Q8_0 (1,96 GiB) y BF16 (3,59 GiB).

El problema que resuelve es el de ejecutar un modelo multimodal de ~28B parametros en hardware de consumo: el nivel Small cabe en 12 GB de VRAM y alcanza 68,3 tok/s en una RTX 5070 Ti, y el nivel Medium se situa en 11,69 GiB con 60,8 tok/s. Es relevante ahora porque se publica el mismo dia (28 de diciembre de 2026) como release "oficial" de QuantWise 4.1 con DOI asignado en Zenodo, y porque su nivel Small reporta una perplejidad (2,0480) inferior a la de un cuantizado RTN-Medium de 2,17 GiB mas grande (2,2409) segun las mediciones del propio autor.

No hay informacion independiente sobre el modelo base en los datos disponibles: la model card no detalla arquitectura interna, contexto nativo, datos de entrenamiento ni benchmarks estandar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, multimodal con proyector de vision (segun tags y pipeline); no se detalla si es transformer puro u otra variante |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion del repo; el ejemplo de `llama-server` usa `-c 32768` y la verificacion `c=2048`. El contexto nativo del modelo base no se indica |
| Tipos de cuantizacion | GGUF en tres niveles: Good (14,55 GiB), Medium (11,69 GiB) y Small (9,52 GiB), con calibracion imatrix y "unified SwiGLU Ridge/Cholesky GPTQ"; proyectores de vision en Q8_0 y BF16 |
| Idiomas soportados | No disponibles (los tags no incluyen lista de idiomas; el autor cita pruebas en prosa finesa, codigo Python y OCR, pero no declara lista oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / LM Studio), con plantilla de chat Jinja nativa de Meta que requiere `--jinja` |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, de arquitectura densa con capacidad multimodal y proyector de vision. La cuantizacion QuantWise 4.1 se construye directamente desde los pesos BF16 oficiales sin poda (0 % de pruning) y se describe como compatible con `llama.cpp` y LM Studio en su forma estandar. El proceso de cuantizacion, segun el autor, aplica Cholesky GPTQ sin parches sobre 52 capas densas (208/208 proyecciones de atencion `q/k/v/o` aceptadas en todos los niveles), GPTQ con Ridge unificado en las proyecciones SwiGLU `gate/up/down`, rotacion de Paley Hadamard mencionada en el titulo de la cita, y una tecnica quirurgica llamada `SOMA-LAST` sobre las capas L45-L48.

La calibracion usó 96 documentos de 512 tokens segun la nota de verificacion, y la perplejidad se midio sobre 4 fragmentos de 512 tokens multilingues y de codigo. El tag `SOMA` y la descripcion "zero-refusal SOMA history" sugieren una modificacion orientada a eliminar rechazos (el tag `uncensored` apunta en la misma direccion), pero el autor no documenta el procedimiento ni su alcance exacto. No hay informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La cita del autor menciona "Zero-Patch Cholesky GPTQ, Unified SwiGLU Ridge, and Paley Hadamard Rotation for Consumer GGUF Quantization".

## Capacidades

- Generacion de texto conversacional en formato imagen-texto a texto (`image-text-to-text`).
- Razonamiento multimodal: las pruebas del autor incluyen OCR exacto sobre una imagen de banner en 531 ms con el proyector Q8_0.
- Generacion y finalizacion de codigo; el autor cita verificacion en Python.
- Capacidad multilingue no declarada oficialmente; se mencionan pruebas en prosa finesa en la model card.
- Modo de conversacion con plantilla Jinja de Meta (`--jinja` obligatorio en `llama.cpp`).
- Comportamiento "uncensored" segun los tags y la referencia a "zero-refusal SOMA history", no documentado en detalle.
- No se declara soporte de tool calling, function calling, modo agente ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- OCR y extraccion estructurada de documentos: con el proyector `mmproj-Q8_0` (1,96 GiB) el modelo hace lectura de texto en imagen con errores verificados por el autor; util para digitalizar facturas o etiquetas en entornos sin API externa.
- Asistencia en escritorio local con vision: el nivel Small (9,52 GiB) cabe en una GPU de 12 GB y permite captura de pantalla mas consulta en un asistente de escritorio con `llama.cpp` o LM Studio.
- Generacion de codigo en estaciones de desarrollo: el nivel Medium (11,69 GiB) deja espacio para contexto amplio en 16 GB de VRAM y funciona con `llama-server`, valido para autocompletado y explicacion de codigo en local.
- Prototipado de agentes conversacionales privados: al ser Apache-2.0 y ejecutarse en hardware de consumo, sirve para experimentar con dialogos multi-turno sin enviar datos a terceros.
- Transcripcion y describccion de imagenes en pipelines offline: el modelo puede describir capturas o fotografias en lotes, por ejemplo para etiquetado de datasets.
- Investigacion sobre cuantizacion: las tres variantes con metricas de MSE frente a RTN y perplejidad permiten reproducir comparativas de tecnicas GPTQ contra cuantizacion de referencia en modelos densos de ~28B.
- Despliegue en Mac con memoria unificada: el nivel Small cabe en un Mac de 16 GB y el Medium en 16-24 GB, util para demos y pruebas locales en equipo compacto.

## Benchmarks y rendimiento

No hay benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son metricas internas de cuantizacion y velocidad medidas por el autor el 28 de diciembre de 2026 en una RTX 5070 Ti de 16 GB con `llama.cpp b13709`, `-ngl 99`, `c=2048`:

| Nivel | Tamano | MSE retenido vs RTN | PPL vs RTN de tamano equivalente | Velocidad (1x RTX 5070 Ti) |
|---|---|---|---|---|
| Good | 14,55 GiB | 0,00975 -> 0,00555 (-43,0 %) | 2,0131 vs 2,0137 | 50,9 tok/s |
| Medium | 11,69 GiB | 0,03219 -> 0,01929 (-40,1 %) | 2,0393 vs 2,0856 | 60,8 tok/s |
| Small | 9,52 GiB | 0,06785 -> 0,04543 (-33,0 %) | 2,0480 vs 2,2409 (frente a RTN-Medium de 2,17 GiB mas) | 68,3 tok/s |

Advertencia: estas cifras son declaraciones del autor de la cuantizacion, no verificaciones independientes, y la PPL se midio sobre 4 fragmentos de 512 tokens, una muestra pequena.

## Requisitos de hardware

- Nivel Good (14,55 GiB): 16 GB de VRAM para 100 % GPU (RTX 4060 Ti 16G, 5060 Ti 16G, 5070 Ti); modo hibrido con 8-12 GB de VRAM y 24 GB de RAM; Mac con 24 GB de memoria unificada.
- Nivel Medium (11,69 GiB, recomendado): 16 GB de VRAM con contexto amplio o 12 GB con contexto ajustado; hibrido con 8 GB de VRAM y 16-24 GB de RAM; Mac de 16-24 GB.
- Nivel Small (9,52 GiB): 12 GB de VRAM (RTX 3060 12G, 4070, 5070) para 100 % GPU; hibrido con 6-8 GB de VRAM y 16 GB de RAM; Mac de 16 GB.
- Proyector de vision: `mmproj-Q8_0` suma 1,96 GiB; `mmproj-BF16` suma 3,59 GiB.
- Despliegue: `llama.cpp` (con `--jinja`), LM Studio con control deslizante de offload GPU, y por los tags tambien `endpoints_compatible`; se mencionan `gptq` y `ridge` como etiquetas del metodo de cuantizacion. No se confirma soporte de vLLM ni TGI.
- Rendimiento declarado: 50,9 tok/s (Good), 60,8 tok/s (Medium) y 68,3 tok/s (Small) en una RTX 5070 Ti de 16 GB; OCR de banner en 531 ms con el proyector Q8_0.
- No cabe en GPUs de 8 GB en modo 100 % GPU; solo en hibrido con RAM del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kataguru Muse-Glimmer-1.5-30B QuantWise v4.1 (Small/Medium/Good) | 27,85B (denso) | No disponible | PPL 2,0480 (Small) a 2,0131 (Good) segun autor | Apache-2.0 | GGUF en Hugging Face (0 descargas al publicar) |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 27,85B (denso) | No disponible | Referencia oficial | Apache-2.0 | Pesos BF16 del modelo base |
| Cuantizado RTN-Medium de 11,69 GiB equivalente | 27,85B (denso) | No disponible | PPL 2,2409 (frente a 2,0480 del Small QuantWise) | Segun el autor del cuantizado | No se identifica repositorio concreto en la informacion |

No se dispone de datos de otros modelos comparables de la misma categoria (multimodales densos de ~28-32B) en la informacion proporcionada, por lo que no es posible ofrecer una comparativa mas amplia.

## Limitaciones y advertencias

- La cuantizacion es obra de un usuario individual (kataguru) y las metricas de calidad son autoinformadas; no hay evaluacion independiente ni benchmarks publicos.
- Las modificaciones `SOMA` estadisticamente no documentadas alteran el comportamiento del modelo base; puede afectar a la alineacion y al cumplimiento de politicas si se usa en produccion.
- El modelo base tiene una licencia Apache-2.0, pero el text de la model card no especifica obligaciones adicionales derivadas de la modificacion; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- Riesgo de alucinacion y sesgos no evaluados en los datos disponibles; el OCR se verifico solo en una muestra (un banner).
- Sin lista oficial de idiomas: no se puede garantizar calidad multilingue fuera de los casos citados (fines, ingles no confirmado).
- El contexto nativo no se documenta; el `-c 32768` del ejemplo es una configuracion de servidor, no una garantia de contexto efectivo.
- La model card contiene instrucciones de uso en fines y en ingles; algunos textos estan mezclados, lo que dificulta reproducir configuraciones.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugeting Face: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- DOI de la metodologia QuantWise 4.1: https://zenodo.org/record/25700661
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
