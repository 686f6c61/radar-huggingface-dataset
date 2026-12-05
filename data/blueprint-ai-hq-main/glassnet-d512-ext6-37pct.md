# blueprint-ai-hq-main/glassnet-d512-ext6-37pct

## Resumen

GlassNet es un modelo de lenguaje experimental desarrollado por Blueprint AI HQ que se distingue por estar implementado desde cero en NumPy puro, sin PyTorch, sin la librería transformers y sin ningún motor de autograd. El checkpoint `glassnet-d512-ext6-37pct` es la variante de mayor tamaño publicada hasta la fecha, con 15.567.566 parámetros y una ventana de contexto de tan solo 32 tokens. Su propósito no es competir en calidad de generación, sino servir como plataforma de investigación sobre interpretabilidad: incorpora 256 neuronas de concepto con nombre explícito ("is_a_question", "mentions_self", etc.) y una función `explain()` que traza qué conceptos contribuyeron a cada salida.

La arquitectura es recurrente en lugar de basada en atención: un núcleo de cómputo transporta un vector de estado a través de las 32 posiciones, seguido de una capa de conceptos auditables y un readout atado a la matriz de embeddings sobre un vocabulario de 12.002 tokens. El modelo está marcado explícitamente como "not-for-production" y "experimental, still under test" por sus propios autores, con una precisión de siguiente token en held-out del 37,37% (28,57% bajo la métrica heredada por id).

Es relevante ahora como artefacto de investigación reproducible: todos los logs de entrenamiento, incluidos los fallos, están publicados, y la model card documenta abiertamente qué no funciona (aritmética sobre operandos no vistos, atención de un solo head, la propia arquitectura propietaria frente a la forma plana). La licencia Blueprint AI 1.0 no es OSI-approved y exige licencia comercial por encima de 1.000.000 USD de facturación anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente desde cero en NumPy (núcleo de estado + 256 neuronas de concepto + readout atado); sin atención multi-head estándar |
| Parametros totales | 15.567.566 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens (fija, no ampliable) |
| Tipos de cuantizacion | No disponible (pesos en safetensors estándar; no se documentan variantes GGUF/cuantizadas) |
| Idiomas soportados | en |
| Licencia | Blueprint AI License 1.0 (no OSI-approved; gratuita por debajo de 1.000.000 USD de facturación anual, 1% de revenue share por encima) |
| Formato de pesos | safetensors (+ config.json y labels.json) |

## Arquitectura y entrenamiento

GlassNet se compone de cuatro etapas encadenadas: embedding (0,0053 ms/token), núcleo de cómputo recurrente que arrastra un vector de estado a través de las 32 posiciones en lugar de usar atención (0,0027 ms/token), capa de 256 neuronas de concepto cada una auditada contra una definición medible (0,0008 ms/token) y readout atado que comparte la matriz de embedding sobre un vocabulario de 12.002 tokens (0,0273 ms/token). El código completo son unas 7.000 líneas de NumPy legible, con derivadas escritas a mano y verificación de gradientes por operación (9/9 PASS, error absoluto máximo 7,5e-10). No se emplean pesos preentrenados ni librerías de autograd.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, pero sí documenta resultados negativos de ablaciones: un bloque de atención de un solo head sin posiciones, residual ni normalización perdió 5,41 puntos (18,69% frente a 24,10%), y la arquitectura propietaria perdió frente a la forma plana en ambas semillas (3,87/4,07 frente a 5,53/5,87) por un residual sin normalizar que saturaba el estado. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto a nivel de siguiente token con gramática real pero contenido débil, según los propios autores.
- Razonamiento e interpretabilidad: `explain()` imprime qué conceptos con nombre se activaron y cuánto empujaron la salida.
- Inspección en vivo: `lens/liveview.py` sirve pesos reales y activaciones de neuronas en el navegador (puerto 8770).
- Aritmética: 0,0% de exactitud en operandos no vistos; una sonda por dígito muestra una regla parcial en formación (el dígito 0 alcanza el 100% en operandos no vistos).
- Multilingüe: no, solo inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en interpretabilidad: el modelo permite auditar directamente 256 neuronas de concepto con nombre y trazar su contribución a la salida mediante `explain()`, algo imposible en modelos de caja negra.
- Reproducción de experimentos de entrenamiento desde cero: al estar implementado en NumPy puro y publicar todos los logs (incluidos fallos), sirve como material didáctico para estudiar backpropagation y verificación de gradientes.
- Enseñanza de arquitecturas de lenguaje: sus 7.000 líneas legibles y su documentación de ablaciones fallidas lo convierten en un caso de estudio sobre qué no funciona y por qué.
- Prototipado de sistemas de auditoría de modelos: la capa de conceptos y la función `explain()` pueden servir como banco de pruebas para diseñar herramientas de transparencia.
- Estudio de modelos recurrentes frente a atención: las mediciones publicadas (pérdida de 5,41 puntos del bloque de atención sin posiciones/residual/normalización) ofrecen datos concretos para comparar paradigmas.
- Validación de pipelines de carga sin framework: `examples/load_weights.py` demuestra cómo cargar safetensors con NumPy, útil para entornos sin PyTorch.

