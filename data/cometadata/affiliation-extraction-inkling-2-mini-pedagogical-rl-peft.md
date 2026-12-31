# cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl-peft

## Resumen

`cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl-peft` es un adaptador LoRA de tipo PEFT, publicado por cometadata, que especializa el modelo base `thinkingmachines/Inkling-2-Mini` en la extracción estructurada de autores y afiliaciones institucionales a partir del texto completo de articulos academicos en 45 idiomas. El adaptador devuelve un array JSON compacto con objetos de dos claves (`name` y `affiliations`), respetando el orden de aparicion en el documento y preservando literalmente las cadenas de afiliacion en su idioma y alfabeto originales.

El checkpoint corresponde a una conversion bit a bit en FP32 del checkpoint ganador en validacion de un proceso de Pedagogical RL (`prl_student_rl/000100`) sobre el commit `c9d028302cd0f035fdf8e7e91f089a4ce94d2195` de Inkling-2-Mini. Se distribuye como adaptador PEFT con `safetensors` y licencia Apache 2.0, orientado a pipelines de metadatos cientificos como OpenAlex.

Es relevante ahora porque cubre una tarea de extraccion de informacion de alta complejidad (byline multiautor, jerarquia de afiliaciones, documentos bilingues, encabezados PDF con notas al pie) con un modelo "mini" y un adaptador ligero, lo que abarata el procesamiento a gran escala de corpus academicos multilingues frente a enfoques con modelos frontera. El repositorio ocupa 6,6 GB e incluye tambien un benchmark propio (`cometadata/openalex-affiliations-benchmark`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base multimodal (carga con `AutoModelForImageTextToText`); arquitectura interna del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el base `Inkling-2-Mini` no reporta cifra en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; se menciona una variante fusionada en UE8M0 MXFP8 (`1 x 32`) para vLLM en el repo hermano |
| Idiomas soportados | 45: af, ar, az, bg, ca, cs, da, de, el, en, es, et, eu, fa, fi, fr, gl, hi, hr, hu, id, it, ja, kk, ko, lt, mk, ms, nl, no, pl, pt, ro, ru, sh, sk, sl, sr, sv, th, tr, uk, uz, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT LoRA en `safetensors` (exportacion nativa de 434 tensores Tinker archivada en la rama `tinker-adapter-v1`); pesos fusionados MXFP8 en el repo hermano |

Datos operativos adicionales:

| Parametro | Valor |
|---|---|
| Libreria | `peft` |
| Versiones requeridas | `transformers==5.24.1`, `peft==0.22.0` |
| Modo de razonamiento | "thinking" nativo de Inkling con `reasoning_effort=0.5` |
| Tamano del repo | 6,6 GB |
| Memoria GPU estimada (BF16 + merge + generacion) | ~53 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, un modelo cargado en la practica con la clase `AutoModelForImageTextToText` y con `attn_implementation="eager"` y `experts_implementation="eager"`. El campo `experts_implementation` sugiere soporte de capas de tipo mixture-of-experts en el base, aunque la model card no detalla el numero de expertos, parametros activos ni el diseno completo de la arquitectura. El adaptador es un LoRA estandar de PEFT, con exportacion nativa de 434 tensores generada mediante Tinker.

El entrenamiento se describe como Pedagogical RL: el checkpoint publicado es `prl_student_rl/000100`, el ganador en validacion de ese proceso, y el modelo se entrena con el modo thinking nativo del base a `reasoning_effort=0.5`. El dataset asociado es `cometadata/openalex-affiliations-benchmark`, orientado a extraccion de afiliaciones de OpenAlex. No se indican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron RLHF, DPO u otras tecnicas de alineamiento adicionales. La model card incluye un prompt de sistema extenso y muy prescriptivo (reglas sobre orden de autores, exclusion de roles no byline, tratamiento de encabezados bilingues, eliminacion de marcadores de nota al pie y metadatos de contacto), lo que indica que el comportamiento depende fuertemente de seguir ese prompt.

## Capacidades

- Extraccion estructurada de autores y afiliaciones institucionales desde texto completo de articulos academicos, devolviendo JSON con `name` y `affiliations`.
- Preservacion literal de las cadenas de afiliacion en su idioma y alfabeto originales, sin traduccion ni expansion de abreviaturas.
- Manejo de documentos bilingues: emite ambas versiones linguisticas de la afiliacion como entradas separadas del array.
- Gestion de listas de autores largas (multi-autor, task-force) sin truncamiento, respetando el orden del documento.
- Distincion de roles: excluye supervisores cientificos, traductores, personas de contacto sin firma y similares; en revisiones extrae solo al revisor.
- Filtrado de ruido de PDF: recompone guiones de salto de linea, elimina marcadores de nota al pie y superindices, y descarta metadatos de contacto (telefono, fax, email, ORCID, URL).
- Seleccion del trabajo objetivo cuando el documento contiene varios articulos, usando titulo y DOI de referencia.
- Cobertura multilingue de 45 idiomas segun la metadata del modelo.
- Soporte de modo thinking nativo con `reasoning_effort` configurable.
- Capacidades generales del modelo base (multimodalidad, tool calling, agentes): no detalladas en la informacion disponible para este adaptador.

## Casos de uso

- Enriquecimiento de OpenAlex u otras bases bibliograficas: procesar en lote PDFs o XML de articulos y generar el campo de autores y afiliaciones normalizado como JSON, listo para ingesta; el adaptador esta entrenado especificamente contra el benchmark de afiliaciones de OpenAlex.
- Deduplicacion de instituciones: al preservar la afiliacion literal en el idioma original, el pipeline puede aplicar despues reglas de normalizacion y clustering sobre cadenas verbatim sin perder informacion de departamento, ciudad o pais.
- Corpus multilingues de ciencia: articulos en 45 idiomas (incluidos arabe, hindi, coreano, turco, vietnamita o chino) se procesan con el mismo modelo y prompt, evitando traducir previamente el documento y perdiendo fidelidad en nombres propios.
- Extraccion en documentos bilingues (por ejemplo, articulos con cabecera en idioma nativo e ingles): el modelo devuelve ambas cadenas como entradas separadas, util para indexacion bilingue y para busqueda en el idioma original del autor.
- Analisis bibliometrico de redes de colaboracion: extraer pares autor-institucion en miles de articulos para construir grafos de coautoria institucional y estudiar movilidad o colaboracion internacional.
- Procesamiento de informes de ensayos clinicos y consorcios con listas de autores muy largas (task forces): el prompt obliga a no truncar y el adaptador esta ajustado para listas extensas con afiliaciones compartidas.
- Desambiguacion de roles en revisiones por pares: el modelo descarta supervisores, traductores y contactos sin firma y se queda con el revisor, algo critico en revistas que imprimen comites y equipos editoriales en la misma pagina.
- Validacion de metadatos editoriales en produccion: integrar el adaptador en un pipeline de control de calidad que compara el JSON extraido con las cabeceras declaradas por el autor y marca discrepancias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint es el ganador en validacion del proceso `prl_student_rl` (paso `000100`) sobre `cometadata/openalex-affiliations-benchmark`, pero no se incluyen metricas numericas (precision, recall, F1 por idioma u otras) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 53 GB de memoria GPU para pesos BF16 del modelo base mas la fusion del adaptador y la generacion, segun la model card.
- No cabe en GPU de consumo en BF16: una RTX 4090 (24 GB) o RTX 5090 (32 GB) no permiten el flujo explicado en la model card. Se requiere cuantizacion o el repo hermano fusionado en MXFP8 (`1 x 32` UE8M0) para reducir el requisito.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200, dado el consumo de ~53 GB. No hay datos publicados para configuraciones en GPU consumer.
- Opciones de despliegue: `transformers==5.24.1` + `peft==0.22.0` con merge del adaptador (`merge_and_unload`); para servicio vLLM independiente se recomienda la variante fusionada MXFP8 `cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl`.
- `attn_implementation="eager"` y `experts_implementation="eager"` son las opciones indicadas en el ejemplo de carga, lo que sugiere que kernels optimizados no estan garantizados con este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de rendimiento ni descripciones de modelos comparables en la tarea de extraccion de afiliaciones academicas multilingues. Los unicos modelos referenciados son el propio base (`thinkingmachines/Inkling-2-Mini`) y la variante fusionada del mismo adaptador (`cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl`), que no son alternativas independientes sino empaquetados del mismo ajuste.

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thinkingmachines/Inkling-2-Mini` | Modelo base | No disponible | No disponible | No disponible | Hugging Face |
| `cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl` | Mismo adaptador fusionado en MXFP8 para vLLM | No disponible | No disponible | apache-2.0 | Hugging Face |
| Este adaptador PEFT | LoRA sobre el base | No disponible | No disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El resultado depende del prompt de sistema largo y prescriptivo incluido en la model card; cambios en esas reglas pueden alterar la calidad de la extraccion.
- El modelo devuelve afiliaciones literales (sin normalizar ni expandir abreviaturas): requiere una fase posterior de normalizacion y deduplicacion si se busca consolidar instituciones.
- No hay metricas publicadas en la informacion disponible: precision, recall y comportamiento por idioma no se pueden verificar con datos.
- Riesgo de alucinacion o de mal apareamiento de afiliaciones en cabeceras complejas (marcadores superindices, notas al pie compartidas, listas multiautor), propio de tareas de extraccion estructurada.
- Requisitos de version muy especificos (`transformers==5.24.1`, `peft==0.22.0`) y carga con `experts_implementation="eager"`; incompatibilidades con otras versiones no estan documentadas.
- Coste de memoria elevado (~53 GB) para un modelo "mini" en BF16, lo que restringe el despliegue a GPU de datacenter salvo por la variante MXFP8.
- La licencia del adaptador es Apache 2.0, pero no se detalla en la informacion disponible la licencia del modelo base ni la del dataset; conviene verificarlas antes de uso comercial.
- El adaptador es de reciente publicacion (creado el 2026-12-31) con 0 descargas y 0 likes: no existe validacion externa de la comunidad.
- No se documentan sesgos conocidos ni comportamiento especifico en idiomas de bajos recursos dentro de los 45 declarados.
- Algunos campos de la metadata original estan en un formato parcialmente truncado en la informacion disponible; conviene consultar la model card completa en el repositorio.

## Enlaces

- Hugging Face (adaptador PEFT): https://huggingface.co/cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl-peft
- Variante fusionada MXFP8 para vLLM: https://huggingface.co/cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl
- Rama con la exportacion nativa Tinker LoRA (434 tensores): https://huggingface.co/cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl/tree/tinker-adapter-v1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision del modelo base usada: `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`
- Dataset del benchmark: https://huggingface.co/datasets/cometadata/openalex-affiliations-benchmark
- Autor en Hugging Face: https://huggingface.co/cometadata
