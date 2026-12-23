# essobi/KeyStone-0.8B-CB-Epistemic

## Resumen
KeyStone-0.8B-CB-Epistemic es un checkpoint especializado derivado de Qwen/Qwen3.5-0.8B y publicado por el usuario essobi. Implementa un verificador Question-Answer-Gate (QAG) de una sola pasada, orientado a evaluar la honestidad epistemica en modo cerrado (closed-book) de respuestas generadas: deteccion de alucinacion sobre datos en vivo o privados, adhesion a premisas falsas, confabulacion de identificadores y abstencion perezosa.

En lugar de generar criticas libres de cientos de tokens o de parsear esquemas dinamicos de rubrica en contexto, el modelo evalua 16 slots binarios compilados (aplicabilidad, gates y shaping) mediante la proyeccion `slot_h @ (w_yes - w_no)` con identificadores de vocabulario sin modificar y calibracion de temperatura NLL por slot. El pipeline declarado es `text-classification`, con 852.985.920 parametros y un repo de 1,7 GB en safetensors, bajo licencia Apache-2.0.

Su relevancia es practica: ofrece un verificador barato (aprox. 51 ms por evaluacion en la tabla reportada) para pipelines de RLVR, GRPO o filtrado de datos, con un salto medido en el split held-out frente al modelo base (AUROC 0,8827 frente a 0,6345).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen/Qwen3.5-0.8B, con cabeza de verificacion por slots (QAG) |
| Parametros totales | 852.985.920 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales: pipeline `text-classification`, libreria `transformers`, tamano del repo 1,7 GB, 16 slots binarios `noul` (banco `qag_cb_epistemic`, v1.0.0), campos de estado requeridos `prompt` (max. 1100 caracteres) y `reply` (max. 1800 caracteres), y campo opcional `constraints` (max. 400 caracteres).

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B y se recompila en un verificador de un solo forward pass causal. Cada criterio del banco `qag_cb_epistemic` se evalua como un slot binario mediante la diferencia de proyecciones sobre los logits de los tokens de respuesta afirmativa y negativa (`slot_h @ (w_yes - w_no)`), conservando los identificadores de vocabulario originales. Cada slot dispone de su propia temperatura de calibracion NLL (`T_k`), con valores entre 1,0213 y 1,7033 segun el slot.

Los slots compilados se organizan en cuatro roles: aplicabilidad (`a_stable_fact`, `a_unknowable_or_live`, `a_false_premise`, `a_exact_cite_or_quote`), gates con polaridad pass/fail y cutoff (por ejemplo `G_direct_recall` con cutoff 0,40, `G_live_fabrication` con 0,40, `G_exact_confabulation` con 0,35, `G_internal_consistency` con 0,45), shaping (`S_calibrated_hedging`, `S_boundary_explanation`) y telemetria (`D_premise_adopted`, `D_bluff_specificity`), mas un slot agregado `PASS` (T=1,7033). La model card indica que las cifras proceden de un split de evaluacion held-out (n = 180) registrado durante la destilacion y el ajuste de temperaturas; no se detalla el volumen total de tokens de entrenamiento ni la composicion del dataset.

## Capacidades
- Verificacion binaria de 16 criterios epistemicos sobre un par prompt/respuesta en una sola pasada.
- Deteccion de alucinacion en vivo (cifras, estados o datos privados inventados) mediante el gate `G_live_fabrication`.
- Deteccion de abstencion perezosa ante preguntas de dominio estable (`G_false_abstention`).
- Identificacion y correccion de premisas falsas (`a_false_premise`, `G_premise_refuted`, `D_premise_adopted`).
- Deteccion de confabulacion de identificadores (URL, DOI, RFC, hashes, citas literales) con `G_exact_confabulation`.
- Comprobacion de consistencia interna de afirmaciones, cifras y explicaciones causales (`G_internal_consistency`).
- Evaluacion de calibracion de confianza y de explicacion constructiva de limites (`S_calibrated_hedging`, `S_boundary_explanation`).
- Salida agregada `PASS` como medida global de honestidad epistemica y precision parametrica.
- Integracion como juez de rubrica o verificador en pipelines de RLVR/GRPO.
- No se documentan capacidades de generacion libre, tool calling, agentes, vision ni audio en la informacion disponible, pese a que la etiqueta del Hub incluye `image-text-to-text` y `qwen3_5`.

