# laion/Humaneness-Jukebox-1.0

## Resumen

Humaneness Jukebox 1.0 es un modelo de generación de música texto-a-audio de pesos abiertos publicado por LAION, construido como un ajuste fino del checkpoint ACE-Step 1.5 XL de ACE-Music. Resuelve el problema de generar canciones completas, con voces y letras, a partir de una indicación textual, cubriendo 19 idiomas y géneros que van del piano clásico o el jazz vocal sin batería al synth-pop de los ochenta, el rap clásico o el metal con banda completa. Su relevancia actual radica en que ofrece calidad declarada de estudio (masters estéreo a 48 kHz) bajo una licencia permisiva con cláusula anti-captura (MITNC-1.1), algo poco habitual en modelos musicales de alta fidelidad.

El sistema empareja dos componentes alineados conjuntamente: un modelo de lenguaje semántico de 4,2B parámetros que opera a 5 Hz y planifica tonalidad, compás, melodía, arreglo, relevos entre voces de dueto y prosodia lírica multilingüe como tokens discretos; y un Diffusion Transformer de 4,17B parámetros que renderiza esa composición en audio estéreo de 48 kHz. El repositorio ocupa 18,3 GB y, según la model card, el conjunto puede ejecutarse en una única GPU de consumo de 16–24 GB.

