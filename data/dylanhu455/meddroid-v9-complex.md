# dylanhu455/meddroid-v9-complex

## Resumen

MedDroid-v9 Complex es un ajuste fino QLoRA de `CryptoGod97/meddroid-v9-lora`, a su vez derivado de `google/medgemma-4b-it`, orientado a la generacion de diagnosticos diferenciales estructurados en casos clinicos complejos. Lo publica el usuario `dylanhu455` como artefacto cuantizado en GGUF (`Q4_K_M`) para el hackathon MedDroid-v9 de IA offline para casos complejos. El modelo resuelve un problema muy concreto: forzar al modelo base a emitir JSON estricto y validable en dos llamadas (`p_dx` para diagnostico diferencial y `p_qt` para preguntas aclaratorias), algo que el baseline incumplia en el 100% de los casos segun la evaluacion del autor.

La relevancia practica esta en el entorno de despliegue: un GGUF de 2,49 GB que corre en una GPU de consumo (probado en RTX 4090 con `n_ctx=8192`) y que alcanza el 100% de validacion estricta en los conjuntos `test_cases_20` y `val_50` del autor, frente al 75% y 50% del baseline. Es un modelo de 4B parametros, solo texto en ingles, con licencia Health AI Developer Foundations de Google y restricciones explicitas de uso: investigacion y educacion, no dispositivo medico ni atencion al paciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, base `google/medgemma-4b-it`) con adaptador LoRA fusionado |
| Parametros totales | 4B (escala del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en la evaluacion (`n_ctx=8192`); `max_seq_length=3072` durante el entrenamiento |
| Tipos de cuantizacion | Q4_K_M (unico artefacto publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Health AI Developer Foundations (`health-ai-developer-foundations`, terminos en developers.google.com) |
| Formato de pesos | GGUF (`meddroid-v9-complex.Q4_K_M.gguf`, 2.489.902.496 bytes); el repo tambien declara safetensors en tags |
| Tamano del repo | 2,6 GB |
| Modelo base | `google/medgemma-4b-it`, adaptador `CryptoGod97/meddroid-v9-lora` |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-4b-it`, un transformer decoder-only de la familia Gemma 3 con torre de vision multimodal. Sobre el adaptador LoRA existente `CryptoGod97/meddroid-v9-lora` (`r=8`, `alpha=16`, `dropout=0.05`, solo capas de lenguaje) se aplica un segundo ajuste QLoRA con Unsloth en una NVIDIA L4 de 24 GB. La torre de vision permanece congelada durante todo el entrenamiento, por lo que el proyector multimodal `medgemma-4b-it.F16-mmproj.gguf` del repo base sigue siendo compatible para entradas multimodales.

Los datos de SFT provienen de `dylanhu455/meddroid-v9-sft-targets`, generados estrictamente a partir de `train.parquet` del dataset MIT `zou-lab/MedCaseReasoning` (sin solapamiento con `val.parquet`, `test.parquet` ni `test_cases_20.jsonl`). Son 1.000 casos complejos de 680 revistas medicas convertidos en 2.000 turnos exactos de dos llamadas (`p_dx` + `p_qt`) mediante `gemini-3.8-flash`, filtrados con `meddroid_eval.validate()`, `word_match_rank == 1`, regex de ICD-10 de la OMS, grounding secuencial de hechos `f1..fk` y comprobaciones anti-eco de placeholders. El conjunto se balancea en tres regimenes de condicionamiento: 496 casos sin diagnostico de trabajo (`anchoring: null`), 350 con diagnostico de trabajo incorrecto (`anchoring.supported: false`) y 154 con diagnostico de trabajo correcto (`anchoring.supported: true`). El entrenamiento usa enmascarado de perdida solo sobre la respuesta del asistente tras `<start_of_turn>model\n` (`completion_only=true`, `bf16=true`, batch efectivo 16, cosine schedule, `warmup_ratio=0.08`, 2 epocas). Se barrio con dos tasas de aprendizaje: `5e-5` (`best_eval_loss=0.7745`, 3364,9 s) y `1e-4` (`best_eval_loss=0.7433`, 3061,4 s); se selecciono la segunda y se cuantizo a `Q4_K_M`.

## Capacidades

- Generacion de texto en ingles con formato conversacional (formato de chat de Gemma, sin system prompt en el harness oficial).
- Razonamiento clinico estructurado: emite diagnosticos diferenciales ordenados con codigos ICD-10 validos, enlaces de evidencia, banderas rojas, preguntas aclaratorias y sugerencias de pruebas diagnosticas.
- Salida en JSON estricto validable en dos llamadas (`p_dx` y `p_qt`), con cumplimiento del 100% en los conjuntos evaluados por el autor.
- Condicionamiento por diagnostico de trabajo: distingue entre ausencia de diagnostico de trabajo (`anchoring: null`), diagnostico de trabajo incorrecto (`anchoring.supported: false`) y correcto (`anchoring.supported: true`), evitando anclaje cuando no hay diagnostico de trabajo.
- Grounding de hechos mediante identificadores secuenciales `f1..fk`.
- Soporte multimodal heredado de MedGemma (torre de vision congelada, proyector `medgemma-4b-it.F16-mmproj.gguf` compatible), aunque el entrenamiento y la evaluacion son solo texto.
- Ejecucion offline con `llama.cpp`; el autor no documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Apoyo a la decision diagnostica diferencial en entornos clinicos: el modelo genera una lista ordenada de diagnosticos con codigos ICD-10 y banderas rojas a partir de la historia del caso, util como borrador que el clinico revisa. Su ventana de 8192 tokens permite incluir historiales extensos de casos complejos.
- Evaluacion reproducible de pipelines clinicos offline: el harness `meddroid_eval.py` con `validate()` permite comprobar cumplimiento de esquema en cada ejecucion, algo relevante en entornos sin conectividad donde no se puede depender de APIs externas.
- Triage de casos con diagnostico de trabajo: el modelo detecta anclaje (por ejemplo, si el diagnostico de trabajo sugerido no esta respaldado por la evidencia) y marca `anchoring.supported: false`, util en sistemas de segunda opinion.
- Generacion de preguntas aclaratorias para historias clinicas incompletas: la segunda llamada (`p_qt`) produce preguntas dirigidas que un profesional puede usar para completar la anamnesis antes de decidir pruebas.
- Formacion medica y simulacion de casos: al entrenarse sobre casos de revistas PMC sesgados hacia presentaciones raras, sirve para estudiar presentaciones atipicas de enfermedades con material de referencia enlazado.
- Investigacion sobre ajuste fino de modelos medicos pequenos: el repositorio documenta receta completa (datos, filtros, barrido de LR, cuantizacion) y resultados comparados con el baseline, lo que lo convierte en una referencia metodologica reproducible.
- Despliegue en hardware modesto: un GGUF de 2,49 GB con pico de RAM de 2.985,4 MB permite ejecutar el modelo en portatiles o estaciones con GPU de consumo, sin depender de la nube.

## Benchmarks y rendimiento

Evaluacion offline del autor con `llama.cpp` Q4_K_M en RTX 4090, `n_ctx=8192`, `temp=0.2`, `top_k=40`, `top_p=0.95`, harness oficial de dos llamadas sin system prompt, `seed=42`:

| Split | Modelo | Validator pass | JSON estricto | Null anchoring (sin WD) | Top-1 | Top-3 | Top-5 | Seg/caso |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `test_cases_20` (n=20) | Baseline `CryptoGod97/meddroid-v9` | 75,0% (15/20) | 0,0% (0/20) | 10,0% | 35,0% | 45,0% | 45,0% | 8,92 |
| `test_cases_20` (n=20) | Fine-tuned (este repo) | 100,0% (20/20) | 100,0% (20/20) | 100,0% | 45,0% | 50,0% | 55,0% | 5,96 |
| `val_50` (n=50) | Baseline `CryptoGod97/meddroid-v9` | 50,0% (25/50) | 0,0% (0/50) | 6,0% | 24,0% | 30,0% | 30,0% | 8,63 |
| `val_50` (n=50) | Fine-tuned (este repo) | 100,0% (50/50) | 100,0% (50/50) | 100,0% | 26,0% | 32,0% | 36,0% | 5,84 |
| `SAMPLE_MM_WD` (caso con WD, mieloma multiple) | Baseline `CryptoGod97/meddroid-v9` | 0,0% (4 errores) | 0,0% | — | 100,0% | 100,0% | 100,0% | 12,16 |
| `SAMPLE_MM_WD` | Fine-tuned (este repo) | 100,0% (0 errores) | 100,0% | — | 0,0% | 0,0% | 100,0% | 6,00 |

Pico de memoria host (RSS): 2.985,4 MB frente a 3.567,3 MB del baseline. El autor senala que el README oficial de la competicion reporta 17/20 problemas de formato en su entorno de referencia (Top-1 40%, Top-3 50%, Top-5 55%). No hay resultados publicados de benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto Q4_K_M ocupa 2,49 GB; con `n_ctx=8192` y overhead de KV cache, cabe holgadamente en GPUs de 8 GB. El autor reporta un pico de RAM host de 2.985,4 MB.
- GPU recomendadas: RTX 4090 (entorno de evaluacion del autor, 5,84-5,96 s por caso en los splits evaluados). Por tamano, cualquier GPU consumer con 8 GB o mas deberia ser suficiente; el autor no documenta pruebas en otras GPU.
- Cabe en GPU de consumo: si, con el GGUF Q4_K_M.
- Opciones de despliegue: `llama.cpp` (probado con `llama.cpp v0.4.10+cu132`), y por extension los runners compatibles con GGUF (Ollama, llama-cpp-python). El autor no documenta vLLM ni TGI.
- Latencia y throughput estimados: 5,96 s/caso en `test_cases_20`, 5,84 s/caso en `val_50` y 6,00 s/caso en `SAMPLE_MM_WD` sobre RTX 4090; el baseline tarda 8,92 s, 8,63 s y 12,16 s respectivamente. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dylanhu455/meddroid-v9-complex` (este repo) | 4B (base MedGemma) | 8192 tokens en evaluacion | 100% validator pass, 100% JSON estricto; Top-1 45% (`test_cases_20`) | Health AI Developer Foundations | GGUF Q4_K_M en HF |
| `CryptoGod97/meddroid-v9` (baseline) | 4B (base MedGemma) | no disponible | 75% validator pass, 0% JSON estricto; Top-1 35% (`test_cases_20`) | no disponible en esta ficha | GGUF en HF, con proyector multimodal F16 |
| `google/medgemma-4b-it` (modelo base) | 4B | no disponible en la informacion | no evaluado en el harness del autor | Health AI Developer Foundations | safetensors y GGUF en HF |

La comparativa se limita a la familia MedGemma porque el autor no aporta resultados frente a otros modelos medicos abiertos. El dato diferencial de este ajuste no es la precision diagnostica Top-1 (que sube solo 10 puntos en `test_cases_20` y 2 puntos en `val_50`), sino el cumplimiento de esquema (100% frente a 0% de JSON estricto) y la eliminacion de alucinaciones de anclaje cuando no hay diagnostico de trabajo.

## Limitaciones y advertencias

- No es un dispositivo medico ni debe usarse para atencion al paciente; el autor lo restringe a investigacion y educacion. Las salidas pueden ser incompletas o incorrectas y no sustituyen el juicio clinico.
- Sesgo hacia presentaciones raras: el entrenamiento usa casos publicados en PMC (`MedCaseReasoning`), sesgados hacia enfermedades poco frecuentes. En el caso sintetico `SAMPLE_MM_WD`, el modelo acierta el formato al 100% pero coloca el mieloma multiple en 5a posicion en lugar de 1a.
- Escala de 4B: el autor advierte de dosis de farmacos imprecisas y deriva ocasional de detalles clinicos.
- Riesgo de alucinacion: el baseline generaba valores no nulos en `anchoring` cuando no habia diagnostico de trabajo; el ajuste lo corrige en los conjuntos evaluados (100% null anchoring), pero no hay garantia fuera de distribucion.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Licencia restrictiva: Health AI Developer Foundations de Google; es necesario revisar los terminos antes de cualquier uso comercial o clinico.
- Evaluacion limitada: los resultados provienen de un harness propio del autor con 20 y 50 casos y un unico caso adicional; no hay benchmarks generales publicados ni evaluacion por terceros.
- Repo con 0 descargas y 0 likes en el momento de la consulta; el artefacto es reciente (creado el 2026-12-18) y no ha sido validado de forma independiente.
- La torre de vision esta congelada y no fue entrenada; el soporte multimodal es heredado del base y no esta evaluado en este ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dylanhu455/meddroid-v9-complex
- Adaptador base: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Repo baseline con proyector multimodal: https://huggingface.co/CryptoGod97/meddroid-v9
- Dataset de targets SFT: `dylanhu455/meddroid-v9-sft-targets` (referenciado en la model card, sin URL explicita)
- Dataset de casos: `zou-lab/MedCaseReasoning` (MIT, referenciado en la model card, sin URL explicita)
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
