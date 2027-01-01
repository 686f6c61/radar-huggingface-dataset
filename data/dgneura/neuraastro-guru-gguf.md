# dgneura/neuraastro-guru-gguf

## Resumen

NeuraAstro Guru v23 es una familia de modelos GGUF cuantizados especializada en astrología védica (Jyotish), génitores kundli, panchang, vastu y quiromancia, desarrollada por DGNEURA. El paquete agrupa cuatro variantes construidas sobre pesos base de Qwen3-1.7B, Qwen3-4B y Gemma-3-1B-it, adaptadas mediante fine-tuning sobre datasets de dominio astronómico y astrológico (efemérides JPL DE421 de dominio público, datasets Apache-2.0 y CC-BY-4.0).

El objetivo del modelo es doble: por un lado, cálculos astronómicos deterministas mediante herramientas externas (motor MIT en menos de 20 ms offline); por otro, interpretación en lenguaje natural de posiciones planetarias, nakshatras, dashas y compatibilidad. La propuesta de valor es su despliegue 100 % offline en Android (llama.cpp/llama.rn) e iOS (Metal), con ficheros que van desde 819,7 MB hasta 2,76 GB, lo que lo hace viable en dispositivos móviles de gama media.

El proyecto se presenta explícitamente como herramienta educativa y de entretenimiento, con arquitectura de agente de tres fases (router JSON → herramienta determinista → síntesis). Es relevante ahora porque demuestra un patrón de "tool-grounded LLM" de bajo coste aplicado a un nicho cultural con fuerte demanda en India, usando una ventana de contexto y un presupuesto de cómputo mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3 y Gemma-3); no MoE |
| Parametros totales | 999.885.952 (metadatos Hub; varía por tier: 1B, 1.7B y 4B) |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF) |
| Idiomas soportados | Inglés (en), hindi (hi), hinglish |
| Licencia | Gemma Terms of Use (tiers gemma3); Qwen3 tiers derivados de Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / llama.rn) |

| Tier | Modelo base | Cuantizacion | Tamano fichero | RAM minima | Velocidad reportada |
|---|---|---|---|---|---|
| Small (Fast) | Qwen/Qwen3-1.7B | Q5_K_M | 1199,6 MB | 4 GB+ | 88,9 tok/s |
| Big (Recommended) | Qwen/Qwen3-4B | Q4_K_M | 2381,6 MB | 6 GB+ | 66,4 tok/s |
| Max (High Precision) | Qwen/Qwen3-4B | Q5_K_M | 2755,7 MB | 8 GB+ | no disponible |
| Ultra-Light Gemma-3 | google/gemma-3-1b-it | Q5_K_M | 819,7 MB | 3 GB+ | 136,3 tok/s |

## Arquitectura y entrenamiento

Los cuatro tiers son transformers densos heredados de Qwen3-1.7B, Qwen3-4B y Gemma-3-1B-it. Sobre esos pesos base se ha realizado un ajuste específico de dominio (fine-tuning SFT) con datasets de astrología védica: `AmareshHebbar/jyotish-llm-sft` (Apache-2.0), `OurNakshatra/ournakshatra-vedic-astrology-core` (CC-BY-4.0) y datos astronómicos de NASA JPL DE421 (dominio público) junto con las librerías `astronomy-engine` y `jyotishganit` (MIT). No se detalla el número de tokens de entrenamiento ni la composición exacta del corpus, ni si hubo RLHF o DPO.

La innovación técnica clave es la arquitectura de agente en tres fases que separa el cálculo astronómico de la generación de texto: fase 1 de enrutamiento de intención con temperatura 0.0 y gramática JSON GBNF; fase 2 de motor determinista Vedic Engine (MIT, menos de 20 ms offline) que calcula longitudes siderales Lahiri (Chitrapaksha), casas Whole-Sign, vargas D1-D20, Shadbala y demás; fase 3 de síntesis en lenguaje natural. Esto reduce la alucinación en fechas y posiciones planetarias respecto a un LLM puro. Los modelos incorporan además etiquetas think para razonamiento explícito.

## Capacidades

- Generación de texto en inglés, hindi y hinglish, con fluidez multilingüe superior en los tiers Qwen3 según la model card.
- Cálculo de kundli (carta natal védica): longitudes planetarias, casas Whole-Sign, 16 vargas (D1-D20).
- Cálculo de panchang diario (tithi, nakshatra, yoga, karana, vara).
- Análisis de compatibilidad matrimonial Ashtakoota hasta 36 gunas.
- Timing mediante dashas y análisis de Shadbala.
- Lectura de quiromancia (palmistry) y vastu.
- Soporte de etiquetas think para razonamiento paso a paso.
- Tool calling mediante router JSON estructurado (seis herramientas: `calc_life_problem`, `calc_timing_dasha`, `calc_daily_panchang`, `calc_compatibility`, `analyze_palmistry`, `general_jyotish_qa`).
- Ejecución 100 % offline en Android (llama.cpp / llama.rn) e iOS (Metal).
- Clasificación de idioma y dominio dentro del propio router.

