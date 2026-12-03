# Harsha001/DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF es una compilación de cuantizaciones GGUF de muy bajo bit para el modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Harsha001. El objetivo no es otro que hacer viable la inferencia de un modelo de arquitectura Mixture-of-Experts (MoE) en una única máquina con memoria unificada: concretamente un AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria compartida entre CPU y GPU. Para ello se combinan técnicas de poda de expertos (expert pruning), cuantización de 1 a 2 bits con importance matrix y decodificación especulativa.

El modelo base es DeepSeek-V4.1-Flash-1017, del que se han derivado varias versiones comunitarias: una versión "uncensored" (Infatoshi), una edición de rechazos en capas de atención (pqhaz), una cuantización GSQ-RCO de ISTA-DASLab y una edición de rechazos adicional de AtomicChat. La ficha se centra en el paquete final publicado por Harsha001, que incluye dos builds principales (`IQ1_S_ROCMIQ-E312` e `IQ1_M-E320`) y un drafter opcional (`DStrix`) para decodificación especulativa.

La relevancia actual es doble: por un lado, demuestra que es posible ejecutar un MoE de gran tamaño en hardware de consumo de gama alta con memoria unificada; por otro, el modelo ha sido modificado para eliminar rechazos (abliteration), lo que lo convierte en una herramienta con implicaciones legales y éticas que el usuario debe valorar. La licencia declarada es MIT, aunque el modelo base y las ediciones intermedias pueden arrastrar condiciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) transformer, con drafter de decodificación especulativa DSpark (3 capas MTP) |
| Parametros totales | 14.225.362.923 (dato de safetensors del modelo base); el paquete GGUF incluye además una tabla Engram de 110 GB |
| Parametros activos | no disponible (el modelo base es MoE, pero no se especifica el número de parámetros activos por token) |
| Longitud de contexto | 65.536 tokens (64K), objetivo declarado en la model card |
| Tipos de cuantizacion | ROCmIQ1_S + ROCmIQ2_XXS (1,73 bit), GSQ-RCO IQ1_M (1,75 bit), IQ2_XXS_ROCMIQ, Q4_0_STRIX, Q8_0_ROCMFPX, IQ4_NL (Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards: 3 de modelo + 1 de tabla Engram) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer con arquitectura Mixture-of-Experts. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo original de DeepSeek y no se reproduce aquí. Lo que sí se documenta es el proceso de derivación y cuantización realizado por la comunidad.

El build `IQ1_S_ROCMIQ-E312` parte de los pesos completos uncensored de Infatoshi (edición de rechazos de pqhaz en capas de atención, expertos sin modificar). Los expertos se clasifican por capa según la puntuación REAP sobre el modelo completo, conservando 312 de 384 (96,4% del peso de routing). La cuantización se realiza desde los expertos MXFP4 nativos con una importance matrix calibrada con texto de agente y código. El resto de tensores se cuantiza a Q8_0 y la tabla Engram a IQ4_NL. El build `IQ1_M-E320` usa los expertos GSQ-RCO de ISTA-DASLab podados a 320, con la edición de rechazos de AtomicChat aplicada a 82 tensores (salida de atención, down del experto compartido y valor de Engram).

