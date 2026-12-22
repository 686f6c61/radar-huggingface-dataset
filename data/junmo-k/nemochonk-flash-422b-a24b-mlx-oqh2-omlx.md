# junmo-k/NemoChonk-Flash-422B-A24B-MLX-oQh2-omlx

## Resumen

NemoChonk-Flash-422B-A24B-MLX-oQh2-omlx es una conversión del modelo Mistral NemoChonk-Flash-422B-A24B-Preview a formato nativo de oMLX, una librería de inferencia para Apple Silicon. El trabajo lo publica el usuario junmo-k a partir de una cuantización oQh2 de MrKingLollipop, y añade de vuelta la torre de visión del modelo base, de modo que el paquete resultante acepta entradas de imagen y texto.

El modelo es un Mixture of Experts de 422.000 millones de parámetros totales con 24.000 millones activos por token, según la nomenclatura del identificador. La conversión no recuantiza los pesos: los expertos enrutados conservan el formato oQh v1 de 2 bits con rotación de Walsh-Hadamard y bloques de 256. El repositorio ocupa 117,6 GB (109,6 GiB en la rama `main` con visión; 106,4 GiB en `text-only`).

Su relevancia es práctica: permite ejecutar un MoE de este tamaño en un Mac con memoria unificada suficiente mediante `omlx serve`, con decodificación de 75 tok/s medidas en un M5 Ultra y soporte de caché de prefijo. No es un modelo pensado para GPU convencionales, sino para estaciones Apple Silicon de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión; 52 capas y 1 capa MTP según la carga en oMLX |
| Parametros totales | 422B (según el identificador; recuento no verificado) |
| Parametros activos | 24B (según el identificador; recuento no verificado) |
| Longitud de contexto | No disponible de forma explícita; se han probado tareas needle de 32K y 128K |
| Tipos de cuantizacion | oQh v1 de 2 bits en expertos enrutados (Walsh-Hadamard, bloque 256); torre de visión en BF16 sin cuantizar |
| Idiomas soportados | No disponibles; se han probado tareas en coreano |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`LICENSE.md`) |
| Formato de pesos | safetensors (MLX), 74 módulos oQh, 1.892 parámetros |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de 52 capas más una capa MTP (multi-token prediction), con dimensión oculta de 5632 según el proyector de visión. Los expertos enrutados se mantienen en el formato oQh v1 de 2 bits del repositorio fuente, con rotación de Walsh-Hadamard y bloques de 256; no se ha recuantizado nada en esta conversión. La torre de visión procede del shard `consolidated-00013-of-00013.safetensors` del modelo base y se almacena en BF16 (3,16 GiB).

Los cambios respecto al repositorio fuente son estructurales: prefijo `language_model.`, renombrado de `mlp.experts` a `mlp.switch_mlp`, división de `indexer.wk_weights_proj` [136, d] en `wk` [128, d] y `weights_proj` [8, d] (orden de filas inferido por la distribución de normas, no documentado por la fuente), configuración anidada `text_config` y ficheros de tokenizer idénticos byte a byte a los del release NemoChonk Nano. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (esfuerzo por defecto en las mediciones).
- Generación de código: 21/24 en tareas de código de una suite privada de 30 tareas.
- Tool calling: 18/18 en la misma suite.
- Capacidades multilingües, con coreano verificado a 18/18.
- Contexto largo: 6/6 en tareas needle de 32K y 128K.
- Visión: OCR de recibos y lectura de gráficos de barras (6/6); también comprobaciones simples de color en imágenes.
- Multi-token prediction (MTP) activado en las mediciones.
- Caché de prefijo: 4.662 de 4.663 tokens reutilizados en una segunda petición idéntica de 4,7K tokens.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling fiable (18/18 en la suite) y caché de prefijo que reduce el tiempo hasta el primer token de 4,15 s a 0,15 s en peticiones repetidas, lo que abarata los system prompts largos.
- Análisis de documentos con imágenes: la torre de visión en BF16 permite extraer datos de recibos y gráficos; combinado con el contexto de 128K probado, sirve para procesar informes extensos con figuras.
- Generación de código en producción: el rendimiento de 21/24 en tareas de código y el soporte de tool calling lo hacen apto para asistentes de código integrados en pipelines, siempre que se acepte la latencia de un Mac de gama alta.
- Razonamiento sobre contexto largo: las pruebas needle a 32K y 128K indican uso viable en resumen y QA sobre repositorios o contratos extensos.
- Despliegue local en Apple Silicon: con `omlx serve` y 118 GB de memoria unificada, un equipo M5 Ultra puede servir el modelo sin GPU dedicada, útil para entornos con requisitos de privacidad.
- Investigación en cuantización extrema: el formato oQh de 2 bits con rotación de Walsh-Hadamard permite estudiar el impacto de la cuantización agresiva en MoE de gran escala.
- Asistencia multilingüe en coreano: los resultados 18/18 en coreano lo hacen adecuado para aplicaciones en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos en la información disponible. Las únicas mediciones son de una suite privada de 30 tareas (3 muestras cada una, 90 ejecuciones, evaluadores regex/exact, no es un benchmark público) y de rendimiento en un M5 Ultra con oMLX 0.8.7:

