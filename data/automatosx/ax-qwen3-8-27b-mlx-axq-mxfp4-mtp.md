# AutomatosX/AX-Qwen3.8-27B-MLX-AXQ-MXFP4-MTP

## Resumen

AX-Qwen3.8-27B-MLX-AXQ-MXFP4-MTP es un checkpoint cuantizado de precisión mixta en formato MLX, desarrollado por AutomatosX, que parte del modelo denso Qwen/Qwen3.8-27B (arquitectura Qwen3_5ForConditionalGeneration). El paquete aplica el cuantizador propietario AXQuant 3.0.1 para comprimir la ruta de lenguaje a un presupuesto de bloque MXFP4, manteniendo la torre de visión y la cabeza de predicción multi-token (MTP) en BF16. El resultado ocupa 17,33 GB en safetensors (frente a los 33 GB del repo completo) con un BPW medido de 4,82 en el modelo principal y 4,99 incluyendo MTP.

El modelo resuelve el problema de ejecutar un LLM de 27,36 mil millones de parámetros con capacidades de visión y decodificación especulativa en hardware Apple Silicon con memoria unificada, un escenario donde los pesos BF16 completos (~54 GB) resultan prohibitivos en equipos de gama alta de consumo. La ventana de contexto configurada alcanza los 262.144 tokens, aunque el límite práctico depende de la memoria unificada disponible.

