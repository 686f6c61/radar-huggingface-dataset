# BlairQ/qwen3.8_27b_idiotSavant_sm_86

## Resumen

qwen3.8_27b_idiotSavant_sm_86 es una cuantización int4 del modelo Qwen3.8-27B-Uncensored (una variante sin censura y "abliterated" de la familia Qwen3.8 de 27 356 millones de parámetros), publicada por el usuario BlairQ. El modelo base se distribuye en BF16 con un peso de 55 GB; esta versión lo comprime hasta 18,6 GB manteniendo los pesos en int4 (simétrico, grupo 128) y sirviéndose como W4A8 (pesos int4, activaciones int8) sobre los tensor cores mediante kernels Marlin en vLLM. La innovación central es la rotación del flujo residual con transformadas de Hadamard (bloques de 512 antes de `down_proj`, una por cabeza antes de `o_proj`/`out_proj`), que reduce el error de cuantización hasta una divergencia KL de 0,0178 frente a BF16, un 54 % menos que el int4 AutoRound convencional.

El objetivo declarado es hacer viable un modelo de 27B en GPUs de consumo con arquitectura Ampere, en concreto la RTX 3090 (sm_86), a velocidades de prefill de 2368 tok/s con 28k de contexto y 2014 tok/s con 57k, con decodificación de ~130 tok/s en prosa usando un modelo drafter (DFlash2) y especulación de árbol. El pipeline declarado es image-text-to-text, por lo que conserva capacidades de visión del modelo original, y soporta inglés, español y chino.

Es relevante porque demuestra que la cuantización agresiva a int4 con rotaciones Hadamard puede igualar a BF16 en razonamiento corto y código (IFBench, GPQA, LiveCodeBench dentro de sus intervalos de confianza) a costa de pérdidas medibles en razonamiento largo y percepción visual fina. No es un checkpoint int4 de usar y listar: requiere un fork específico de vLLM con las rotaciones activadas obligatoriamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, con componentes GDN; detalles completos no disponibles) |
| Parámetros totales | 27 356 728 560 (27,36B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262k tokens de razonamiento según la model card del modelo base; benchmarks ejecutados con topes de 81 920 y 200 000 tokens |
| Tipos de cuantización | int4 pesos (simétrico, grupo 128), W4A8 (activaciones int8), GPTQ, QuaRot, compressed-tensors, rotación Hadamard |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27,36B parámetros de la familia Qwen3.8, en su variante Uncensored (abliterated) publicada por orcarouter. La model card menciona componentes GDN (gated delta network) con proyecciones `in_proj_a`/`in_proj_b` cuantizadas en int4, lo que sugiere una arquitectura híbrida con capas de atención lineal o de estado recurrente combinadas con atención estándar; el detalle completo de la arquitectura no está disponible en la información proporcionada.

El proceso de esta ficha no es un entrenamiento nuevo sino una cuantización post-entrenamiento: se parte de los pesos BF16 (55 GB), se aplica GPTQ con rotaciones Hadamard (QuaRot) para redistribuir los valores atípicos del flujo residual antes de cuantizar, y se sirve con kernels enteros. La actualización de pesos del 28 de septiembre de 2026 añadió Hadamard por cabeza en `o_proj`/`out_proj` y en las puertas GDN `in_proj_a/b`, bajando la KL de 0,0194 a 0,0178. Se acompaña de un drafter DFlash2 reajustado contra este modelo con 5,62 tokens aceptados por paso en codificación agéntica. No se documentan datos de entrenamiento, número de tokens ni fases de RLHF/DPO para el modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento extenso (hasta 262k tokens según la card del base) y `reasoning_effort=xhigh`.
- Codificación: soporte de LiveCodeBench v6 y etiqueta "agentic-coding"; integrable en flujos de agente con tool calling (el pipeline declara endpoints compatibles).
- Matemáticas y razonamiento científico: evaluado en GPQA Diamond y HLE.
- Visión: pipeline image-text-to-text; evaluado en MathVision, BabyVision, CharXiv, RealWorldQA y ERQA.
- Capacidades multilingües en inglés, español y chino.
- Sin censura / abliterated: el modelo base elimina los rechazos alineados, lo que amplía el rango de respuestas pero elimina salvaguardas.
- Decodificación especulativa con drafter DFlash2 (5,62 tokens aceptados/paso) y cierre forzado de razonamiento en serving (`--reasoning-force-close`).

## Casos de uso

- Asistente de codificación agéntica en local: con 27B parámetros, tool calling y un drafter que acepta 5,62 tokens por paso, puede integrarse en un IDE o pipeline de CI/CD sobre una RTX 3090 para generar parches, tests y revisiones de código sin enviar datos a la nube.
- Atención al cliente multilingüe: cubre inglés, español y chino con contexto largo (hasta 262k tokens de razonamiento), adecuado para conversaciones multi-turno con historial extenso y documentación adjunta.
- Análisis de documentos con imágenes: al conservar el pipeline image-text-to-text, puede extraer información de capturas, diagramas y formularios, aunque con pérdida de precisión fina (BabyVision −19,6 frente a BF16).
- Investigación sobre cuantización: sirve como referencia reproducible para estudiar el efecto de las rotaciones Hadamard por capa, con un informe técnico público que documenta tipos de datos por operación y sensibilidad por capa en SM86.
- Despliegue en hardware de consumo: 18,6 GB de pesos permiten ejecutar un modelo de 27B en una sola RTX 3090 (24 GB) con cuantización int4 y KV en int8, algo inviable en BF16 (55 GB).
- Generación de contenido sin restricciones de alineación: para investigación sobre comportamiento de modelos abliterated, red teaming y evaluación de sesgos, donde los rechazos del modelo base interferirían.
- Razonamiento científico asistido: GPQA Diamond de 91,9 lo sitúa al nivel de BF16 en preguntas de posgrado, útil para borradores de revisión bibliográfica con verificación humana.

## Benchmarks y rendimiento

Resultados ejecutados contra este modelo tal como se sirve (W4A8, KV int8, DFlash2, 2× RTX 3090), comparados con la card oficial de Qwen3.8-27B en BF16:

| Benchmark | idiotSavant | Qwen3.8-27B BF16 | Δ | n |
|---|---|---|---|---|
| IFBench (prompt-level loose) | 83,0 ±4,3 | 79,5 | +3,5 | 300 |
| GPQA Diamond | 91,9 ±3,8 | 89,2 | +2,7 | 198 |
| HLE (muestra fija) | 23,6 ±3,7 (28,2 cerrando etiquetas think) | 30,8 | −7,2 | 500 de 2500 |
| LiveCodeBench v6 (2025-02..05) | 90,8 ±5,0 | 90,3 | +0,5 | 131 |
| MathVision, sin intérprete | 81,9 ±4,3 | 90,0 | −8,1 | 304 (testmini) |
| BabyVision, sin intérprete | 46,1 ±5,0 | 65,7 | −19,6 | 388 |
| CharXiv (RQ), sin intérprete | 81,3 ±2,4 | 83,7 | −2,4 | 1000 |
| RealWorldQA | 82,0 ±2,7 | 85,9 | −3,9 | 765 |
| ERQA | 67,5 ±4,6 | 65,5 | +2,0 | 400 |

Rendimiento de serving medido: prefill de 2368 tok/s con 28k de contexto y 2014 tok/s con 57k; decodificación de ~130 tok/s en prosa con una petición y el drafter. Divergencia KL frente a BF16 en tokens de asistente: 0,0178 (frente a 0,0385 del int4 AutoRound, −54 %).

## Requisitos de hardware

- VRAM estimada: 18,6 GB solo de pesos; con KV en int8 y contexto de 28k–57k se ajusta a una RTX 3090 de 24 GB, aunque con margen limitado para contextos muy largos.
- GPU recomendadas: RTX 3090 (sm_86, objetivo declarado), 2× RTX 3090 para servir con drafter; en Ampere también A100/A10; en arquitecturas más nuevas no se garantiza el mismo rendimiento de kernels enteros.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB); en GPUs de 16 GB no cabe con contexto útil.
- Despliegue: exclusivamente vLLM con el fork blairq/vllm-idiotsavant (imagen Docker `ghcr.io/blairq/vllm-idiotsavant`); las rotaciones Hadamard son obligatorias y se activan desde `config.json`. No es compatible con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill 2368 tok/s a 28k, 2014 tok/s a 57k; decode ~130 tok/s en prosa con drafter en 2× RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3.8_27b_idiotSavant_sm_86 | 27,36B | hasta 262k (razonamiento) | Apache 2.0 | Hugging Face, requiere fork de vLLM | W4A8 con rotaciones Hadamard, 18,6 GB |
| Qwen3.8-27B (BF16) | 27,36B | hasta 262k | Apache 2.0 | Hugging Face | 55 GB, referencia de calidad; sin pérdida de cuantización |
| orcarouter/Qwen3.8-27B-Uncensored | 27,36B | no disponible | Apache 2.0 | Hugging Face | Modelo base abliterated en BF16 |
| Int4 AutoRound convencional | 27,36B | no disponible | Apache 2.0 | Hugging Face | KL 0,0385 frente a BF16, el doble de error que esta ficha |

