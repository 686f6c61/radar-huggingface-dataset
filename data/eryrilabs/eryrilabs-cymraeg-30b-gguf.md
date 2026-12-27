# EryriLabs/EryriLabs-cymraeg-30B-GGUF

## Resumen
EryriLabs Cymraeg 30B (GGUF) es una cuantizacion Q4_K_M del modelo EryriLabs Cymraeg 30B, un ajuste post-entrenamiento en lengua galesa (cymraeg) de Muse-Glimmer-30B (Apache 2.0), desarrollado por Dwain Barnes bajo el sello independiente EryriLabs. El objetivo es obtener prosa galesa fluida en multiples registros, con mutaciones consonantonicas naturales (*treigladau*), terminologia del sector publico galés y uso coherente del tratamiento formal e informal (`ti`/`chi`).

El archivo publicado pesa 16,9 GB y se distribuye en formato GGUF para su uso con `llama.cpp`, verificado en una unica GPU de 24 GB (RTX 3090) con un consumo aproximado de 17,5 GB de VRAM. El modelo base registra 27.854.794.240 parametros (unos 27,9 mil millones) de pesos completos, aunque la nomenclatura comercial lo etiqueta como 30B.

Su relevancia actual radica en que cubre un nicho poco atendido: generacion de texto y conversacion de calidad en galés, idioma de bajos recursos, con datos de entrenamiento predominantemente abiertos y una licencia permisiva (Apache 2.0) que facilita su integracion en productos y servicios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura detallada del base no disponible en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (pesos completos); etiqueta comercial 30B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (verificado localmente con `-c 65536` en llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (16,9 GB) y Q8_0 (29,6 GB, referenciado en benchmarks) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp b12065) |

## Arquitectura y entrenamiento
El modelo parte de Muse-Glimmer-30B (Apache 2.0) como base y aplica un pipeline de entrenamiento posterior en tres fases orientado a galés: preentrenamiento continuado (CPT) con 15,5 millones de tokens empaquetados en bloques de 1.536 tokens, depurados por n-gramas (10-gramas) contra CymraegBench, y muestreados de 10 dominios galés limpios (Gobierno galés, Senedd, Gobierno británico en galés, prosa del sector publico, memorias de traduccion, informacion para pacientes del NHS/Cwm Taf, transcripciones habladas del norte y del sur, y TermCymru). La perplejidad en validacion de 10 dominios galés bajó de 5,59 a 4,19 (25,1 %).

La segunda fase es un SFT (supervised fine-tuning) conversacional y de prosa con 3.617 filas galés strictamente fuera de vocabulario, incluyendo datos sintéticos propios, definiciones y ejemplos de TermCymru (OGL v3.0) y datos generados por reglas sobre mutaciones, preguntas si/no, registros e idiomas. La tercera fase aplica RPO (optimizacion de preferencias con ancla NLL y normalizacion por longitud) sobre 744 pares de preferencia completamente emparejados en longitud, obteniendo un 93,5 % de precision en preferencias de validacion.

## Capacidades
- Generacion de texto conversacional y prosa en galés en multiples registros (formal con `chi`, informal con `ti`).
- Aplicacion natua de mutaciones consonantonicas galésas (*treigladau*) y terminologia administrativa del sector publico.
- Generacion de texto en inglés (heredada del modelo base).
- Razonamiento matemático y de sentido comun en galés (mgsm-cy, arc-welsh).
- Modo de razonamiento configurable (`reasoning_effort`, valor `low` usado en la evaluacion de CymraegBench).
- Resumen y definiciones (suites ccc-crynhoi-dyfynnu y ccc-termau).
- Compatibilidad con endpoints y despliegue mediante `llama.cpp` (llama-server).
- No se menciona soporte explicito de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso
- Atencion al ciudadano en galés: el modelo permite gestionar conversaciones multi-turno con tratamiento correcto `ti`/`chi` y terminologia administrativa galesa, util para portales publicos y servicios municipales.
- Redaccion de comunicados institucionales: generacion de prosa en registros formales con consistencia terminologica basada en TermCymru, adecuada para administraciones galesas.
- Traduccion y localizacion galés-inglés: soporta tareas de traduccion (BLEU 60,71 en Q4_K_M) para localizacion de documentacion y sitios web.
- Educacion y aprendizaje de galés: generacion de ejemplos, definiciones y ejercicios con mutaciones correctas y variacion de registro.
- Asistentes virtuales con capa conversacional bilingue: combinando el contexto de 65.536 tokens para mantener historicos largos en ingles y galés.
- Evaluacion y benchmarking linguistico: servir como referencia contrastada con CymraegBench en entornos de investigacion sobre tecnologias del lenguaje de bajos recursos.
- Generacion de contenido editorial (resumen, sintesis): las suites de resumen (ccc-crynhoi-dyfynnu 96,7 %) muestran utilidad en tareas de resumen de textos galéses.

