# MentX-MedAI/MentX-MedGround-9B

## Resumen

MentX-MedGround-9B es un modelo vision-lenguaje (VLM) medico de 9B parametros, desarrollado por MentX-MedAI y afinado a partir de Qwen/Qwen3.5-9B. Su proposito es especializarse en grounding visual: localizar lesiones de forma precisa y con coordenadas verificables en multiples modalidades de imagen medica (CT, MRI, rayos X, ecografia y endoscopia gastrointestinal), tanto en estudios aislados como en seguimiento longitudinal con dos exploraciones.

El modelo ataca un problema concreto de los VLM medicos actuales: la falta de grounding espacial fiable. Segun la model card, los modelos generalistas y medicos de mayor tamano fallan al detectar lesiones sutiles, generan hallazgos inexistentes en exploraciones normales y no mantienen la misma lesion entre visitas de seguimiento. MedGround-9B se posiciona como un especialista de percepcion que proporciona evidencia visual para sistemas de razonamiento clinico de nivel superior, dentro de una vision modular de la IA clinica.

Es relevante ahora por su rendimiento en la comparativa publicada por el autor: en MentX-Grounding-Bench obtiene T1 OvF1@0.5 de 44,76 frente a 16,49 del modelo base Qwen3.5-9B y 35,26 de Kimi-K3.1-Pro (2,8T-A104B), y en T2 Joint@0.5 alcanza 38,89 frente a 0,00 del base. El modelo se publica bajo licencia Apache 2.0, es de tipo denso y usa pesos en safetensors (unos 18 GB en BF16, repositorio de 19,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje denso basado en transformers (arquitectura Qwen 3.5, tipo qwen3_5); pipeline image-text-to-text |
| Parametros totales | 9.653.104.368 (aproximadamente 9B, denso) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en BF16 safetensors |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

MentX-MedGround-9B es un VLM denso de 9B parametros obtenido mediante post-entrenamiento sobre Qwen/Qwen3.5-9B (la etiqueta del Hub indica finetune del modelo base). Combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text, y genera sus predicciones de localizacion en un formato estructurado: coordenadas normalizadas en el rango entero [0, 1000] como [xmin, ymin, xmax, ymax] con origen en la esquina superior izquierda, precedidas de una breve observacion visual de razonamiento clinico.

El post-entrenamiento esta orientado a grounding visual especializado y a la retencion de capacidad medica general. La model card afirma que se suprime el olvido catastrofico y que, en el mismo split de 441 preguntas de MedBench 5.0 VLM Self-Test, la metrica MedDetect pasa de 8,1 a 38,9 (un aumento de 4,8x) y el Overall de 12 tareas sube de 48,3 a 53,3 respecto a Qwen3.5-9B. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Localizacion de lesiones multi-modalidad: CT, MRI, rayos X, ecografia y endoscopia gastrointestinal, con salida de coordenadas [xmin, ymin, xmax, ymax] normalizadas en [0, 1000].
- Retencion de negativos: supresion de falsos positivos en exploraciones normales (T1 Spec de 84,81 en modo Thinking y 93,67 en modo Non-Thinking).
- Seguimiento longitudinal a doble fotograma: compara la exploracion previa y la actual para identificar la misma lesion y determinar su progresion fisica de tamano (T2 Joint@0.5 de 38,89; direccion de cambio con 53,57 de acierto).
- Razonamiento visual conciso: emite observaciones breves y clinicas antes de las coordenadas JSON estructuradas, manteniendo la inferencia rapida.
- Modos con y sin razonamiento: la model card menciona un modo Thinking y un modo Non-Thinking (enable_thinking=False).
- Capacidad medica general retenida tras el afinado (12 tareas de MedBench 5.0 VLM Self-Test, Overall 53,3).
- Idiomas chino e ingles; no se declaran capacidades de audio ni de otro tipo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Soporte a radiologia en la deteccion de lesiones: el modelo localiza lesiones en CT/MRI/rayos X devolviendo cajas normalizadas que un sistema de revision puede superponer sobre la imagen, lo que reduce el coste de revision manual y permite priorizar casos con hallazgos.
- Seguimiento longitudinal de pacientes oncologicos: con dos exploraciones (previa y actual) identifica la misma lesion y estima si ha crecido o disminuido, util para informes de progression en consultas de seguimiento.
- Control de calidad y deteccion de falsos positivos: al mantener una especificidad de 84,81 en modo Thinking (93,67 en Non-Thinking), es adecuado para filtrar alertas de normaleidad y reducir el volumen de revisiones innecesarias en sistemas de triaje.
- Endoscopia gastrointestinal asistida: localiza lesiones en imagenes endoscopiadas, por ejemplo pólipos o hallazgos mucosos, generando candidatos que el endoscopista valida en tiempo real.
- Generacion de evidencia visual para pipelines de razonamiento clinico: actua como especialista de percepcion que suministra coordenadas verificables a modelos de razonamiento superiores en una arquitectura multi-agente; su formato JSON estructurado facilita el encaje en pipelines.
- Ecografia y rayos X de bajo coste: al ser un modelo de 9B que cabe en GPU de 24 GB, puede desplegarse en equipos locales de hospitales o clinicas sin dependencia de la nube, con el requisito de estar conectado con revisión por personal cualificado.
- Investigacion en grounding visual medico: su benchmark y toolkit de evaluacion publicados permiten reproducir y comparar metricas de localizacion (F1@0.5, Recall@0.5, Joint@0.5) en investigacion academica.

## Benchmarks y rendimiento

Tabla 1: MentX-Grounding-Bench (decodificacion greedy, temperatura 0,0, media de 3 ejecuciones).

| Modelo | Tamano | T1 OvF1@0.5 | T1 Spec | T2 Joint@0.5 | T2 Dir Acc |
|---|---|---:|---:|---:|---:|
| MentX-MedGround-9B (Ours) | 9B denso | 44,76 | 84,81 | 38,89 | 53,57 |
| Kimi-K3.1-Pro | 2,8T-A104B | 35,26 | 75,11 | 12,70 | 38,49 |
| LingSante-3.1-air-VL | 124B-A5.5B | 23,92 | 67,09 | 3,57 | 39,69 |
| Sage-Med-Preview | 35B-A3B | 22,66 | 61,18 | 11,51 | 37,30 |
| Qwen3.5-397B-A17B | 397B-A17B | 19,75 | 69,20 | 1,59 | 26,59 |
| Qwen3.5-35B-A3B | 35B-A3B | 17,53 | 68,78 | 0,40 | 31,74 |
| Qwen3.5-9B (base) | 9B denso | 16,49 | 64,56 | 0,00 | 2,38 |

Datos adicionales de la model card: en T1, Recall@0.50 de lesiones positivas pasa de 15,96% (Qwen3.5-9B base) a 40,61% en modo Thinking. En modo Non-Thinking: T1 OvF1@0.5 = 38,37, T1 Spec = 93,67, T2 Joint@0.5 = 33,73. En MedBench 5.0 VLM Self-Test (441 preguntas): MedDetect 8,1 → 38,9 y Overall de 12 tareas 48,3 → 53,3. En MedSG-Bench se evaluaron las 9.630 preguntas con MentX-MedEval, pero en la informacion proporcionada no aparece la tabla numerica de resultados de ese benchmark; no se dispone de resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: ≥24 GB en BF16 para inferencia; ≥40 GB recomendados para contexto largo o alta concurrencia, segun la model card. Los pesos ocupan unos 18 GB en safetensors BF16 (repositorio de 19,3 GB).
- GPU recomendadas: A100 40/80 GB, H100 y L40S para despliegue en servidor; en consumer, una RTX 4090 (24 GB) queda en el limite justo del minimo indicado.
- Cabe en consumer GPU: si, en modelos de 24 GB (por ejemplo RTX 4090) con margen limitado; cuantizaciones mas agresivas podrian reducir el requisito, aunque no se han publicado tipos de cuantizacion.
- Opciones de despliegue: transformers (biblioteca declarada); la model card no enumera vLLM, llama.cpp, Ollama ni TGI. La etiqueta endpoints_compatible indica compatibilidad con endpoints del Hub.
- Decodificacion recomendada: greedy determinista (temperature=0.0, do_sample=False) para grounding reproducible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | T1 OvF1@0.5 | T2 Joint@0.5 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| MentX-MedGround-9B | 9B denso | No disponible | 44,76 | 38,89 | Apache 2.0 | HF (MentX-MedAI/MentX-MedGround-9B) |
| Kimi-K3.1-Pro | 2,8T-A104B | No disponible | 35,26 | 12,70 | No disponible | No disponible en la informacion |
| Qwen3.5-9B | 9B denso | No disponible | 16,49 | 0,00 | No disponible | HF (Qwen/Qwen3.5-9B) |
| Sage-Med-Preview | 35B-A3B | No disponible | 22,66 | 11,51 | No disponible | No disponible en la informacion |
| LingSante-3.1-air-VL | 124B-A5.5B | No disponible | 23,92 | 3,57 | No disponible | No disponible en la informacion |

En la comparativa de la model card, MedGround-9B supera en T1 OvF1@0.5 y T2 Joint@0.5 a modelos MoE de hasta 2,8T parametros totales, y su ventaja frente a Qwen3.5-9B base es notable en deteccion de lesiones y seguimiento longitudinal.

## Limitaciones y advertencias

- No es un dispositivo medico: la model card indica explicitamente que es un modelo de investigacion, que sus salidas pueden ser incompletas o inexactas y que no sustituye consejo, diagnostico o tratamiento medico profesional. Todo uso clinico o comercial de alto riesgo exige revision por personal cualificado, validacion independiente y cumplimiento de normativa de privacidad, seguridad y sanidad.
- Riesgo de alucinacion: aunque se reporta baja tasa de falsos positivos (especificidad de 84,81 en Thinking y 93,67 en Non-Thinking), persiste el riesgo de hallazgos inexistentes, especialmente en exploraciones normales.
- Sesgos y dominios: los datos de entrenamiento y evaluacion provienen de conjuntos especificos; no se documentan sesgos por poblacion, modalidad o normas clinicas de otros paises.
- Contexto: no se ha publicado la longitud de contexto, lo que dificulta dimensionar aplicaciones con muchos estudios o informes largos.
- Idiomas: solo chino e ingles; no hay soporte declarado para castellano.
- Licencia: Apache 2.0 permite uso comercial, pero las advertencias de la model card sobre evaluacion clinica independiente preceden cualquier despliegue.
- Reproducibilidad: las recomendaciones de decodificacion greedy con temperature=0.0 son importantes para evitar jitter en coordenadas; usar decodificacion muestral puede degradar la precision espacial.
- Cuantizacion y despliegue: no se documentan tipos de cuantizacion ni soporte de motores de inferencia optimizados.
- Estado de madurez: modelo muy reciente (creado el 24 de diciembre de 2026, 81 descargas, 14 likes); la validacion externa es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/MentX-MedAI/MentX-MedGround-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Web del autor: https://mentx.com/
- GitHub: https://github.com/MentX-MedAI/MentX-MedGround-9B
- Blog tecnico: https://mentx-medai.github.io/blog/mentx-medground-9b/
- Benchmark: https://huggingface.co/datasets/MentX-MedAI/MentX-Grounding-Bench
- Toolkit de evaluacion: https://github.com/MentX-MedAI/MentX-MedEval
- Demo online: https://huggingface.co/spaces/hugging-apps/mentx-medground-9b
- Referencia arXiv citada en la model card (Sage-Med / MedSG-Bench): https://arxiv.org/abs/2611.34575