## Limitaciones y advertencias

- No es un checkpoint int4 de usar y listar: sin las rotaciones Hadamard activas el modelo produce salida basura; requiere el fork vllm-idiotsavant.
- Pérdida real en razonamiento largo: HLE cae 7,2 puntos y el 16 % de las respuestas de HLE terminan sin cerrar las etiquetas think, con la respuesta dentro del razonamiento y descartada por el parser; la tasa crece con la longitud (0 % por debajo de 8k, 25 % entre 64k y 82k).
- Pérdida acusada en percepción visual fina: BabyVision −19,6 y MathVision −8,1 frente a BF16.
- Truncamiento con presupuestos de tokens insuficientes: con tope de 81 920 tokens, el 16 % de HLE y 10 de 131 respuestas de LiveCodeBench se cortaron; con 200k solo 8 de 500.
- Modelo abliterated y sin censura: elimina salvaguardas de alineación; no apto para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación inherente a un modelo de 27B, agravado en contextos largos donde el razonamiento no se cierra correctamente.
- Idiomas limitados a inglés, español y chino; el rendimiento fuera de esos idiomas no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y esta cuantización no incluyen garantías; verificar la cadena de licencias del modelo abliterated original.
- Adopción muy baja (14 descargas, 3 likes) y fecha de creación reciente: ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Card del modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86_dflash2
- Informe técnico: https://huggingface.co/spaces/BlairQ/idiotSavant-sm86-report
- Fork de vLLM: https://github.com/blairq/vllm-idiotsavant
- Quick start: https://github.com/blairq/vllm-idiotsavant#quick-start
- Compose de referencia: https://github.com/blairq/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen38-27b-sm86.yml
- Papers citados: arXiv:2404.00456, arXiv:2405.16406, arXiv:2501.13484, arXiv:2604.13440
