# local-inference-lab/NemoChonk-Flash-422B-A24B-Preview

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo multimodal de texto e imagen de tipo mixture-of-experts (MoE) híbrido, desarrollado conjuntamente por Mistral y NVIDIA en el marco de la Nemotron Coalition y publicado bajo la Mistral 5 Ecosystem Open Weight License. El checkpoint combina 422,1B de parámetros totales con 24,1B de parámetros activos por token, repartidos en 56 bloques que mezclan capas de atención lineal Gated Delta Product (GDP), capas de atención dispersa MQA y capas densas, con 512 expertos enrutados almacenados en MXFP4 y un experto compartido en BF16.

El modelo destaca por su ventana de contexto de 1.048.576 tokens, su codificador de visión Pixtral, su vocabulario de 262.144 entradas y el soporte de tool calling y razonamiento de Mistral. Este repositorio concreto no distribuye pesos en un formato estándar, sino paquetes firmados del runtime Flare, un motor de inferencia nativo en Rust de NVIDIA que ejecuta los pesos preparados directamente en GPU con kernels precompilados y grafos de ejecución capturados, sin Python ni compilación en tiempo de ejecución.

La relevancia práctica es doble: por un lado, muestra el estado del arte en modelos MoE dispersos de gran escala con contexto de un millón de tokens; por otro, introduce una vía de despliegue alternativa a Transformers, vLLM, SGLang o llama.cpp, orientada a sistemas DGX y GPU Blackwell con tensor parallelism gestionado por Orbit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal GDP, atención dispersa MQA y capas densas; 56 bloques (16 GDP independientes, 4 FFN densos, 24 GDP + MoE latente, 12 Sparse MQA + MoE latente); ancho oculto 5.632; conexiones residuales de 3 flujos; capa MTP draft |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (bloques de 32 elementos, escalas UE8M0) para los 512 expertos enrutados; BF16 sin pérdida para proyecciones densas, de atención, GDP, experto compartido y salida; FP8 en el indexador DSA |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`other`) |
| Formato de pesos | Paquetes firmados de Flare (`model.safetensors` como primario de metadatos, ficheros companion direccionados por contenido y `publisher.json`); no compatible con Transformers, vLLM, SGLang ni llama.cpp |

Otros datos técnicos relevantes: 512 expertos enrutados MXFP4 con `top-10`, dimensión latente 1.536 y hidden por experto 7.168, más un experto compartido BF16 de 7.168; 12 capas Sparse MQA con 32 cabezas de consulta, 1 cabeza KV, `head_dim = 256` y `topk = 2.048` seleccionados por un indexador DSA FP8 de 8 cabezas y 128 dimensiones; 40 capas de atención lineal GDP; vocabulario de 262.144 entradas.

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido MoE diseñado para reducir el coste de la atención en contextos muy largos. De los 56 bloques, 40 emplean Gated Delta Product, un mecanismo de atención lineal que evita el crecimiento cuadrático del coste con la longitud de secuencia, mientras que 12 bloques usan Sparse MQA con selección dispersa de 2.048 claves mediante un indexador DSA en FP8. La capa MTP (multi-token prediction) actúa como borrador para decodificación especulativa adaptativa, con anchuras 1, 2, 4 y 6 y `token_capacity = 128`. Los 512 expertos enrutados se almacenan en MXFP4 con escalas UE8M0 por bloque de 32 elementos, mientras que todas las proyecciones densas, de atención, GDP, del experto compartido y de salida permanecen en BF16 sin pérdida.

El modelo fue preentrenado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otras técnicas de alineación. El codificador de visión es Pixtral, lo que habilita la entrada de imágenes junto con texto en la pipeline `image-text-to-text`.

## Capacidades

- Generación de texto y razonamiento, con soporte explícito de modo de razonamiento de Mistral.
- Comprensión de imágenes mediante el codificador de visión Pixtral (entrada image-text-to-text).
- Tool calling y function calling compatibles con el formato de Mistral.
- Razonamiento multi-paso y uso en agentes, apoyado en la ventana de 1.048.576 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa nativa mediante la capa MTP draft con anchuras adaptativas.
- Servicio mediante API compatible con OpenAI bajo el nombre `NemoChonk-Flash-422B-A24B-Preview`.
- Verificación de firma del publicador antes de cargar el paquete, como característica del runtime Flare.

## Casos de uso

