# BH-Language-AI/bs-qwen35-9b-agent-nonthink-q8-bundle

## Resumen

BH-AgentMujo-1-9B-9Q-Bundle es un paquete de cuantizaciones GGUF en Q8_0 derivadas del modelo Qwen3.5-9B, afinado por el colectivo BH-Language-AI (Kolektiv d.o.o.) para tareas de function calling y agentes en lengua bosnia (código ISO `bs`). El repositorio funciona como archivo histórico de 15 compilaciones de la línea 9B (etiquetas gold01–gold08, v0.1–v0.6 y dpo01), con un total aproximado de 143 GB de pesos cuantizados. El autor indica explícitamente que este repositorio es de archivo y que, para despliegue, debe usarse el repositorio de producción `bh-agentmujo-1-9b`, cuyo fichero `model-q8.gguf` corresponde a gold06 con subversiones de gold01, gold02, gold04 y gold05.

El modelo base es Qwen/Qwen3.5-9B (Apache-2.0), con 8.953.803.264 parámetros reales según los safetensors del repositorio, una dimensión oculta de 4096, 32 capas y un vocabulario de 248.320 tokens. Sobre esa base se aplicó un pipeline de ajuste supervisado (SFT) con datos densos en dialecto bosnio, encadenando adaptadores LoRA de rango 16 (jt01–jt05) y rango 64 (r6401–r6406) hasta las iteraciones gold. La cuantización se realizó con `convert_hf_to_gguf.py --no-mtp` y el tipo Q8_0 de llama.cpp, con aproximadamente 9,5 GB por fichero.

La relevancia del modelo radica en su especialización: no es un modelo generalista, sino un ajuste orientado a agentes que emiten llamadas a herramientas en bosnio, con un banco de evaluación propio (AgentMujo-Bench v0.5, 48 casos) que mide el *gate* de invocación de herramienta y la corrección de argumentos. La compilación gold06 reporta 0,70 en tool gate y 0,846 en argumentos bajo el prompt de producción por defecto, lo que sitúa su utilidad en el nicho de asistentes conversacionales con acceso a herramientas para el mercado bosnio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B); dimension oculta 4096, 32 capas, vocab 248320 |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF) exclusivamente en este repositorio |
| Idiomas soportados | Bosnio (`bs`) como idioma declarado; capacidades multilingues heredadas del base no documentadas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (15 ficheros, ~9,5 GB cada uno); el repositorio tambien expone safetensors con 8.953.803.264 parametros |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.5-9B, un transformer decoder-only con 32 capas, dimensión oculta de 4096 y vocabulario de 248.320 tokens, según los datos declarados en la model card. Sobre esta base, BH-Language-AI aplicó una cadena de ajuste supervisado con datos densos en dialecto bosnio: primero adaptadores LoRA de rango 16 (jt01–jt05, con una mezcla de datos v0.35) y después adaptadores de rango 64 (r6401–r6406), culminando en las iteraciones gold01 a gold06. El framework empleado se publica como `agentmujo-training`.

La cuantización se realizó con el script `convert_hf_to_gguf.py` de llama.cpp con la opción `--no-mtp` y el tipo Q8_0, generando ficheros de aproximadamente 9,5 GB. El autor documenta que el SFT con datos densos en dialecto "rompió el techo" de rendimiento y que el formato de llamada a herramientas funciona incluso bajo el prompt de producción por defecto, sin especificación de formato explícita. No se documentan detalles sobre volumen total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO más allá de la existencia de una compilación `dpo01` en el archivo histórico.

## Capacidades

- Generación de texto conversacional en bosnio, con soporte de plantilla de chat vía `apply_chat_template`.
- Function calling / tool calling: emisión de llamadas a herramientas con argumentos estructurados, evaluado mediante el *gate* de herramienta y la corrección de argumentos en AgentMujo-Bench v0.5.
- Comportamiento de agente multi-paso: el autor describe un patrón "check-then-ask" (verificar antes de preguntar) en lugar de actuación ciega, lo que implica razonamiento secuencial sobre el estado de la herramienta.
- Perfil "non-think": el nombre del repositorio indica que la variante desplegada no usa modo de razonamiento extendido; el perfil *think* no forma parte del release.
- Capacidades multilingües: no documentadas; el idioma declarado es únicamente `bs`.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia conversacional en bosnio para atención al cliente: el modelo gestiona diálogos multi-turno con plantilla de chat y puede invocar herramientas de consulta de pedidos o estado de cuenta, aprovechando el ajuste específico en dialecto bosnio que mejora la naturalidad frente al base.
- Automatización de operaciones de inventario: el ejemplo de la model card ("Provjeri zalihu artikla XHD211 i reci cijenu") ilustra el patrón de consulta de stock y precio mediante function calling, integrable en un backend de ERP.
- Agentes de back-office con verificación previa: el patrón "check-then-ask" es adecuado para flujos donde el agente debe confirmar datos antes de ejecutar una acción irreversible, como cancelaciones o modificaciones de reserva.
- Despliegue local en infraestructura propia: al ser GGUF Q8_0 de ~9,5 GB, puede servirse con llama.cpp u Ollama en una sola GPU consumer de 12–16 GB o incluso en CPU con suficiente RAM, lo que facilita el cumplimiento de requisitos de soberanía de datos.
- Prototipado rápido de pipelines de agentes: el formato GGUF y la compatibilidad con `endpoints_compatible` permiten levantar un endpoint compatible con la API de chat en minutos para pruebas de integración.
- Evaluación comparativa de variantes: el repositorio de archivo conserva 15 compilaciones con métricas de gate documentadas, útil para reproducir la curva de mejora del SFT (de 0,60/0,654 en gold01 a 0,70/0,846 en gold06).

