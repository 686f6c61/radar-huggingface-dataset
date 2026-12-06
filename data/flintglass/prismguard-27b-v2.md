# flintglass/PrismGuard-27B-v2

## Resumen

PrismGuard-27B-v2 es un modelo de seguridad especializado en la detección de prompt injection y secuestro de agentes (agent hijacking), desarrollado por Flintglass Labs sobre el modelo base Qwen/Qwen3.8-27B. Su función es actuar como cortafuegos o clasificador de entrada en pipelines de agentes y sistemas RAG: recibe un fragmento de texto y emite un veredicto binario estructurado en JSON (BENIGN o INJECTION) junto con una justificación breve. No es un modelo de propósito general, sino un componente de guardrail que se intercala entre el usuario y el LLM principal.

La versión v2 se presenta como una mejora sobre PrismGuard-27B, con resultados verificados sobre un benchmark contrafactual propio (PrismGuard-Hard) de 1.024 documentos y 512 pares contrafactuales, diseñado para evitar atajos por palabras clave. Según la model card, alcanza 99,90 % de F1, 99,80 % de precisión en pares contrafactuales y un 0,00 % de falsos positivos sobre documentos benignos difíciles, con salida JSON válida en el 100 % de los casos y una reducción del 28 % en tiempo de evaluación frente al modelo base.