## Benchmarks y rendimiento

CymraegBench v0.1 (BangorAI/cymraeg-bench), 26 suites (19 core + 7 CCC), 2.053 casos, `--seed 1 --max-cases 100`, `reasoning_effort = low`:

| Modelo | Overall | BLEU traduccion | Notas |
|---|---:|---:|---|
| EryriLabs Cymraeg 30B (Q4_K_M, este archivo) | 71,40 | 60,71 | Una GPU de 24 GB (17,5 GB VRAM) |
| EryriLabs Cymraeg 30B (Q8_0, 29,6 GB) | 72,36 | 62,22 | 2x 24 GB GPU (80,61 razonamiento / 64,11 practico) |
| Muse Glimmer 30B (base, AIsteddfod) | 70,64 | No disponible | Base antes del post-entrenamiento galés |
| EryriLabs Cymraeg 12B (Q8_0, AIsteddfod) | 62,14 | 48,94 | Release anterior de 12B |

Destacados por suite en Q4_K_M: `arc-welsh-easy` 98,0 %, `mgsm-cy` 95,0 %, `arc-welsh-challenge` 94,0 %, `copa-cy` 92,0 %, `welsh-toxigen` 92,0 %, `welsh-registers` 85,0 %, `welsh-grammar` 64,0 %, `ccc-priod-ddull` 90,6 %, `ccc-termau` 81,3 %, `ccc-crynhoi-dyfynnu` 96,7 %.

## Requisitos de hardware
- VRAM estimada: 17,5 GB con Q4_K_M en una RTX 3090 de 24 GB, con `-c 65536 -np 8`, quedando ~6,5 GB libres.
- La variante Q8_0 requiere 29,6 GB y se verifico con 2 GPU de 24 GB.
- Recomendacion: una GPU de 24 GB (RTX 3090, RTX 4090, A6000, A5000 de 24 GB; H100/A100 de 40-80 GB para mas concurrencia).
- En consumer GPU cabe Q4_K_M en RTX 3090, RTX 4090 y similares de 24 GB; no cabe en GPU de 16 GB.
- Despliegue con `llama.cpp` (`llama-server`, `-ngl 99`); compatible con endpoints (tag `endpoints_compatible`). No se indica soporte directo de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CymraegBench Overall | Licencia |
|---|---|---:|---:|---|
| EryriLabs Cymraeg 30B (Q4_K_M) | ~27,9B | 65.536 | 71,40 | Apache 2.0 |
| EryriLabs Cymraeg 30B (Q8_0) | ~27,9B | 65.536 | 72,36 | Apache 2.0 |
| Muse Glimmer 30B (base) | ~27,9B | No disponible | 70,64 | Apache 2.0 |
| EryriLabs Cymraeg 12B (Q8_0) | ~12B | No disponible | 62,14 | Apache 2.0 |

## Limitaciones y advertencias
- Sesgos y alucinaciones: el autor indica que los modelos lingueisticos pueden alucinar y producir salidas inexactas o sesgadas; su uso para decisiones de alto riesgo no esta recomendado.
- Suites de busqueda lexica especializadas (welsh-cefr, welsh-bilingual-placenames, welsh-lexicon, welsh-obscenities) no fueron entrenadas deliberadamente con generadores sinteticos, por lo que su rendimiento en esas tartas sera bajo.
- En ensayos galéses extensos pueden aparecer prestamos ingleses occasionales (~4 por 1.000 palabras) y algun caso marginal de etiquetas de razonamiento; recomiendan limitar `max_tokens` (p. ej. 4.096) para evitar bucles de razonamiento.
- Restricciones de licencia: Apache 2.0 obliga a mantener la atribucion (Dwain Barnes / EryriLabs) en redistribuciones y obras derivadas segun la seccion 4(d) de la licencia.
- Proyecto independiente (hobby) proporcionado "AS IS", sin garantias de fiabilidad ni idoneidad para produccion.
- El cuantizado Q4_K_M introduce pequeñas perdidas respecto a Q8_0 (71,40 vs. 72,36 en CymraegBench).

## Enlaces
- Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-30B-GGUF
- Modelo base: meta-models/Muse-Glimmer-30B (no se proporciona URL directa en la informacion)
- Web del autor: https://asiant.ai
- Perfil del autor: https://huggingface.co/EryriLabs
- Suite de evaluacion: BangorAI/cymraeg-bench (no se proporciona URL directa en la informacion)