## Benchmarks y rendimiento

Resultados reportados por el autor en AgentMujo-Bench v0.5 (48 casos, prompt de producción por defecto):

| Compilacion | Tool gate | Argumentos | Notas |
|---|---|---|---|
| model-q8-gold06.gguf | 0,70 | 0,846 | Produccion (release v1.0); loop tool 0,833, strict 0,75, task 0,979 |
| model-q8-gold05.gguf | 0,667 | 0,808 | Archivo |
| model-q8-gold04.gguf | No disponible (mejor pre-gold06) | No disponible | Archivo |
| model-q8-gold03.gguf | 0,50 | 0,50 | Regresion por sesgo de listado; descartado |
| model-q8-gold02.gguf | 0,633 | 0,731 | Archivo |
| model-q8-gold01.gguf | 0,60 | 0,654 | Primer formato por defecto |

Limitaciones declaradas de gold06: 0,25–0,50 en casos sin herramienta (el autor atribuye el exceso a la capa de política). Adicionalmente, el autor publica un benchmark de GUI-grounding (`cua`) con ScreenSpot-Pro 1.355/1.581 = 85,71 % y DOI 10.5281/zenodo.24732632, aunque no se especifica que corresponda a este modelo concreto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,5 GB de pesos Q8_0 más overhead de contexto; en la práctica, 11–12 GB para ventanas moderadas.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) para inferencia cómoda; A100/H100 sobredimensionadas para este tamaño, útiles solo para servir en paralelo.
- Cabe en GPU consumer: sí, en tarjetas de 12 GB o más con contexto reducido; en 8 GB no cabe en Q8_0.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama (`ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b`), y endpoints compatibles con la API de chat; también es posible cargar los safetensors con Transformers y `device_map="auto"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B-9Q-Bundle | 8,95 B | No disponible | Apache-2.0 | Function calling en bosnio | GGUF Q8_0, safetensors |
| bh-agentmujo-1-9b (repo de produccion) | 8,95 B | No disponible | Apache-2.0 | Function calling en bosnio (gold06) | GGUF |
| bh-agentmujo-1-4b-8q | ~4 B (no confirmado) | No disponible | No disponible | Function calling en bosnio, menor tamano | GGUF Q8 |
| Qwen/Qwen3.5-9B (base) | 8,95 B | No disponible | Apache-2.0 | Proposito general, multilingue | Safetensors, GGUF comunitario |

No se dispone de datos de benchmarks comparativos frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Repositorio de archivo: el autor desaconseja su uso en producción y remite a `bh-agentmujo-1-9b`; desplegar gold06 directamente requiere seleccionar el fichero correcto, lo que aumenta el riesgo de error operativo.
- Sesgo de listado documentado: la compilación gold03 sufrió una regresión por sesgo hacia listados (0,50/0,50); aunque corregida en gold06, el fenómeno sugiere sensibilidad del ajuste a la distribución de datos.
- Falsos positivos de herramienta: en casos sin herramienta, gold06 puntúa 0,25–0,50, es decir, invoca herramientas en exceso; el autor lo atribuye a la capa de política, pero implica necesidad de validación externa.
- Cobertura lingüística limitada: solo se declara bosnio; el rendimiento en castellano, inglés u otros idiomas no está documentado y no debe asumirse por herencia del base.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede fabricar argumentos de herramienta o valores de parámetros.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el ajuste recae en el colectivo, no en el fabricante del base.
- Perfil *think* ausente: no debe esperarse razonamiento extendido; el modelo está optimizado para respuestas directas con llamada a herramienta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-q8-bundle
- Repositorio de produccion: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Base bosnio de referencia: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark GUI-grounding (cua): https://github.com/gamai-io/cua
- DOI ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
- Modelos relacionados: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q, https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b, https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b, https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
