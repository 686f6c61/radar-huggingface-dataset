# EryriLabs/EryriLabs-cymraeg-30B-GGUF

## Resumen

EryriLabs Cymraeg 30B es un ajuste fino en galés del modelo base Muse-Glimmer-30B de Meta (licencia Apache 2.0), desarrollado por Dwain Barnes (EryriLabs). El objetivo es obtener prosa fluida en galés en múltiples registros, con mutaciones consonánticas (*treigladau*) naturales, terminología del sector público galés y un uso consistente de los registros `ti`/`chi`. La versión publicada en este repositorio es una cuantización GGUF `Q4_K_M` de 16,9 GB, pensada para ejecutarse en una única GPU de 24 GB.

El modelo cuenta con 27.854.794.240 parámetros en los metadatos del Hub y soporta los idiomas galés (`cy`) e inglés (`en`). Su entrenamiento se organizó en tres fases (preentrenamiento continuado, SFT y optimización de preferencias RPO) usando únicamente datos abiertos permisivos. Es relevante porque cubre un hueco poco atendido: modelos abiertos con calidad específica en galés, un idioma de bajos recursos, ejecutables en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse-Glimmer-30B; arquitectura concreta no especificada) |
| Parámetros totales | 27.854.794.240 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 65.536 tokens (verificado con `-c 65536` en llama.cpp); 16.384 en el quickstart |
| Tipos de cuantización | GGUF `Q4_K_M` (16,9 GB) y `Q8_0` (29,6 GB); cuantizado con llama.cpp b12065 |
| Idiomas soportados | Galés (`cy`) e inglés (`en`) |
| Licencia | Apache 2.0 (sujeta a `USAGE_POLICY.md` del modelo base de Meta y con archivo `NOTICE`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base Muse-Glimmer-30B en la información disponible. El proceso de ajuste fino se dividió en tres etapas:

1. **Preentrenamiento continuado en galés (CPT):** 15,5 millones de tokens empaquetados en bloques de 1.536 tokens, con decontaminación por n-gramas de 10 contra CymraegBench, sobre 10 dominios galeses limpios (Gobierno de Gales, Senedd, Gobierno del Reino Unido en galés, prosa del sector público, memorias de traducción, información al paciente del NHS/Cwm Taf, transcripciones habladas del norte y del sur, y TermCymru). La perplejidad de validación en 10 dominios cayó un 25,1 % (de 5,59 a 4,19).
2. **SFT orientado a fluidez:** 3.617 filas conversacionales y de prosa en galés, estrictamente fuera de vocabulario (OOV-clean), sin salidas de APIs cerradas. Incluye prosa autogenerada con Glimmer (Apache 2.0), definiciones y ejemplos de TermCymru (OGL v3.0) y datos generados por reglas sobre mutaciones, sí/no, registro, expresiones idiomáticas y conversaciones multiturno.
3. **RPO con normalización de longitud (DPO + ancla NLL):** 744 pares de preferencia emparejados en longitud, combinando prosa galesa limpia frente a marcada y contrastes de mutaciones y registro `ti`/`chi` de OGL v3.0, con un 93,5 % de precisión de preferencia en validación.

Destaca el uso de datos exclusivamente permisivos: sin CC-BY-NC, sin CC-BY-SA y sin salidas sintéticas de APIs cerradas.

## Capacidades

- Generación de texto en galés e inglés, con foco en prosa galesa fluida y natural.
- Manejo de mutaciones consonánticas (*treigladau*) y de los registros `ti`/`chi`.
- Terminología del sector público galés y del ámbito sanitario (NHS/Cwm Taf).
- Razonamiento básico y matemáticas (mgsm-cy: 95,0 % en `Q4_K_M`).
- Conversación multiturno (el modelo se etiqueta como `conversational`).
- Compatible con endpoints y con `llama.cpp` (`llama-server`), incluyendo plantilla Jinja y control de esfuerzo de razonamiento (`--reasoning-effort`).
- Capacidad de resumen y definición de términos (ccc-crynhoi-dyfynnu: 96,7 %; ccc-priod-ddull: 90,6 %).
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- **Atención al cliente en galés:** el modelo puede gestionar conversaciones multiturno con un contexto de hasta 65.536 tokens, lo que permite mantener el historial completo de la interacción y respetar el registro `ti`/`chi` adecuado en cada caso.
- **Traducción y redacción de textos del sector público:** su entrenamiento con OGL v3.0 de Gobierno de Gales, Senedd y TermCymru lo hace adecuado para redactar comunicados, avisos y documentos administrativos con terminología consistente (BLEU de traducción de 60,71 en `Q4_K_M`).
- **Información al paciente en el ámbito sanitario:** entrenado con prosa de información al paciente del NHS/Cwm Taf, puede generar textos divulgativos y resúmenes de documentos clínicos en galés.
- **Generación de contenido editorial en galés:** con una puntuación de 85,0 % en `welsh-registers` y 64,0 % en `welsh-grammar`, es útil para redactar artículos, boletines y textos de blog con variación de registro.
- **Asistente de escritura local en una única GPU:** al caber en una RTX 3090 de 24 GB con 17,5 GB de VRAM ocupada, puede desplegarse como asistente de escritura privado sin conexión a servicios externos.
- **Evaluación y benchmarking de idiomas de bajos recursos:** su integración con `BangorAI/cymraeg-bench` (26 suites, 2.053 casos) permite usarlo como referencia reproducible en investigación sobre modelos en galés.
- **Resumen y extracción de información de documentos:** la suite `ccc-crynhoi-dyfynnu` (96,7 %) indica buen rendimiento en tareas de resumen sobre material galés.

## Benchmarks y rendimiento

Resultados en CymraegBench v0.1 (ejecución local reproducible, `--seed 1 --max-cases 100`, `reasoning_effort = low`), sobre 26 suites (19 core + 7 CCC, 2.053 casos):

| Modelo (`reasoning_effort = low`) | Overall | Translation BLEU | Notas |
|---|---:|---:|---|
| EryriLabs Cymraeg 30B (`Q4_K_M`, este archivo) | 71,40 | 60,71 | Una GPU de 24 GB (17,5 GB VRAM) |
| EryriLabs Cymraeg 30B (`Q8_0`, 29,6 GB) | 72,36 | 62,22 | 2× GPU de 24 GB (80,61 razonamiento / 64,11 práctico) |
| Muse Glimmer 30B (base, referencia AIsteddfod) | 70,64 | — | Modelo base antes del ajuste en galés |
| EryriLabs Cymraeg 12B (`Q8_0`, referencia AIsteddfod) | 62,14 | 48,94 | Lanzamiento anterior de 12B |

Resultados destacados por suite en `Q4_K_M`: `arc-welsh-easy` 98,0 %, `mgsm-cy` 95,0 %, `arc-welsh-challenge` 94,0 %, `copa-cy` 92,0 %, `welsh-toxigen` 92,0 %, `welsh-registers` 85,0 %, `welsh-grammar` 64,0 %, `ccc-priod-ddull` 90,6 %, `ccc-termau` 81,3 %, `ccc-crynhoi-dyfynnu` 96,7 %.

## Requisitos de hardware

- **VRAM estimada:** 17,5 GB con `Q4_K_M` a `-c 65536 -np 8` (verificado en una RTX 3090 de 24 GB, con unos 6,5 GB libres); `Q8_0` requiere unos 29,6 GB y dos GPU de 24 GB.
- **GPU recomendadas:** RTX 3090 de 24 GB (verificada), cualquier GPU con 24 GB o más para `Q4_K_M`; dos GPU de 24 GB para `Q8_0`.
- **Cabe en GPU de consumo:** sí, en una RTX 3090 de 24 GB (y modelos equivalentes con 24 GB de VRAM).
- **Opciones de despliegue:** `llama.cpp` (`llama-server`), con plantilla Jinja (`--jinja`), `-ngl 99` y control de esfuerzo de razonamiento (`--reasoning-effort low`). Compatible con endpoints.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CymraegBench (overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs Cymraeg 30B (`Q4_K_M`) | 27,85 B | 65.536 | 71,40 | Apache 2.0 | GGUF en Hugging Face |
| EryriLabs Cymraeg 30B (`Q8_0`) | 27,85 B | 65.536 | 72,36 | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 30B (base) | No disponible | No disponible | 70,64 | Apache 2.0 | No disponible |
| EryriLabs Cymraeg 12B (`Q8_0`) | No disponible | No disponible | 62,14 | Apache 2.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- **Suites de consulta MCQ no entrenadas:** `welsh-cefr`, `welsh-bilingual-placenames`, `welsh-lexicon` y `welsh-obscenities` no se reforzaron deliberadamente con generadores sintéticos de exámenes, por lo que su rendimiento en esas tareas será previsiblemente menor.
- **Préstamos del inglés:** en ensayos largos y abiertos en galés pueden aparecer préstamos del inglés a razón de unos 4 por cada 1.000 palabras.
- **Bucles de razonamiento:** pueden darse casos límite con las etiquetas think en razonamientos largos; se recomienda fijar un tope de tokens de salida (por ejemplo, `max_tokens = 4096`).
- **Riesgo de alucinación:** no se dispone de datos específicos; como todo modelo generativo, puede producir contenido incorrecto, especialmente fuera de los dominios de entrenamiento.
- **Idiomas:** solo galés e inglés; el rendimiento en otros idiomas o en galés muy especializado fuera de los 10 dominios de entrenamiento no está garantizado.
- **Licencia y atribución:** Apache 2.0, pero sujeta al `USAGE_POLICY.md` del modelo base de Meta; las redistribuciones y obras derivadas deben conservar la atribución en el archivo `NOTICE` (Sección 4(d)) y citar a Dwain Barnes (EryriLabs).
- **Datos de terceros:** los datos de Banc Trawsgrifiadau Bangor son CC0 1.0, pero los usuarios no deben intentar identificar a los hablantes de las transcripciones.
- **Cuantización:** el `Q4_K_M` pierde aproximadamente 1 punto de CymraegBench respecto al `Q8_0` (71,40 frente a 72,36).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-30B-GGUF
- Eryri Labs: https://www.eryrilabs.com/
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en la model card, sin URL directa en la información disponible)
- Benchmark: BangorAI/cymraeg-bench (referenciado en la model card, sin URL directa en la información disponible)
- Memoria de traducción Cwm Taf: techiaith/cwm-taf-morgannwg-university-health-board-tm-en-cy
- Banc Trawsgrifiadau Bangor: techiaith/banc-trawsgrifiadau-bangor
