# lazzyfair/Qwen4-35B-A3B-COTW-v2.5-MLX-24GB

## Resumen

COTW Qwen4-35B-A3B Surgical v2.5-EQ65 es un paquete de inferencia local para Apple Silicon construido sobre el modelo base Qwen/Qwen4-35B-A3B (Apache-2.0), publicado por el usuario lazzyfair. No es un modelo entrenado desde cero, sino un artefacto de despliegue que combina un backbone MoE multimodal cuantizado en precisión mixta, una tabla N-gram de 20,48B de parámetros en formato PLE (Engram) transmitida desde disco sin ocupar memoria unificada, una torre de visión, una cabeza MTP de decodificación especulativa y un adaptador LoRA de post-entrenamiento, todo empaquetado con un runtime propio de seis ficheros para macOS.

El objetivo declarado es ejecutar un modelo de aproximadamente 56,82B de parámetros (35,04B en el backbone de texto con unos 3B activos por token) de forma completamente offline en un MacBook Pro con 24 GB de memoria unificada, a una velocidad de 40-54 tokens por segundo y con un consumo de Metal RAM de 14,1-14,5 GB. El repo ocupa 24,7 GB en disco e incluye pesos, sidecars de visión y MTP, el adaptador LoRA en BF16 y una exportación PEFT estándar de 26,57 MB para su uso en Linux, CUDA, vLLM o transformers.

La relevancia del paquete es doble: por un lado, demuestra técnicas agresivas de gestión de memoria (cuantización por capas, split hot/cold en los expertos MoE, streaming con F_NOCACHE de la tabla N-gram); por otro, expone un servidor compatible con la API de OpenAI en localhost, lo que permite conectarlo a clientes habituales como Open WebUI, Cline, Cursor o el SDK de Python. La model card advierte que los cargadores estándar (LM Studio, Ollama, mlx_lm.server sin parches) no pueden cargar estos pesos directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone de texto Qwen4-35B-A3B + torre de visión ViT de 27 bloques + cabeza MTP de decodificación especulativa) |
| Parametros totales | 35.037.607.040 en safetensors del backbone; 56,82B contando PLE, visión y MTP |
| Parametros activos | ~3B por token en el backbone de texto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (tag), Q3-g128 en expertos hot, FWHT+Q2-g128 en expertos cold, Q6-g64 en núcleo denso, Q8-g64 en mHC, Q4-g128 en tabla PLE, Q8/BF16 en visión, Q3/Q6 en MTP |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), binario PLE (ple_q4_g128.bin), npz de telemetría, adaptador PEFT en safetensors |

## Arquitectura y entrenamiento

El backbone es un transformer MoE derivado de Qwen/Qwen4-35B-A3B, con 35,04B de parámetros totales y aproximadamente 3B activos por token. Sobre esa base, el autor aplica una cuantización de precisión mixta por capas: 152 planos de control en BF16 (0,13 GB), núcleo denso en Q6-g64, mHC en Q8-g64, expertos hot-64 en Q3-g128 y expertos cold-192 en FWHT+Q2-g128 con imatrix-OptClip y refit de mínimos cuadrados en dos pasos. Esta separación hot/cold de los expertos se denomina B1_Hot64 y es la que impide la carga con cargadores MLX estándar.

Además del backbone, el paquete incorpora una tabla N-gram PLE (Engram) de 20,48B parámetros (160M filas) cuantizada offline con FWHT(128)+OptClip Q4-g128, que se consulta mediante hashing multiplicativo determinista (16 IDs de fila por token) y se transmite desde disco con pread() alineado a 4 KiB y F_NOCACHE, sin mapearse en Metal. La torre de visión tiene 0,45B parámetros en 27 bloques ViT con mRoPE 3D intercalado, y la cabeza MTP de borrador (K=3) tiene 0,86B parámetros con FR-Spec y verificación de Leviathan sin sesgo. El post-entrenamiento se materializa en un LoRA BF16 de 16,71M parámetros (140 módulos) llamado v2.5-EQ65, ejecutado en vivo sin fusionar en Q6, y del que existe una copia PEFT bit-exacta de 26,57 MB. La model card menciona GRPO y nullspace-projection entre las técnicas de post-entrenamiento, aunque no se detallan los volúmenes de datos ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre el backbone Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de visión sidecar, con OCR y descripción de formas según el smoke test incluido.
- Tool calling / function calling a través del servidor compatible con la API de OpenAI, con verificación de UTF-8 en el smoke test.
- Decodificación especulativa con cabeza MTP (K=3) y verificación de Leviathan, que acelera la generación.
- Modo de razonamiento configurable mediante el parámetro reasoning_effort (por ejemplo, "low").
- Telemetría de routing expuesta en GET /cotw/telemetry/last a partir de una sonda linear de cinco señales (TAPS_L20, RouterEntropy, SharedGate).
- Capacidades multilingües limitadas al inglés según el campo language de la model card.
- Ejecución completamente offline en Apple Silicon con un único comando (./run.sh).

