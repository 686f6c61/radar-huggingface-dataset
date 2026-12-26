# aesoteric/DeepSeek-V4.1-Flash-1017-Tandem-VQ2

## Resumen
DeepSeek-V4.1-Flash-1017-Tandem-VQ2 es una cuantizacion vectorial de 2 bits (VQ2) del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario aesoteric bajo licencia MIT. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con pesos densos "uncensored" mediante abliteracion `pqhaz`/`OBLITERATUS`, pensado para servir localmente modelos de la clase de DeepSeek-V4.1 en GPUs NVIDIA accesibles (Ampere `sm_86`, Hopper `sm_90`, Blackwell `sm_100`/`sm_120`) mediante streaming de expertos desde RAM/SSD.

El pack esta disenado para ejecutarse con el motor `aesoteric-labs/tandem` (y su variante `ewhacc/tandem`), que aporta decodificacion especulativa DFly2, cache KV paginada unificada de hasta 1M de contexto y carga de tablas Engram desde fichero o RAM. El repositorio ocupa ~313,6 GB (unos ~292 GiB), lo que refleja el coste de almacenar el modelo completo pese a la compresion VQ2. Es relevante ahora porque permite ejecutar un modelo de frontera abierto en un unico nodo de GPU profesional (por ejemplo, una RTX PRO 6000 de 96 GiB con 192+ GiB de RAM) sin depender de infraestructura de centro de datos.

La ficha cubre tanto el checkpoint `1017` documentado (objeto de este repositorio) como referencias al checkpoint posterior `1214` que el autor recomienda en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer, con pesos densos abliterados y cuantizacion vectorial VQ2 en expertos |
| Parametros totales | no disponible (la model card no declara el numero; el repo pesa 313,6 GB en cuantizacion VQ2) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (1M) con cache KV paginada unificada (`MAX_LEN=262144` en el ejemplo de despliegue; 1M en configuracion H200) |
| Tipos de cuantizacion | VQ2 (vector quantization de 2 bits) en expertos; pesos densos en 8-bit/FP8 segun tags; el checkpoint `1214` hermano usa STQ 2,7 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Mixture-of-Experts (MoE) heredada de DeepSeek-V4.1-Flash-1017. Los expertos se almacenan con cuantizacion vectorial VQ2 (2 bits) y se "streamean" desde RAM del host o desde disco, de modo que la GPU mantiene en memoria solo las capas densas, las tablas de indices y una porcion activa de expertos. Las capas densas han sido transformadas mediante la tecnica de abliteracion `pqhaz`/`OBLITERATUS` para eliminar rechazos ("uncensored").

El runtime `tandem` implementa cache KV paginada unificada (MLA), decodificacion especulativa DFly2 (`SPEC_METHOD=dfly2`), tablas Engram cargables desde disco o RAM (`ENGRAM=files` / `ENGRAM=ram`), y particionado configurable de memoria (`BASE_GB`, `KV_GB`, `FP4_TOP`, `RAM_GB`, `MAX_LEN`, `NUM_SEQS`). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si el base model empleo RLHF o DPO; esos datos corresponden al modelo DeepSeek-V4.1-Flash-1017 original y no se reproducen aqui. El checkpoint `1214` recomendado por el autor emplea un esquema STQ de 2,7 bits por peso y el motor `aesoteric-labs/basalt`.

## Capacidades
- Generacion de texto de proposito general en modelos de la familia DeepSeek-V4.1.
- Decodificacion especulativa DFly2 para reducir la latencia con modelos de borrador.
- Contexto muy largo (hasta 1M de tokens) con cache KV paginada unificada.
- Tool calling / function calling (mencionado explicitamente en la tabla de la API hospedada del checkpoint `1214`; no se confirma en la documentacion del propio `1017`).
- Capacidad de vision (texto + imagen) en el checkpoint `1214` servido por la API; no disponible para el `1017` VQ2.
- Comportamiento "uncensored" derivado de la abliteracion de pesos densos.
- Compatible con APIs OpenAI y Anthropic (`/v1/chat/completions` y endpoints equivalentes) a traves de tandem.
- Multiples GPUs y configuraciones (un solo equipo con 96 GiB, 3x RTX A6000, H200 para 1M).

## Casos de uso
- Inferencia local en workstation: ejecutar una cuantizacion de un modelo MoE de frontera en una RTX PRO 6000 (96 GiB, `sm_120`) con 192 GiB de RAM, valido para laboratorios o desarrolladores que no pueden subir datos a la nube.
- Procesamiento de documentos largos (1M de contexto): analisis de libros tecnicos, codigos o logs extensos usando la cache KV paginada y `MAX_LEN=262144` o 1M en H200.
- Desarrollo asistido por IA sin restricciones de contenido: el modelo abliterado es util para prototipos donde se requieren respuestas sin filtros editoriales, sabiendo que se asume el riesgo de alucinacion y sesgos.
- Servicio compatible OpenAI/Anthropic en red interna: exponer el endpoint `/v1/chat/completions` a herramientas de desarrollo (Claude Code, OpenCode, agentes) apuntando al servidor local.
- Investigacion sobre cuantizacion vectorial 2-bit y decodificacion especulativa: replica configuraciones DFly2, mide throughput con y sin especulacion, compara VQ2 frente a STQ 2,7 bpw del checkpoint `1214`.
- Evaluacion de tecnicas de abliteracion: comparar el comportamiento del checkpoint abliterado frente al base original en tareas de seguridad y utilidad.
- Prototipado de agentes multi-paso con tool calling (si el base model lo soporta, segun la documentacion del `1214`).
- Despliegue en configuraciones multi-GPU (3x RTX A6000 `sm_86`) para entornos mixtos con Ampere, sin necesidad de Hopper o Blackwell.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni otras metricas numericas para este checkpoint ni para el base model. Tampoco se declaran cifras de latencia o throughput medidas.

