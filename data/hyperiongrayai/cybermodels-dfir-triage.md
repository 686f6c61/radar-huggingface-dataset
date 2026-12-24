# HyperionGrayAI/cybermodels-dfir-triage

## Resumen

HyperionGrayAI/cybermodels-dfir-triage (v0.4) es un adaptador LoRA de tipo PEFT desarrollado por Hyperion Gray para tareas de respuesta ante incidentes, forense digital (DFIR) y triaje de seguridad defensiva. No es un modelo completo, sino un ajuste ligero sobre el modelo base Qwen/Qwen3-Coder-Next que especializa el comportamiento del mismo en conocimiento técnico verificable de seguridad defensiva, sin alterar los pesos originales.

El adaptador se ha entrenado con una técnica poco habitual denominada GPUless native averaged MeZO + pTPU VNNI, que realiza una adaptación de rango 4 sobre la capa lm_head con un enfoque de optimización sin memoria de gradiente (MeZO) y aceleración VNNI. Incluye artefactos operativos como un índice SQLite FTS5 empaquetado para recuperación offline y un fichero de evaluación con métricas held-out sin fuga de pasajes entre particiones.

Su relevancia actual radica en la creciente demanda de asistentes de seguridad defensiva que operen en entornos con recursos limitados (incluso sin GPU) y que requieran trazabilidad y verificabilidad documental, algo que este adaptador aborda mediante el índice FTS5 incluido y una evaluación transparente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT (rank 4, sparse lm_head) sobre Qwen/Qwen3-Coder-Next |
| Parámetros totales | No disponible (pesos del adaptador; repo de 0.0 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-Coder-Next) |
| Tipos de cuantización | No disponible (adaptador safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) de rango 4 aplicado sobre la capa lm_head de Qwen/Qwen3-Coder-Next, gestionado con la librería PEFT. El entrenamiento emplea la técnica GPUless native averaged MeZO (Memory-Efficient Zeroth-Order optimization) junto con pTPU VNNI (Vector Neural Network Instructions), lo que permite realizar el ajuste sin requerir gradientes completos y con aceleración en CPU. La adaptación se restringe a una matriz sparse de rango 4 sobre lm_head, lo que limita drásticamente el número de parámetros entrenables.

El conjunto de entrenamiento se construyó para cubrir conocimiento técnico de seguridad defensiva (DFIR, triaje, correlación de logs, preservación de evidencia volátil, contención y recuperación según NIST SP 800-61) con la garantía explícita de "cero fuga de pasajes" entre los splits de entrenamiento y held-out. No se dispone de información sobre el número de tokens de entrenamiento, composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto especializada en seguridad defensiva, respuesta ante incidentes y forense digital.
- Razonamiento técnico sobre procedimientos de contención y recuperación según NIST SP 800-61.
- Correlación de logs y triaje de eventos de seguridad.
- Preservación de evidencia volátil y guía de recuperación.
- Recuperación aumentada (RAG) mediante índice SQLite FTS5 empaquetado offline.
- Compatibilidad con el modelo base Qwen3-Coder-Next, lo que hereda sus capacidades de generación de código y razonamiento.
- Soporte para ejecución sin GPU (GPUless) gracias a la técnica de entrenamiento y despliegue en CPU (pTPU VNNI).
- Capacidad de tool calling y uso en agentes: no disponible de forma explícita (depende del modelo base, no documentado en la model card).

## Casos de uso