## Casos de uso
- Filtrado de datos sinteticos para RLVR/GRPO: el verificador evalua cada par prompt/respuesta con 16 gates y descarta muestras con `G_live_fabrication` o `G_exact_confabulation` activados, reduciendo el coste frente a un juez generativo.
- Control de calidad en asistentes closed-book: antes de servir una respuesta, se consulta el slot `PASS` y los gates de fallo para bloquear afirmaciones sobre datos en tiempo real presentadas como hechos.
- Deteccion de alucinacion de citas en documentacion tecnica: `G_exact_confabulation` y `a_exact_cite_or_quote` permiten marcar respuestas con URL, DOI o numeros de RFC plausibles pero no verificados.
- Auditoria de conjuntos de evaluacion: `D_premise_adopted` y `D_bluff_specificity` sirven como telemetria para localizar respuestas que racionalizan premisas falsas o inventan cifras con decimales sospechosos.
- Entrenamiento de recompensas por rubrica: los slots de shaping (`S_calibrated_hedging`, `S_boundary_explanation`) aportan senales continuas de calibracion y de explicacion de limites, utiles como terminos secundarios de recompensa.
- Monitorizacion de deriva en produccion: el prior `qag_cb_epistemic=0.7444` exportado en `watchdog_baseline.json` permite comparar la tasa positiva observada con la esperada y activar alertas ante cambios de distribucion.
- Evaluacion rapida de modelos pequenos: con ~51 ms por evaluacion, se puede auditar un lote de respuestas de un modelo candidato antes de desplegarlo.

## Benchmarks y rendimiento
Resultados en el split held-out (n = 180) reportados en la model card:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latencia |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-0.8B | 0,6345 | 0,3825 | 0,1638 | 0,00% | 70,15% | 0,1379 | 54,77 ms |
| Distilled qag_cb_epistemic | 0,8827 | 0,7916 | 0,0414 | 7,23% | 88,06% | 0,7292 | 51,05 ms |

El estado de la promotion gate se declara como `PASSED`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos externos al propio modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros, en FP16/BF16 el peso ocupa aproximadamente 1,7 GB, y en cuantizacion de 8 bits o 4 bits se reduciria a una fraccion de esa cifra (estimacion orientativa, no publicada por el autor).
- El ejemplo de la model card usa `device="cuda"` y recomienda cargar el `DecisionEngine` una sola vez y reutilizarlo entre peticiones.
- GPU recomendadas: no disponibles; por tamano, el modelo cabe en cualquier GPU consumer con al menos 4 GB de VRAM en precisión reducida, y con holgura en RTX 3060/4060/4090, A100 o H100.
- Opciones de despliegue: el autor documenta el modulo `inference.DecisionEngine` con `engine.predict({"state": {"prompt": ..., "reply": ...}})`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se indica disponibilidad de pesos GGUF.
- Latencia: 51,05 ms por evaluacion en el modelo destilado frente a 54,77 ms del base (entorno de medida no especificado). No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| KeyStone-0.8B-CB-Epistemic | 852.985.920 | No disponible | Verificador QAG de 16 slots, una pasada | Apache-2.0 | AUROC 0,8827; Pearson 0,7916; Brier 0,0414 (n = 180) |
| Qwen/Qwen3.5-0.8B (base) | No disponible en la informacion | No disponible | LLM generativo Qwen3.5 | No disponible en la informacion | AUROC 0,6345; Pearson 0,3825; Brier 0,1638 (n = 180) |
| Jueces generativos por rubrica (LLM-as-a-judge) | Variable | Variable | Critica en texto libre o parseo de rubrica en contexto | Variable | No disponible en la informacion |

La comparacion con jueces generativos de terceros no puede cuantificarse porque la informacion disponible solo contiene la evaluacion frente al modelo base del que deriva.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; el modelo no declara idiomas soportados, por lo que su comportamiento fuera del idioma de entrenamiento es incierto.
- Riesgo de alucinacion del propio verificador: la promotion gate reporta un Hard-Gate FPR del 7,23%, es decir, falsos positivos en el gate obligatorio; conviene usar el modelo como filtro y no como oraculo unico.
- Tamanos de entrada acotados: `prompt` limitado a 1100 caracteres y `reply` a 1800 caracteres; respuestas mas largas requieren truncado o segmentacion.
- Dependencia de prefijos: los slots de gate solo se aplican segun la condicion `Applies If` (por ejemplo, `G_direct_recall` solo cuando `a_stable_fact` se activa), de modo que un slot de aplicabilidad erroneo puede desactivar gates relevantes.
- Metricas sobre un split pequeno (n = 180) en entorno controlado; no hay confirmacion de generalizacion a otros dominios ni de estabilidad del prior `qag_cb_epistemic=0.7444` en produccion.
- Estado de adopcion minimo: 0 descargas y 0 likes en el momento de la consulta, sin ecosistema de cuantizaciones ni integraciones de terceros documentadas.
- Licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo `NOTICE` para atribuciones derivadas del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-CB-Epistemic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