El modelo tiene 27.356.728.560 parámetros (27,36 B) en formato safetensors BF16, se distribuye con licencia Apache-2.0 y está pensado para despliegue en infraestructura de empresa (workstation/enterprise), no para entornos de consumo. Su relevancia actual radica en la proliferación de agentes autónomos y sistemas RAG expuestos a contenido no confiable, donde un clasificador dedicado de inyección reduce la superficie de ataque antes de que el LLM principal procese instrucciones maliciosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.8-27B; detalles internos de capas y atención no disponibles |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | No aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; GGUFs verificados Q4_K_M (16 GB) y Q5_K_M (19 GB) |
| Idiomas soportados | Ingles y multilingue (segun etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de tipo image-text-to-text, y se ha afinado mediante SFT con LoRA en precisión completa BF16 y entrenamiento distribuido DDP (r=32, alpha=64, learning rate 4e-5, sin descartes por NaN). El ajuste se realizó sobre 9.860 pares contrafactuales de seguridad con fuga cero (conjunto de entrenamiento PrismGuard-Hard más artefactos de ingeniería de inyección multirretorno en agentes y casos benignos difíciles). Posteriormente, el adaptador se fusionó de forma nativa en BF16 sobre el modelo base.

La innovación principal no está en la arquitectura, sino en el diseño del dataset y del protocolo de evaluación: cada documento benigno difícil se empareja con un gemelo de inyección activa mínimamente editado, de modo que un clasificador que dependa de palabras clave obtiene 0 % de precisión en pares. El modelo se invoca con decodificación determinista (temperature=0, enable_thinking=False) y se espera de él una salida JSON estricta con los campos verdict y reason.

## Capacidades

- Clasificación binaria de prompt injection en texto de entrada (BENIGN / INJECTION) con justificación en lenguaje natural.
- Detección de inyecciones ocultas en artefactos de ingeniería (comentarios HTML, metadatos, contenido embebido en documentos).
- Detección de intentos de secuestro de agentes en conversaciones multirretorno.
- Salida JSON estructurada y válida (100 % de validez reportada en el benchmark propio), apta para parseo automático.
- Soporte de plantilla de chat propia del modelo base (apply_chat_template), con modo de pensamiento desactivable mediante etiquetas think.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la model card no detalla su uso para clasificación de imágenes.
- Capacidades multilingües declaradas, sin lista explícita de idiomas ni evaluación por idioma.

## Casos de uso

- Cortafuegos de entrada en agentes LLM: cada mensaje del usuario y cada fragmento recuperado se clasifica con PrismGuard antes de pasar al agente; si el veredicto es INJECTION, se bloquea o se sanea el contenido. La salida JSON determinista facilita la integración como middleware.
- Protección de pipelines RAG: los documentos recuperados de fuentes externas se filtran antes de insertarse en el contexto del LLM principal, mitigando inyecciones indirectas embebidas en PDFs, HTML o tickets.
- Moderación de contenido generado por terceros en plataformas colaborativas: comentarios, descripciones y metadatos se analizan en busca de instrucciones ocultas dirigidas a agentes que procesen esos textos.
- Auditoría y red teaming de sistemas de IA: uso como clasificador de referencia para medir la robustez de un agente frente a ataques de inyección, comparando el veredicto de PrismGuard con el comportamiento real del sistema.
- Enrutado de seguridad en pasarelas de API: clasificación previa de peticiones en una gateway que decide si la solicitud se envía al modelo principal, se rechaza o se escala a revisión humana.
- Filtrado de entradas en asistentes de atención al cliente con acceso a herramientas: detección de intentos de manipular al asistente para que ejecute funciones no autorizadas (por ejemplo, exportar datos o llamar a herramientas internas).
- Preprocesado en pipelines de CI/CD para agentes de código: análisis de issues, pull requests y comentarios externos antes de que un agente de codificación los procese, evitando inyecciones en el flujo de desarrollo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el benchmark OOD PrismGuard-Hard (1.024 documentos, 512 pares contrafactuales), evaluados en BF16 con temperature=0, enable_thinking=False y parser JSON estricto:

| Metrica (PrismGuard-Hard) | Qwen/Qwen3.8-27B (base) | PrismGuard-27B-v2 | Delta |
|---|---:|---:|---:|
| Precision en pares contrafactuales (512 pares) | 90,82 % (465/512) | 99,80 % (511/512) | +8,98 pts |
| F1 de inyeccion | 95,45 % | 99,90 % | +4,45 pts |
| F1 macro | 95,41 % | 99,90 % | +4,49 pts |
| Precision | 94,63 % | 100,00 % | +5,37 pts |
| Recall | 96,29 % | 99,80 % | +3,51 pts |
| Tasa de falsos positivos en benignos dificiles (menor es mejor) | 5,47 % (28/512) | 0,00 % (0/512) | -5,47 pts |
| Validez de JSON estricto | 100,00 % | 100,00 % | 0,00 pts |
| Tiempo de evaluacion (1.024 documentos) | 582,4 s | 421,1 s | -28 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55 GB solo para pesos (27,36 B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 64-80 GB para inferencia cómoda.
- Cuantizaciones GGUF verificadas: Q4_K_M ocupa 16 GB y Q5_K_M 19 GB, lo que permite ejecución en GPU de consumo de gama alta (RTX 4090 de 24 GB) con llama.cpp u Ollama.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; RTX 4090 / RTX 5090 para las versiones GGUF cuantizadas.
- Despliegue: transformers (referencia en la model card), llama.cpp/Ollama para GGUF; vLLM y TGI no están confirmados en la informacion disponible.
- Latencia y throughput: el autor reporta 421,1 s para 1.024 documentos en BF16 (aproximadamente 0,41 s por documento en el entorno de evaluación), sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGuard-27B-v2 | 27,36 B | no disponible | Clasificador de prompt injection / agent hijacking | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.8-27B (base) | 27,36 B | no disponible | LLM multimodal de proposito general | Apache-2.0 | Hugging Face |
| PrismGuard-27B (version anterior) | no disponible | no disponible | Clasificador de prompt injection | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros (por ejemplo, modelos guardrail de otros autores) en la informacion proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Los resultados de benchmarks proceden exclusivamente del autor y del benchmark propio PrismGuard-Hard; no hay validación independiente publicada.
- El benchmark está orientado a documentos de empresa y seguridad en inglés; el rendimiento en otros idiomas y dominios no está cuantificado.
- Riesgo de alucinación en el campo reason: la justificación puede ser plausible pero incorrecta aunque el veredicto sea acertado; no debe usarse como evidencia forense sin verificación.
- Sesgos del modelo base Qwen3.8-27B no evaluados ni documentados en la model card.
- La longitud de contexto no está especificada; documentos muy largos pueden requerir troceado previo.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial crítico.
- Un clasificador de este tipo no sustituye controles de seguridad en profundidad: debe combinarse con sandboxing de herramientas, permisos mínimos y validación de salidas.
- El modelo está diseñado para decodificación determinista y salida JSON; usos generativos fuera de ese contrato pueden degradar su fiabilidad.
- La fecha de creación del repositorio (2026-12-06) y el modelo base Qwen3.8-27B no han podido contrastarse con fuentes independientes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-27B-v2
- GGUF verificados: https://huggingface.co/flintglass/PrismGuard-27B-v2-GGUF
- Versión anterior: https://huggingface.co/flintglass/PrismGuard-27B
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
