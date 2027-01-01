# BrinkIntelligence/Arc-5.8-26B-A4B

## Resumen

Arc 5.8 26B-A4B es un modelo de lenguaje Mixture-of-Experts (MoE) de 26.000 millones de parámetros totales con 4.000 millones activos por token, desarrollado por Brink Intelligence. Se basa en `TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2`, sobre el que el autor aplicó un proceso de post-entrenamiento y ajuste fino con LoRA en BF16 fusionado, y lo distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M (16,8 GB / 15,64 GiB).

El modelo está orientado a cargas de trabajo técnicas: ingeniería de software, auditoría de seguridad autorizada, razonamiento, ciencia y scripting 3D (Blender, OpenSCAD, Three.js, GLSL). Su principal ventaja es la relación velocidad/capacidad: al activar solo 4B parámetros por token, la generación es notablemente más rápida que en un modelo denso de 26B-30B, con la ventaja añadida de caber en GPUs de consumo de 24 GB de VRAM o en Macs con memoria unificada de 32-48 GB.

La relevancia inmediata radica en su enfoque para flujos de agentes locales: viene post-entrenado para emitir bloques de tool calling estructurados (bash, list, read, write, search) y admite niveles de esfuerzo configurables (de `none` a `max`) que controlan un presupuesto de razonamiento. El único idioma declarado es el inglés y la licencia es la de Google Gemma Terms of Use.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre base Gemma 4 |
| Parametros totales | 26B (25.233.142.046 según metadatos del Hub) |
| Parametros activos | 4B por token |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de `llama-server`; no se especifica máximo oficial) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado; 16,8 GB / 15,64 GiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Google Gemma Terms of Use (gemma) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Arc 5.8 26B-A4B emplea una arquitectura Mixture-of-Experts con 26B parámetros totales y 4B activos por token, heredada de la familia Gemma 4 de Google a través del modelo base `TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2`. El modelo base fue destilado a partir de salidas de Claude Opus v2 según su denominación, y sobre él Brink Intelligence aplicó post-entrenamiento y ajuste fino con LoRA en BF16 fusionado.

Los detalles sobre el volumen de tokens de entrenamiento, la composición exacta del dataset y si se emplearon técnicas de RLHF o DPO no están disponibles en la información proporcionada. Sí se documenta que el post-entrenamiento de Brink Intelligence prioriza salidas concisas y técnicas, así como la emisión directa y estructurada de tool calls sin relleno. La arquitectura base de Gemma 4 es multimodal (texto + visión), si bien el GGUF distribuido aquí no incluye el proyector `mmproj`, por lo que la entrada efectiva es solo texto.

Como innovación operativa, el modelo soporta niveles de esfuerzo (`auto`, `none`, `low`, `medium`, `high`, `extra`, `max`) que asignan presupuestos de tokens de razonamiento de 0 a 16.384, gestionables desde la CLI de Brink Intelligence o desde configuraciones de reasoning-budget de `llama.cpp`.

## Capacidades

- Generación de texto y código en inglés, con post-entrenamiento específico para software engineering y scripting 3D (Blender, OpenSCAD, Three.js, GLSL).
- Razonamiento y resolución de problemas científicos con profundidad configurable mediante niveles de esfuerzo.
- Tool calling estructurado mediante bloques cercados: `tool:bash`, `tool:list`, `tool:read`, `tool:write` y `tool:search`.
- Flujos de agente locales multi-paso, pensados para agentes que ejecutan comandos y manipulan ficheros.
- Auditoría de seguridad autorizada (etiqueta `cybersecurity` del autor).
- Niveles de esfuerzo / presupuesto de razonamiento ajustables de 0 a 16.384 tokens.
- Multilingüe: no disponible (solo declarado inglés).
- Visión: no disponible en este GGUF (la arquitectura base es multimodal, pero no se incluye `mmproj`).
- Audio: no disponible.

## Casos de uso

- **Asistente de código en terminal con ejecución controlada**: el modelo emite bloques `tool:bash`, `tool:read` y `tool:write` que un agente local puede interpretar para editar proyectos sin salir del entorno. Es adecuado por su post-entrenamiento específico en tool calling directo y sin relleno.
- **Revisión de seguridad de código en preproducción**: su orientación a auditoría autorizada permite analizar ficheros y scripts con presupuestos de razonamiento `high` o `extra` (4.096-8.192 tokens) para trazas de verificación más profundas.
- **Generación de scripts 3D para Blender, OpenSCAD o Three.js**: el author documenta explícitamente esta área entre los focos del modelo, por lo que puede usarse para automatizar geometría procedural y shaders GLSL con menos iteraciones que modelos genéricos.
- **Refactorización y explicación de código en IDE local**: con 4B parámetros activos, la latencia en GPU consumer es baja, lo que lo hace viable como copiloto offline en equipos de desarrollo sin enviar código a la nube.
- **Depuración multi-paso con presupuesto `medium` (2.048 tokens)**: para explicaciones y edits diarios; el presupuesto acotado reduce uso innecesario de memoria y tiempo de espera.
- **Indexación y búsqueda asistida de repositorios locales**: combinando `tool:list`, `tool:read` y `tool:search`, un agente puede recorrer un árbol de ficheros y responder preguntas sobre el mismo.
- **Punto de conexión local compatible con OpenAI**: `llama-server` expone una API OpenAI-compatible en el puerto 8080 con contexto de 16K, útil para integrar en pipelines internos de CI/CD o prototipos de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no aporta cifras de MMLU, HumanEval, GSM8K ni evaluaciones equivalentes; la única referencia cuantitativa es que activa 4B parámetros por token frente a los 26B totales, con la consiguiente mejora de velocidad frente a un denso de tamaño comparable.