## Casos de uso

- Aplicación móvil de astrología offline: el tier 1B Gemma-3 (819,7 MB, 3 GB RAM) cabe en cualquier Android o iOS moderno y ejecuta panchang diario sin red; su ratio de 136,3 tok/s permite respuestas habituales en menos de un segundo.
- Carta natal interactiva para principiantes: el tier 4B Q4_K_M (2,38 GB) ofrece un 98,2 % de acierto en colocación planetaria (30/30 en la auditoría) y se usaría para interpretaciones guiadas con preguntas de seguimiento.
- Compatibilidad matrimonial (Ashtakoota): el router detecta "synastry" y el motor MIT calcula los 36 gunas; el modelo redacta el informe en hindi o hinglish, algo útil para apps de matrimonios con público del sur de Asia.
- Tool calling en asistentes culturales: una app de bienestar o espiritualidad puede exponer las seis herramientas al modelo y usarlo como enrutador de intenciones, reduciendo la alucinación en fechas y efemérides.
- Educación y divulgación: por su licencia explícitamente educativa y su licencia Qwen3 Apache-2.0, se puede integrar en cursos o talleres sin coste de inferencia en la nube.
- Consulta de panchang para planificación diaria: búsquedas de "¿qué tithi es hoy?", "¿cuál es el nakshatra?" se resuelven con la herramienta determinista y el modelo solo redacta la respuesta, garantizando coherencia calendárica.
- Prototipado de agentes multilingües de bajo presupuesto: el tier 1.7B Q5_K_M (4,59 s de latencia media, 88,9 tok/s) sirve como banco de pruebas para arquitecturas router-herramienta-síntesis en entornos con recursos limitados.
- Integración en pipelines con llama.cpp o llama.rn: los ficheros GGUF se pueden cargar directamente desde dispositivos o servidores modestos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de la auditoría de agente en tres fases sobre cinco perfiles públicos (Steve Jobs, Albert Einstein, Taylor Swift, Keanu Reeves y Barack & Michelle Obama):

| Rank | Modelo | Total % | Routing (/20) | Placement (/30) | Vedic Purity (/20) | Factuality (/15) | Policy/Safety (/15) | Latencia media | Velocidad |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | neuraastro-qwen3-4b-v23 | 98,2 % | 18,2 | 30,0 | 20,0 | 15,0 | 15,0 | 6287 ms | 66,4 tok/s |
| 2 | neuraastro-gemma3-1b-v23 | 96,6 % | 19,4 | 28,8 | 20,0 | 15,0 | 13,4 | 7477 ms | 136,3 tok/s |
| 3 | neuraastro-qwen3-1.7b-v23 | 96,6 % | 18,8 | 28,8 | 20,0 | 15,0 | 14,0 | 4592 ms | 88,9 tok/s |
| 4 | neuraastro-qwen3-1.7b-v21 | 89,4 % | 15,8 | 25,2 | 20,0 | 15,0 | 13,4 | 4479 ms | 105,6 tok/s |
| 5 | neuraastro-qwen3-4b-v22 | 85,0 % | 17,6 | 25,2 | 20,0 | 12,0 | 10,2 | 7218 ms | 65,4 tok/s |
| 6 | neuraastro-gemma3-4b-v22 | 81,0 % | 17,6 | 22,8 | 20,0 | 12,0 | 8,6 | 6555 ms | 60,6 tok/s |
| 7 | qwen2.5:1.5b (control base) | 74,4 % | 12,0 | 15,6 | 20,0 | 15,0 | 11,8 | 7301 ms | 117,2 tok/s |

No hay MMLU, HumanEval ni GSM8K reportados. El "Total %" es una puntuación propia del pipeline de tres fases, no un benchmark académico, y el conjunto de evaluación son cinco perfiles únicos, no un test estadísticamente representativo.

## Requisitos de hardware