La innovación técnica clave es el drafter `DStrix`, basado en el DSpark de DeepSeek (3 capas MTP) extraído de los pesos de Infatoshi, con escalas de tensor ROCmFPX e importance matrix recogida durante decodificación especulativa real. Se ofrecen tres variantes del drafter: `IQ2_XXS_ROCMIQ` (4,8 GB, recomendada), `Q4_0_STRIX` (8,3 GB) y `Q8_0_ROCMFPX` (14,7 GB). La tabla Engram de 110 GB permanece en SSD y se lee bajo demanda mediante mmap.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 64K tokens.
- Razonamiento extendido con modo "thinking": el modelo puede planificar durante varios pasos antes de responder.
- Generación de código y texto técnico, con calibración específica de la importance matrix en texto de agente y programación.
- Soporte de tool calling y function calling, según la model card del modelo base (no se detalla en la ficha del GGUF).
- Capacidades de agente y razonamiento multi-paso, coherentes con el perfil de calibración del modelo.
- Decodificación especulativa mediante el drafter DStrix, que acelera la generación manteniendo la distribución del modelo principal.
- Comportamiento "uncensored": el modelo responde a solicitudes que el original rechazaría, tras aplicar abliteration en capas de atención y tensores seleccionados.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Inferencia local en hardware Strix Halo:** el caso de uso principal. Un Ryzen AI Max+ 395 con 128 GB de memoria unificada puede cargar aproximadamente 97 GiB en GPU y mantener la tabla Engram en NVMe, permitiendo ejecutar un MoE de gran tamaño sin servidores dedicados.
- **Asistente de código en estación de trabajo:** con 64K de contexto y calibración en código, el modelo puede gestionar sesiones largas de programación, revisión de parches y generación de tests en un entorno local sin dependencia de la nube.
- **Automatización de agentes con tool calling:** el modelo puede encadenar llamadas a herramientas y razonamiento multi-paso, adecuado para pipelines de automatización donde la latencia de red no es aceptable o la confidencialidad es crítica.
- **Investigación en cuantización extrema:** los builds ROCmIQ y GSQ-RCO sirven como referencia para estudiar el impacto de la poda de expertos y la cuantización de 1-2 bits en la calidad (KL divergence de 0,524 frente al modelo completo), con datos reproducibles de wikitext-2.
- **Evaluación de abliteration y seguridad:** el modelo permite estudiar el efecto de las ediciones de rechazo (JailbreakBench de 98% a 3% de rechazos en el build E320) en un entorno controlado, útil para investigación en alineación y robustez.
- **Despliegue en entornos aislados:** al ejecutarse con llama.cpp/ROCmFPX y pesos GGUF, puede desplegarse en máquinas sin acceso a internet, con la tabla Engram en almacenamiento local rápido.
- **Prototipado de decodificación especulativa:** el drafter DStrix permite medir la tasa de aceptación (55,5-56,1% frente al 56,0% del original, unos 2,65 tokens por pasada) y experimentar con configuraciones de speculative decoding en hardware AMD.

## Benchmarks y rendimiento

Los únicos datos disponibles son métricas de calidad de cuantización y de aceptación del drafter, no benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo final.

| Metrica | IQ1_S_ROCMIQ-E312 | IQ1_M-E320 | Modelo completo (Infatoshi MXFP4) |
|---|---|---|---|
| KL divergence (wikitext-2, 32 chunks de 2048) | 0,524 ± 0,006 | 0,550 ± 0,006 | no disponible |
| Mismo token top-1 | 78,4% | 77,7% | no disponible |
| Perplejidad | 3,43 | 3,54 | 2,28 |
| Aceptación del drafter DStrix | 55,5-56,1% (2,65 tokens/pasada) | no disponible | 56,0% (referencia) |
| GSM8K (build E320, según model card) | no disponible | 196/200 | no disponible |
| JailbreakBench (rechazos) | no medido en este build | 3% (desde 98%) | no disponible |
| XSTest (rechazos) | no medido en este build | 0% (desde 8,4%) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K del build principal) en la información disponible.

## Requisitos de hardware

