# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored es un ajuste fino (finetune) multimodal de tipo image-text-to-text construido sobre Qwen/Qwen3.5-9B por el usuario master-is-six. El modelo conserva la torre de visión original (el autor afirma que los 333 tensores del encoder visual y del merger multimodal son idénticos al modelo base) y añade un ajuste orientado a eliminar rechazos ("uncensored"), mejorar razonamiento matemático y científico, y reforzar el grounding de interfaces gráficas (GUI grounding) para tareas de computer-use.

Con 9.409.813.744 parámetros reales en safetensors y un repositorio de 18,9 GB, se posiciona como un VLM de tamaño medio (9B) con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El autor publica una evaluación completa sobre datasets oficiales sin muestreo, comparando contra el modelo base Qwen/Qwen3.5-9B bajo idéntico entorno (vLLM 0.34.0, lm-eval 0.4.13, temperatura 0.0, seed 42), con trazas JSONL por ítem y resultados registrados en Hugging Face Community Evals.

La relevancia actual del modelo reside en su combinación de tres factores poco habituales en la franja 9B: capacidades de grounding de pantalla que superan a modelos GUI dedicados de 7B según el autor (ScreenSpot-v2 94,42%), un ajuste "uncensored" con supuesto 0% de rechazos, y una política de auditoría que publica las salidas crudas de cada benchmark. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que su validación por parte de la comunidad es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5; torre de visión + merger + LLM decoder; el autor no detalla la configuración interna de capas |
| Parametros totales | 9.409.813.744 (9,41B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los scripts de evaluación usan max_model_len=8192 |
| Tipos de cuantizacion | GGUF DP-5GB, Q4_K_M, Q8_0 y mmproj-F16 publicados en un repo GGUF separado; pesos principales en safetensors (BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo es un finetune del VLM Qwen/Qwen3.5-9B, que combina un encoder visual con un decoder de lenguaje de 9B parámetros. La model card insiste en que los pesos del encoder de visión y del merger multimodal son bit-idénticos al modelo base (333/333 tensores sin tocar), de modo que todo el ajuste se concentra en el decoder de lenguaje. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO o SFT supervisado.

La innovación declarada por el autor es doble: por un lado, un ajuste "uncensored" que según la model card produce un 0% de rechazos; por otro, un refuerzo simultáneo de matemáticas (GSM8K), razonamiento científico (ARC-Challenge) y grounding de GUI (ScreenSpot-v2 y ScreenSpot-Pro) sin degradar en exceso el código (HumanEval+) ni el seguimiento de instrucciones (IFEval). El autor denomina a este equilibrio "9B Hexagon". No se documentan innovaciones arquitectónicas propias (atención lineal, decodificación especulativa u otras); se trata de un finetune sobre la arquitectura existente de Qwen3.5.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento matemático: GSM8K completo con 87,87% según la evaluación del autor.
- Razonamiento científico y de sentido común: ARC-Challenge con 61,09%.
- Generación de código: HumanEval+ con 78,66% y HumanEval base con 84,15% según el autor.
- Seguimiento de instrucciones: IFEval con 80,59%.
- Comprensión de imágenes (image-text-to-text) con encoder visual idéntico al de Qwen3.5-9B.
- GUI grounding: localización de elementos de interfaz en capturas de pantalla, con soporte de bounding boxes en formatos xywh (ScreenSpot-v2) y xyxy (ScreenSpot-Pro).
- Computer-use / agentes: orientado a interacción con entornos gráficos y automatización de interfaces.
- Modo thinking: la model card menciona el uso de "etiquetas think" y parámetros enable_thinking en la plantilla de chat oficial; las evaluaciones publicadas se hicieron con enable_thinking=False.
- Comportamiento "uncensored": el autor declara 0% de rechazos, sin que se detallen las técnicas empleadas.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede recibir una captura de pantalla y devolver las coordenadas de un botón o campo de texto (grounding xywh/xyxy), lo que permite generar scripts de test E2E sobre aplicaciones web o de escritorio sin selectores frágiles.
- Agentes de computer-use: con ScreenSpot-v2 al 94,42% según el autor, es adecuado para pipelines donde un agente debe decidir dónde hacer clic en una GUI a partir de una imagen y una instrucción en lenguaje natural.
- Asistente de atención al cliente multimodal: puede procesar capturas de pantalla enviadas por el usuario (mensajes de error, facturas, formularios) y responder en inglés o chino, con la ventana de contexto configurable que use el despliegue (los scripts de evaluación usan 8192 tokens).
- Tutor de matemáticas y ciencias: con GSM8K al 87,87% y ARC-Challenge al 61,09%, sirve para resolver y explicar problemas de nivel escolar y preuniversitario en inglés o chino.
- Generación de código en pipelines de CI: HumanEval+ al 78,66% permite usarlo como generador de funciones y tests unitarios; su licencia Apache 2.0 facilita integrarlo en herramientas internas sin obligaciones de copyleft.
- Generación de contenido sin restricciones de rechazo: para aplicaciones creativas o de investigación donde los filtros de rechazo del modelo base interrumpen la generación (ficción, guiones, escenarios de seguridad), el ajuste declara 0% de rechazos, aunque debe revisarse el cumplimiento legal en cada jurisdicción.
- Análisis de documentación técnica escaneada: al conservar el encoder visual original, puede extraer y razonar sobre diagramas, tablas e imágenes técnicas en inglés y chino.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el 100% del split oficial, con vLLM 0.34.0 en BF16, temperatura 0.0, seed 42 y enable_thinking=False, comparados contra Qwen/Qwen3.5-9B evaluado en idénticas condiciones:

| Benchmark | Framework | Qwen3.5-9B (base) | Este modelo | Delta |
|---|---|---|---|---|
| IFEval (N=541) | lm-eval 0.4.13 | 84,47% | 80,59% | -3,88 pp |
| GSM8K (N=1.319) | lm-eval 0.4.13 | 83,85% | 87,87% | +4,02 pp |
| ARC-Challenge (N=1.172) | lm-eval 0.4.13 | 56,06% | 61,09% | +5,03 pp |
| EvalPlus HumanEval+ (N=164) | evalplus 0.3.1 | 79,88% | 78,66% | -1,22 pp |
| ScreenSpot-v2 (N=1.272) | vLLM 0.34.0 | 93,24% | 94,42% | +1,18 pp |
| ScreenSpot-Pro (N=1.581) | vLLM 0.34.0 | 52,88% | 52,56% | -0,32 pp |

El autor declara una media de 75,87% en los seis benchmarks (6.049 ítems), +0,81 pp sobre el modelo base. También afirma que HumanEval base alcanza 84,15% (+3,05 pp sobre Omni-Agent-9B) y que IFEval supera en +2,40 pp a Omni-Agent-9B, pero no se aportan las cifras de esos modelos comparados en la información disponible. Todos los resultados son autopublicados por el autor y no han sido replicados de forma independiente.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para inferencia con contexto moderado.
- VRAM en Q8_0: alrededor de 10 GB de pesos; cabe en GPUs consumer de 12-16 GB con contexto corto.
- VRAM en Q4_K_M: alrededor de 6-7 GB de pesos; cabe en GPUs de 8 GB, aunque el encoder visual (mmproj-F16) añade consumo adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S para BF16 en producción; RTX 4090 (24 GB) para BF16 con contexto limitado; RTX 3090, 4080, 4070 Ti para cuantizaciones GGUF.
- Cabe en GPU consumer: sí, en formato GGUF Q4_K_M o Q8_0 en GPUs de 8-16 GB; en BF16 requiere 24 GB o más.
- Opciones de despliegue: vLLM 0.34.0 (usado por el autor en las evaluaciones), transformers 5.22.2 con trust_remote_code, llama.cpp/Ollama mediante los GGUF publicados, y servidores compatibles con la API OpenAI (/v1/chat/completions).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored | 9,41B | no disponible (evals a 8192) | 94,42% (autor) | Apache 2.0 | HF, 0 descargas |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 93,24% (autor) | Apache 2.0 | HF |
| UI-TARS-1.5-7B | ~7B | no disponible | no disponible | no disponible | citado por el autor |
| GTA1-7B | ~7B | no disponible | no disponible | no disponible | citado por el autor |
| GUI-Actor-7B | ~7B | no disponible | no disponible | no disponible | citado por el autor |

El autor afirma que este modelo supera a UI-TARS-1.5-7B, GTA1-7B, GUI-Actor-7B y GUI-Cursor-7B en ScreenSpot-v2, pero no incluye sus puntuaciones en la información disponible. Tampoco se aportan datos de contexto ni de licencia de esos modelos comparados.

## Limitaciones y advertencias

- Validación comunitaria nula: 0 descargas y 0 likes en el momento de la ficha; todos los benchmarks son autopublicados y no han sido replicados por terceros.
- El ajuste "uncensored" elimina los rechazos según el autor, lo que implica un riesgo elevado de generar contenido dañino, ilegal o inexacto; requiere filtros externos y revisión legal antes de cualquier despliegue público.
- Regresión en seguimiento de instrucciones: IFEval cae 3,88 pp respecto al modelo base (80,59% frente a 84,47%), lo que puede afectar a tareas que dependen de formatos estrictos.
- Regresión leve en código (HumanEval+ -1,22 pp) y en ScreenSpot-Pro (-0,32 pp) frente al base.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano, por lo que el rendimiento en español es incierto.
- Longitud de contexto no documentada en la model card; los scripts de evaluación usan 8192 tokens, pero no se confirma el máximo real del modelo.
- Procedencia del ajuste poco documentada: no se detallan dataset, método de entrenamiento ni técnicas de alineación, lo que dificulta auditar el origen del comportamiento "uncensored".
- Riesgo de alucinación no cuantificado: no se publican métricas de factualidad ni de calibración.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo "uncensored" puede incumplir normativas sectoriales (salud, finanzas, menores) según la jurisdicción; la licencia no exime del cumplimiento legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Repositorio GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Trazas de evaluación: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/tree/main/eval_artifacts/full_benchmarks
- Trazas IFEval: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/samples_ifeval_2026-12-06T19-08-47.623956.jsonl
- Trazas GSM8K: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/samples_gsm8k_2026-12-06T19-08-47.623956.jsonl
- Trazas ARC-Challenge: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/samples_arc_challenge_2026-12-06T19-08-47.623956.jsonl
- Trazas HumanEval+: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/content--jumping_omni_9b_hex_v3_vllm_temp_0.0.jsonl
- Trazas ScreenSpot-v2: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/screenspot_v2_full_traces.jsonl
- Trazas ScreenSpot-Pro: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/screenspot_pro_full_traces.jsonl
