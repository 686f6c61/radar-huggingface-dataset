# BH-Language-AI/bh-agentmujo-1-9b-9q-bundle

## Resumen

BH-AgentMujo-1-9B-9Q-Bundle es un repositorio de archivo publicado por el colectivo GAMA / BH-Language-AI que reúne las 15 compilaciones GGUF en cuantización Q8_0 derivadas de su modelo de agentes BH-AgentMujo-1-9B, un ajuste fino de Qwen/Qwen3.5-9B orientado a function calling y flujos de agentes en lengua bosnia. No es un modelo nuevo, sino el histórico completo de pesos (gold01–gold08, v0.1–v0.6 y dpo01) conservado para que los enlaces antiguos no se rompan; la versión recomendada para despliegue es el repositorio de producción bh-agentmujo-1-9b.

El modelo resuelve el problema de la interacción con herramientas en un idioma de bajos recursos como el bosnio: el ajuste se centró en que el modelo emita llamadas a función con argumentos correctos y en formato estable, incluso bajo un prompt de producción por defecto sin especificación de formato. Según la model card, la compilación gold06 (release v1.0) alcanza una tasa de acierto de herramienta de 0,70 y de argumentos de 0,846 en AgentMujo-Bench v0.5 (48 casos), con un 0,979 en la métrica de tarea.

El interés actual del repositorio es fundamentalmente práctico y de trazabilidad: documenta la cadena completa de SFT y DPO sobre una base de 8.953.803.264 parámetros, con hidden de 4096, 32 capas y vocabulario de 248.320 tokens, y permite auditar la evolución de las compilaciones. Para cualquier uso en producción, la propia card redirige al repositorio canónico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-9B; hidden 4096, 32 capas) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); el repositorio contiene 15 ficheros de ~9,5 GB cada uno |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp `convert_hf_to_gguf.py --no-mtp`) |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.5-9B en la revisión `c20223623`, con licencia Apache-2.0, dimensión oculta de 4096, 32 capas y vocabulario de 248.320 tokens. Sobre ella se aplicó una cadena de ajuste supervisado en dos fases: primero LoRA de rango 16 (jt01–jt05, con una mezcla de datos v0.35) y después LoRA de rango 64 (r6401–r6406), seguida de las iteraciones gold01 a gold06. Existe además una rama de DPO (dpo01) y compilaciones experimentales gold07 y gold08 sin métricas de puerta publicadas. El framework de entrenamiento es agentmujo-training, publicado por el propio equipo.

La cuantización se realizó con llama.cpp en Q8_0, generando ficheros de aproximadamente 9,5 GB. La model card indica que el ajuste con datos densos en dialecto alcanzó su techo: el formato de llamada a herramienta funciona incluso con el prompt de producción por defecto, sin especificación explícita de formato. No se documentan en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en bosnio, con plantilla de chat propia aplicable mediante `apply_chat_template`.
- Function calling: emisión de llamadas a herramienta con nombre y argumentos estructurados; métrica de puerta de 0,70 en herramienta y 0,846 en argumentos para gold06.
- Flujos de agentes de un solo paso con verificación previa: el modelo tiende a comprobar el estado antes de actuar (check-then-ask) en lugar de ejecutar a ciegas, un comportamiento declarado como intencional.
- Razonamiento multi-paso limitado: la card menciona un perfil de razonamiento (etiquetas think) que no forma parte de la release.
- Capacidades multilingües: únicamente se declara bosnio; no se documenta soporte fiable de otros idiomas.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Automatización de atención al cliente en bosnio: el modelo puede gestionar conversaciones multi-turno con formato de chat y derivar a herramientas internas de consulta de pedidos o incidencias, gracias a su ajuste específico en function calling para este idioma.
- Consulta de inventario y precios: el ejemplo de la propia card (verificar stock de un artículo y devolver su precio) ilustra el patrón de llamada a herramienta con argumentos verificables, adecuado para integraciones con ERP o catálogos.
- Agentes de back-office con verificación previa: su sesgo check-then-ask lo hace apropiado para flujos donde conviene validar el estado antes de ejecutar una acción sensible, como cancelaciones o modificaciones de datos.
- Asistentes de voz o texto para administración local en Bosnia y Herzegovina: al ser uno de los pocos ajustes publicados con licencia Apache-2.0 para bosnio, sirve para prototipos de tramitación guiada con llamadas a API.
- Enrutamiento de intenciones en pipelines de agentes: la salida estructurada de herramienta y argumentos permite usarlo como clasificador-enrutador en un sistema mayor, con una tasa de acierto de herramienta de 0,70 en el benchmark interno.
- Evaluación y auditoría de técnicas de ajuste: el repositorio conserva 15 compilaciones con métricas por iteración, lo que lo convierte en un material útil para estudiar la evolución de un SFT con LoRA de rango 16 a 64 y una rama DPO.
- Despliegue en local con llama.cpp u Ollama: el formato GGUF Q8_0 y el comando `llama serve` documentado permiten probar el modelo en una sola máquina sin infraestructura de servido compleja.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al benchmark interno AgentMujo-Bench v0.5 (48 casos, prompt por defecto, margen de ±2,08 puntos porcentuales):

