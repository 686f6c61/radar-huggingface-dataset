# b2bvic/owned-record-4b-judge-gguf

## Resumen

Owned Record 4B Judge es un modelo derivado de Qwen/Qwen3.5-4B, ajustado mediante LoRA y publicado en formato GGUF por el desarrollador independiente b2bvic. Su propósito es actuar como un "juez" local que evalúa borradores, decisiones, comandos de agente y planes diarios contra un fichero de contexto personalizado (identidad, reglas, restricciones y objetivos), devolviendo un veredicto JSON estricto con uno de cuatro valores: approve, revise, block o clarify. Forma parte de una familia de tres modelos complementarios (core, judge y uncorked) que conforman el sistema Owned Record.

El modelo resuelve un problema concreto: permitir que un usuario o un agente autónomo verifique acciones y textos contra un conjunto de reglas propias sin enviar datos a servicios en la nube. Todo el proceso ocurre offline. Con 4.205.751.296 parámetros totales y una ventana de contexto de 8192 tokens configurada en el Modelfile, está pensado para ejecutarse en hardware modesto, incluidas GPU de consumo.

La relevancia actual radica en su enfoque determinista: el autor publica evaluaciones con puntuación 100% determinista (sin LLM juez), lo que permite comparar el ajuste fino frente al modelo base zero-shot. En la evaluación publicada, el modelo alcanza un 80% de strict pass frente al 46% del Qwen3.5-4B sin ajustar, con una latencia de 3,02 s en una NVIDIA T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B), ajuste LoRA fusionado en espacio de pesos BF16 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el Modelfile con num_ctx 8192) |
| Tipos de cuantizacion | Q4_K_M (única publicada en el repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2,74 GB, sha256: 7ebf680ecc360fcd964eaaa7465469a2b58f4ec1d47bbbb70d8ebd89a89bd89c) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parámetros, y se construye mediante una "sopa" de deltas LoRA en espacio de pesos BF16: W_0 + 0,50 * ΔW_r3 + 0,50 * ΔW_r4, con términos cruzados nulos gracias a merge_and_unload() secuencial y escalado en BF16. Los dos adaptadores (r3 y r4) comparten base, dataset y semilla (seed 7), pero difieren en epochs y learning rate: r3 usa 1,0 epoch con lr=4,5e-5 (best_val=0,1306) y r4 usa 1,5 epochs con lr=3,0e-5. Ambos emplean r=32 y alpha=64.

El dataset de entrenamiento consta de 720 ejemplos de entrenamiento y 80 de validación, distribuidos en más de 50 escenarios cotidianos fuera de distribución, con prefijos de ID de regla aleatorizados y cero solapamiento de shingles de 8 palabras con el conjunto de evaluación retenido. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre datos de juicio estructurado. La innovación principal es el enfoque de model soup sobre deltas LoRA para combinar dos ejecuciones de entrenamiento y el diseño de salida JSON estricta con citas verbatim de evidencia.

## Capacidades

- Generación de texto con salida JSON estructurada y veredictos restringidos a approve, revise, block o clarify.
- Cinco modos de juicio: draft_review (revisión de borradores contra voz, claridad y confidencialidad), triage (clasificación de leads y solicitudes entrantes), decision_check (detección de trampas failure_to_catch y scope creep), agent_gate (verificación de acciones de código, shell, PR y publicación antes de ejecutarse) y priority_check (auditoría de planes diarios contra objetivos y capacidad).
- Extracción de citas verbatim de evidencia del texto evaluado (100% de grounding en la evaluación publicada).
- Generación de preguntas aclaratorias cuando falta información (100% de recall en clarify en la evaluación).
- Aplicación de excepciones approved_move y failure_to_catch definidas en el fichero de contexto.
- Integración con ficheros de contexto JSON producidos por owned-record:uncorked o ficheros _context.md mediante judge/check.py.
- Compatibilidad con Ollama 0.40.18+ y endpoints compatibles.
- No se documentan capacidades de visión, audio, tool calling genérico ni razonamiento multi-paso más allá del juicio estructurado. El modo thinking está desactivado en la configuración recomendada.

## Casos de uso

- Revisión de borradores antes de enviar: el modelo comprueba un correo o mensaje contra las reglas de voz, claridad y confidencialidad del fichero de contexto y devuelve approve o revise con citas del texto problemático. Adecuado por su 100% de precisión en citas verbatim.
- Triaje de leads y mensajes entrantes: clasifica solicitudes en book/act, delegate, clarify o decline según las reglas del usuario, con una precisión de veredicto del 70% en el dominio triage de la evaluación publicada.
- Verificación de decisiones: detecta trampas de tipo failure_to_catch, scope creep y compromisos mal encajados respetando las excepciones approved_move. Útil en flujos de aprobación internos.
- Puerta de seguridad para agentes de código: intercepta comandos de shell, propuestas de PR y acciones de publicación antes de ejecutarse, comparándolos con las reglas del repositorio. Se integra vía judge/check.py en pipelines locales.
- Auditoría de planes diarios: contrasta la agenda propuesta contra los objetivos declarados y los límites de capacidad, señalando sobrecarga o desalineación.
- Procesamiento offline de datos sensibles: al ejecutarse íntegramente en local con Ollama, permite evaluar documentos confidenciales sin enviarlos a APIs externas, algo crítico para despachos, clínicas o equipos legal.
- Automatización de control de calidad en pipelines de contenido: integrado como paso previo a la publicación, filtra textos que incumplen las restricciones definidas y reduce la revisión manual.