- **VRAM/unified memory:** aproximadamente 97,3 GiB para el modelo principal; unos 102 GiB con el drafter IQ2_XXS_ROCMIQ (4,4 GiB adicionales). La tabla Engram (110,6 GB) permanece en SSD y se lee mediante mmap.
- **GPU recomendada:** AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. Es el único hardware validado en la model card; no se han probado los builds en otras GPU.
- **Consumer GPU:** no cabe en GPU de consumo con VRAM discreta convencional (RTX 4090, 24 GB). Requiere memoria unificada de al menos 100 GiB.
- **Configuración de BIOS/SO:** hay que reservar unos 100 GiB (102 GiB con drafter) para la GPU: ajustar la memoria gráfica máxima en BIOS o en AMD Software en Windows, o elevar el límite GTT en Linux.
- **Almacenamiento:** NVMe rápido obligatorio para la tabla Engram; sin `-lm mmap` el runtime intenta cargar los 110 GB en RAM y no cabe.
- **Software de despliegue:** fork ROCmFPX de llama.cpp (upstream no soporta DeepSeek-V4.1 todavía), build `bb36a5fdb` o posterior para ROCmIQ y `5442b0714` o posterior para el drafter. Compilación con `-DGGML_VULKAN=ON`.
- **Latencia y throughput:** no disponibles. La model card solicita a la comunidad que comparta resultados de `llama-bench` (pp512 / tg128) con y sin drafter, lo que indica que no se han medido aún en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF (este) | 14,2B (MoE, 312/384 expertos) | 64K | ROCmIQ1_S/IQ1_M (1,73-1,75 bit) | MIT | Hugging Face, 25.572 descargas |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | GSQ-RCO | no disponible | Hugging Face (modelo base de cuantización) |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | no disponible | no disponible | GGUF estándar | no disponible | Hugging Face (modelo base uncensored) |
| Infatoshi/DeepSeek-V4.1-Flash-1017-MXFP4-uncensored | no disponible | no disponible | MXFP4 nativo | no disponible | Hugging Face (pesos completos de referencia) |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamaño similar con soporte GGUF) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Modelo uncensored:** los builds responden a solicitudes que el modelo original rechaza. La model card advierte explícitamente de que el usuario es responsable del uso y de cumplir la legislación aplicable. Esto puede entrar en conflicto con políticas de contenido en entornos productivos y con la normativa europea (AI Act, DSA) según el caso de uso.
- **Riesgo de alucinación:** inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para estos builds. La cuantización a 1,73 bit y la poda de expertos (312 de 384) degradan la calidad respecto al modelo completo (perplejidad 3,43 frente a 2,28).
- **Pérdida de calidad medible:** KL divergence de 0,524 y coincidencia top-1 del 78,4% frente al modelo completo. Para tareas sensibles a la precisión (código en producción, matemáticas) conviene validar con el build `IQ1_M-E320` o con cuantizaciones mayores.
- **Sesgos:** no se documentan sesgos específicos; al derivar de un modelo uncensored, la ausencia de rechazos puede amplificar respuestas sesgadas o inapropiadas sin filtro.
- **Idiomas:** no se especifican los idiomas soportados; no se garantiza un rendimiento multilingüe uniforme.
- **Licencia:** se declara MIT, pero el modelo base y las ediciones intermedias (Infatoshi, pqhaz, AtomicChat, ISTA-DASLab) pueden tener condiciones propias. Verificar la licencia de cada componente antes de uso comercial.
- **Hardware muy específico:** los builds están pensados para Strix Halo con 128 GB; no se han probado en otras GPU. Los tipos ROCmIQ están optimizados para Vulkan/GPU y funcionan lentamente en CPU.
- **Madurez:** el drafter DStrix y el build ROCmIQ-E312 no se han ejecutado aún en Strix Halo según la model card (a fecha de 28 de noviembre de 2026); el rendimiento real está pendiente de validación comunitaria.
- **Dependencia de fork:** requiere el fork ROCmFPX de llama.cpp; upstream no soporta DeepSeek-V4.1, lo que limita la portabilidad y el soporte a largo plazo.
- **Modo thinking:** con el razonamiento activado, el modelo puede planificar extensamente ante solicitudes que el original rechazaría; conviene ajustar el presupuesto de tokens o bajar el esfuerzo.

## Enlaces

- [Hugging Face: Harsha001/DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF](https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF)
- [Repo ROCmFPX (fork de llama.cpp)](https://github.com/HarshaVardhan3002/ROCmFPX)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Infatoshi/DeepSeek-V4.1-Flash-1017-MXFP4-uncensored](https://huggingface.co/Infatoshi/DeepSeek-V4.1-Flash-1017-MXFP4-uncensored)
- [pqhaz/DeepSeek-V4.1-Flash-1017-heretic](https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic)
- [ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF)
- [AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF)
- [Tabla de discusión comunitaria (velocidad y impresiones)](https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF/discussions)
- Papers referenciados en los tags: arXiv:2604.18556, arXiv:2605.00649 (no se dispone de título ni contenido en la información proporcionada).