Es relevante ahora porque combina tres piezas poco habituales en un único artefacto MLX: cuantización mixta por roles (no uniforme), sidecar MTP para aceleración especulativa y torre de visión preservada. No obstante, el propio autor lo etiqueta explícitamente como evidencia de desarrollo y no como release certificado: no publica mediciones de calidad, contexto largo ni velocidad de kernels, por lo que debe tratarse como artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3_5ForConditionalGeneration), ruta de texto optimizada |
| Parametros totales | 27.356.723.952 (27,36B lógicos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens configurados; límite práctico según memoria unificada |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 (precisión mixta AXQuant 3.0.1) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (sin PyTorch ni GGUF) |

Datos adicionales de cuantización: BPW medido del modelo principal 4,8209; BPW total con MTP 4,9918; bloques de 32 pesos con una escala E8M0 compartida; tamaño de pesos safetensors 17,33 GB; descarga completa aproximada 17,37 GB. Reparto por precisión: MXFP4 24,35B parámetros (87,65%), MXFP8 2,54B (9,15%), BF16 888,07M (3,20%). Sidecar MTP: 15 tensores, 424,70M parámetros, 0,85 GB en BF16.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8 con arquitectura Qwen3_5ForConditionalGeneration, que incluye una torre de visión (modelo condicional multimodal texto-imagen) y una cabeza MTP de predicción multi-token. AutomatosX no reentrena el modelo: parte del checkpoint BF16 original (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) y aplica cuantización post-entrenamiento con AXQuant 3.0.1 bajo una política de roles que asigna precisión según la sensibilidad de cada tensor.

La innovación técnica reside en la política de precisión mixta: los tensores protegidos (vision, MTP, normas) permanecen en BF16, mientras que el grueso de los pesos de lenguaje cae a MXFP4 (87,65% de los parámetros). El sidecar MTP permite decodificación especulativa con un contrato de ejecución `qwen3-next-mtp`, y el paquete declara un objetivo DFlash2 (`z-lab/Qwen3.8-27B-DFlash2`) seleccionable por AX Engine. El artefacto registra MLX 0.32.4, MLX-LM 0.32.2 y AX Engine 8.1.0. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general en la ruta de lenguaje cuantizada.
- Razonamiento y matemáticas: heredados del modelo base Qwen3.8-27B (sin métricas publicadas en este paquete).
- Generación de código: capacidad del modelo base, ejecutable vía MLX-LM o AX Engine.
- Visión: torre de visión preservada en BF16; requiere runtime que cargue el sidecar `vision.safetensors` (MLX-LM estándar puede ignorarlo).
- Predicción multi-token (MTP): decodificación especulativa mediante sidecar `mtp.safetensors`, soportada por AX Engine, oMLX (importación de sidecar y modo Lightning MTP) y MTPLX.
- Contexto largo: hasta 262.144 tokens configurados, sujeto a memoria unificada.
- Tool calling y agentes: no confirmado explícitamente en la información disponible; depende de las capacidades del modelo base.
- Multilingüismo: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: un Mac Studio o MacBook Pro de gama alta puede cargar los 17,33 GB de pesos y ejecutar el modelo sin GPU dedicada, algo inviable con los ~54 GB en BF16 del modelo base.
- Prototipado de asistentes conversacionales: MLX-LM permite lanzar `mlx_lm.generate` con el checkpoint directamente para iterar sobre prompts y temperaturas sin infraestructura adicional.
- Aceleración especulativa en producción local: con AX Engine u oMLX en modo Lightning MTP, el sidecar MTP puede reducir la latencia de decodificación en flujos de generación larga, siempre que se validen las ganancias con benchmarks propios.
- Tareas multimodal texto-imagen: la torre de visión en BF16 permite clasificación, descripción o extracción de información de imágenes, usando un runtime consciente de sidecars (AX Engine) en lugar de MLX-LM estándar.
- Procesamiento de documentos extensos: la ventana de 262.144 tokens posibilita resumir o consultar contratos, informes o bases de código largas, con la salvedad de que el consumo de KV cache crece con el contexto y puede exceder la memoria del equipo.
- Evaluación comparativa de esquemas de cuantización: investigadores pueden contrastar este pack MXFP4 con el hermano MXFP8 y el pack CUDA NVFP4 W4A16 del mismo origen BF16 para estudiar el impacto de la precisión mixta en calidad y velocidad.
- Desarrollo de pipelines de agentes con tool calling: si el modelo base lo soporta, el checkpoint puede integrarse en orquestadores locales, aunque la información disponible no confirma esta capacidad de forma explícita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernels ni velocidad MTP, y advierte que la etiqueta AXQ no debe interpretarse como una afirmación de benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 17,37 GB solo para pesos; con overhead de runtime, KV cache y contexto largo, se recomiendan 32 GB o más de memoria unificada para uso cómodo.
- Hardware objetivo: Apple Silicon (MLX). El repo no contiene pesos PyTorch ni GGUF, por lo que no es directamente ejecutable en GPU NVIDIA sin el pack hermano CUDA NVFP4 W4A16.
- GPU de consumo: no aplica en el sentido tradicional; encaja en Mac con chip M-series y memoria unificada suficiente (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max con 32 GB o más).
- Opciones de despliegue: MLX-LM (texto/backbone estándar), AX Engine 8.1.0 (`ax-engine serve`), oMLX 0.6.3rc2 o superior con importación de sidecar MTP, MTPLX (`mtplx quickstart`).
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad ni de aceleración MTP con checkpoint idéntico.
- Disco: prever al menos 17,37 GB libres para la descarga completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3.8-27B-MLX-AXQ-MXFP4-MTP | 27,36B | 262.144 | MLX Safetensors (MXFP4/8/BF16) | Apache 2.0 | BPW 4,99; MTP y visión en BF16 |
| AX-Qwen3.8-27B-MLX-AXQ-MXFP8-MTP | 27,36B | 262.144 | MLX Safetensors (MXFP8/BF16) | Apache 2.0 | Misma política AXQ en bloque MXFP8; mayor precisión, mayor tamaño |
| AX-Qwen3.8-27B-CUDA-AXQ-NVFP4-W4A16-MTP | 27,36B | 262.144 | CUDA NVFP4 W4A16 | Apache 2.0 | Cuantizado desde el mismo BF16; activaciones en BF16; orientado a NVIDIA |
| Qwen/Qwen3.8-27B (base) | 27,36B | 262.144 | BF16 | Apache 2.0 | Referencia sin cuantizar; ~54 GB de pesos |

Los tres packs AXQ comparten origen y política de roles, por lo que la comparación relevante es de formato y plataforma, no de arquitectura. No se dispone de benchmarks comparativos publicados entre ellos.

## Limitaciones y advertencias

- Paquete de desarrollo, no certificado: el autor declara ausencia de evidencia medida de calidad, contexto largo, velocidad de kernels y velocidad MTP; no debe citarse como benchmark.
- MLX-LM estándar puede ignorar metadatos AXQuant y sidecars (`vision.safetensors`, `mtp.safetensors`), de modo que el comando básico no garantiza ni visión ni aceleración MTP.
- El límite práctico de contexto depende de la memoria unificada; 262.144 tokens configurados no implican viabilidad real a esa longitud en todos los equipos.
- Solo formato MLX: no hay pesos PyTorch ni GGUF, lo que excluye llama.cpp, Ollama y vLLM sin conversión adicional.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado en este paquete.
- Riesgo de alucinación y sesgos: propios del modelo base Qwen3.8-27B; no se documentan evaluaciones de sesgo en la información disponible.
- Tool calling y capacidades de agente no confirmadas explícitamente para este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de certificación de calidad traslada al desplegador la responsabilidad de validar el modelo en su dominio.
- Para reproducibilidad, fijar el commit del Hub en lugar de depender de `main`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3.8-27B-MLX-AXQ-MXFP4-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Hermano MXFP8: https://huggingface.co/AutomatosX/AX-Qwen3.8-27B-MLX-AXQ-MXFP8-MTP
- Hermano CUDA NVFP4 W4A16: https://huggingface.co/AutomatosX/AX-Qwen3.8-27B-CUDA-AXQ-NVFP4-W4A16-MTP
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
- Repositorio AXQuant (conversión, certificados, tooling): https://github.com/defai-digital/axquant
