# gyubinh001/meddroid-v9-finetuned

## Resumen

MedDroid-v9 finetuned es un ajuste fino por continuacion de QLoRA sobre `google/medgemma-4b-it`, entrenado para responder al harness de evaluacion "Second Opinion" de MedDroid en su formato JSON exacto de dos partes: banderas rojas estructuradas, comprobacion explicita de anclaje cognitivo y un diagnostico diferencial ordenado. El modelo deriva de `CryptoGod97/meddroid-v9-lora` (LoRA con r=8 y alpha=16) y se distribuye como un unico GGUF cuantizado en Q4_K_M de 2.49 GB, con plantilla de chat de Gemma-3 integrada y arquitectura declarada `gemma3`.

El desarrollo se enmarca en el hackathon MedDroid-v9 "Offline AI for Complex Cases" (track "Sharper Second Opinion"), con un enfoque de ejecucion local y sin dependencia de APIs en la nube. El modelo resuelve el problema de obtener una segunda opinion estructurada y verificable a partir de casos clinicos en texto, devolviendo siempre una lista ordenada de posibilidades con razones en lugar de un diagnostico definitivo.

Es relevante ahora por su caracter reproducible y ligero: entrenado en una sola Tesla T4 (15.6 GB) durante 3.70 horas, con 5,882 ejemplos generados por scripts deterministas a partir de casos publicos de PMC, y pensado para despliegue offline. No obstante, se trata de un modelo de investigacion y uso educativo, explicitamente no apto para decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma-3 (base `google/medgemma-4b-it`), LoRA fusionado |
| Parametros totales | No disponible (repo de 2.5 GB en Q4_K_M; delta LoRA de 14,901,248 parametros, 0.345 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | n_ctx_train = 131072; evaluacion e inferencia con n_ctx = 8192 |
| Tipos de cuantizacion | Q4_K_M (stock, sin imatrix); exportacion intermedia F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (terminos Health AI Developer Foundations de Google) |
| Formato de pesos | GGUF (Q4_K_M) y safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un transformer Gemma-3 de 4B de parametros ajustado mediante QLoRA con base en 4-bit NF4 y computo en fp16, usando perdida solo sobre la completacion. El adaptador LoRA mantiene r=8, alpha=16 y dropout 0.05, con 14,901,248 parametros entrenables (0.345 %) activos unicamente en capas de lenguaje; la torre de vision no se modifica. Se aplicaron parches de escalado de activaciones fp16 de Gemma-3 (embed y layernorm post-attention/FFN multiplicados por 1/64) y gelu de MLP en fp32 para T4.

Los datos de entrenamiento provienen exclusivamente del split de entrenamiento de `zou-lab/MedCaseReasoning` (MIT, 13,092 filas de informes de casos PMC de acceso abierto); `test.parquet` y `test_cases_20.jsonl` nunca se usaron, y `val.parquet` solo se empleo como conjunto de evaluacion retenido (60 casos). Los objetivos se generaron con `build_sft.py` de forma determinista: 2,500 casos de entrenamiento produjeron 2,500 objetivos `p_dx`, 2,500 `p_qt` y 882 pares de preservacion de texto libre (15 %), totalizando 5,882 ejemplos. Cada objetivo paso el harness oficial con `meddroid_eval.validate(out, case) == []` y `out["echoed"] == []`, con 2,500/2,500 pares aceptados sin problemas de formato.

El entrenamiento duro 1 epoca, 736 pasos sin skips, batch 1 con acumulacion de gradiente 8, longitud de secuencia 2,048 tokens (maximo medido 1,374, sin truncacion), optimizador AdamW con lr 1e-4 coseno y 20 pasos de calentamiento hasta 1e-5, weight decay 0.01, clip de grad-norm 1.0 y GradScaler 2^15. La perdida media paso de 1.158 en los primeros 10 pasos a 0.342 en los ultimos 25. El hardware fue 1x Kaggle Tesla T4 (15.6 GB), 18.1 s/paso, 3.70 h, con pico de memoria GPU de 9.47 GB.

## Capacidades

- Generacion de texto clinico estructurado con salida JSON en dos partes (`p_dx` y `p_qt`).
- Listado ordenado de diagnosticos diferenciales con justificacion por candidato.
- Extraccion y reporte estructurado de banderas rojas.
- Comprobacion explicita de anclaje (anchoring check).
- Preservacion de texto libre en pares especificos (882 ejemplos del entrenamiento).
- Cumplimiento estricto del formato del harness de evaluacion MedDroid (`meddroid_eval.py`).
- Operacion offline y local, sin dependencia de APIs en la nube.
- Inferencia en ingles; no se declaran capacidades multilingues.

## Casos de uso

- Segunda opinion estructurada en investigacion clinica: el modelo devuelve un diferencial ordenado con banderas rojas para casos de texto, siendo adecuado porque su salida JSON cumple el esquema exacto del harness y puede alimentar pipelines de analisis automaticos.
- Evaluacion reproducible de razonamiento clinico: al integrarse con `meddroid_eval.py`, permite comparar modelos sobre casos PMC de acceso abierto con metricas consistentes de formato y coincidencia de rango por palabras.
- Demo offline en entornos de bajo recurso: al ser un GGUF Q4_K_M de 2.49 GB, puede ejecutarse en portatiles y estaciones sin GPU dedicada para educacion y talleres, evitando enviar datos fuera del dispositivo.
- Sistemas de formacion medica: el modelo puede usarse como generador de ejercicios de diagnostico diferencial con explicaciones ordenadas, ya que su formato exige razones por candidato y no emite diagnosticos finales.
- Prototipado de asistentes de triaje en texto: mediante su salida estructurada de banderas rojas, un desarrollador puede construir un prototipo que destaque signos de alarma para revision humana, no para decision clinica.
- Investigacion sobre anclaje cognitivo: el campo explicito de comprobacion de anclaje facilita estudios sobre sesgos de confirmacion en modelos medicos, con datos de entrenamiento publicos y verificables.
- Validacion de formatos de salida en pipelines de IA sanitaria: su entrenamiento con validacion estricta del harness lo hace util como referencia para probar validadores de esquemas JSON en sistemas de segunda opinion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye ficheros de evaluacion sobre 60 casos retenidos (`eval_val60_summary.json` y `eval_val60_baseline_summary.json`) frente al GGUF base de MedDroid-v9, con el mismo harness, temperatura 0.2, top_k 40, top_p 0.95 y n_ctx 8, pero no se han proporcionado las cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el fichero GGUF Q4_K_M ocupa 2.49 GB, por lo que la carga completa en GPU requiere espacio para pesos mas overhead de contexto (n_ctx 8192 en la evaluacion).
- GPU recomendadas: no disponibles de forma especifica; el entrenamiento se realizo en 1x Tesla T4 (15.6 GB) con pico de 9.47 GB, por lo que cualquier GPU con al menos 10-12 GB de VRAM es suficiente para esa configuracion de entrenamiento.
- Cabe en GPU de consumo: si, dada la cuantizacion Q4_K_M y el tamano de 2.49 GB, en tarjetas consumer con 8 GB o mas de VRAM.
- Opciones de despliegue: `llama-cpp-python 0.3.37` con `Llama(model_path, n_ctx=8192, n_gpu_layers=-1)`; tambien es compatible con `llama.cpp` (conversion y cuantizacion hechas con el tag b13693) y, por el formato GGUF, con Ollama y otros runners GGUF.
- Latencia y throughput: no disponibles; la evaluacion se ejecuto con temperatura 0.2, top_k 40 y top_p 0.95, pero no se reportan tiempos por caso en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 finetuned (este) | Base 4B; LoRA 14.9M fusionado | n_ctx_train 131072; inferencia 8192 | Eval de 60 casos con harness propio; cifras no disponibles | health-ai-developer-foundations | Hugging Face (`gyubinh001/meddroid-v9-finetuned`) |
| MedDroid-v9 base GGUF | 4B (base MedGemma) | No disponible | Baseline del mismo eval de 60 casos; cifras no disponibles | Google Health AI Developer Foundations | `CryptoGod97/meddroid-v9/medgemma-4b-it.Q4_K_M.gguf` |
| MedDroid-v9 LoRA original | LoRA r=8 alpha=16 sobre MedGemma-4B | No disponible | Punto de partida sin el ajuste de formato | Google Health AI Developer Foundations | `CryptoGod97/meddroid-v9-lora` |
| google/medgemma-4b-it | 4B | No disponible en la informacion | No disponible | Health AI Developer Foundations | Modelo base de Google |

## Limitaciones y advertencias

- Uso exclusivo de investigacion y educacion: no es un dispositivo medico ni esta destinado a decisiones clinicas; devuelve una lista ordenada de posibilidades, nunca un diagnostico final.
- Riesgo de alucinacion: el propio autor advierte de que el modelo puede equivocarse; la decision final corresponde al clinico.
- Idioma: solo ingles (`en`), sin soporte multilingue declarado.
- Sesgos: no se documentan sesgos especificos; los datos provienen de informes de casos PMC de acceso abierto, lo que puede introducir sesgos de seleccion editorial.
- Restricciones de licencia: la licencia `health-ai-developer-foundations` impone los terminos de Google para IA sanitaria, por lo que conviene revisar las condiciones antes de cualquier uso comercial.
- Formato de salida rigido: el modelo esta ajustado para el harness `meddroid_eval.py` y su esquema JSON de dos partes; usarlo fuera de ese formato puede degradar la utilidad.
- Cobertura de evaluacion limitada: los resultados disponibles corresponden a 60 casos retenidos y no a benchmarks publicos estandar.
- Datos de entrenamiento: 2,500 casos de entrenamiento, con 882 pares de preservacion de texto libre; el volumen es reducido para dominios medicos amplios.
- Riesgo de sobreajuste al harness: el entrenamiento prioriza el cumplimiento de formato sobre la precision diagnostica y no se reportan metricas de acierto diagnostico.

## Enlaces

- Hugging Face: https://huggingface.co/gyubinh001/meddroid-v9-finetuned
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Modelo espejo no restringido usado en entrenamiento: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- LoRA de partida: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- GGUF base de MedDroid-v9: https://huggingface.co/CryptoGod97/meddroid-v9
- Dataset de entrenamiento: https://huggingface.co/datasets/zou-lab/MedCaseReasoning
