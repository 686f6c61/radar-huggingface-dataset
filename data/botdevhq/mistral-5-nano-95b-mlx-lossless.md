# botdevhq/Mistral-5-Nano-95B-MLX-Lossless

## Resumen

Mistral-5-Nano-95B-MLX-Lossless es un repack comunitario en formato MLX del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 95.000 millones de parametros totales y unos 7.000 millones activos por token (A7B), preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. Lo publica el usuario `botdevhq` como conversion independiente para Apple Silicon, no como lanzamiento oficial de Mistral.

El objetivo del repack es preservar bit a bit los pesos MXFP4/MXFP8 que usa el runtime propio de Mistral, de modo que el modelo completo quepa en la memoria unificada de Macs de 96 GB y 128 GB. El repositorio ocupa 61,9 GB en disco y unos 54,5 GiB cargados en modo solo texto. Incluye tokenizador Tekken v15 completo (vocabulario de 262.144 tokens) y soporte nativo de razonamiento y llamadas a herramientas.

Su relevancia actual es practica: permite ejecutar localmente un MoE de 95B con ventana de 1M de tokens en hardware Apple Silicon sin cuantizacion adicional destructiva, con decodificacion especulativa mediante un cabezal MTP de 3 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 4 capas FFN densas, expertos compartidos y cabezal MTP de 3 pasos |
| Parametros totales | 95B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A7B (aproximadamente 7B activos por token, segun el nombre del modelo) |
| Longitud de contexto | 1M tokens declarados; probado hasta 129K tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) y MXFP8 (112 tensores del spine); sin re-cuantizacion |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | safetensors en formato MLX (MXFP4/MXFP8); repo de 61,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 512 expertos enrutados, expertos compartidos, 4 capas FFN densas y un cabezal MTP (multi-token prediction) de 3 pasos que habilita decodificacion especulativa. Los pesos se almacenan en MXFP4 para todos los expertos enrutados y en MXFP8 para los 112 tensores del spine; el repack verifica que estos ultimos coinciden con lo que calcula `quantize_weight_to_mxfp8()` en carga, con diferencia maxima de 0,0 sobre 1.305.477.120 valores. No se poda ni se re-cuantiza nada.

El preentrenamiento fue conjunto entre Mistral AI y NVIDIA en el marco de la Nemotron Coalition. La model card no detalla numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO. El repositorio incluye tambien una torre de vision Pixtral de 3,11 GiB que el runtime `mlx-serve` omite cargar, por lo que la variante distribuida funciona solo con texto. Se convierte `tekken.json` a `tokenizer.json` y se genera `config.json` desde `params.json`.

## Capacidades

- Generacion de texto en 50 idiomas, incluidos espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi y varios idiomas indios.
- Razonamiento con esfuerzo configurable por peticion (`reasoning_effort` en niveles `low`, `high` y `max`) mediante etiquetas think.
- Llamadas a herramientas nativas con el formato `[TOOL_CALLS]` de Mistral, tanto en streaming como sin streaming.
- Ventana de contexto de 1M de tokens declarada; recuperacion de informacion verificada hasta 129K tokens.
- Decodificacion especulativa con cabezal MTP de 3 pasos, con aceptacion media de 1,14 tokens borrador por ronda (37,9% de los borradores).
- Tokenizacion Tekken v15 completa con 262.144 entradas de vocabulario.
- Modo solo texto: las peticiones de imagen devuelven HTTP 400 porque la torre Pixtral no se carga.
- Compatible con el servidor `botdevhq/mlx-serve` (v26.12.4-botdev.6) en los endpoints `/v1/chat/completions` y `/v1/completions`.

## Casos de uso

