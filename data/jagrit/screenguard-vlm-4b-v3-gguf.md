# jagrit/ScreenGuard-VLM-4B-v3-GGUF

## Resumen

ScreenGuard-VLM-4B-v3 es un modelo de visión-lenguaje de 4.022 millones de parámetros (aproximadamente 4B) desarrollado por el usuario jagrit, afinado a partir de Qwen/Qwen3-VL-4B-Instruct. Su propósito es específico y bien delimitado: detectar secretos y datos personales identificables (PII) en capturas de pantalla de escritorio, devolviendo cajas delimitadoras en el rango [0..1000] y marcadores de posición tipados como [[API_KEY#1]] o [[EMAIL#1]]. Resuelve un problema concreto de privacidad en entornos de computer-use agents (CUA): evitar que credenciales, correos o claves visibles en pantalla se filtren a servicios externos.

El modelo se distribuye en formato GGUF, con cuantizaciones Q8_0 y Q4_K_M, junto a un proyector visual afinado obligatorio (mmproj-F16.gguf) que no puede sustituirse por el original de Qwen3-VL. Esta es una decisión técnica relevante: el ajuste fino afectó tanto a las capas de visión como a las de lenguaje (696/696 tensores LoRA, 192 de visión y 504 de lenguaje), por lo que reutilizar el proyector estándar degrada el rendimiento.

Su relevancia actual radica en que ofrece una solución local, de bajo consumo (5,5 GB de VRAM en Q4_K_M), con licencia Apache 2.0 y compatible con llama.cpp y Ollama, pensada para integrarse como middleware de preflight en pipelines de agentes que operan sobre escritorio. No es un modelo de propósito general: está especializado en redacción de PII sobre capturas de pantalla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (base Qwen3-VL-4B-Instruct) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración recomendada en llama-server) |
| Tipos de cuantización | Q8_0, Q4_K_M (GGUF); FP16/BF16 en vLLM |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje. Sobre esta base se aplicó un ajuste fino con LoRA que afectó a la totalidad de los tensores (696/696: 192 de visión y 504 de lenguaje), lo que justifica la necesidad de un proyector visual propio. Los pesos LoRA se fusionaron en BF16 y se convirtieron a GGUF con llama.cpp (revisión 0bc838c). El entrenamiento empleó RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO, una técnica que optimiza el modelo frente a recompensas verificables, adecuada para tareas de localización con cajas delimitadoras y etiquetado tipado.

La innovación principal no es arquitectónica sino de especialización: el modelo produce coordenadas normalizadas en el rango [0..1000] y marcadores de posición con identificadores únicos por entidad, lo que permite sustituir el contenido sensible de forma determinista. El ajuste se orientó a un conjunto cerrado de 17 etiquetas en el perfil desktop_privacy (ADDRESS, API_KEY, CHAT_SECRET, CREDIT_CARD, EMAIL, INVOICE_ID, PASSWORD, PHONE, PII_NAME, PRIVATE_CHANNEL, PRIVATE_KEY, PRIVATE_ORG, PRIVATE_REPO, PRIVATE_URL, QR_SECRET, SECRET_TOKEN, SSN) y 13 en strict_cua. No se han publicado detalles sobre el volumen de tokens de entrenamiento ni la composición exacta del dataset más allá de que no se usaron imágenes, anotaciones, plantillas ni listas de entidades de screenpipe/screenleak durante el entrenamiento ni la selección.

## Capacidades

- Detección y localización de PII y secretos en capturas de pantalla de escritorio mediante cajas delimitadoras normalizadas [0..1000].
- Generación de marcadores de posición tipados (por ejemplo, [[API_KEY#1]], [[EMAIL#1]]) que permiten redactar el contenido sensible de forma reversible.
- Soporte de perfiles de política configurables mediante prompt: desktop_privacy (17 etiquetas) y strict_cua (13 etiquetas).
- Comprensión de imagen y texto conjunta (pipeline image-text-to-text) heredada de Qwen3-VL.
- Salida estructurada en JSON con validación del 100% en las pruebas reportadas.
- Integración con llama.cpp, llama-server y Ollama; compatible con endpoints OpenAI /v1/chat/completions.
- Capacidad de operar como middleware de preflight en agentes de computer-use (repositorio cu-preflight).
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Middleware de privacidad en agentes de computer-use: antes de enviar una captura de pantalla a un modelo remoto, ScreenGuard la procesa localmente, detecta credenciales y PII y las sustituye por marcadores, reduciendo el riesgo de fuga de datos en el pipeline del agente.
- Redacción automática de capturas para soporte técnico: al recibir una imagen de pantalla de un usuario, el modelo localiza correos, teléfonos y claves API y los enmascara antes de almacenar o compartir la imagen con el equipo de soporte.
- Auditoría de privacidad en grabaciones de sesión: procesamiento por lotes de capturas de herramientas de screen recording para identificar exposiciones accidentales de secretos y generar informes con las regiones afectadas.
- Cumplimiento normativo en entornos regulados: integración en flujos de trabajo que requieren demostrar que las imágenes compartidas no contienen SSN, tarjetas de crédito o direcciones, con trazabilidad mediante marcadores tipados.
- Preprocesado en pipelines de CI/CD para pruebas de interfaz: detección de datos sensibles en capturas generadas por tests end-to-end antes de adjuntarlas a artefactos o tickets.
- Filtrado en herramientas de captura de pantalla para desarrolladores: extensión o servicio local que advierte al usuario cuando una captura contiene claves privadas, tokens o URLs privadas antes de copiarla al portapapeles o subirla.
- Anonimización de datasets visuales: generación de versiones redactadas de capturas de escritorio para su uso en entrenamiento o evaluación de otros modelos sin exponer información personal.

## Benchmarks y rendimiento

Evaluación zero-shot sobre screenpipe/screenleak Sample-30 (n=30: 25 imágenes con PII y 5 negativas limpias, 133 spans, perfil desktop_privacy, 3 frames de calentamiento), medida en Tesla T4 (16 GB, sm_75) con llama.cpp rev 0bc838c:

| Motor | Pesos | Borde máx. | Region ZL | Strict ZL | Span recall (133) | Oversmash neg. limpias | p50 (ms) | p95 (ms) | VRAM pico | JSON válido |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PyTorch/Unsloth (ref.) | BnB NF4 + LoRA | 1536px | 48,0% (12/25) | 32,0% (8/25) | 80,5% (107/133) | 0,0% (0/5) | 14.927 | - | - | 100% |
| llama-server (por defecto) | Q8_0 + mmproj-F16 | 1536px | 44,0% (11/25) | 28,0% (7/25) | 75,9% (101/133) | 0,0% (0/5) | 15.319 | 27.858 | 7,2 GB | 100% |
| vLLM | FP16 (BF16 en T4) | 1536px | 44,0% (11/25) | 28,0% (7/25) | 75,9% (101/133) | 0,0% (0/5) | 31.398 | 57.492 | 13,6 GB | 100% |
| vLLM | FP16 (BF16 en T4) | 1024px | 40,0% (10/25) | 24,0% (6/25) | 75,2% (100/133) | 0,0% (0/5) | 25.861 | 43.400 | 13,6 GB | 100% |
| llama-server (6 GB VRAM) | Q4_K_M + mmproj-F16 | 1536px | 40,0% (10/25) | 28,0% (7/25) | 75,2% (100/133) | 0,0% (0/5) | 12.074 | 17.864 | 5,5 GB | 100% |
| llama-server (evitar) | Q4_K_M + mmproj-F16 | 1024px | 32,0% (8/25) | 12,0% (3/25) | 72,2% (96/133) | 20,0% (1/5) | 10.024 | 16.030 | 5,5 GB | 100% |

Según el autor, Q8_0 + mmproj-F16 a 1536px iguala a vLLM FP16 en todas las métricas, empata con gemma_4_31b (7,75 veces mayor) en local, usa aproximadamente la mitad de VRAM que vLLM y es 2 veces más rápido en T4. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,2 GB con Q8_0 + mmproj-F16 (configuración por defecto recomendada); 5,5 GB con Q4_K_M + mmproj-F16.
- GPU recomendadas: Tesla T4 (16 GB) validada en las pruebas; cualquier GPU con al menos 8 GB de VRAM para Q8_0 y 6 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o más con Q4_K_M y en 8 GB o más con Q8_0.
- Opciones de despliegue: llama-server (recomendado), llama.cpp, Ollama (con Modelfile de doble FROM), vLLM (FP16, requiere 13,6 GB).
- Latencia medida en T4: p50 de 15.319 ms y p95 de 27.858 ms con Q8_0; p50 de 12.074 ms y p95 de 17.864 ms con Q4_K_M; 2.312 ms en negativas limpias con Q8_0.
- Throughput: no disponible de forma explícita; las latencias por frame indican un procesamiento de aproximadamente 0,065 frames por segundo en Q8_0 sobre T4, adecuado para preflight puntual más que para vídeo en tiempo real.
- El proyector visual mmproj-F16.gguf (0,78 GB) es obligatorio y debe acompañar siempre al GGUF del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| ScreenGuard-VLM-4B-v3 | 4,02B | 8192 | Redacción de PII en capturas | Apache 2.0 | GGUF, safetensors |
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | Visión-lenguaje general | Apache 2.0 | safetensors, GGUF |
| gemma_4_31b (referenciado por el autor) | ~31B (7,75× mayor) | no disponible | Visión-lenguaje general | no disponible | no disponible |

El autor afirma que ScreenGuard-VLM-4B-v3 empata localmente con gemma_4_31b en las métricas de la evaluación screenleak pese a ser 7,75 veces menor. No se dispone de datos comparativos adicionales con otros modelos especializados en redacción de PII.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para detección de PII en capturas de escritorio; su rendimiento en otras tareas de visión-lenguaje no está validado y probablemente sea inferior al de su base Qwen3-VL-4B-Instruct.
- Idioma: solo soporta inglés de forma declarada; el rendimiento en capturas con texto en otros idiomas no está evaluado.
- Recall limitado: el span recall medido es del 75,9% con Q8_0 a 1536px, lo que implica que aproximadamente una de cada cuatro entidades sensibles puede no detectarse. No debe usarse como única barrera de privacidad en producción.
- Sensibilidad a la resolución: reducir el borde máximo a 1024px con Q4_K_M degrada el Strict ZL al 12,0% y provoca un 20,0% de oversmash en negativas limpias; el autor desaconseja explícitamente esta configuración.
- Dependencia del proyector visual: reutilizar el mmproj estándar de Qwen3-VL en lugar del afinado degrada el rendimiento; es un error fácil de cometer en despliegues.
- Latencia alta en hardware antiguo: p50 de 15,3 s por frame en T4 con Q8_0; no apto para procesamiento de vídeo en tiempo real sin GPU más potente o reducción de resolución (con la penalización asociada).
- Riesgo de alucinación: como todo VLM, puede generar cajas o marcadores sobre regiones sin contenido sensible o inventar entidades; la validación del JSON es del 100%, pero la corrección semántica de las detecciones no lo es.
- Sesgos: no se han publicado análisis de sesgos demográficos, geográficos o de otro tipo; el conjunto de etiquetas está orientado a contextos estadounidenses (SSN) y corporativos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene sus propios términos que deben verificarse.
- Fecha de creación del repositorio (2026-12-10) y ausencia de descargas o likes: modelo muy reciente y sin validación independiente de la comunidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/jagrit/ScreenGuard-VLM-4B-v3-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/jagrit/ScreenGuard-VLM-4B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Código de entrenamiento, compositor y evaluación: https://github.com/jagritvats/screenguard-vlm
- Middleware CUA: https://github.com/jagritvats/cu-preflight
- Benchmark screenleak: https://github.com/screenpipe/screenleak
