# laion/humaneness-music-ears

## Resumen

Humaneness Music EARS 1.0 (`laion/humaneness-music-ears`) es un modelo de evaluación musical y reward model multilingüe desarrollado por LAION. Se construye sobre el backbone congelado `laion/clap2-medium-audioxl-s1B` (CLAP2-M) y añade 36 cabezales MLP compactos destilados que predicen más de 575 señales de evaluación musical en una única pasada forward de aproximadamente 25 ms en GPU.

El modelo resuelve un problema práctico: unificar en una sola inferencia métricas que normalmente requieren varios sistemas independientes (calidad de producción, detección de artefactos, estética, género, emoción, expresividad vocal y recompensa para RLHF/DPO). Incluye además calibración empírica de dominio musical (z-scores y percentiles sobre 47.359 canciones limpias de 479 subgéneros) y un guardián de limpieza local con ventana deslizante de 3 segundos.

Es relevante ahora porque el ecosistema de generación musical abierta (Humaneness-Jukebox 1.0) necesita reward models reproducibles y auditables para entrenamiento con RLHF/DPO y filtrado de corpus a gran escala, sin depender de descargas externas: todo el paquete (~1,02 GB) está autocontenido en un único repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone CLAP2-M (NaFlexViT, block-12) congelado + 36 cabezales MLP compactos destilados (~32,8k–36,1k parámetros por cabeza) |
| Parametros totales | Backbone CLAP2-M (612 MB en disco, parámetros exactos no disponibles) + 36 cabezales nuevos (2,60 MB BF16); suite completa de cabezales ~15,5 MB |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No aplica (modelo de audio; ventana deslizante local de 3 s para el guardián de limpieza) |
| Tipos de cuantizacion | BF16 (cabezales y pesos); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles (la calibración incluye 4.750 pistas de estudio en 19 idiomas) |
| Licencia | MITNC-1.1 (cabezales y calibración); backbone CLAP2-M Apache-2.0; ensemble de estética 497 subgéneros CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo congela el backbone `CLAP2-M` (`laion/clap2-medium-audioxl-s1B`) y extrae dos representaciones en una sola pasada forward: la proyección contrastiva estándar de 640 dimensiones (`emb_640`) y estadísticas de la última capa oculta del bloque 12 del NaFlexViT (`last_hidden_stats`: media enmascarada + desviación típica + máximo, 1920 dimensiones, más `last_hidden_attn` de 640 dimensiones). Sobre estas representaciones operan 36 cabezales MLP compactos (~32,8k–36,1k parámetros cada uno) que producen más de 575 señales simultáneas.

El entrenamiento de los cabezales emplea destilación, con datos y metodología orientados a RLHF y DPO; las etiquetas provienen de sistemas como SongEval, Audiobox, DNSMOS y clasificadores de emoción, género y artefactos. La calibración de dominio musical se construyó empíricamente sobre N = 47.359 clips musicales limpios sin aumento, que cubren 479 de 497 subgéneros (32.330 pistas multiplataforma + 10.279 pistas estratificadas por subgénero + 4.750 pistas de estudio en 19 idiomas). El modelo incluye una taxonomía Macro-Género verificada de 497 → 30 clases con vectores de calibración de priors. No se disponibles más detalles sobre número de tokens de entrenamiento ni composición exacta del dataset.

## Capacidades

- Evaluación musical todo-en-uno en una sola pasada forward: 575+ señales de calidad, estética, género, afecto y recompensa.
- Reward model para RLHF y DPO en pipelines de generación musical.
- Detección de artefactos y guardián de limpieza localizado con ventana deslizante de 3 segundos.
- Clasificación de género con taxonomía macro de 30 clases derivada de 497 subgéneros.
- Reconocimiento de emoción, expresividad vocal y puntuaciones de "humaneness" (vulnerability, genuineness, ranting).
- Evaluación de calidad de producción y estética (métricas Audiobox PQ, SongEval, DNSMOS).
- Salidas calibradas con tres valores por cabeza: score nativo, z-score de dominio musical y percentil empírico (0–100).
- Representaciones duales (embeddings contrastivos de 640-D y estadísticas ocultas de 1920-D) reutilizables para tareas derivadas.
- No soporta generación de texto, tool calling ni razonamiento agéntico: es un evaluador/classificador de audio, no un LLM.

## Casos de uso

