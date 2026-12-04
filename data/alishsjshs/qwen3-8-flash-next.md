# Alishsjshs/Qwen3.8-Flash-Next

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) y distribuido en Hugging Face bajo el identificador Alishsjshs/Qwen3.8-Flash-Next. Se presenta como una vista previa experimental de la arquitectura que sustentará la futura familia Qwen4, con un total de 180.000 millones de parámetros almacenados (125B en el modelo base con 6B activados, más 51B en embeddings n-gram y 4B en módulos MTP). El modelo resuelve el problema de escalar parámetros y ventana de contexto sin disparar el coste computacional, mediante atención híbrida con Qwen Sparse Attention (QSA), Gated Residual y embeddings n-gram desacoplados del cómputo denso.

La relevancia actual del modelo radica en que combina una ventana de contexto nativa de 262.144 tokens (extensible hasta 1.000.000) con una arquitectura MoE de 512 expertos, de los que se activan 10 enrutados más 1 compartido. Está pensado para cargas agénticas de contexto largo, donde la latencia de atención domina el coste real. El pipeline declarado es image-text-to-text, lo que confirma capacidades multimodales de entrada.

El modelo se distribuye en formato safetensors con un repositorio de 360 GB, licencia qwen-community-1.0 y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. Existe una versión gestionada denominada Qwen3.8-Flash, servida a través de Qwen Cloud, que añade 1M de contexto por defecto y herramientas integradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated DeltaNet + Qwen Sparse Attention (QSA), MoE, Gated Residual y embeddings n-gram |
| Parametros totales | 179.999.981.459 (~180B, según safetensors) |
| Parametros activos | 6B (125B en el modelo base + 51B n-gram + 4B MTP) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 48 capas con dimensión oculta de 2560 y un layout de 12 bloques que alternan tres pares (Gated DeltaNet → MoE) con un par (Qwen Sparse Attention → MoE). Gated DeltaNet emplea 48 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 24 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de 64 dimensiones, un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2048 tokens. La innovación clave de QSA es que selecciona micro-bloques en lugar de tokens individuales, lo que reduce la latencia en contexto largo sin degradar la calidad de recuperación.

La capa MoE contiene 512 expertos con 10 enrutados más 1 compartido activados por token y dimensión intermedia de 640. Gated Residual modula el flujo de información en los residuales mediante una compuerta de lectura dependiente de datos y una compuerta escalar de escritura por rama, con 4 ramas y rango de cuello de botella 320. Los embeddings n-gram (20.000.000 de bigramas y trigramas en la capa 2) permiten escalar parámetros con menor cómputo y son aptos para offloading, algo crítico en aceleradores con memoria limitada. El vocabulario es de 248.320 tokens (padded) y se incluye un módulo MTP de 1 capa entrenado con múltiples pasos, útil para decodificación especulativa.