| Compilacion | Gate herramienta | Gate argumentos | Notas |
|---|---|---|---|
| gold06 (release v1.0) | 0,70 | 0,846 | loop tool 0,833; strict 0,75; task 0,979 |
| gold05 | 0,667 | 0,808 | archivada, iteración SFT cerrada en gold04 |
| gold02 | 0,633 | 0,731 | archivada |
| gold01 | 0,60 | 0,654 | primer formato por defecto |
| gold03 | 0,50 | 0,50 | regresión por sesgo de listado, descartada |
| gold07 / gold08 | no disponible | no disponible | experimentales, sin métricas de puerta |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La card menciona además ScreenSpot-Pro con 1.355/1.581 = 85,71 % para su línea de computer-use, pero asociado a un benchmark externo del equipo, no a este modelo de 9B.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q8_0 el peso ocupa aproximadamente 9,5 GB, por lo que se necesitan en torno a 10-11 GB de VRAM para el modelo más overhead de contexto; con cuantizaciones menores no documentadas en este repositorio, el requisito bajaría en proporción.
- GPU recomendadas: A100 o H100 para servido concurrente; una RTX 4090 (24 GB) permite ejecutar Q8_0 con contexto amplio y margen para KV cache.
- GPU de consumo: sí cabe en GPUs de 12 GB o más en Q8_0 con contexto moderado (RTX 3060 12 GB, RTX 4070, RTX 4080); en 8 GB exigiría cuantizaciones inferiores no incluidas en este bundle.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama (`ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b`), y carga directa con transformers usando `device_map="auto"`. No se documenta soporte específico de vLLM o TGI para estos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B (este bundle) | 8,95 B | no disponible | Function calling en bosnio | Apache-2.0 | GGUF Q8_0, 15 compilaciones |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Modelo generalista | Apache-2.0 | Pesos completos en HF |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | ~9 B | no disponible | Ajuste en bosnio sin modo razonamiento | no disponible | GGUF Q8 |
| BH-AgentMujo-1-4B-8Q | ~4 B | no disponible | Function calling en bosnio, versión reducida | Apache-2.0 | GGUF Q8 |

La comparación con modelos de propósito general de otros proveedores no está disponible en la información proporcionada. Frente a la base Qwen3.5-9B, la diferencia es el ajuste específico en bosnio y en formato de herramienta; frente a la variante de 4B del mismo equipo, este modelo ofrece mayor capacidad a costa de duplicar los requisitos de VRAM.

## Limitaciones y advertencias

- Este repositorio es un archivo histórico, no la release de producción: la propia card recomienda usar bh-agentmujo-1-9b (`model-Q8_0.gguf`). Los espejos en GitCode, AtomGit y CSDN no se actualizan, por lo que pueden faltar correcciones como la del tokenizer del 2026-12-05.
- Riesgo de alucinación en llamadas a herramienta: la tasa de acierto de herramienta de gold06 es 0,70, es decir, aproximadamente tres de cada diez casos pueden fallar en la selección de herramienta; requiere una capa de validación o política externa.
- Comportamiento sin herramienta deficiente: la card reconoce un rendimiento de 0,25–0,50 en escenarios sin tool, que la capa de política del sistema debe compensar.
- Sesgo de listado documentado en gold03, que provocó una regresión hasta 0,50/0,50; sirve como advertencia sobre la sensibilidad del ajuste a la composición de datos.
- Cobertura lingüística limitada al bosnio; no se garantiza un comportamiento correcto en castellano, serbio, croata u otros idiomas.
- Longitud de contexto no documentada; no debe asumirse la ventana nativa de Qwen3.5 sin verificación empírica.
- El perfil de razonamiento (etiquetas think) no forma parte de la release, por lo que no debe esperarse un modo de pensamiento extendido.
- La licencia Apache-2.0 permite uso comercial, pero la card no ofrece garantías sobre exactitud de las llamadas a herramienta en dominios críticos; se recomienda evaluación propia antes de producción.
- El tamaño del repositorio (85,7 GB declarados en Hugging Face, ~143 GB según la card) implica un coste de almacenamiento y descarga considerable si se clona completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Repositorio de producción recomendado: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Organización: https://huggingface.co/BH-Language-AI
- Código fuente y de entrenamiento: https://github.com/gamai-io/bh-language-ai
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida en bosnio: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Benchmark computer-use (ScreenSpot-Pro): https://github.com/gamai-io/cua
- DOI del benchmark cua: https://doi.org/10.5281/zenodo.24732632
- Evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
- Sitio del equipo: https://gamai.io