## Requisitos de hardware

- **VRAM estimada**: 24 GB+ en GPU o 32-48 GB de memoria unificada en Mac (según el autor). El archivo Q4_K_M ocupa 16,8 GB, por lo que se necesita margen adicional para KV cache y buffers según longitud de contexto.
- **GPU recomendadas**: el autor no especifica modelos concretos; por la huella indicada, encajan GPUs de consumo de gama alta con 24 GB (por ejemplo, RTX 4090) o superiores profesionales (A100, H100) con holgura. No hay datos específicos para A100/H100 en la información disponible.
- **Consumer GPU**: sí cabe en GPUs de 24 GB con la cuantización Q4_K_M publicada; por debajo de esa cifra no está documentado.
- **Mac Apple Silicon**: el autor indica que funciona "muy rápido" en chips M-series Pro/Max con 32-48 GB de memoria unificada.
- **Opciones de despliegue**: `llama-cli`, `llama-server` (API OpenAI-compatible, ejemplo con `-c 16384`), Ollama (mediante `Modelfile`) y la CLI de Brink Intelligence.
- **Latencia y throughput**: no disponible (no se publican cifras numéricas).

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Arc 5.8 26B-A4B | 26B (4B activos) | MoE | 16K (ejemplo) | Gemma Terms of Use | GGUF Q4_K_M | Base de Brink Intelligence; texto + tool calling |
| Arc 5.8 Ultra 30B | ~29,6B | Dense | no disponible | Apache 2.0 | GGUF Q4_K_M (16,9 GB) | Mismo autor; denso y multimodal en base |
| Arc 5.8 9B | 9B | Dense | no disponible | Apache 2.0 | GGUF Q4_K_M (5,68 GB) | Mismo autor; mucho más ligero |
| Arc 5.8 1B | 1B | Dense | no disponible | Llama 3.2 | GGUF Q4_K_M (0,81 GB) | Mismo autor; perfil ultraligero |
| Gemma 4 26B-A4B (base) | 26B (4B activos) | MoE | no disponible | Google Gemma Terms of Use | Safetensors | Base upstream sobre la que se construye este fine-tune |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas, por lo que la comparativa se limita a arquitectura, tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al derivar de un modelo base Gemma destilado de Claude Opus y entrenado en inglés, cabe esperar sesgos propios de dichas fuentes, pero no hay datos formales.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de seguridad y auditoría conviene usar niveles de esfuerzo `high` o superiores y verificación posterior.
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado y no debería asumirse.
- Contexto: el ejemplo de despliegue usa 16.384 tokens; no se especifica un máximo oficial del modelo.
- Licencia: Google Gemma Terms of Use, con las obligaciones y restricciones de uso que dicha licencia impone; revisar compatibilidad con uso comercial antes de desplegar.
- Visión: aunque la arquitectura base es multimodal, este GGUF no incluye proyector `mmproj`, por lo que es un modelo de solo texto.
- Cuantización única: solo se publica Q4_K_M; no hay Q8, Q6 ni pesos en safetensors ni BF16 en el repositorio.
- Tool calling basado en bloques cercados: el consumo por parte de agentes depende de que el cliente sepa interpretar esos formatos (`tool:bash`, `tool:list`, `tool:read`, `tool:write`, `tool:search`); no se documenta compatibilidad con el protocolo estándar de OpenAI function calling.
- Modelo de autoría independiente: los detalles de entrenamiento (tokens, dataset, RLHF/DPO) no están publicados, lo que limita la auditabilidad.

## Enlaces

- [Hugging Face: BrinkIntelligence/Arc-5.8-26B-A4B](https://huggingface.co/BrinkIntelligence/Arc-5.8-26B-A4B)
- [Modelo base: TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2](https://huggingface.co/TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2)
- [Arc 5.8 1B](https://huggingface.co/BrinkIntelligence/Arc-5.8-1B)
- [Arc 5.8 9B](https://huggingface.co/BrinkIntelligence/Arc-5.8-9B)
- [Arc 5.8 Ultra 30B](https://huggingface.co/BrinkIntelligence/Arc-5.8-Ultra-30B)