- Análisis de documentos extensos y código de gran tamaño: la ventana de 1.048.576 tokens permite procesar repositorios completos, expedientes o libros técnicos en una sola petición sin troceado, con la atención lineal GDP y la atención dispersa MQA manteniendo el coste controlado.
- Agentes autónomos con memoria larga: el modelo combina tool calling, razonamiento multi-paso y contexto de un millón de tokens, lo que permite mantener el historial completo de una sesión de agente sin resumen ni compactación agresiva.
- Atención al cliente multimodal: al aceptar imágenes y texto, puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas, facturas o fotografías de producto, manteniendo el contexto de toda la interacción.
- Generación y revisión de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD como revisor de cambios o generador de parches, invocando herramientas externas para ejecutar tests o consultar documentación.
- Procesamiento de documentación técnica con imágenes: informes con gráficos, planos o diagramas pueden analizarse conjuntamente con el texto asociado gracias al codificador Pixtral y al contexto largo.
- Asistentes de investigación sobre corpus propios: la combinación de contexto de 1M tokens y razonamiento permite responder preguntas sobre bases documentales completas sin recuperación previa, o usarlo como etapa de reranking y síntesis sobre resultados de búsqueda.
- Despliegue en infraestructura DGX o GPU Blackwell: en entornos con GB300 o 4× RTX PRO 6000 Blackwell, el paquete Flare ofrece serving de baja latencia con throughput medido de hasta 1.730 tok/s con concurrencia 16 en GB300.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de serving del paquete `gb300`:

| Metrica (GB300, TP=1) | Valor |
|---|---|
| Prefill | 28,4K–28,9K tok/s (21,5K–86K) |
| Decodificacion C=1 | 103,5 steps/s |
| Decodificacion Tetris | 350,6 tok/s (490,0 en 1s-pk) |
| Decodificacion Math | 408,7 tok/s |
| Decodificacion C=16 | 1.729,5 tok/s |
| Tokens KV en HBM | 1.088.256 (sin spill a host) |
| Memoria GPU ocupada | 229,73 GiB de 231,81 GiB; 5,91 GiB mapeados en host |

## Requisitos de hardware

- VRAM estimada: el paquete `gb300` ocupa 231,81 GiB y deja 19,42 GiB libres para KV en HBM; el paquete `gb202` ocupa 263,73 GiB repartidos en 4 GPU.
- GPU recomendadas: NVIDIA GB300 de 256 GB (SM103) en configuración de una sola GPU con `TP=1`, o 4× RTX PRO 6000 Blackwell de 96 GB (SM120) en un solo host con `TP=4`.
- No cabe en GPU de consumo: los requisitos de memoria (más de 230 GiB) excluyen cualquier RTX 4090 o similar.
- Opciones de despliegue: exclusivamente el runtime Flare (`flare-inference` v0.7.6 o superior, instalable desde el repositorio APT firmado de Local Inference Lab), con soporte de tensor parallelism mediante Orbit y API compatible con OpenAI. Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput: en GB300, 103,5 steps/s con concurrencia 1 y hasta 1.729,5 tok/s con concurrencia 16; prefill de 28,4K–28,9K tok/s según longitud.
- Requisitos de plataforma: `gb300` requiere Linux ARM64 con Grace NVLink-C2C; `gb202` requiere Linux x86-64.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio modelo se presenta como Mistral 5 Flash Preview, dentro de la familia Mistral 5, pero no se han facilitado cifras de otros miembros de la familia ni de alternativas MoE de tamaño similar para contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Formato propietario: los pesos solo son utilizables con el runtime Flare; no hay conversión publicada a GGUF, safetensors estándar ni compatibilidad con ecosistemas habituales de inferencia.
- Hardware muy restringido: requiere GB300 o 4× RTX PRO 6000 Blackwell; no es desplegable en infraestructura convencional ni en GPU de consumo.
- Licencia: Mistral 5 Ecosystem Open Weight License, con condiciones específicas que deben revisarse en `LICENSE.md` antes de cualquier uso comercial; no es una licencia open source estándar.
- Idiomas soportados no documentados: no se especifica la cobertura multilingüe, lo que impide garantizar calidad fuera del inglés sin evaluación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación; en contextos de un millón de tokens el riesgo de degradación por posición (lost in the middle) no está cuantificado.
- Sesgos: no hay información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Integridad del paquete: el primario `model.safetensors`, todos los ficheros companion y `publisher.json` deben mantenerse juntos con sus nombres originales; no se deben mezclar ficheros entre revisiones.
- Estado de vista previa: el nombre del modelo indica Preview, por lo que la API, el formato del paquete y el rendimiento pueden cambiar en revisiones posteriores.
- Almacenamiento: el repositorio ocupa 532,1 GB, lo que exige planificación de espacio en disco además de la memoria GPU.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/NemoChonk-Flash-422B-A24B-Preview
- Guía de plataforma GB300: https://huggingface.co/local-inference-lab/NemoChonk-Flash-422B-A24B-Preview/blob/gb300/README.md
- Revisión GB202 (árbol de ficheros): https://huggingface.co/local-inference-lab/NemoChonk-Flash-422B-A24B-Preview/tree/gb202
- Repositorio de Flare: https://github.com/NVIDIA/flare-local-inference
- Repositorio APT de Local Inference Lab: https://ppa.local-inference-lab.ai