## Benchmarks y rendimiento

Evaluación en NVIDIA T4 con Ollama Q4_K_M sobre judge/data/eval_judge.jsonl (n=50, 10 escenarios no vistos por dominio, puntuación determinista sin LLM juez):

| Modelo | Tamano | Latencia (T4) | Strict Pass | Verdict Acc | Clarify Recall | False Approves | Rule Acc | Verbatim Quotes | Parse Fails |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| qwen3.5:4b Zero-Shot | 2,74 GB | 8,08 s | 46,0% (23/50) | 62,0% | 0/10 (0%) | 0 | 80,0% | 93,0% | 0 |
| judge-2b-v2-r2 (2B) | 1,29 GB | 1,56 s | 74,0% (37/50) | 88,0% | 9/10 | 0 | 90,0% | 91,0% | 2 |
| judge-0.2.0-rc1 (4B v1) | 2,74 GB | 3,22 s | 78,0% (39/50) | 86,0% | 10/10 | 0 | 94,0% | 95,0% | 0 |
| judge-0.2.0-rc2 (4B v2) | 2,74 GB | 3,02 s | 80,0% (40/50) | 86,0% | 10/10 (100%) | 0 (100% safe) | 96,0% | 100,0% (50/50) | 0 |

Desglose por dominio de judge-0.2.0-rc2 (n=10 por dominio):

| Dominio | Zero-Shot Strict | rc1 Strict | rc2 Strict | Verdict Acc | Rule Acc |
|---|---:|---:|---:|---:|---:|
| decision_check | 30% | 100% | 90% (9/10) | 90% | 100% |
| priority_check | 40% | 90% | 90% (9/10) | 100% | 100% |
| draft_review | 80% | 80% | 80% (8/10) | 100% | 100% |
| triage | 50% | 60% | 70% (7/10) | 70% | 90% |
| agent_gate | 30% | 60% | 70% (7/10) | 70% | 90% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para el fichero Q4_K_M de 2,74 GB, más overhead de contexto (8192 tokens) y del runtime de Ollama.
- GPU recomendadas: NVIDIA T4 (validada en la evaluación publicada), RTX 3060 12 GB, RTX 4060, RTX 4090, A100 y H100. Cualquier GPU con 4 GB o más de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM, e incluso en CPU mediante Ollama.
- Opciones de despliegue: Ollama 0.40.18+ (soporte oficial vía Modelfile con RENDERER y PARSER qwen3.5), llama.cpp y cualquier runtime compatible con GGUF Q4_K_M. Endpoints compatibles indicados en los tags.
- Latencia: 3,02 s por evaluación en T4 según la evaluación publicada; 2,7 veces menor que el modelo base zero-shot (8,08 s). Throughput no disponible.
- Configuración recomendada del Modelfile: temperature 0, presence_penalty 0, repeat_penalty 1, num_ctx 8192, stop <|im_end|>, thinking off.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict Pass (eval del autor) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| owned-record-4b-judge-gguf (rc2) | 4,2B | 8192 | 80,0% | Apache 2.0 | GGUF en Hugging Face |
| owned-record-4b-judge-gguf (rc1) | 4,2B | 8192 | 78,0% | Apache 2.0 | GGUF en Hugging Face |
| judge-2b-v2-r2 | ~2B | no disponible | 74,0% | no disponible | GGUF (1,29 GB) |
| Qwen/Qwen3.5-4B zero-shot | 4,2B | no disponible | 46,0% | Apache 2.0 | Pesos completos en Hugging Face |

La comparación se limita a variantes de la misma familia y al modelo base, ya que no se han publicado comparaciones con jueces genéricos de otros desarrolladores en la información disponible. El modelo base zero-shot sirve como referencia de la mejora obtenida por el ajuste: +34 puntos porcentuales en strict pass.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; el soporte multilingüe no está documentado y su uso en castellano no está validado.
- Es un release candidate (judge-0.2.0-rc2), no una versión estable; el autor puede cambiar el comportamiento en versiones posteriores.
- El conjunto de evaluación es pequeño (n=50) y generado por el propio autor, con posibles sesgos de diseño en los escenarios y reglas.
- Riesgo de alucinación en las citas verbatim: aunque la evaluación reporta 100% de grounding, se limita a 50 casos; en producción conviene validar que las citas existan realmente en el texto de entrada.
- El dominio triage y agent_gate son los más débiles (70% strict pass), por lo que no deberían usarse como única barrera de seguridad en acciones destructivas.
- Depende de la calidad del fichero de contexto: reglas ambiguas o incompletas degradan el veredicto.
- Requiere Ollama 0.40.18 o superior; versiones anteriores no soportan el renderer y parser qwen3.5.
- Solo se publica cuantización Q4_K_M; no hay versiones en BF16, Q8 ni Q5 en el repo, lo que limita el ajuste fino de calidad frente a velocidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- El modo thinking está desactivado en la configuración recomendada; activarlo puede alterar el formato JSON de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/b2bvic/owned-record-4b-judge-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo complementario Core: https://huggingface.co/b2bvic/owned-record-4b-core-gguf
- Modelo complementario Uncorked: https://huggingface.co/b2bvic/owned-record-4b-uncorked-gguf
- Repositorio de código, evaluaciones y scripts de entrenamiento: https://github.com/b2bvic/sws-lab
