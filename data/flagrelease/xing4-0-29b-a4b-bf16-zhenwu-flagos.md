# FlagRelease/Xing4.0-29B-A4B-BF16-zhenwu-FlagOS

## Resumen

Xing4.0-29B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por China Telecom Artificial Intelligence Technology Co., Ltd., presentado como la nueva generación de la familia Xingchen (construida sobre la serie TeleChat1-3) y orientada a escenarios de agentes de IA. Cuenta con 29.000 millones de parámetros totales y solo 4.000 millones activos por token, con una ventana de contexto nativa de 256K tokens ampliable a 512K.

La versión publicada en este repositorio, `FlagRelease/Xing4.0-29B-A4B-BF16-zhenwu-FlagOS`, es una adaptación multichip realizada por la comunidad open source FlagOS en el día 0 del lanzamiento, verificada sobre nueve plataformas de chips (T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Hygon, Iluvatar CoreX, Tsingmicro y ARM). El repositorio concreto corresponde al despliegue en PPU-ZW810E de T-Head en precisión BF16, con imagen de contenedor FlagOS-Zhenwu y scripts de inferencia listos para usar con vLLM.

Su relevancia radica en dos factores: por un lado, es el primer modelo de decenas de miles de millones de parámetros entrenado íntegramente con potencia de cálculo y frameworks nacionales chinos según la model card; por otro, demuestra que un MoE de 29B con 4B activos puede ofrecer capacidades de planificación multi-paso, invocación de herramientas y cadenas de razonamiento complejas con un coste de inferencia reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura mHC+MLA+MTP (transformer con atención multi-cabeza latente y predicción multi-token) |
| Parámetros totales | 29B |
| Parámetros activos | 4B |
| Longitud de contexto | 256K nativa, ampliable a 512K |
| Tipos de cuantización | BF16 (versión publicada); W4A8 disponible para plataforma ARM |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, requiere `trust_remote_code`) |
| Tamaño del repositorio | 124,9 GB |
| Descargas / likes | 34 descargas, 2 likes |
| Fecha de creación | 17 de septiembre de 2026 |
| Última actualización | 24 de diciembre de 2026 |

## Arquitectura y entrenamiento

Xing4.0-29B-A4B emplea una arquitectura MoE (mezcla de expertos) que combina tres componentes técnicos: mHC (atención multi-cabeza con mecanismo de compresión), MLA (Multi-head Latent Attention, técnica popularizada por DeepSeek que comprime las claves y valores en un espacio latente para reducir la memoria de la caché KV) y MTP (Multi-Token Prediction, que permite predecir varios tokens por paso de decodificación para acelerar la generación). Con 29B parámetros totales y 4B activos, el modelo mantiene la calidad de un modelo denso de mayor tamaño con un coste de cómputo por token propio de un modelo de 4B.

Según la model card, el modelo fue entrenado íntegramente con potencia de cálculo y frameworks de origen chino, y está específicamente optimizado para tareas de ingeniería complejas y escenarios de agentes. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. El modelo incorpora un parser de razonamiento específico (`xing4_0`) en el servidor vLLM, lo que indica soporte nativo de modo de razonamiento con etiquetas think.

La adaptación FlagOS añade una capa de portabilidad: el mismo modelo se ha verificado sobre nueve plataformas de chips, con siete de ellas en BF16 y una versión cuantizada W4A8 para ARM, mediante la pila unificada FlagOS (FlagTree, FlagGems y plugins específicos de vLLM).

## Capacidades

- Generación de texto en chino e inglés con razonamiento avanzado y modo de razonamiento explícito (parser `xing4_0` en vLLM).
- Razonamiento matemático de alto nivel: 97,4 en Math_500 según los benchmarks publicados.
- Conocimiento general y razonamiento científico: 85,72–86,26 en MMLU y 61,62 en GPQA_Diamond.
- Soporte para escenarios de agentes: planificación multi-paso, invocación de herramientas (tool calling / function calling) y ejecución de cadenas de razonamiento complejas, según la model card.
- Manejo de tareas de largo horizonte gracias a la ventana de contexto de 256K tokens (ampliable a 512K), adecuada para repositorios de código extensos, documentos largos y conversaciones multi-turno prolongadas.
- Capacidades multilingües limitadas a chino e inglés.
- Despliegue con vLLM y soporte de tensor parallelism (configuración de referencia con `--tensor-parallel-size 4`).
- Integración con interfaces compatibles con OpenAI API (`/v1/chat/completions`) y con clientes como AnythingLLM.

## Casos de uso

- Atención al cliente automatizada en chino e inglés: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (256K tokens) sin perder el hilo, lo que permite mantener historiales extensos de cliente, documentación de producto y políticas internas en la misma ventana de contexto.
- Agentes de automatización de tareas de ingeniería: con soporte de tool calling y planificación multi-paso, puede orquestar llamadas a APIs, ejecutar consultas a bases de datos y encadenar acciones sobre sistemas internos en flujos de trabajo de larga duración.
- Generación y revisión de código en producción: su contexto de 256K permite analizar repositorios completos o múltiples ficheros simultáneamente, y su integración con vLLM facilita el despliegue en pipelines de CI/CD para revisión automática de pull requests.
- Asistentes de razonamiento matemático y científico: los resultados en Math_500 (97,4) y GPQA_Diamond (61,62) lo hacen adecuado para tutorización técnica, resolución de problemas de ingeniería y apoyo a investigadores que necesitan explicaciones paso a paso.
- Procesamiento de documentos extensos: análisis de contratos, informes técnicos o expedientes legales de cientos de páginas en una sola pasada, con extracción estructurada y resumen mediante instrucciones.
- Despliegue en infraestructura china heterogénea: gracias a la adaptación FlagOS a nueve plataformas de chips (T-Head, Huawei Ascend, Hygon, Moore Threads, etc.), es una opción para organizaciones que necesitan inferencia soberana sobre hardware nacional sin depender de GPU NVIDIA.
- Chatbot de dominio con RAG: la combinación de contexto largo y modo de razonamiento permite construir asistentes sobre bases de conocimiento corporativas con recuperación aumentada, manteniendo coherencia en cadenas de consulta complejas.
- Evaluación comparativa de stacks de software: la existencia de variantes para múltiples chips y la validación de consistencia frente al stack nativo de NVIDIA lo convierten en una referencia útil para equipos que evalúan portabilidad de modelos entre aceleradores.

