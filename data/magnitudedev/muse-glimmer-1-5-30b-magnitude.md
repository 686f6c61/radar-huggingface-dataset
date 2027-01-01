# magnitudedev/Muse-Glimmer-1.5-30B-Magnitude

## Resumen
Muse-Glimmer-1.5-30B-Magnitude es la cuantizacion elastica oficial (formato `EQ1`–`EQ8`) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por magnitudedev para su runtime Magnitude. El modelo base es un transformer causal denso de 29,6B parametros, 52 capas, atencion gated con proporcion 3:1 entre ventana deslizante y global, GQA 16:1, contexto de mas de 1M de tokens y vision nativa. Esta ficha cubre la version cuantizada en GGUF, que pesa 33,1 GB en el repositorio y ofrece variantes de 2 a 4 bits por peso.

La relevancia de esta publicacion radica en que comprime un modelo de casi 28B parametros reales hasta 7,00-13,95 GB manteniendo, segun el autor, una fidelidad cercana a BF16: la variante EQ4 obtiene un KL de 0,0310 frente a BF16 y un 95,07% de coincidencia top-1, frente al 90,26% del Q4_K QAT oficial de Meta. Incluye el proyector de vision ViT-G/14 en INT4 y es compatible con el drafter especulativo DFlash-2 de Meta.

Es importante senalar que estos tensores usan identificadores `ggml_type` propietarios (10101-10108) con rotacion de entrada RHT256, por lo que no cargan en `llama.cpp` estandar y requieren el runtime Magnitude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atencion gated (3:1 sliding-window/global), GQA 16:1 y vision nativa |
| Parametros totales | 27.858.420.258 (27,86B) segun metadatos del Hub; el modelo base se describe como 29,6B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M de tokens (1M+) |
| Tipos de cuantizacion | Elastic EQ1-EQ8; variantes publicadas EQ2 (2,01 bpw), EQ3 (3,00 bpw) y EQ4 (4,00 bpw); proyector de vision en INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con tipos propietarios `ggml_type` 10101-10108 (Magnitude Elastic) |

## Arquitectura y entrenamiento
El modelo base es un transformer causal denso de 52 capas con atencion gated que alterna ventana deslizante y atencion global en proporcion 3:1, agrupacion de cabezas GQA 16:1 y una ventana de contexto superior al millon de tokens. Incorpora vision nativa mediante un proyector ViT-G/14 de Meta, empaquetado en este repositorio como `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`. El autor indica compatibilidad con el drafter especulativo DFlash-2 de Meta para acelerar la decodificacion.

La cuantizacion se ha realizado desde BF16 nativo con el esquema Elastic de Magnitude (`EQ1`-`EQ8`), que aplica formatos Dual-Bank estrictamente anidados a las 418 matrices de pesos (embeddings, Q/K/V/gate/O, FFN y LM head) sin recaer en `Q8_0` ni `Q4_K`, junto con rotacion universal de entrada RHT256. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional multi-turno con ventana de hasta 1M de tokens.
- Razonamiento configurable mediante el parametro `reasoning_effort` con cuatro niveles: `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`; se recomienda `high` o `xhigh` para codigo y tareas agenticas).
- Multimodalidad imagen-texto: pipeline `image-text-to-text` con proyector ViT-G/14 en INT4.
- Codigo y tareas agenticas: el autor recomienda los niveles altos de esfuerzo de razonamiento para estos casos.
- Compatibilidad con endpoints OpenAI y Anthropic expuestos por el servidor local de Magnitude en el puerto 10100.
- Decodificacion especulativa mediante el drafter DFlash-2 de Meta.
- Integracion con clientes agente (Pi, OpenCode, Hermes, OpenClaw, Codex, Claude Code, Oh My Pi, Cline) mediante la pestana Connections de Magnitude Desktop.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M de tokens de contexto, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin tecnicas de recuperacion adicionales.
- Analisis de documentos extensos con imagenes: al combinar contexto de 1M y vision nativa, se pueden procesar informes, contratos o articulos largos junto con figuras y tablas en una sola pasada.
- Asistente de programacion en produccion: con `reasoning_effort` en `high` o `xhigh` y la compatibilidad con clientes como Claude Code o Codex, puede integrarse en flujos de trabajo de edicion de codigo y revision de cambios.
- Despliegue local en estaciones de trabajo: la variante EQ2 de 7,00 GB permite ejecutar un modelo de 27,86B parametros en equipos con VRAM limitada, manteniendo capacidades generales fuertes segun el autor.
- Servidor de inferencia autoalojado: el CLI `magnitude serve` expone API compatible con OpenAI y Anthropic en el puerto 10100, lo que facilita migrar aplicaciones existentes sin reescribir el cliente.
- Agentes autonomos multi-paso: la ventana de 1M tokens mantiene el estado de tareas largas y los niveles de razonamiento configurables permiten ajustar el coste computacional segun la complejidad.
- Generacion asistida por vision en entornos sin GPU dedicada: el proyector ViT-G/14 en INT4 reduce el coste de la parte visual, permitiendo abordar tareas de descripcion o extraccion de informacion de imagenes en equipos de consumo.

