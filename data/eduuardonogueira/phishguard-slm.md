# eduuardonogueira/phishguard-slm

## Resumen

PhishGuard SLM es un conjunto de adaptadores LoRA publicados por Ed uardo Nogueira (UFRA, 2026) para clasificar URLs de phishing dirigidas al público brasileño mediante modelos de lenguaje pequeños ejecutados localmente. El repositorio contiene 12 adaptadores (2 modelos base × 2 datasets × 3 conjuntos de atributos) que se aplican sobre google/gemma-3-1b-it y Qwen/Qwen2.5-0.5B-Instruct, y que devuelven una respuesta binaria `sim`/`nao` (phishing/no phishing) cuya probabilidad normalizada se compara con un umbral calibrado en validación.

El modelo resuelve un problema concreto: la detección de phishing localizado en portugués de Brasil sin depender de servicios en la nube, pensado para ejecutarse en CPU detrás de una extensión de navegador. Los adaptadores se entrenaron sobre el dataset PhishBR-URL (18.751 ejemplos de entrenamiento) y sobre el dataset del trabajo base Phishing Guardian, con partición por dominio para evitar fugas entre train, validación y test.

La relevancia actual radica en su enfoque de eficiencia: el adaptador Qwen2.5-0.5B alcanza un F1 de 0,9372 en el dataset BR con una latencia p95 de 671 ms en CPU (4 hilos), lo que lo hace viable en hardware de consumo. El repositorio ocupa 0,2 GB y la licencia es mixta: Apache 2.0 para los adaptadores Qwen y licencia Gemma para los adaptadores Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers decoder-only: Qwen2.5-0.5B-Instruct y Gemma 3 1B IT |
| Parametros totales | No disponible (adaptadores LoRA con r=16, alpha=32 sobre modelos base de 0,5B y 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_len de entrenamiento: 384 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Mixta: Apache 2.0 (adaptadores `qwen05b__*`) y Gemma (adaptadores `gemma1b__*`) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA con r=16, alpha=32 y dropout de 0,05 aplicados sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de dos modelos base decoder-only: Qwen2.5-0.5B-Instruct y Gemma 3 1B IT. El entrenamiento consistió en 1 época con tasa de aprendizaje 2e-4, batch 8 × acumulación 2, `max_len` de 384 y semilla 42, en GPU CUDA con bfloat16. Los runs BR utilizaron 18.751 ejemplos de entrenamiento.

La partición de los datasets es 70/15/15 por dominio para evitar vazamiento entre particiones. Los conjuntos de atributos `corr` se seleccionaron por correlación de Spearman con la etiqueta en el conjunto de entrenamiento. Cada run se identifica con el formato `<modelo>__<dataset>__<atributos>`, donde los atributos pueden ser `url` (solo la URL), `corr` (atributos seleccionados por correlación: page_rank, caract_hifen, is_https, y en el dataset paper también activate_days, url_lenght, iframe) o `todas` (los 13 atributos). La inferencia devuelve `sim` o `nao` y la probabilidad de phishing se calcula como la probabilidad normalizada entre ambas palabras, comparada con un umbral de mejor F1 en validación.

## Capacidades

- Clasificación binaria de URLs de phishing (respuesta `sim`/`nao`) con probabilidad calibrada.
- Detección localizada para portugués de Brasil, entrenada específicamente con URLs dirigidas al público brasileño.
- Tres modos de entrada según el run: solo URL, atributos seleccionados por correlación o los 13 atributos completos (page_rank, activate_days, caract_hifen, url_lenght, iframe, is_https, entre otros).
- Ejecución local en CPU con latencias p95 de 593 a 2374 ms por URL según run y modelo.
- Integración con extensión de navegador mediante servidor local incluido en el repositorio de código.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un clasificador especializado, no un modelo de propósito general.

## Casos de uso

- Filtrado en extensión de navegador: el adaptador `qwen05b__br__corr` (F1 0,9372, latencia p95 671 ms en CPU) se ejecuta en local detrás de una extensión y clasifica URLs antes de que el usuario las abra, sin enviar datos a la nube.
- Pasarela de correo corporativo: integración del adaptador en un pipeline que extrae atributos de red (WHOIS, TLS, Open PageRank) y clasifica enlaces entrantes con el run `todas` para bloquear dominios sospechosos antes de la entrega.
- Análisis de URLs en SOC: uso del run `gemma1b__br__corr` (F1 0,9552) como capa de triaje que prioriza alertas de phishing en portugués, reduciendo el volumen de casos que llegan a analistas humanos.
- Protección de usuarios finales en banca y fintech: despliegue local del adaptador Qwen 0,5B en equipos de atención para verificar enlaces reportados por clientes brasileños, con latencia inferior a 1 segundo en CPU.
- Investigación académica en ciberseguridad: los 12 runs y el dataset PhishBR-URL (DOI 10.34740/KAGGLE/DSV/22753851) sirven como referencia reproducible para estudiar detección de phishing localizada con SLMs.
- Clasificación por lotes en servidores sin GPU: el adaptador `qwen05b__br__url` (593 ms p95, solo URL) permite procesar listas de enlaces en infraestructura CPU-only, sin dependencia de APIs externas.
- Evaluación comparativa de atributos: los runs `url`, `corr` y `todas` permiten medir el impacto de los atributos de red en el rendimiento y decidir qué extracción implementar en producción.

## Benchmarks y rendimiento

Resultados en el conjunto de test del dataset BR (PhishBR-URL), umbral de mejor F1 en validación, latencia p95 en CPU con 4 hilos sin contar extracción de atributos:

| Run | Modelo base | Atributos | Umbral | F1 | Precision | Recall | AP | FPR | Latencia p95 |
|---|---|---|---|---|---|---|---|---|---|
| `gemma1b__br__corr` | gemma-3-1b-it | page_rank, caract_hifen, is_https | 0,45 | 0,9552 | 0,9607 | 0,9499 | 0,9734 | 0,0282 | 1400 ms |
| `gemma1b__br__todas` | gemma-3-1b-it | 13 atributos | 0,70 | 0,9268 | 0,9524 | 0,9025 | 0,9757 | 0,0327 | 1966 ms |
| `gemma1b__br__url` | gemma-3-1b-it | solo URL | 0,45 | 0,9314 | 0,9413 | 0,9217 | 0,9712 | 0,0417 | 1213 ms |
| `qwen05b__br__corr` | Qwen2.5-0.5B-Instruct | page_rank, caract_hifen, is_https | 0,50 | 0,9372 | 0,9460 | 0,9285 | 0,9758 | 0,0384 | 671 ms |
| `qwen05b__br__todas` | Qwen2.5-0.5B-Instruct | 13 atributos | 0,80 | 0,9325 | 0,9466 | 0,9189 | 0,9853 | 0,0376 | 985 ms |
| `qwen05b__br__url` | Qwen2.5-0.5B-Instruct | solo URL | 0,40 | 0,9149 | 0,9405 | 0,8907 | 0,9745 | 0,0409 | 593 ms |

Resultados en el dataset del trabajo base (Phishing Guardian):

| Run | Modelo base | Atributos | Umbral | F1 | Precision | Recall | AP | FPR | Latencia p95 |
|---|---|---|---|---|---|---|---|---|---|
| `gemma1b__paper__corr` | gemma-3-1b-it | 6 atributos | 0,90 | 0,9523 | 0,9111 | 0,9975 | 0,9973 | 0,1329 | 2148 ms |
| `gemma1b__paper__todas` | gemma-3-1b-it | 13 atributos | 0,95 | 0,9532 | 0,9134 | 0,9967 | 0,9967 | 0,1289 | 2374 ms |
| `gemma1b__paper__url` | gemma-3-1b-it | solo URL | 0,95 | 0,9608 | 0,9267 | 0,9975 | 0,9993 | 0,1076 | 1469 ms |
| `qwen05b__paper__corr` | Qwen2.5-0.5B-Instruct | 6 atributos | 0,05 | 0,9363 | 0,8810 | 0,9990 | 0,9998 | 0,1841 | 1028 ms |
| `qwen05b__paper__todas` | Qwen2.5-0.5B-Instruct | 13 atributos | 0,40 | 0,9806 | 0,9637 | 0,9981 | 0,9998 | 0,0513 | 1481 ms |
| `qwen05b__paper__url` | Qwen2.5-0.5B-Instruct | solo URL | 0,70 | 0,9421 | 0,8920 | 0,9981 | 0,9985 | 0,1649 | 786 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base Qwen2.5-0.5B en bfloat16 requiere aproximadamente 1 GB de VRAM, y Gemma 3 1B IT aproximadamente 2 GB, más el adaptador LoRA (r=16 sobre 4 proyecciones).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para los modelos base; el diseño está orientado a CPU, por lo que no se requieren GPU dedicadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el repositorio de código incluye un servidor local (`phishguard serve --run <run>`); carga directa con `transformers` + `peft` + `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput: latencia p95 por URL en CPU con 4 hilos entre 593 ms (`qwen05b__br__url`) y 2374 ms (`gemma1b__paper__todas`), sin contar la extracción de atributos de red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhishGuard SLM (`qwen05b__br__corr`) | 0,5B + LoRA | max_len 384 en entrenamiento | Clasificacion de phishing PT-BR | Apache 2.0 | Hugging Face |
| PhishGuard SLM (`gemma1b__br__corr`) | 1B + LoRA | max_len 384 en entrenamiento | Clasificacion de phishing PT-BR | Gemma | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32K (modelo base) | LLM generalista | Apache 2.0 | Hugging Face |
| Gemma 3 1B IT (base) | 1B | 32K (modelo base) | LLM generalista | Gemma | Hugging Face |

No se dispone de datos de benchmarks de otros clasificadores de phishing comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo fue entrenado con URLs dirigidas al público brasileño y puede no generalizar a otros contextos geográficos o lingüísticos.
- Los runs `corr` y `todas` dependen de atributos de red (WHOIS, TLS, Open PageRank); sin ellos, los atributos quedan fuera del prompt y el rendimiento se aleja del medido.
- En prevalencia realista de 7% de phishing, la precisión cae notablemente (ver `f1_realista` en el leaderboard); el modelo es una herramienta de apoyo y no sustituye otras capas de protección.
- Riesgo de alucinación: al ser un modelo generativo que responde `sim`/`nao`, la salida debe interpretarse mediante la probabilidad normalizada y el umbral, no como texto libre fiable.
- Licencia mixta: los adaptadores `qwen05b__*` son Apache 2.0, pero los `gemma1b__*` están sujetos a la licencia Gemma, con posibles restricciones para uso comercial.
- El prompt debe montarse exactamente igual que en entrenamiento para que los umbrales calibrados sean válidos; el formato está en `src/phishguard_slm/prompting.py`.
- No se documentan sesgos específicos más allá de la limitación geográfica y lingüística.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/eduuardonogueira/phishguard-slm
- Código, datos y resultados: https://github.com/eduuardonogueira/phishguard-slm-tcc
- Dataset PhishBR-URL: https://doi.org/10.34740/KAGGLE/DSV/22753851
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Gemma 3 1B IT: https://huggingface.co/google/gemma-3-1b-it