El entrenamiento combina pre-entrenamiento y post-entrenamiento, con Muon y AdamW aplicados a categorías específicas de pesos. Según la model card, las leyes de escalado reajustadas permiten eliminar el warmup de batch size y arrancar directamente en el tamaño objetivo, reduciendo pasos de optimizador y admitiendo learning rates más altos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contexto largo, con ventana nativa de 262.144 tokens y extensión hasta 1.000.000.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión integrado.
- Razonamiento multi-paso y cargas agénticas, favorecidas por la reducción de latencia de QSA en contextos extensos.
- Decodificación especulativa mediante el módulo MTP de 1 capa entrenado con múltiples pasos.
- Compatibilidad con motores de inferencia de alto rendimiento: Transformers, vLLM, SGLang y TokenSpeed.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para los pesos abiertos; la versión gestionada Qwen3.8-Flash incluye herramientas integradas oficiales.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 262.144 tokens nativos, el modelo puede ingerir varios módulos de código y sus pruebas en una sola pasada, lo que permite tareas de revisión, refactorización y detección de bugs con contexto cruzado entre ficheros.
- Agentes autónomos de larga duración: la combinación de QSA y Gated DeltaNet reduce la latencia por paso en cadenas de razonamiento extensas, adecuada para bucles de planificación-ejecución con historial acumulado de decenas de miles de tokens.
- Document intelligence multimodal: al aceptar imagen y texto, puede procesar capturas de pantalla, diagramas o PDFs escaneados junto con instrucciones textuales para extracción estructurada de datos.
- Asistencia técnica sobre documentación extensa: indexación de manuales y bases de conocimiento de cientos de miles de tokens para responder consultas con trazabilidad al fragmento original.
- Generación de código en pipelines de CI/CD: integrable vía vLLM o SGLang para tareas de autocompletado, generación de tests y revisión automatizada, con decodificación especulativa MTP para mejorar throughput.
- Investigación sobre arquitecturas híbridas: al ser una vista previa experimental de la arquitectura Qwen4, sirve como banco de pruebas para estudiar el comportamiento de QSA, Gated Residual y embeddings n-gram en cargas reales.
- Procesamiento de actas y transcripciones largas: reuniones de varias horas caben en la ventana nativa sin truncado, permitiendo resumen jerárquico y extracción de acuerdos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de resultados con estilos CSS, pero los datos numéricos no están presentes en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 360 GB en safetensors, por lo que en precisión original requiere al menos 4 GPU de 96 GB (H100 80GB en número superior) o un nodo multi-GPU. Con cuantización a 8 bits podría situarse en torno a 180-200 GB; a 4 bits, en torno a 90-100 GB. Estas estimaciones son orientativas y no están confirmadas en la información disponible.
- GPU recomendadas: H100 80GB, H200, A100 80GB en configuraciones multi-GPU; el desembarco en consumer GPU no es viable en precisión completa.
- Cabe en consumer GPU: no en precisión completa. Con cuantizaciones agresivas (4 bits o inferiores) podría requerir varias RTX 4090 de 24 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se menciona soporte explícito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible. La model card afirma reducción significativa de latencia en contexto largo gracias a QSA, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next | ~180B (125B base + 51B n-gram + 4B MTP) | 6B | 262.144 nativo / 1M extensible | qwen-community-1.0 | Pesos abiertos en HF |
| Qwen3.8-Flash (gestionado) | no disponible | no disponible | 1M por defecto | servicio comercial | Qwen Cloud |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo describe como vista previa de la arquitectura Qwen4, por lo que su estabilidad y soporte a largo plazo no están garantizados.
- Licencia qwen-community-1.0: es necesario revisar los términos del fichero LICENSE antes de cualquier uso comercial; la licencia se declara como "other" y no como Apache 2.0.
- Idiomas soportados no documentados: no se especifica la cobertura lingüística, lo que impide garantizar calidad en castellano u otros idiomas distintos del inglés sin evaluación previa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de hallucination en la información disponible.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigación.
- Contexto extensible a 1M: la extensión más allá de los 262.144 tokens nativos puede degradar la calidad y no está cuantificada.
- Requisitos de hardware elevados: 360 GB de pesos en safetensors limitan el despliegue a infraestructura multi-GPU de datacenter.
- Sin datos de benchmarks: la ausencia de resultados publicados impide validar el rendimiento frente a alternativas antes de adoptarlo en producción.
- Diferencias con la versión gestionada: Qwen3.8-Flash añade herramientas integradas y 1M de contexto por defecto que no están confirmados en los pesos abiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alishsjshs/Qwen3.8-Flash-Next
- Blog oficial: https://qwen.ai/blog?id=qwen3.8-flash-next
- Informe técnico: https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/main/tech_report.pdf
- Repositorio GitHub: https://github.com/QwenLM/Qwen3.8-Flash-Next
- Qwen Cloud (versión gestionada): https://www.qwencloud.com
- Descripción de Qwen3.8-Flash: https://www.qwencloud.com/models/qwen3.8-flash
- Imagen de arquitectura: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.8-Flash-Next/architecture.png