## Benchmarks y rendimiento
Datos de fidelidad respecto a BF16 publicados por el autor:

| Variante | Tamano | bpw medio | Forward KL (menor es mejor) | Assistant KL (menor es mejor) | Top-1 | EAR |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 59,20 GB | 16,00 | 0 | 0 | 100% | 100% |
| Meta QAT Q4_K (oficial) | 15,69 GB | 4,50 | 0,0947 | 0,0531 | 90,26% | 90,77% |
| EQ4 (Precise) | 13,95 GB | 4,00 | 0,0310 | 0,0319 | 95,07% | 95,40% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), ni datos comparativos de EQ3 y EQ2 frente a BF16.

## Requisitos de hardware
- VRAM estimada para inferencia: EQ2 aproximadamente 7,00 GB de pesos, EQ3 aproximadamente 10,45 GB y EQ4 aproximadamente 13,95 GB, mas la sobrecarga de la cache KV segun el contexto y el proyector de vision INT4.
- GPU recomendadas: no disponibles especificaciones oficiales; por tamano de pesos, EQ2 y EQ3 caben en GPU de consumo (tarjetas de 8-12 GB para EQ2 y de 12-16 GB para EQ3), mientras que EQ4 requiere al menos 16 GB. En GPU de datacenter como A100 u H100 se pueden usar las tres variantes con contextos amplios.
- Cabe en GPU de consumo: si, en al menos la variante EQ2 y, segun la VRAM disponible, tambien EQ3.
- Opciones de despliegue: Magnitude Desktop, CLI `magnitude` (`magnitude models pull`), servidor local con `magnitude serve` (API compatible OpenAI en `/inference/v1` y Anthropic en `/inference/anthropic`), instalacion en Docker y servidores headless. No es compatible con `llama.cpp` estandar ni, presumiblemente, con Ollama o TGI, al usar tipos GGUF propietarios.
- Latencia y throughput: el autor indica que Magnitude Desktop muestra una estimacion de tok/s antes de descargar, pero no se han publicado cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Magnitude (EQ4) | 27,86B (29,6B en modelo base) | 1M+ | Apache 2.0 | Hugging Face, runtime Magnitude | Formato propietario, requiere Magnitude |
| Muse-Glimmer-1.5-30B (Meta QAT Q4_K) | 29,6B | 1M+ | Apache 2.0 | Hugging Face | Formato GGUF compatible con llama.cpp, 15,69 GB, fidelidad inferior segun datos del autor |
| Muse-Glimmer-1.5-30B BF16 (referencia) | 29,6B | 1M+ | Apache 2.0 | Hugging Face | 59,20 GB, calidad de referencia |
| Alternativas de otros fabricantes de ~30B con vision | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias
- Incompatibilidad con `llama.cpp` estandar: los tipos `ggml_type` 10101-10108 no se cargan fuera del runtime Magnitude, lo que limita la portabilidad y las opciones de despliegue.
- Idiomas soportados no declarados en la informacion disponible; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en contexto de 1M tokens la precision puede degradarse en la parte media del contexto si no se gestiona bien el posicionamiento de la informacion (no se han publicado datos al respecto en la informacion disponible).
- Las variantes EQ2 y EQ3 muestran fidelidad progresivamente inferior a EQ4; el autor reconoce una ligera perdida en problemas dificiles con EQ2.
- Sesgos conocidos no documentados en la informacion proporcionada; al derivar de un modelo de terceros, hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar que el uso de los formatos Elastic de Magnitude cumple con los terminos de la herramienta.
- El proyector de vision esta en INT4, lo que puede introducir degradacion en tareas visuales finas (no cuantificada en la informacion disponible).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/magnitudedev/Muse-Glimmer-1.5-30B-Magnitude
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Descarga de Magnitude: https://magnitude.dev/download
- Documentacion: https://docs.magnitude.dev
- Instalacion CLI: https://docs.magnitude.dev/installation/cli-only
- Instalacion Docker: https://docs.magnitude.dev/installation/docker
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- Twitter/X: https://x.com/usemagnitude