## Benchmarks y rendimiento

| Métrica | Xing4.0-29B-A4B-Nvidia-Origin | Xing4.0-29B-A4B-Zhenwu-FlagOS |
|---|---:|---:|
| Math_500 | 97,4 | 97,4 |
| MMLU | 85,72 | 86,26 |
| GPQA_Diamond | no disponible | 61,62 |

La línea base NVIDIA procede de FlagEval (https://flageval.baai.ac.cn/#/eval/detail?id=3890). Los resultados muestran una consistencia prácticamente total entre el stack nativo de NVIDIA y el stack FlagOS-Zhenwu sobre hardware PPU-ZW810E de T-Head: Math_500 idéntico y MMLU ligeramente superior en la versión FlagOS. No se han publicado en la información disponible resultados de benchmarks de código (HumanEval, SWE-bench), razonamiento multilingüe u otras evaluaciones de agentes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 124,9 GB, por lo que la inferencia en BF16 requiere del orden de 60–70 GB de memoria de modelo más la caché KV para el contexto de 256K tokens; la configuración de referencia usa 4 aceleradores PPU-ZW810E con `--gpu-memory-utilization 0.8` y `--tensor-parallel-size 4`.
- GPU recomendadas: la configuración oficial documentada emplea 4× PPU-ZW810E (T-Head) en BF16. La model card indica adaptación a NVIDIA, Huawei Ascend, Moore Threads, MetaX, Hygon, Iluvatar CoreX, Tsingmicro y ARM, aunque no detalla los modelos concretos de cada plataforma.
- GPU de consumo: no cabe en una GPU de consumo individual en BF16 dado el tamaño de pesos; sería necesario cuantizar (no se publican variantes GGUF en este repositorio) o usar múltiples GPU.
- Opciones de despliegue: vLLM 0.32.0 con plugin FlagOS (`VLLM_PLUGINS=fl`, `USE_FLAGGEMS=1`), imagen de contenedor `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:xing4.0-29b-a4b-zhenwu-20261217`, descarga de pesos vía ModelScope. Requiere `--trust-remote-code` por el código personalizado.
- Latencia y throughput: no disponibles en la información proporcionada. La configuración de referencia limita a `--max-num-seqs 32` y `--max-num-batched-tokens 2048` con `--max-model-len 262144`.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xing4.0-29B-A4B | 29B / 4B (MoE) | 256K (ampliable a 512K) | Apache 2.0 | Hugging Face, ModelScope, 9 plataformas de chips |
| Alternativas MoE de ~30B | no disponible en la información proporcionada | no disponible | no disponible | no disponible |
| Alternativas densas de ~30B | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificados de modelos comparables de la misma categoría (MoE de ~30B con ~4B activos), por lo que no se ofrece una comparativa cuantitativa. Los únicos puntos de referencia objetivos son los benchmarks internos frente al stack nativo NVIDIA del propio modelo.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés: no hay evidencia de soporte de calidad para español u otras lenguas, lo que restringe su uso en mercados hispanohablantes sin evaluación previa.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido plausible pero incorrecto; los benchmarks de conocimiento (MMLU 86,26, GPQA_Diamond 61,62) indican un margen de error significativo en preguntas científicas de nivel experto.
- Sesgos conocidos: no se documentan en la información disponible; el entrenamiento con datos predominantemente chinos puede introducir sesgos culturales y de dominio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo requiere `trust_remote_code` por su código personalizado, lo que implica ejecutar código del repositorio y debe auditarse antes de producción.
- Restricciones de despliegue: la configuración oficial documentada está ligada a hardware PPU-ZW810E de T-Head y a la pila FlagOS; el despliegue en otras plataformas requiere las variantes específicas publicadas y no se detallan sus requisitos.
- Contexto efectivo: aunque la ventana nativa es de 256K tokens, no se publican evaluaciones de rendimiento en contextos largos (long-context benchmarks), por lo que la degradación con contextos muy extensos es desconocida.
- Madurez del ecosistema: el repositorio tiene 34 descargas y 2 likes en el momento de la consulta, lo que indica una adopción todavía muy incipiente y poca validación comunitaria.
- Ausencia de datos de entrenamiento: no se especifican tokens de entrenamiento, composición del dataset ni técnicas de alineación, lo que dificulta evaluar riesgos de contaminación de benchmarks o de sesgos de datos.
- Versión BF16: la variante publicada en este repositorio es BF16; no se ofrecen pesos cuantizados en GGUF u otros formatos ligeros para este repositorio concreto, lo que limita su uso en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.0-29B-A4B-BF16-zhenwu-FlagOS
- FlagEval (resultados de referencia NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3890
- AnythingLLM (cliente compatible): https://anythingllm.com/