## Casos de uso

- Asistente local de escritorio en MacBook Pro de 24 GB: el paquete arranca un servidor OpenAI-compatible en http://127.0.0.1:8080/v1 con un cold boot de unos 5,8 s, lo que permite usar Open WebUI o Cline sin conexión a internet ni coste por token.
- Análisis de documentos con OCR y descripción de imágenes: la torre de visión de 0,45B procesa imágenes en 247,6 ms por codificación, adecuada para extraer texto de capturas o digitalizar formularios en local.
- Automatización de agentes con tool calling: el soporte de function calling y la API estándar permiten integrar el modelo en flujos multi-paso controlados por Cursor, Cline o scripts propios sin exponer datos a terceros.
- Investigación en cuantización y MoE: el repo separa explícitamente el backbone base (shards model-00001 a model-00004) del LoRA, de modo que renombrar cotw_lora_bf16.safetensors permite hacer A/B testing entre Qwen4 base y la versión post-entrenada con el mismo runtime.
- Despliegue en Linux/CUDA con vLLM o transformers: la exportación PEFT de 26,57 MB en ./peft_adapter/ se puede aplicar sobre el Qwen/Qwen4-35B-A3B oficial para reproducir el post-entrenamiento en infraestructura con GPU.
- Prototipado de asistentes con razonamiento ajustable: el parámetro reasoning_effort permite equilibrar latencia y profundidad de razonamiento en tareas como resumen o clasificación.
- Monitorización de routing MoE en producción: el endpoint de telemetría expone señales del router que permiten detectar colapsos de expertos o derivas durante la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de rendimiento operativo: 40-54 tok/s de generación, 14,1-14,5 GB de Metal RAM, 0 MB de UBC, 87,45% de hit rate en la caché de 64,4 MB de la tabla PLE, 247,6 ms de codificación de visión y 5,8 s de cold boot.

## Requisitos de hardware

- VRAM/memoria unificada: 14,1-14,5 GB de Metal RAM para el stack completo; el repo ocupa 24,7 GB en disco.
- Hardware objetivo: Apple Silicon con al menos 24 GB de memoria unificada (MacBook Pro M-series); se ha validado según el autor en un MacBook Pro de 24 GB.
- No cabe en GPUs consumer tipo RTX 4090 (24 GB) con este runtime, porque el formato B1_Hot64 y el streaming PLE dependen de Metal y del runtime propio; para CUDA se ofrece la vía PEFT sobre el modelo base.
- Opciones de despliegue: ./run.sh (runtime propio con servidor OpenAI-compatible), mlx_lm.server no es compatible sin parches, LM Studio y Ollama tampoco cargan estos pesos directamente; en Linux/CUDA, vLLM o transformers con el adaptador PEFT.
- Latencia y throughput: 40-54 tok/s en el hardware objetivo, cold boot de 5,8 s, auto-descarga de pesos Metal a ~0,25 GB tras 20 minutos de inactividad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| COTW Qwen4-35B-A3B v2.5-EQ65 | 35,04B backbone / 56,82B stack | no disponible | Apache-2.0 | Hugging Face (MLX + PEFT) | Runtime propio para Apple Silicon de 24 GB |
| Qwen/Qwen4-35B-A3B (base) | 35,04B (~3B activos) | no disponible | Apache-2.0 | Hugging Face | Modelo original sin cuantización específica para Apple Silicon |
| Versiones MLX comunitarias de Qwen4-35B-A3B | 35,04B | no disponible | Apache-2.0 | Hugging Face | Carga con mlx_lm estándar, sin sidecars de visión/MTP ni runtime PLE |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- El campo language de la model card solo declara inglés; el rendimiento en castellano no está verificado.
- El paquete depende de un runtime propio de seis ficheros; LM Studio, Ollama y mlx_lm.server estándar no pueden cargarlo, lo que limita la portabilidad.
- La tabla PLE se transmite desde disco en cada token; un almacenamiento lento (HDD, red) degradaría seriamente el throughput.
- El adaptador LoRA se ejecuta en vivo en BF16; su desactivación cambia el comportamiento del modelo y debe gestionarse con cuidado en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card menciona un test de abstención epistémica, pero no se aportan métricas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y sus condiciones deben verificarse por separado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se documentan sesgos conocidos ni composición del dataset de post-entrenamiento.
- El endpoint de telemetría expone señales internas del router; en entornos compartidos conviene restringir su acceso.

## Enlaces

- Hugging Face: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-v2.5-MLX-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
