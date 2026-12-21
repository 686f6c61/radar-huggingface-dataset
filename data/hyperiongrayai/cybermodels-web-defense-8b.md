# HyperionGrayAI/cybermodels-web-defense-8b

## Resumen

HyperionGrayAI/cybermodels-web-defense-8b es un adaptador LoRA de rango 4 sobre el modelo base Qwen/Qwen3-8B, desarrollado por Hyperion Gray y especializado en seguridad defensiva de aplicaciones web. El adaptador se centra en políticas de respuesta HTTP orientadas al navegador, cookies de sesión, caching, privacidad y configuración de transporte, con un alcance estrictamente defensivo y de ingeniería de sistemas.

El modelo se entrenó con una técnica denominada GPUless native averaged MeZO junto con pTPU VNNI, un enfoque de ajuste eficiente en memoria que no requiere GPU dedicada durante el entrenamiento. El artefacto incluye el adaptador PEFT en safetensors, un índice de referencia SQLite FTS5 empaquetado para recuperación offline, y una versión GGUF v3 del LoRA para uso con llama.cpp.

Su relevancia radica en su enfoque de especialización vertical con evaluación rigurosa de fuga de datos entre particiones de entrenamiento y evaluación, y en la inclusión de un índice de recuperación que permite despliegues con RAG local sin dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B, rango 4 con adaptación sparse en lm_head |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (solo se menciona GGUF v3 para el adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF v3 (adapter.gguf), SQLite FTS5 (references.sqlite) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 entrenado sobre Qwen/Qwen3-8B, con adaptación sparse en la capa lm_head. El entrenamiento se realizó mediante una técnica propietaria denominada GPUless native averaged MeZO (Zero-Order optimization) combinada con pTPU VNNI, lo que permite ajustar el modelo sin requerir GPU dedicada. El dataset de entrenamiento proviene de HyperionGrayAI/cybermodels-team y HyperionGrayAI/cybermodels-v0.3, con un diseño que garantiza cero fuga de pasajes entre las particiones de entrenamiento y evaluación held-out.

El adaptador se acompaña de un índice de referencia SQLite FTS5 empaquetado que permite recuperación offline de pasajes relevantes durante la inferencia, lo que habilita un flujo RAG completamente local sin servicios externos. La evaluación held-out se realizó en dos condiciones: sin recuperación (question only) y con recuperación FTS5 (test-rag).

## Capacidades

- Generación de texto especializada en seguridad defensiva de aplicaciones web.
- Conocimiento técnico sobre políticas de respuesta HTTP, cookies de sesión, caching, privacidad y configuración de transporte.
- Recuperación aumentada mediante índice SQLite FTS5 empaquetado para consultas offline.
- Soporte de despliegue con llama.cpp mediante adaptador GGUF v3.
- Capacidades de razonamiento y generación de código heredadas del modelo base Qwen3-8B.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Auditoría de cabeceras HTTP en pipelines de seguridad: el modelo puede analizar configuraciones de cabeceras de respuesta (CSP, HSTS, X-Frame-Options) y sugerir políticas defensivas basándose en su especialización en políticas de respuesta HTTP orientadas al navegador.
- Revisión de configuración de cookies de sesión: puede evaluar atributos como Secure, HttpOnly, SameSite y dominio, y proponer configuraciones seguras para aplicaciones web en producción.
- Asistencia en hardening de caching y privacidad: útil para revisar directivas Cache-Control, Pragma y políticas de privacidad en respuestas HTTP, con el índice FTS5 como fuente de referencia local.
- Despliegue en entornos sin GPU: gracias al entrenamiento GPUless y al adaptador GGUF v3, puede ejecutarse en infraestructura CPU-only con llama.cpp para consultas de seguridad en entornos air-gapped.
- Formación técnica interna: el modelo puede servir como asistente de consulta para equipos de desarrollo que necesitan orientación sobre configuración segura de transporte y sesiones sin depender de servicios en la nube.
- Integración en flujos RAG locales: el índice SQLite FTS5 empaquetado permite construir asistentes de seguridad con recuperación offline, útil en entornos con restricciones de conectividad o requisitos de soberanía de datos.

## Benchmarks y rendimiento

Evaluación held-out sin fuga de pasajes entre entrenamiento y test:

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (test-closed) | 121 | 47.93% | 49.59% | 6.280 | 6.260 |
| Con recuperación FTS5 (test-rag) | 322 | 75.16% | 75.78% | 2.855 | 2.839 |

Las mejoras del adaptador LoRA sobre el modelo base son marginales en ambas condiciones (aproximadamente +1.66 puntos en Top-1 sin recuperación y +0.62 puntos con recuperación), lo que sugiere que el valor principal del artefacto reside en el índice FTS5 y en la especialización temática más que en una mejora sustancial de la capacidad del modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador LoRA es de rango 4, por lo que su huella adicional sobre el modelo base Qwen3-8B es mínima.
- GPU recomendadas: no disponible. El entrenamiento se realizó sin GPU (GPUless), pero la inferencia del modelo base Qwen3-8B requiere hardware adecuado para un modelo de 8B parámetros.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; depende del modelo base Qwen3-8B y de la cuantización aplicada.
- Opciones de despliegue: llama.cpp (mediante adapter.gguf), PEFT (mediante adapter_model.safetensors), y despliegue con índice SQLite FTS5 para RAG local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-web-defense-8b | LoRA rango 4 sobre Qwen3-8B | No disponible | Seguridad defensiva web | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en ciberseguridad | No disponible | No disponible | Seguridad | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con otros modelos especializados en seguridad defensiva. El modelo base Qwen3-8B es la referencia directa, y las métricas held-out muestran mejoras marginales del adaptador sobre este.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: presente, como en cualquier modelo basado en Qwen3-8B; la evaluación held-out muestra NLL de 6.260 sin recuperación, lo que indica incertidumbre considerable en modo closed-book.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente para inglés; no se documenta soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe verificarse por separado.
- Advertencia de producción: las mejoras del adaptador sobre el modelo base son marginales (menos de 2 puntos porcentuales en Top-1), por lo que el valor real del artefacto depende en gran medida del índice FTS5 y del flujo RAG asociado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y sin validación comunitaria extensa.
- El alcance declarado es estrictamente defensivo; el modelo no está diseñado ni evaluado para tareas ofensivas.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-web-defense-8b
- Dataset team: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
