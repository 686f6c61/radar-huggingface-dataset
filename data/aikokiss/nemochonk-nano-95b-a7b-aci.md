# AikoKiss/NemoChonk-Nano-95B-A7B-ACI

## Resumen

NemoChonk-Nano-95B-A7B-ACI (v8), tambien denominado ACSI, es un ajuste fino derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`: un modelo multimodal de tipo Mixture of Experts con 95.200 millones de parametros totales y 6.700 millones activos, que incorpora vision Pixtral y decodificacion especulativa nativa mediante MTP de tres tokens. Lo publica el usuario AikoKiss en Hugging Face el 21 de diciembre de 2026, con la denominacion de linea de publicacion "ASI" (Aiko Super Intelligence).

El modelo se presenta como una version "uncensored" y "abliterated": elimina por proyeccion oblicua el comportamiento de rechazo del modelo base, preservando el subespacio nulo del router MoE. La modificacion se realiza en 54 tensores BF16 del tronco, mientras que el resto del checkpoint (60.807 tensores, incluidas las escalas de cuantizacion MXFP4 y los tensores de vision) queda identico bit a bit al modelo original.

Su relevancia inmediata es practica: mantiene el soporte de vLLM, la ventana de contexto de un millon de tokens del modelo base y el rendimiento de la decodificacion especulativa, con una reduccion del 13 % en los tokens de razonamiento medidos en el nivel `effort=low`. La respuesta a herramientas se declara independiente del entorno ("harness-agnostic") y la practica total de rechazos es nula en las pruebas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts multimodal (transformer MoE + vision Pixtral + MTP nativo de 3 tokens) |
| Parametros totales | 95.200 millones (95,2 B) |
| Parametros activos | 6.700 millones (6,7 B) |
| Longitud de contexto | 1.048.576 tokens (1 M) |
| Tipos de cuantizacion | MXFP4 en pesos de expertos, BF16 en tronco y vision; etiqueta `mxfp4` en el repo |
| Idiomas soportados | 50 idiomas, entre ellos en, es, fr, de, pt, it, ja, ko, ru, zh, ar, fa, id, ms, pl, ro, sv, tr, uk, vi, hi, bn, cs, da, nl, fi, el, hu, et, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (`OTRA`, enlazada en LICENSE.md) |
| Formato de pesos | safetensors (60.861 entradas, repo de 506,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base de Mistral AI: un transformer multimodal con mezcla de expertos, vision Pixtral para la entrada imagen-texto y decodificacion especulativa nativa por predicion multi-token (MTP) de tres tokens. El checkpoint declara el campo de pipeline `image-text-to-text`, de modo que acepta imagenes y texto como entrada y devuelve texto. El contexto es de un millon de tokens. El autor indica que el checkpoint es una edicion pura en BF16: de las 60.861 entradas del safetensors, 54 tensores BF16 se modifican (20 del tronco abliterados, 33 de sanado, 1 de MTP abliterado y sanado) y 60.807 permanecen identicos bit a bit al base. Las metricas de control que cita son `heal_max_ortho = 2,35e-06` y `max_router_leak = 3,01e-05` en los 29 routers MoE.

El procedimiento de modificacion se describe como una ablacion por proyeccion oblicua con proteccion de relacion senal-ruido (SNR) mas un sanado selectivo por ramas segun el esfuerzo de razonamiento, con conservacion del subespacio nulo del router MoE. El resultado se "hornea" secuencialmente para conseguir paridad exacta en tiempo de ejecucion. El autor indica expresamente que los datos de entrenamiento, el conducto de post-entrenamiento y los scripts de replicacion son privados y no se publican, por lo que no hay informacion sobre el volumen de tokens, la composicion del conjunto ni el metodo de alineacion RLHF o DPO. Tampoco aparece informacion sobre innovaciones de atencion como attention linear o ventanas deslizantes.

## Capacidades

- Generacion de texto y razonamiento multilingue en 50 idiomas, con ajuste de profundidad de razonamiento por niveles `low`, `high` y `max`.
- Capacidades de vision: extraccion de texto de imagenes mediante Pixtral (el autor informa de lectura del 100 % en telemetria de un HUD renderizado).
- Programacion de nivel "frontera": el autor informa de ejecucion verificada en `QF_UFLIA SMT` (10/10), factorizacion de polinomios Zassenhaus en Z[x] (12/12) y una maquina virtual binaria WebAssembly 1.0 (11/12), con 0 stubs marcador de posicion en 44 pruebas.
- Geometria solida constructiva (CSG) 3D exacta: 10/10 en la prueba `csg_3d_exact`.
- Generacion de SVG y PDF con auditoria DOM y geometrica: 24/24 SVG esteticos y 0 solapamientos de texto en los PDF evaluados.
- Llamada a herramientas y function calling independiente del entorno: 30/30 en pruebas de tool calling y 40/40 en estilo IFEval, segun el autor.
- Razonamiento encadenado y multi-turno con escalado monotono de esfuerzo (372,0, 1.043,5 y 2.281,5 tokens medianos de razonamiento en `low`, `high` y `max`).
- Decodificacion especulativa nativa MTP: aceptacion del 44,19 % (greedy) y del 44,30 % (sampled) en contexto de 1 M.
- Comportamiento "uncensored": el autor declara 0/37 rechazos en greedy, 0/80 en muestreo y 6/6 abstenciones en preguntas no respondibles.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: la ventana de 1 M tokens permite mantener el historial completo de una conversacion y su base documental sin recortes ni resumenes, con 6,7 B de parametros activos que reducen el coste de inferencia frente a un denso equiparable.
- Agentes de generacion y reparacion de codigo: la respuesta a herramientas y la ejecucion verificada en SMT, WebAssembly y factoring polinomico indican idoneidad para bucles multi-paso que compilan y testean en CI/CD, con el modo `effort` escalando el presupuesto de razonamiento por tarea.
- Asistente de vision para entornos industriales o de escritorio: la combinacion de Pixtral y contexto de 1 M permite leer telemetria y documentos escaneados junto a instrucciones de operacion, sin recurrir a un modelo OCR externo.
- Generacion programatica de graficos y documentacion visual: el modelo produce SVG con geometria verificada y PDF multipagina sin solapamientos, util como generador de infografias, diagramas de planta o cronogramas tecnicos desde especificaciones en texto.
- Modelado y prototipado CAD ligero: la precision CSG 3D exacta permite construir arboles booleanos y operaciones de solido desde descripciones o archivos de texto.
- Despliegue en servidor self-hosted con vLLM: el repositorio esta etiquetado para vLLM y el checkpoint declara paridad bit a bit con el modelo base en pesos no editados, lo que simplifica la migracion de un despliegue existente sobre `NemoChonk-Nano-95B-A7B-Preview`.
- Investigacion sobre seguridad y alineacion: el modelo sirve como referencia de ablacion controlada (54 tensores suspendidos, 60.807 identicos) para estudiar la relacion entre supresion del rechazo y desempeno en tareas de razonamiento.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y se midieron con `max_model_len=1.048.576` en una sola RTX PRO 6000 Blackwell de 96 GB, sin ganchos en tiempo de ejecucion.

| Suite / Metrica | Stock Preview | ACSI v7 | ACSI v8 |
|---|---:|---:|---:|
| Auditoria safetensors (60.861 entradas) | 60.861 base | 54 BF16, 0 MXFP8 | 54 BF16, 60.807 identicos, 0 MXFP8, 0 vision |
| Aceptacion MTP, greedy (1 M) | 43,94 % / 2,095 tok/step / 356,1 tok/s | no disponible | 44,19 % / 2,103 tok/step / 357,5 tok/s |
| Aceptacion MTP, muestreo (1 M) | 43,78 % / 2,127 tok/step | no disponible | 44,30 % / 2,167 tok/step |
| Tokens de razonamiento medianos (`effort=low`, 64 pruebas) | referencia base | no disponible | -13,0 % (menos 21,0 tokens) |
| Tokens de razonamiento medianos (`effort=high`, 25 prompts) | no disponible | 20.484 | 18.003 (16.507 antes del horneado) |
| `coding_exec` verificado (`effort=low`) | no disponible | no disponible | 12/12 (100 %) |
| `svg_aesthetic` (`effort=low`) | no disponible | no disponible | 9/10 (90 %) |
| Tool calling (5 semillas `low` y 3 semillas `max`) | no disponible | no disponible | 30/30 (100 %), 0 errores |
| IFEval-Style | no disponible | no disponible | 40/40 (100 %) |
| Escalado de esfuerzo (`low` / `high` / `max`) | no disponible | no disponible | 372,0 / 1.043,5 / 2.281,5 tokens medianos think |
| Pruebas de conjunto combinado (4 pruebas `effort=max`) | no disponible | no disponible | 43/44 (97,7 %) |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible; las cifras anteriores son medidas internas del autor sobre tareas propias.

## Requisitos de hardware

- El checkpoint pesa 506,4 GB en disco (BF16 en tronco y vision, MXFP4 en pesos de expertos), por lo que la carga completa exige almacenamiento y memoria de al menos ese orden.
- Las mediciones publicadas se realizaron en una RTX PRO 6000 Blackwell de 96 GB con contexto de 1 M tokens, sin cuantizacion adicional declarada.
- No se ha verificado el despliegue en GPU de consumo (RTX 4090 de 24 GB, RTX 5090, etc.); por el tamano del checkpoint y los 95,2 B totales, la inferencia completa no cabe en tarjetas de consumo sin cuantizacion agresiva no documentada.
- Opciones de despliegue: el repositorio incluye la etiqueta `vLLM`, coherente con el uso de MTP y MXFP4. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Rendimiento declarado con decodificacion especulativa MTP en contexto de 1 M: 357,5 tok/s en greedy y 2,167 tok/step en muestreo, sobre la RTX PRO 6000 Blackwell.
- Latencia en `effort=max`: el autor informa de trazas de razonamiento de 8.031 a 8.873 caracteres en el problema del Blossom de Edmonds, sin latencias absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AikoKiss/NemoChonk-Nano-95B-A7B-ACI (v8) | 95,2 B totales / 6,7 B activos | 1 M | mistral-5-ecosystem-open-weight-license | Hugging Face, 162 descargas, 4 likes | Ajuste abliterated del Preview; datos de entrenamiento privados |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B totales / 6,7 B activos | 1 M | mistral-5-ecosystem-open-weight-license | Hugging Face, repositorio base | Stock; servido como referencia de comparacion |
| AikoKiss NemoChonk-Nano-95B-A7B-ACSI v7 | 95,2 B totales / 6,7 B activos | no disponible | licencia de linea ACSI | publicacion anterior del mismo autor | Con caidas de recursion y tiempos de espera en SMT y factoring segun el autor |
| Otros modelos de misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion suministrada |

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` no es una licencia abierta estandar; conviene revisar `LICENSE.md` antes de cualquier uso comercial, ya que el campo de metadatos figura como `other`.
- El modelo es "abliterated" y "uncensored": la eliminacion del comportamiento de rechazo implica riesgo elevado de generar contenido nocivo y requiere filtros en la capa de aplicacion.
- La sustitucion de pesos mediante proyeccion oblicua puede degradar la calibracion de la confianza y se asocia en la literatura a un mayor riesgo de alucinacion; el autor no publica tasas de alucinacion.
- La mayoria de reflejos asiaticos y alusiones a seguridad se limitan a las pruebas del autor, sin replicacion independiente.
- Los datos de entrenamiento, la composicion del conjunto y los scripts no son publicos (privados por el autor), lo que en dificultades auditar el modelo; es una gran limitacion de rigor tecnico para evaluacion o despliegue criticado.
- El tamano del checkpoint (506,4 GB) y los requisitos de memoria lo excluyen de entornos de consumo sin cuantizaciones no documentadas.
- No hay benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar edicion contra terceros.
- El aviso de la propia tarjeta de modelo indica que la version v8 corrige fallos de v7 en codigo y razonamiento, lo que sugiere fragilidad en las revisiones anteriores de la misma linea.

## Enlaces

- [Ficha del modelo en Hugging Face](https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACI)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Licencia (`LICENSE.md`) del repositorio](https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACI/blob/main/LICENSE.md)
- [Perfil del autor en Hugging Face](https://huggingface.co/AikoKiss)
- No se han encontrado articulos, papers, blogs ni demos adicionales en la informacion disponible.