| Categoría | Aciertos |
|---|---|
| Código (8 tareas) | 21/24 |
| Tool calling (6) | 18/18 |
| Coreano (6) | 18/18 |
| Razonamiento (6) | 18/18 |
| Contexto largo, needle 32K y 128K (2) | 6/6 |
| Visión: OCR de recibo, gráfico de barras (2) | 6/6 |

| Métrica de rendimiento | Resultado |
|---|---|
| Tiempo de carga | 15-16 s (caché de disco caliente) |
| Decodificación, petición única, muestreo recomendado | mediana 75,0 tok/s (rango 70,1-84,0; 4 prompts × 6 ejecuciones, 512 tokens) |
| Decodificación greedy, mismo sesión, alternado ABBA | mediana 76,2 tok/s |
| Prefill | 29.528 tokens a 1.749 tok/s |
| Caché de prefijo | 4.662/4.663 tokens; TTFT de 4,15 s a 0,15 s |

## Requisitos de hardware

- Memoria: aproximadamente 118 GB de memoria unificada para los pesos (114 GB en la rama `text-only`) más la caché KV.
- Hardware probado: Apple Silicon M5 Ultra; no se han probado otras configuraciones.
- GPU convencionales: no disponible; el formato MLX y el tamaño de 118 GB lo descartan para consumer GPU como RTX 4090 (24 GB) o incluso A100/H100 de 80 GB en una sola tarjeta.
- Despliegue: `omlx serve --model-dir /path/to/models` con oMLX 0.8.7 o superior (probado en el commit `ac72c2f80` de jundot/omlx sin parches locales). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación mediana de 75 tok/s y prefill de 1.749 tok/s en M5 Ultra; tiempo de carga de 15-16 s con caché de disco caliente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks públicos ni de especificaciones de modelos comparables en la información proporcionada. La única referencia directa es el repositorio fuente:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-MLX-oQh2-omlx (este) | 422B totales / 24B activos (según identificador) | No disponible (probado a 128K) | Mistral 5 Ecosystem Open-Weight License | MLX safetensors, oQh 2 bits |
| MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-oQh2 | 422B / 24B (según identificador) | No disponible | Mistral 5 Ecosystem Open-Weight License | MLX safetensors, oQh 2 bits; solo texto |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B (según identificador) | No disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales con torre de visión |

## Limitaciones y advertencias

- El orden de filas de `indexer.wk_weights_proj` se infirió por la distribución de normas; el autor advierte explícitamente de que los resultados de calidad son consistentes con esa inferencia, pero no constituyen una prueba.
- Debilidad conocida: en una ejecución previa de 13 tareas, un puzzle de consonantes iniciales en hangul hizo que el modelo razonara hasta el límite de 16.384 tokens sin responder, en dos ocasiones.
- Las completaciones son largas en general (mediana de unos 550 tokens en la suite), lo que incrementa el coste y la latencia en producción.
- Los recuentos de parámetros (422B/24B) proceden del identificador y no están verificados; no deben usarse para inferir VRAM.
- Los benchmarks son de una suite privada con evaluadores regex/exact, no un benchmark público; no son comparables con MMLU, HumanEval o GSM8K.
- La licencia Mistral 5 Ecosystem Open-Weight License exige leer la sección 2 antes de usar el modelo en un servicio alojado o a escala de gran empresa.
- Requiere Apple Silicon con unos 118 GB de memoria unificada; no es desplegable en GPU convencionales ni en equipos con menos memoria.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación más allá de lo indicado.
- El modelo base es un preview y la conversión tiene pocas descargas y un único like; el soporte de la comunidad es mínimo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/junmo-k/NemoChonk-Flash-422B-A24B-MLX-oQh2-omlx
- Repositorio fuente de la cuantización: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-oQh2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- oMLX: https://github.com/jundot/omlx
- Licencia: `LICENSE.md` incluido en el repositorio