- Asistente de programacion local en Mac: con 80-138 tok/s en una M5 Ultra y soporte de tool calling, el modelo puede integrarse en editores o agentes de codigo que ejecuten pruebas en sandbox y devuelvan parches, sin enviar codigo a la nube.
- Analisis de documentos largos: la ventana de 1M tokens y la lectura de 129K tokens en 46,5 s permiten resumir o consultar contratos, informes o bases de codigo extensas manteniendo el contexto completo.
- Automatizacion de agentes multi-paso: el razonamiento con `reasoning_effort` ajustable y las llamadas a herramientas nativas lo hacen adecuado para pipelines que encadenan busquedas, calculos y escritura de ficheros.
- Atencion al cliente multilingue: los 50 idiomas soportados y el contexto largo permiten conversaciones multi-turno con historial extenso y derivacion a herramientas internas.
- Generacion de codigo en produccion con CI/CD: el endpoint `/v1/completions` sin plantilla de chat sirve para autocompletado de codigo, y el soporte de tool calling permite orquestar tareas de revision o generacion de tests.
- Procesamiento de datos estructurados: las tareas de razonamiento JSON del conjunto de pruebas del autor (3 de 12 tareas) indican utilidad para extraccion y transformacion de datos con esquemas estrictos.
- Investigacion sobre MoE y decodificacion especulativa: el repack conserva los pesos originales bit a bit, lo que lo convierte en una base reproducible para estudiar MTP, enrutamiento de expertos y cuantizacion MXFP4/MXFP8 en Apple Silicon.
- Despliegue air-gapped en estaciones de trabajo: al caber en 96 GB de memoria unificada sin swapping, es viable en entornos sin conexion donde no se permite inferencia en la nube.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en una Mac de 256 GB con M5 Ultra, con cache de prompt desactivada y `mlx-serve` v26.12.4-botdev.6. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Prueba (M5 Ultra 256 GB, cache off) | Resultado |
|---|---|
| Tiempo de arranque (MTP off / on) | 6,1 s / 5,1 s |
| Memoria wired tras carga / pico | 57,9 GiB / 59,7 GiB |
| Swapping (pageouts / swapouts) | 0 / 0 |
| Una peticion, MTP off (Python / completado / prosa / razonamiento) | 80,4 / 79,7 / 79,6 / 80,0 tok/s |
| Una peticion, MTP on (mismos cuatro) | 122,7 / 138,4 / 111,8 / 125,4 tok/s (mediana 124,0 vs 79,9; 1,55x) |
| 4 peticiones simultaneas (total / cada una) | 220,8 / 58,2 tok/s |
| 8 peticiones simultaneas (total / cada una) | 288,2 / 38,6 tok/s |
| Recuperar un dato plantado a 4K tokens | Aprobado, lectura a 3.712 tok/s (1,10 s) |
| Recuperar un dato plantado a 32K tokens | Aprobado, lectura a 4.042 tok/s (8,11 s) |
| Recuperar un dato plantado a 129K tokens | Aprobado, lectura a 2.842 tok/s (46,48 s) |
| Suite de 12 tareas (codigo, razonamiento, herramientas) con esfuerzo high / low | 10/12 / 11/12 |
| Formato de prompt frente al encoder de referencia de Mistral | 7/7 recuentos de tokens coinciden; tool calls correctas con y sin streaming |

Con mas de una peticion decodificando, el MTP queda practicamente inactivo, por lo que las filas de 4 y 8 peticiones corresponden a decodificacion por lotes sin especulacion.

## Requisitos de hardware

- VRAM/memoria unificada: 54,5 GiB cargados en modo texto; 57,9 GiB wired tras carga y 59,7 GiB de pico durante decodificacion con 8 peticiones.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o 128 GB (objetivo declarado). Solo se ha probado en una Mac de 256 GB con M5 Ultra; no hay mediciones en 96 GB ni 128 GB.
- Encaje en consumer: si, en Macs de 96 GB y superiores segun el calculo del autor (por debajo del limite GPU por defecto de unos 72 GiB en un Mac de 96 GB), aunque no esta verificado experimentalmente. En GPUs NVIDIA no aplica directamente porque el formato es MLX.
- Opciones de despliegue: `botdevhq/mlx-serve` (v26.12.4-botdev.6) sobre macOS 26.2+ con Xcode 26.2+ y Metal Toolchain. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repack.
- Almacenamiento: unos 70 GB libres en SSD NVMe interno.
- Latencia y throughput: 80,4 tok/s con MTP off y 122,7-138,4 tok/s con MTP on en una peticion; 288,2 tok/s agregados con 8 peticiones. Lectura de prompt a 2.842-4.042 tok/s. En chips M3, M4 y M5 Max se espera menor velocidad por menor ancho de banda de memoria, sin cifras medidas.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con otros modelos. La unica referencia interna es el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que este repack hereda arquitectura, parametros y licencia, diferenciandose en el formato (MLX con pesos MXFP4/MXFP8 sin re-cuantizar) y en el runtime de despliegue (`mlx-serve` en Apple Silicon).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-95B-MLX-Lossless (este) | 95B totales / A7B activos | 1M (probado 129K) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / A7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, formato original de Mistral |

## Limitaciones y advertencias

- Conversion comunitaria no oficial: no esta afiliada ni respaldada por Mistral AI ni por NVIDIA.
- Solo texto: la torre de vision Pixtral de 3,11 GiB permanece en los ficheros pero no se carga; las peticiones de imagen devuelven HTTP 400.
- No se puede recuperar el spine original en BF16 porque el fichero de recuperacion de 1,1 GiB no esta incluido en `main`.
- Probado unicamente en una Mac de 256 GB con M5 Ultra; el encaje en 96 GB y 128 GB es una estimacion, no una medicion.
- Rendimiento en M3, M4 y M5 Max no medido; se espera inferior por menor ancho de banda de memoria.
- Con decodificacion por lotes de mas de una peticion, el MTP queda inactivo y se pierde la aceleracion especulativa.
- La model card no documenta sesgos conocidos, tasa de alucinacion ni detalles del dataset de entrenamiento.
- La licencia `mistral-5-ecosystem-open-weight-license` es de categoria "other"; deben revisarse sus terminos en `LICENSE.md` antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado; el tamano de pesos y los requisitos de memoria deben tomarse de las mediciones del autor, no inferirse del nombre.
- Requiere macOS 26.2+, Xcode 26.2+ con Metal Toolchain y unos 70 GB de SSD libre, lo que limita su despliegue fuera del ecosistema Apple.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-Lossless
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime de inferencia: https://github.com/botdevhq/mlx-serve
- Guia de instalacion y seleccion de hardware: https://bot.dev/local
