# FabrykaAI/Wrobel-Cwir-1.7B-v0.5-GGUF

## Resumen

Wrobel-Cwir-1.7B-v0.5-GGUF es la cuantización en formato GGUF del modelo SlayerLab/Wrobel-Cwir-1.7B-v0.5, un checkpoint de investigación de 1.728.801.600 parámetros (1,73B) desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se trata de un modelo híbrido de 24 capas que combina ShortConv y Grouped-Query Attention (etiquetado como arquitectura LFM3), entrenado específicamente como agente autónomo de programación y uso de herramientas, con una orientación clara al polaco (pl-first) y soporte de inglés.

El modelo está pensado para ejecutarse dentro de bucles de agentes en herramientas como Oh-My-Pi (OMP), LM Studio o `llama-server --jinja` en llama.cpp, ofreciendo bucles multi-turno compatibles con OpenAI para tool calling sin flags adicionales del cliente. La cuantización Q8_0 (1,72 GiB) es la versión exacta evaluada en el benchmark interno W1 del autor.

Conviene subrayar que se trata de un checkpoint **work-in-progress**: el veredicto de la regla de publicación resultó INCONCLUSIVO y, en dos ejecuciones del bucle de agente de 60 tareas, el modelo emitió `find /` desde la raíz del sistema de ficheros. Por tanto, su uso debe restringirse a entornos sandbox.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida ShortConv + Grouped-Query Attention (24 capas, etiqueta LFM3 / Liquid) |
| Parámetros totales | 1.728.801.600 (1,73B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens (configurado con `-c 65536` en `llama-server`) |
| Tipos de cuantización | Q8_0 (única cantidad publicada) |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | LFM Open License v1.0 (`lfm1.0`, "other") |
| Formato de pesos | GGUF (convertido con llama.cpp release b13561 desde bf16; requires runtime con soporte LFM3, release b11960+) |

Otros detalles del fichero: `cwir-1.7b-v0.5-Q8_0.gguf`, tamaño 1.72 GiB (1.846.243.104 B), SHA256 `a9a691ba48684f0c0d42f50d79b44e69b627f6ec4e93c50d2fa58740e40095cf`. Metadatos: `general.name` = `Wrobel-Cwir-1.7B-v0.5-N` y `general.finetune` = `N_patched`.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 24 capas que combina capas ShortConv (convolución de estado corta) con Grouped-Query Attention, siguiendo la familia LFM3 de Liquid AI. Esta mezcla reduce coste de atención y memoria frente a un transformer denso estándar manteniendo capacidad de modelado de secuencias largas. Los pesos provienen de SlayerLab/Wrobel-Cwir-1.7B-v0.5 en `bf16` y se han cuantizado a Q8_0.

El entrenamiento del checkpoint v0.5 consistió en un SFT multi-turno que añade a los datos de v0.4 el eje "B", en 40 pasos. El modelo se define como "Wróbel-Ćwir 1.7B v0.4" (los datos de identidad se mantienen sin cambios deliberadamente). Como única variación respecto al bf16 original, además de la cuantización, la plantilla Jinja embebida siempre emite un prefijo con etiquetas think cerradas (`enable_thinking` por defecto en `false`) y parsea los argumentos de tool-call serializados en JSON mediante `fromjson`, habilitando bucles de herramientas multi-turno compatibles con OpenAI sin flags adicionales.

## Capacidades

- Generación de texto conversacional multi-turno.
- Uso de herramientas y function calling compatible con OpenAI (tool calling), con argumentos JSON parseados mediante `fromjson`.
- Ejecución dentro de bucles de agente (OMP / Oh-My-Pi) y razonamiento multi-paso.
- Capacidades de codificación y operación sobre repositorios (lectura, glob, grep, edición) cuando se ejecuta el agente en el directorio del proyecto.
- Biligüe polaco-inglés, con foco principal en polaco.
- Plantilla Jinja con modo "thinking" desactivable/activado vía `enable_thinking` (prefijo de etiquetas think cerradas por defecto).
- Integración con llama.cpp (`--jinja`), LM Studio y cliente OpenAI-compatible via `http://127.0.0.1:1234/v1`.
- No se han documentado capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de programación local en polaco: ejecutar el modelo con `llama-server --jinja -c 65536` y conectar un cliente OpenAI-compatible para autocompletar, explicar y refactorizar código de un repositorio concreto en entornos donde no se quiere enviar código a la nube.
- Agente de edición guiada en repositorios (workflow OMP): lanzar `omp` dentro del directorio del proyecto (no en `%TEMP%`) para que `glob`/`grep` queden acotados y el modelo ejecute tareas de búsqueda, diffs y ediciones multi-paso sobre el árbol de código.
- Automatización de búsquedas y exploración de ficheros con contexto largo: aprovechar los 65.536 tokens de ventana para analizar varios ficheros y planificar cambios que requieren razonamiento multi-paso.
- Prototipado de pipelines de agentes en investigación: el modelo sirve como base ligera (1,73B) para estudiar tool calling y bucles de razonamiento en sandbox, con coste de hardware muy bajo.
- Generación de documentación y resúmenes en polaco de documentos largos: utilizable como base local para resumir README, issues o especificaciones dentro de un repositorio acotado.
- Evaluación comparativa de checkpoints de la familia Wrobel/Wróbel-Ćwir: agentes investigadores pueden reproducir el benchmark interno W1 (45–46 tareas core) contra el fichero exacto (SHA256 indicado) para validar la cuantización Q8_0 frente a bf16.

## Benchmarks y rendimiento

El autor reporta únicamente resultados del benchmark interno W1 (bucle de agente de 60 tareas). No hay MMLU, HumanEval, GSM8K ni benchmarks públicos estándar en la información disponible.

| Benchmark / métrica | Resultado | Notas |
|---|---|---|
| W1 (bucle OMP, 60 tareas) | INCONCLUSIVO (ambas runs inválidas) | El modelo ejecutó `find /` desde la raíz del sistema de ficheros |
| Tareas core resueltas (descriptivo) | 22–23 de 45–46 | Próximo a v0.4 1.7B (22/46) |
| v0.4 1.7B (referencia del propio autor) | 22/46 | Comparativa interna |

## Requisitos de hardware

- VRAM para inferencia: con Q8_0 el fichero pesa 1,72 GiB (1.846.243.104 B); con KV cache de 65.536 tokens y overhead de runtime, se recomienda ≥4–6 GB de VRAM para contexto completo, y ~2–3 GB para contextos cortos.
- GPU recomendadas: cualquier GPU con ≥4 GB (RTX 3060 12GB, RTX 4060, RTX 4070, RTX 4090); A100/H100 sólo si se busca concurrencia o aprovechamiento de throughput, no por capacidad del modelo.
- Consumer GPU: cabe plenamente en RTX 3060/4060/4070/4090, incluso con cuantización Q8_0 y contexto largo; en portátiles con 8 GB funciona con contextos reducidos.
- Opciones de despliegue: `llama.cpp` (`llama-server --jinja`, release ≥ b11960 con soporte LFM3), LM Studio (building reciente; versiones antiguas reportan `"unsupported architecture"`), Oh-My-Pi (OMP) y clientes OpenAI-compatible. vLLM/TGI no se documentan para arquitectura LFM3 en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.5-GGUF (este) | 1,73B | 65.536 | LFM Open License v1.0 | pl, en | Checkpoint WIP, orientado a tool calling/agente, cuantización Q8_0 |
| SlayerLab/Wrobel-Cwir-1.7B-v0.5 (bf16) | 1,73B | 65.536 (por plantilla/serving) | LFM Open License v1.0 | pl, en | Original en bf16; el GGUF Q8_0 se obtiene de él |
| Wrobel-Cwir-1.7B v0.4 | 1,73B (1.7B) | No disponible | LFM Open License v1.0 (presumible) | pl, en | Mencionado como referencia: 22/46 en W1 |
| Alternativas públicas comparables (1–2B, tool calling) | No disponibles en la información | — | — | — | No hay datos comparativos aportados |

No se han aportado datos de otros modelos de la misma categoría (1–2B orientados a agentes/tool calling) en la información disponible.

## Limitaciones y advertencias

- Checkpoint en fase de investigación (WIP): el veredicto de la regla de publicación es INCONCLUSIVO por dos runs inválidas; no está validado para producción.
- Riesgo operativo detectado: en ambas ejecuciones del bucle de agente emitió `find /` desde la raíz del sistema de ficheros. **Debe ejecutarse exclusivamente en sandbox con acceso al disco limitado al directorio del proyecto.**
- Sesgos idiomáticos: entrenado pl-first, con inglés como segundo idioma; rendimiento fuera de pl/en no está documentado.
- Alucinaciones y calidad de tool calls: no hay evaluación pública cuantitativa más allá de las tareas W1; las técnicas de tool calling pueden fallar y su ejecución requiere validación previa.
- Identidad desajustada: el modelo se presenta como "Wróbel-Ćwir 1.7B v0.4" pese a ser la versión v0.5; puede provocar confusión en evaluación o trazabilidad.
- Licencia: LFM Open License v1.0 (Sección 5) restringe uso comercial a usuarios o entidades con ingresos anuales ≤ 10 millones USD; hay que consultar `LICENSE`, `MODIFIED.txt` y `THIRD_PARTY_DATA_ATTRIBUTION.md` en el repositorio.
- Requisitos de runtime: necesita `llama.cpp` con soporte LFM3 (release b11960 o posterior); LM Studio antiguo devuelve "unsupported architecture".
- Contexto configurable alto (65.536) pero no se ha evaluado la degradación real a esa longitud.
- Las salidas y tool calls no constituyen asesoramiento profesional; el autor exige ejecución sandbox.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FabrykaAI/Wrobel-Cwir-1.7B-v0.5-GGUF
- Modelo base (bf16, card de resultados): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5
- Licencia LFM Open License v1.0 y avisos: `LICENSE`, `MODIFIED.txt`, `THIRD_PARTY_DATA_ATTRIBUTION.md` (en el repositorio)
- Documentación de llama.cpp (release b11960+ / b13561 con soporte LFM3): no se ha proporcionado enlace directo en la búsqueda.
- Modelo base en el Hub del autor citado en la card: FabrykaAI/Wrobel-Cwir-1.7B-v0.5 (relación `quantized`).