- Reward model en RLHF/DPO para generadores musicales: las puntuaciones calibradas (`humaneness_music_score`, `songeval_overall`) permiten construir funciones de recompensa escalares y comparables entre lotes, sin necesidad de normalización manual.
- Filtrado de corpus a gran escala (millones de pistas): una única pasada de ~25 ms por canción permite descartar artefactos y ordenar por calidad de producción en pipelines de curación de datos.
- Evaluación automática de modelos generativos frente a un arena de referencia: la suite de cabezales cubre métricas de calidad, estética y género comparables con los benchmarks publicados por el ecosistema Humaneness-Jukebox.
- Auditoría de una canción individual con calibración interpretable: los percentiles (p. ej., `audiobox.PQ` 8,40 = Top 9%) permiten a equipos no expertos interpretar rápidamente el resultado.
- Control de calidad en producción de música sintética: el guardián de limpieza de 3 s localiza tramos problemáticos (clipping, artefactos) en una pista de 60 s.
- Clasificación y taxonomía de catálogos musicales: la taxonomía de 30 macro-géneros y 497 subgéneros permite etiquetar bibliotecas completas para sistemas de recomendación.
- Investigación en expresividad vocal y emoción: los cabezales `genuineness`, `vulnerability` y de reconocimiento emocional aportan señales específicas para estudiar interpretación vocal.
- Evaluación comparativa de sistemas de generación dentro de un benchmark multi-género (24 géneros × 17 sistemas según la documentación del ecosistema).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia una auditoría sobre el "24-Genre × 17-System Benchmark Arena" del espacio Humaneness-Jukebox, pero no se proporcionan números concretos de comparación.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa ~1,02 GB; el backbone CLAP2-M (612 MB) y los 36 cabezales (2,60 MB BF16) caben holgadamente en 2–3 GB de VRAM en BF16. No se documentan estimaciones oficiales de VRAM.
- GPU recomendadas: el rendimiento reportado (~25 ms por pasada forward, ~2.400× tiempo real para una canción de 60 s) está medido en una RTX 3090, que es una GPU de consumo; GPUs de datacenter (A100, H100) no se mencionan en la documentación.
- Cabe sin problemas en GPU de consumo: RTX 3090 sí; por tamaño (unos pocos GB en BF16) es esperable que quepa en GPUs consumer con 6–8 GB o más, aunque no hay cifras oficiales para modelos concretos.
- Opciones de despliegue: librería `open_clip`, con API `HumanenessMusicEars.from_pretrained("laion/humaneness-music-ears")`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas de texto y no aplican a este evaluador de audio).
- Latencia y throughput: ~25 ms por pasada forward en GPU (RTX 3090), ~2.400× tiempo real para una pista de 60 s.
- Ventaja de despliegue: repositorio autocontenido (~1,02 GB), sin descargas externas necesarias.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humaneness Music EARS 1.0 | Evaluador/reward musical multifunción | CLAP2-M congelado | Ventana deslizante 3 s | MITNC-1.1 (cabezales) | HF, autocontenido ~1,02 GB |
| `laion/clap2-medium-audioxl-s1B` | Embeddings audio-texto (CLAP2) | CLAP2-M | No disponible | Apache-2.0 | HF |
| Humaneness-Jukebox 1.0 | Ecosistema de generación musical abierta | No disponible | No disponible | No disponible | HF |
| SongEval / Audiobox / DNSMOS | Métricas especializadas individuales | Diversos | No disponible | No disponible | Herramientas externas |

No se dispone de datos comparativos de rendimiento entre alternativas; los sistemas citados (SongEval, Audiobox, DNSMOS) se emplean como fuentes de etiquetas en el entrenamiento de los cabezales, pero no como modelos comparables en una misma tarea de evaluación unificada.

## Limitaciones y advertencias

- Modelo de evaluación y clasificación: no genera música ni texto; no debe usarse fuera de tareas de puntuación de audio.
- Las puntuaciones crudas de diferentes cabezales viven en escalas muy distintas (0–10, 1–5, 0–6); es imprescindible usar la calibración (`z_music`, `percentile_music`) para interpretar resultados y evitar comparaciones directas entre escalas nativas.
- La calibración se construyó sobre 47.359 canciones limpias y cubre 479 de 497 subgéneros; los 18 subgéneros restantes no están representados en la referencia y sus percentiles deben interpretarse con cautela.
- Las métricas de calidad y estética (SongEval, Audiobox PQ) son predicciones destiladas de otros sistemas; heredan sus sesgos y errores, y no son medidas objetivas independientes de calidad musical.
- Licencia MITNC-1.1 con restricciones no comerciales (según el nombre de licencia `mitnc-1.1`); revisar el archivo LICENSE antes de usar en producción o cualquier uso comercial.
- Licencias heterogéneas dentro del repositorio: cabezales MITNC-1.1, backbone Apache-2.0 y ensemble de estética CC-BY-4.0; comprobar compatibilidades en uso derivado.
- El modelo no documenta sesgos conocidos ni cobertura lingüística específica; los idiomas soportados figuran como no disponibles.
- La evaluación automática de música genera puntuaciones subjetivas (afecto, estética) que pueden alucinar o puntuar de forma inconsistente en géneros poco representados; no debe usarse como único criterio de decisión en producción.
- La ventana deslizante de limpieza de 3 s puede no detectar artefactos transitorios muy breves que queden entre ventanas.
- Los datos de benchmark y comparativas no están publicados en la información disponible; cualquier decisión de despliegue debería validarse con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/laion/humaneness-music-ears
- Modelo base: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Ecosistema Humaneness-Jukebox: https://huggingface.co/laion/Humaneness-Jukebox-1.0
- Benchmark Arena (Space): https://huggingface.co/spaces/laion/humaneness-jukebox#benchmark-24g
- Papers referenciados en tags: arxiv:2611.11592, arxiv:2505.10793, arxiv:2502.05139, arxiv:2110.01763 (enlaces directos no disponibles en la información proporcionada)
- LICENCIA: archivo `LICENSE` en el repositorio (MITNC-1.1)