## Requisitos de hardware
- Almacenamiento: ~292 GiB (~314 GB) en SSD NVMe rapido; las tablas Engram pueden streamearse desde disco (`ENGRAM=files`) o cargarse en RAM (`ENGRAM=ram`).
- RAM del sistema: 192+ GiB recomendados para fijar los ~132 GiB de planos de expertos VQ2 en memoria; configurable a la baja con `RAM_GB=<n>`.
- GPU compatible: NVIDIA Ampere (`sm_86`), Hopper (`sm_90`), Blackwell (`sm_100`/`sm_120`); ejemplo de referencia en la model card: 1x RTX PRO 6000 (96 GiB) con 192+ GiB de RAM.
- Configuraciones alternativas documentadas: 1x H200 (1M de contexto), 3x RTX A6000 (`sm_86`).
- No cabe en GPUs de consumo tipo RTX 4090/5090 (24/32 GiB) de forma directa: el diseno presupone una GPU profesional de 48-96 GiB mas RAM del host muy superior a la de un PC convencional.
- Despliegue: runtime `aesoteric-labs/tandem` (Docker, `docker build` + `docker run`) y, para el checkpoint `1214`, el motor `aesoteric-labs/basalt`; el repo tambien lleva los tags `vllm` y `local-inference` (no se detalla integracion vLLM en la model card).
- Latencia y throughput: no disponibles (la model card no publica cifras).

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Cuantizacion / pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Tandem-VQ2 (este) | MoE DeepSeek-V4.1 + abliteration | hasta 1M | VQ2 2-bit en expertos, densos 8-bit/FP8 | MIT | HF (repo ~313,6 GB) |
| DeepSeek-V4.1-Flash-1017 (base) | MoE DeepSeek-V4.1 | no disponible | pesos originales (bf16/fp8) | MIT | HF (`deepseek-ai/DeepSeek-V4.1-Flash`) |
| DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt | MoE DeepSeek-V4.1 + abliteration | 1M | STQ 2,7 bits por peso | MIT | HF y motor `basalt` |
| DeepSeek-V4.1-Flash-1214-aeso (API) | MoE DeepSeek-V4.1 | 1M | no aplica (servicio) | comercial | API Aesoteric (OpenAI/Anthropic compat) |

Los cuatro puntos de comparacion son variantes del mismo linaje DeepSeek-V4.1-Flash; no se dispone de informacion sobre modelos externos equivalentes (mismo tamano o misma tarea) en la informacion disponible.

## Limitaciones y advertencias
- No hay benchmarks publicados: el rendimiento real frente al base no verificable con datos de la model card.
- La abliteracion (`pqhaz`/`OBLITERATUS`) elimina rechazos; el modelo puede generar contenido dañino, ofensivo o incorrecto sin advertencia, con mayor probabilidad de alucinacion en temas delicados.
- No se declara el numero de parametros totales ni activos; se indica el tamaño del repo (313,6 GB) pero no se puede derivar VRAM o latencia solo de ese dato.
- La distribucion de idiomas y la calidad multilingue no estan documentadas ("idiomas: no disponibles").
- Dependencia fuerte del runtime `tandem` (o `basalt` en el `1214`): el formato VQ2 no es estandar de facto; otras herramientas (vLLM, llama.cpp, TGI, Ollama) no estan confirmadas en la documentacion.
- Requisitos muy altos de hardware (GPU profesional 48-96 GiB + 192+ GiB de RAM + SSD NVMe) para su proposito "local"; no adecuado para portatiles o GPUs de consumo.
- Licencia MIT del base y del pack: permitida la reutilizacion comercial, pero la model card recomienda el uso de la API hospedada del `1214` y aclara que el contenido sin censura puede incumplir politicas de proveedor.
- El checkpoint `1017` esta marcado como "mas antiguo" por el autor, que recomienda migrar al `1214` con `basalt`; mantener dos lineas activas (tandem + basalt) introduce riesgo de fragmentacion.
- El autor anuncia una oferta comercial de la API (1 USD de credito inicial, sin tarjeta) y precios por 1M de tokens ($0.32 entrada, $0.008 cacheado, $1.31 salida): no es una feature del modelo, sino publicidad del servicio, y no afecta a la licencia MIT del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1017-Tandem-VQ2
- Base model: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint recomendado `1214` (STQ, Basalt): https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt
- Runtime `tandem` (fork aesoteric): https://github.com/aesoteric-labs/tandem
- Runtime `basalt`: https://github.com/aesoteric-labs/basalt
- Runtime `tandem` original: https://github.com/ewhacc/tandem
- API hospedada Aesoteric: https://aesoteric.ai
- Documentacion API: https://docs.aesoteric.ai
- Consola de claves API: https://app.aesoteric.ai/keys