## Benchmarks y rendimiento

| Checkpoint | Precisión held-out (por posición) | Precisión métrica heredada (por id) | Parámetros |
|---|---:|---:|---:|
| `glassnet-d512-ext6-37pct` | 37,37% | 28,57% | 15.567.566 |
| `glassnet-d256-2m-24pct` | 24,20% | no disponible | 5.908.686 |

Otras mediciones documentadas: aritmética en operandos no vistos 0,0% exacto en tres implementaciones; bloque de atención de un solo head 18,69% frente a 24,10% sin él; arquitectura propietaria 3,87/4,07 frente a forma plana 5,53/5,87 en dos semillas. Coste por etapa: embedding 0,0053 ms/token, núcleo 0,0027 ms/token, conceptos 0,0008 ms/token, readout 0,0273 ms/token. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el repositorio completo ocupa 0,1 GB en safetensors.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU, dado el tamaño de 15,6M de parámetros.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI (no existe implementación en transformers). El despliegue se realiza con `pip install numpy safetensors` y los scripts del repositorio (`examples/load_weights.py`, `examples/run_locally.md`).
- Latencia y throughput: coste total aproximado de 0,0361 ms/token según las mediciones por etapa de la model card; el throughput global no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión held-out | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| GlassNet d512-ext6-37pct | 15,6M | 32 tokens | 37,37% | Blueprint AI 1.0 (no OSI) | Hugging Face, safetensors |
| GlassNet d256-2m-24pct | 5,9M | no disponible | 24,20% | Blueprint AI 1.0 (no OSI) | Hugging Face, safetensors |
| Alternativas de tamaño similar (p. ej. modelos tipo GPT-2 small o TinyLlama) | 100M-1B | miles de tokens | no comparable (no se publican métricas equivalentes) | variable | variable |

No se dispone de comparaciones directas con modelos de la misma categoría en la información proporcionada; las alternativas convencionales de 15M de parámetros no publican métricas de precisión de siguiente token comparables ni ofrecen la capa de interpretabilidad de GlassNet.

## Limitaciones y advertencias

- Marcado explícitamente como "experimental, still under test" y "not-for-production" por el autor.
- Ventana de contexto de 32 tokens: no permite conversaciones ni párrafos; no es ampliable.
- Precisión de siguiente token del 37,37%: gramática real pero contenido débil, según la propia model card.
- Aritmética en operandos no vistos: 0,0% de exactitud.
- Solo inglés.
- No es OSI-approved open source: requiere licencia comercial por encima de 1.000.000 USD de facturación anual (1% de revenue share); el uso dañino no está licenciado.
- No se puede cargar con `AutoModel.from_pretrained`; requiere NumPy y safetensors.
- Riesgo de alucinación: no documentado explícitamente, pero inherente a un modelo de 15,6M de parámetros con 37% de precisión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Las ablaciones publicadas muestran que su propia arquitectura pierde frente a la forma plana, lo que limita su valor como referencia de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/blueprint-ai-hq-main/glassnet-d512-ext6-37pct
- Organización: https://huggingface.co/blueprint-ai-hq-main
- Repositorio de código, tests y resultados: https://github.com/blueprint-ai-hq-git/glassnet
- Licencia: https://github.com/blueprint-ai-hq-git/glassnet/blob/main/LICENSE
- Estado y porcentajes: `STATUS.md` en el repositorio
- Cómo probar y reportar: `docs/TESTING.md` en el repositorio
- Arquitectura y verificación de gradientes: `docs/ARCHITECTURE.md` en el repositorio
- Contacto: blueprintai.help1@gmail.com