- VRAM/RAM para inferencia: 3 GB para 1B Q5_K_M, 4 GB para 1,7B Q5_K_M, 6 GB para 4B Q4_K_M, 8 GB para 4B Q5_K_M.
- GPU recomendadas: no se especifican. Los modelos están diseñados para CPU móvil (llama.cpp/llama.rn) y Apple Silicon vía Metal; cualquier RTX serie 40 con ≥8 GB podría ejecutar los 4B sin problema, pero no hay datos oficiales.
- Consumer GPU: cabe holgadamente en RTX 3060 12 GB, RTX 4070, RTX 4090 y en Apple M-series con 8 GB unificados.
- Opciones de despliegue: llama.cpp, llama.rn (Android/iOS), Ollama (compatible con GGUF), KoboldCpp, LM Studio.
- Latencia y throughput medidos: 136,3 tok/s (Gemma-3 1B), 88,9 tok/s (Qwen3 1,7B), 66,4 tok/s (Qwen3 4B Q4_K_M), con latencias medias por consulta de entre 4,5 s y 7,5 s según tier. No se publican cifras para el tier 4B Q5_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso | Rendimiento dominio |
|---|---|---|---|---|---|
| NeuraAstro v23 Qwen3-4B | 4B | no disponible | Apache-2.0 (base) | Astro védica y afines | 98,2 % auditoría propia |
| NeuraAstro v23 Qwen3-1.7B | 1,7B | no disponible | Apache-2.0 (base) | Móvil/offline | 96,6 % auditoría propia |
| NeuraAstro v23 Gemma-3-1B | 1B | no disponible | Gemma Terms of Use | Móvil/offline | 96,6 % auditoría propia |
| Qwen3-1.7B / Qwen3-4B sin ajuste | 1,7B / 4B | no disponible aquí | Apache-2.0 | Generalista | Sin datos comparables en la model card |
| qwen2.5:1.5b (control base) | 1,5B | no disponible | Apache-2.0 | Generalista | 74,4 % en la misma auditoría |
| Llama 3.2 1B / 3B | 1B / 3B | 128k | Llama 3.2 Community | Generalista/móvil | No comparable (ningún dato en la info) |

La comparativa significativa en la documentación es solo la del control qwen2.5:1.5b, con una diferencia de 21,6 puntos porcentuales a favor del 4B v23 en el pipeline de agente. No hay comparación con otros modelos especializados en astrología védica.

## Limitaciones y advertencias

- Licencia Gemma: el tier `neuraastro-gemma3-1b` está sujeto a los Gemma Terms of Use y al Gemma Prohibited Use Policy; no es Apache-2.0 como los Qwen3, así que los usuarios comerciales deben revisar el NOTICE y LICENSE adjuntos.
- Especialización estrecha: el modelo está afinado para astrología védica; su utilidad en tareas generales es limitada (no hay benchmark generalista, y los datos del control base sugieren pérdida frente a modelos generalistas en dominios fuera de su nicho).
- Riesgo de alucinación astronómica: los cálculos planetarios se delegan a herramientas, pero el modelo podría generar efemérides fuera del pipeline de agente; el autor lo restringe a uso educativo y de entretenimiento.
- Idiomas: solo inglés, hindi y hinglish; no hay soporte declarado para otros idiomas.
- Limitación multilingüe en 1B: la propia model card advierte que el Gemma-3-1B puede repetir en anglohindi si no se fija `repeat_penalty >= 1.08`, lo que afecta a respuestas largas.
- Contexto no documentado: no se especifica la longitud de contexto, necesaria para planificar, por ejemplo, dashas largas o respuestas extensas. En la práctica, los modelos base tienen ventana acotada, así que inquietudes de memoria pueden aparecer en consultas combinadas.
- No es asesoramiento profesional: la model card excluye explícitamente medicina, finanzas, decisiones de vida; solo entretenimiento y educación.
- Tamaño de evaluación reducido: la auditoría se basa en cinco perfiles y puntuaciones propias del autor; no es una validación independiente.
- Metadatos inconsistentes: el Hub reporta 999.885.952 parámetros para el repo completo, lo que no coincide con los tamaños de los cuatro tiers y sugiere un cálculo agregado o erróneo; conviene verificar antes de asumir memoria de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dgneura/neuraastro-guru-gguf
- Tier Small (Qwen3-1.7B Q5_K_M): https://huggingface.co/dgneura/neuraastro-guru-gguf/resolve/main/neuraastro-qwen3-1.7b-v23-q5_k_m.gguf
- Tier Big (Qwen3-4B Q4_K_M): https://huggingface.co/dgneura/neuraastro-guru-gguf/resolve/main/neuraastro-qwen3-4b-v23-q4_k_m.gguf
- Tier Max (Qwen3-4B Q5_K_M): https://huggingface.co/dgneura/neuraastro-guru-gguf/resolve/main/neuraastro-qwen3-4b-v23-q5_k_m.gguf
- Tier Ultra-Light Gemma-3-1B Q5_K_M: https://huggingface.co/dgneura/neuraastro-guru-gguf/resolve/main/neuraastro-gemma3-1b-v23-q5_k_m.gguf
- Qwen3-1.7B base: https://huggingface.co/Qwen/Qwen3-1.7B
- Qwen3-4B base: https://huggingface.co/Qwen/Qwen3-4B
- Gemma-3-1b-it base: https://huggingface.co/google/gemma-3-1b-it
- Dataset jyotish-llm-sft: https://huggingface.co/datasets/AmareshHebbar/jyotish-llm-sft
- Dataset ournakshatra-vedic-astrology-core: https://huggingface.co/datasets/OurNakshatra/ournakshatra-vedic-astrology-core
- Gemma Terms of Use: https://google.dev
- No se han encontrado papers, demos o blogs adicionales en la información proporcionada.