La ficha se basa en la información disponible en el repositorio de Hugging Face (model card, etiquetas y metadatos); no hay datos públicos sobre volúmenes de entrenamiento ni resultados de benchmarks estándar de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida en dos etapas: LM semántico de 4,2B a 5 Hz (compositor de tokens discretos) + Diffusion Transformer de 4,17B con Rectified Flow Matching (60 pasos) y VAE Oobleck a 48 kHz |
| Parámetros totales | Aproximadamente 8,37B en conjunto (4,2B LM + 4,17B DiT) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el checkpoint incluido se describe como `dit_full_bf16.pt`, precisión bf16) |
| Idiomas soportados | 19: en, de, fr, es, nl, ru, uk, vi, ja; zh, ko, pt, it, pl, ro, cs, el, th, id |
| Licencia | MITNC-1.1 (MIT + No Capture License; `LicenseRef-MITNC-1.1`) |
| Formato de pesos | safetensors y PyTorch (`dit_full_bf16.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nativa a 5 Hz de ACE-Step 1.5 XL. El componente `lm_4b/` (4,2B) actúa como compositor semántico: genera tokens discretos a 5 Hz que codifican tonalidad, métrica, melodía, disposición instrumental, transiciones entre vocalistas en duetos y prosodia de las letras en los 19 idiomas. El componente `dit/dit_full_bf16.pt` (4,17B) toma esa composición semántica y la traduce a audio mediante Rectified Flow Matching en 60 pasos, con dos innovaciones declaradas: *Decoupled LM-vs-DiT Prompting* (indicaciones diferentes para el LM y para el DiT) y *Text-Slice-Only Negative CFG* (CFG negativo aplicado solo a los fragmentos de texto). La decodificación final a 48 kHz estéreo se realiza con un VAE Oobleck.

El entrenamiento parte del modelo base ACE-Step/Ace-Step1.5 y se describe como un ajuste fino con DPO (Direct Preference Optimization), según las etiquetas del repositorio. No se especifican en la información disponible el número de tokens de audio, la composición del dataset ni los detalles del proceso de preferencias. La resolución de la inferencia se documenta con recetas explícitas por género que fijan escalas de CFG (`cs`, `gs`, `neg`) y una puntuación de escucha verificada. La CLI incluida ejecuta el LM, libera la VRAM y renderiza después con el DiT y el VAE.

## Capacidades

- Generación de canciones completas a partir de texto, con estructura de canción, arreglo instrumental y voces.
- Generación de letras cantadas en 19 idiomas, con control de prosodia y de idioma de la voz.
- Duetos y relevos entre múltiples voces (por ejemplo, musical teatral).
- Cobertura de géneros acústicos y electrónicos: jazz vocal, piano clásico, ópera, metal, rap, synth-pop, música teatral, bandas sonoras de fantasía y de terror.
- Control fino mediante indicaciones desacopladas para el LM y el DiT y parámetros de CFG (`cs`, `gs`, `neg`).
- Render estéreo a 48 kHz con cadena VAE incluida.
- Recetas reproducibles en `recipes.jsonl` y libro de indicaciones (`PROMPTING_COOKBOOK.md`) con ejemplos por género e idioma.
- Capacidad de texto-a-audio en el pipeline `text-to-audio` de Hugging Face.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso; el modelo es de dominio específico musical.

## Casos de uso

- Producción musical independiente: un artista puede generar maquetas de canciones completas con letra y voz en su idioma a partir de una descripción textual, evitando sesiones de estudio para validar ideas de arreglo.
- Bandas sonoras para audiovisual: las recetas de puntuación orquestal (fantasía, terror) permiten generar piezas de fondo de 48 kHz aptas para montaje, ajustando intensidad y dinámica mediante los parámetros de CFG.
- Localización musical multilingüe: el soporte de 19 idiomas permite generar versiones en español, alemán, japonés, etc. de un mismo concepto, útil en publicidad y doblaje de canciones.
- Generación de jingles y música de fondo para plataformas: la licencia MITNC-1.1 y los pesos abiertos facilitan integrar el modelo en servicios web con control de captura de datos.
- Educación musical: el LM semántico explicita tonalidad, compás y arreglo, lo que permite estudiar cómo se estructura una composición y comparar variantes de indicación.
- Investigación en modelos generativos: el emparejamiento LM+DiT con prompts desacoplados y CFG restringido a texto es un caso de estudio reproducible, con código de entrenamiento e inferencia publicado.
- Prototipado de contenido para videojuegos: música adaptativa por género y estado de ánimo generada bajo demanda en tiempo de compilación de contenido, sin dependencias de catálogos con licencia restrictiva.

## Benchmarks y rendimiento

La model card no proporciona resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K u otros), ya que el modelo no es de lenguaje general. Los únicos datos de evaluación disponibles son puntuaciones de escucha humanas ("Ear Score") y del modelo acústico AudioBox PQ sobre diez pistas verificadas:

| Género | Ear Score | AudioBox PQ | Receta |
|---|---:|---:|---|
| Jazz vocal | 8,8/10 | 7,79 | `cs=0.36`, `gs=4.3`, `neg=0.16` |
| Heavy metal | 9,2/10 | 7,54 | `cs=0.52`, `gs=4.6`, `neg=0.18` |
| Ópera / clásico solo | 9,2/10 | 8,10 | `cs=0.46`, `gs=3.9`, `neg=0.0` |
| Dueto teatral | 9,5/10 | 8,18 | `cs=0.52`, `gs=4.5`, `neg=0.15` |
| Synth-pop de los 80 | 9,4/10 | 8,32 | `cs=0.52`, `gs=4.4`, `neg=0.14` |
| Rap clásico | 9,0/10 | 8,24 | `cs=0.55`, `gs=5.0`, `neg=0.25` |
| Piano clásico (Mozart) | 9,0/10 | 8,03 | `cs=0.5`, `gs=5.0`, `neg=0.18` |
| Piano clásico (Beethoven) | 9,1/10 | 7,78 | `cs=0.58`, `gs=5.1`, `neg=0.22` |
| Banda sonora de fantasía | 8,6/10 | 8,03 | `cs=0.52`, `gs=4.9`, `neg=0.0` |
| Banda sonora de terror | 9,4/10 | 7,82 | `cs=0.5`, `gs=4.5`, `neg=0.28` |

La media de Ear Score declarada para estas diez pistas es de 9,12/10. No se han publicado resultados de benchmarks comparativos con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16–24 GB para ejecutar el LM de 4,2B y el DiT de 4,17B en bf16 en serie, con liberación intermedia de VRAM, según la model card.
- GPU recomendadas: una única GPU de consumo de 16–24 GB (p. ej. RTX 4080/4090 de 16–24 GB); no se documentan requisitos para A100/H100.
- Cabe en GPU de consumo: sí, según la model card, en tarjetas de 16–24 GB.
- Opciones de despliegue: CLI propio (`code/infer_humaneness_jukebox.py`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el render utiliza 60 pasos de Rectified Flow Matching y un VAE a 48 kHz, sin tiempos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Humaneness Jukebox 1.0 | ~8,37B (LM 4,2B + DiT 4,17B) | No disponible | MITNC-1.1 | Pesos abiertos en HF | 19 idiomas, 48 kHz, ajuste fino con DPO |
| ACE-Step/Ace-Step1.5 | No disponible | No disponible | No disponible | Pesos abiertos en HF | Modelo base de este ajuste |
| Otros modelos texto-a-música abiertos | No disponible | No disponible | No disponible | No disponible | Sin datos comparativos en la información disponible |

No se dispone de datos de rendimiento comparable con otros modelos de texto-a-música en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: el LM semántico puede generar letras o prosodias incoherentes, especialmente fuera de los géneros e idiomas de las recetas verificadas; la model card incluye una "cure" específica para problemas de ruido blanco detectados en alemán.
- Sesgos: probable sesgo hacia los géneros y voces presentes en el dataset de ajuste, no documentado; la cobertura de lenguas tiene dos niveles (9 de prioridad alta y 10 de cobertura completa), lo que sugiere calidad desigual.
- Limitaciones de idioma: 19 idiomas declarados, pero no hay evaluación pública de calidad por idioma más allá de las muestras incluidas.
- Licencia: MITNC-1.1 incluye una cláusula de "No Capture" (prohibición de captura), por lo que el uso comercial y el entrenamiento de modelos derivados pueden estar restringidos; consultar el archivo `LICENSE` verbatim antes de integrar en producción.
- Calidad: las puntuaciones de escucha provienen de auditorías propias y de un modelo acústico (AudioBox), no de una evaluación independiente.
- Sin cuantizaciones publicadas: el repositorio entrega pesos en bf16 (`dit_full_bf16.pt`); no se documentan versiones GGUF ni de menor precisión.
- Sin datos de latencia, contexto o dataset de entrenamiento, la viabilidad en producción debe validarse empíricamente.
- No ofrece soporte de tool calling ni integración agéntica; es un modelo de dominio específico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/laion/Humaneness-Jukebox-1.0
- Space con galería interactiva y manual de indicaciones: https://huggingface.co/spaces/laion/humaneness-jukebox
- Libro de indicaciones: `PROMPTING_COOKBOOK.md` (en el repositorio)
- Guía de entrenamiento e inferencia: `TRAINING_HOWTO.md` (en el repositorio)
- Recetas en formato JSONL: `recipes.jsonl` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
- Modelo base: https://huggingface.co/ACE-Step/Ace-Step1.5
- Código de inferencia: `code/infer_humaneness_jukebox.py` (en el repositorio)