- Triaje de incidentes SOC de nivel 1: el modelo puede clasificar alertas, priorizar por severidad y sugerir los primeros pasos de contención según NIST SP 800-61, usando el índice FTS5 para anclar las respuestas en documentación verificable.
- Respuesta a incidentes en entornos air-gapped: al incluir el índice SQLite FTS5 empaquetado, puede desplegarse en redes aisladas sin acceso a Internet, ofreciendo respuestas con referencias locales sin depender de servicios externos.
- Análisis forense de volcados de memoria y discos: el experto puede consultar el modelo para recordar procedimientos de preservación de evidencia volátil, orden de adquisición de memoria RAM y manejo seguro de artefactos.
- Correlación e interpretación de logs: el modelo ayuda a correlacionar eventos de múltiples fuentes y a identificar indicadores de persistencia o compromiso a partir de fragmentos de log.
- Formación y apoyo a analistas junior: actúa como asistente de consulta para analistas de seguridad que necesitan procedimientos operativos estandarizados sin recurrir a documentación dispersa.
- Automatización de runbooks en pipelines defensivos: con tool calling heredado del modelo base (no documentado de forma explícita), podría integrarse en flujos de enriquecimiento de alertas y generación de resúmenes de incidentes.
- Despliegue en infraestructura sin GPU: al entrenarse y optimizarse para ejecución GPUless (pTPU VNNI), puede correr en servidores CPU-only, reduciendo costes operativos en entornos de seguridad donde la GPU no está disponible.

## Benchmarks y rendimiento

Evaluación held-out sin fuga de pasajes entre entrenamiento y test:

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (test-closed) | 240 | 34.17% | 36.25% | 4.724 | 4.588 |
| Con recuperación FTS5 (test-rag) | 673 | 68.65% | 69.39% | 2.376 | 2.319 |

Punto importante: la mejora del LoRA sobre el base en condiciones de RAG es de solo 0.74 puntos porcentuales (68.65% a 69.39%) y de 2.08 puntos en condiciones cerradas (34.17% a 36.25%). El mayor salto de rendimiento proviene del uso del índice FTS5 (de ~34-36% a ~68-69%), no del adaptador en sí.

## Requisitos de hardware

- VRAM para el adaptador: despreciable (adaptador LoRA de rango 4; el repo pesa 0.0 GB).
- VRAM total: depende del modelo base Qwen3-Coder-Next cargado; no disponible en la información proporcionada.
- GPU recomendadas: no disponibles de forma explícita; el diseño GPUless (pTPU VNNI) sugiere viabilidad en CPU.
- GPU de consumo: no disponible de forma específica; el adaptador es ligero, pero el modelo base requerirá memoria acorde a su tamaño.
- Despliegue: PEFT sobre el modelo base Qwen3-Coder-Next; puede combinarse con vLLM, llama.cpp u Ollama si se fusiona o despliega el base con el adaptador; no se documenta una receta concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-dfir-triage | LoRA PEFT (rank 4) | Qwen3-Coder-Next | No disponible | Apache 2.0 | Top-1 36.25% (closed) / 69.39% (RAG) |
| Alternativas DFIR open source | No disponible en la información proporcionada | — | — | — | — |

No se dispone de modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- El adaptador es de rango 4 sobre lm_head: la capacidad de modificar el comportamiento del modelo base es muy limitada. Las mejoras de rendimiento son modestas (0.74-2.08 puntos porcentuales sobre el base).
- La mayor parte del rendimiento en la evaluación RAG proviene del índice FTS5 empaquetado, no del peso del LoRA. Sin el índice, el rendimiento cae a ~34-36% Top-1.
- Solo soporta inglés (en); no hay evidencia de capacidades multilingües.
- El alcance declarado es estrictamente defensivo y de ingeniería de sistemas; podría degenerar fuera de ese dominio.
- Es un adaptador, no un modelo autónomo: requiere cargar el modelo base Qwen/Qwen3-Coder-Next y la librería PEFT.
- Riesgo de alucinación inherente a LLM: aunque hay anclaje documental con FTS5, las respuestas deben validarse en contextos de producción de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen3-Coder-Next.
- Tamaño del repo de 0.0 GB; las descargas son 24 y los likes 0, lo que indica un proyecto muy reciente (creado 2026-12-21) y con poca validación comunitaria.
- Las etiquetas think del modelo base podrían estar presentes en las respuestas; no se documenta un modo de razonamiento específico para el adaptador.
- No hay datos públicos sobre sesgos, robustez frente a jailbreaks ni comportamiento en entornos adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-dfir-triage
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
