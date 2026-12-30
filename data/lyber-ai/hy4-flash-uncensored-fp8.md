# lyber-ai/Hy4-flash-UNCENSORED-FP8

## Resumen

Hy4-flash-UNCENSORED-FP8 es un ajuste fino (finetune) del modelo tencent/Hy4-flash-FP8 publicado por lyber-ai, orientado a generación de texto conversacional con razonamiento, tool calling y capacidades de visión. Se distribuye en formato safetensors cuantizado en FP8 con un total de 220.260.270.502 parámetros de peso según los metadatos del Hub, lo que lo sitúa en la categoría de modelos MoE de gran escala.

El modelo está etiquetado como "uncensored", es decir, un finetune que relaja los filtros de rechazo del modelo base para tareas de generación sin restricciones editoriales. Soporta siete idiomas (inglés, chino, español, francés, japonés, coreano y ruso) y declara compatibilidad con endpoints y con la librería transformers.

Su relevancia actual radica en ofrecer una variante alternativa de un modelo de razonamiento con ventana de contexto amplia y capacidades multimodales, aunque con acceso restringido en Hugging Face y una licencia propia de lyber-ai que conviene revisar antes de cualquier uso en producción. No había descargas registradas en el momento de la consulta y únicamente 3 likes, lo que indica un modelo recién publicado y poco validado por la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del Hub: moe, hy_v4_flash) |
| Parámetros totales | 220.260.270.502 (según metadatos de pesos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (safetensors); no se detallan otras cuantizaciones |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | lyber-community-model-license-1.0 (license: other) |
| Formato de pesos | safetensors (repo de 297,4 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune de tencent/Hy4-flash-FP8, que pertenece a la familia Hunyuan/Hy4 de Tencent según las etiquetas del Hub ("tencent", "hunyuan", "hy4", "hy4-flash"). La clasificación de arquitectura en las etiquetas es MoE (mixture of experts), y el checkpoint base ya está distribuido en precisión FP8, de modo que el ajuste de lyber-ai parte de pesos cuantizados en 8 bits.

No disponible en la información proporcionada: número de parámetros activos, composición del dataset de entrenamiento, número de tokens empleados, si hubo RLHF, DPO u otras fases de alineación, y cualquier innovación técnica concreta (atención lineal, decodificación especulativa, etc.). Las etiquetas indican fines de razonamiento y tool calling, pero no se detalla cómo se entrena o evalúa ese comportamiento en el finetune.

## Capacidades

- Generación de texto conversacional multilingüe en siete idiomas (en, zh, es, fr, ja, ko, ru).
- Razonamiento (etiquetas "reasoning" y "hy4-flash").
- Tool calling / function calling, según las etiquetas del modelo.
- Visión (etiqueta "vision"), compatible con entrada de imagen en el modelo base.
- Soporte de arquitectura MoE, que en principio permite mayor capacidad efectiva frente a modelos densos de tamaño comparable.
- Compatible con endpoints (tag endpoints_compatible) y con la librería transformers.

No disponible: detalles sobre modo "thinking" explícito, soporte de agentes multi-paso documentado, audio u otras modalidades.

## Casos de uso

- Chat conversacional multilingüe: el modelo puede gestionar conversaciones con usuarios en español, inglés, chino, francés, japonés, coreano o ruso, adecuado para productos con base de usuarios internacional.
- Asistencia con tool calling en aplicaciones: al estar etiquetado para function calling, puede integrarse en asistentes que consulten APIs externas como calendarios, bases de datos o sistemas de tickets.
- Análisis de documentos con imágenes: la capacidad de visión permite describir o extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Generación de contenido sin restricciones editoriales: el finetune "uncensored" puede usarse en entornos creativos o de investigación donde se requiere menor tasa de rechazo, siempre que se respete la licencia.
- Prototipado rápido con transformers: al ser un checkpoint compatible con transformers y con endpoints, es directo desplegarlo en un pipeline de pruebas para comparar contra el base.
- Investigación sobre cuantización FP8: el modelo se puede usar para estudiar el impacto de finetunear sobre pesos en FP8 frente a los modelos base en mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 220.260.270.502 parámetros en FP8 (1 byte por parámetro), solo los pesos ocuparían aproximadamente 220 GB; sumando overhead de activaciones y KV cache para prefill y decodificación se necesitan múltiples GPUs.
- No cabe en ninguna GPU consumer (RTX 4090 de 24 GB, etc.) ni siquiera con cuantización adicional a 4 bits (≈110 GB de pesos), que seguiría requiriendo varios aceleradores.
- GPU recomendadas: clústeres con múltiples H100 (80 GB) o A100 (80 GB), o alternativas de 48 GB (L40S, A6000) combinadas en paralelo; número exacto de GPUs no disponible.
- Opciones de despliegue: transformers para pruebas; para producción, vLLM o TGI con tensor parallelism; llama.cpp/Ollama no son viables a este tamaño salvo cuantizaciones extremas y no documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-flash-UNCENSORED-FP8 (este) | 220.260.270.502 | no disponible | lyber-community-model-license-1.0 | Gated en HF |
| tencent/Hy4-flash-FP8 (base) | no disponible | no disponible | no disponible | HF (referencia del finetune) |

No disponible información sobre otros modelos comparables de la misma categoría (mismo tamaño o tarea) en los datos proporcionados.

## Limitaciones y advertencias

- Modelo etiquetado como "uncensored": es de esperar una tasa de rechazo reducida y mayor probabilidad de generar contenido sensible; requiere revisión y filtrado propio en producción.
- Riesgo de alucinación: no se han publicado evaluaciones que lo cuantifiquen.
- Acceso restringido (gated) en Hugging Face: hay que aceptar las condiciones del repositorio para descargar.
- Licencia propia "lyber-community-model-license-1.0" (marcada como license: other): no es una licencia estándar; es imprescindible leer los términos antes de uso comercial.
- Repositorio muy reciente y poco validado (3 likes, 0 descargas), sin evidencia comunitaria de calidad ni de estabilidad.
- Tamaño de 220 GB en FP8: inviable en hardware doméstico; cualquier despliegue exige infraestructura multi-GPU.
- Los idiomas declarados son siete; no se documenta su cobertura real ni evaluaciones por idioma.
- No se detallan sesgos, limitaciones de contexto ni comportamiento multimodal; conviene validarlo en tareas críticas antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyber-ai/Hy4-flash-UNCENSORED-FP8
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
