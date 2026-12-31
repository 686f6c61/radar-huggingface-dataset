# hletrd/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini-Uncensored-GGUF es una compilación de cuantizaciones GGUF del modelo KRAFTON/Raon-1-mini, publicada por el usuario hletrd en Hugging Face. Se trata de una variante "abliterated" (sin las capas de rechazo habituales) orientada a generación de texto conversacional en coreano e inglés, pensada para su uso con llama.cpp y otros motores compatibles con GGUF. La arquitectura es de tipo Mixture-of-Experts (MoE), con aproximadamente 28.783 millones de parámetros totales según los metadatos del Hub.

El modelo base, Raon-1-mini, es un desarrollo de KRAFTON con un esfuerzo explícito por eliminar los mecanismos de seguridad integrados para permitir una generación sin filtros temáticos. La versión GGUF añade cuantizaciones optimizadas mediante imatrix, lo que reduce drásticamente los requisitos de memoria frente a los pesos en precisión completa, manteniendo un tamaño de repositorio de 161,9 GB repartido entre los distintos niveles de cuantización.

Su relevancia práctica reside en ofrecer una alternativa ejecutable en hardware de consumo (con cuantizaciones bajas) para tareas de generación de texto y conversación en escenarios donde se requiere control total sobre el contenido generado sin las restricciones de seguridad típicas. El acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar el modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) |
| Parámetros totales | 28.783.231.402 (~28,78B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF cuantizado (varios niveles; específicos no disponibles) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Raon-1-mini-Uncensored-GGUF deriva del modelo base KRAFTON/Raon-1-mini, que emplea una arquitectura de tipo Mixture-of-Experts (MoE) con 28.783 millones de parámetros totales según los metadatos del Hub. La variante "abliterated" ha sido sometida a un proceso de eliminación de capas de rechazo (refusal directions), técnica consistente en modificar los pesos internos para suprimir el comportamiento de negativa ante ciertas peticiones. Este proceso se aplica sobre el modelo base antes de generar las cuantizaciones GGUF.

Las cuantizaciones han sido elaboradas con el método imatrix (importance matrix), que mejora la fidelidad de la cuantización al ponderar los pesos según su importancia en las activaciones observadas. No se dispone de información detallada sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del preentrenamiento. La licencia Apache 2.0 aplica al modelo y a sus derivados.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Modo de razonamiento multi-turno para conversaciones con contexto gestionado mediante GGUF/llama.cpp.
- Capacidad de seguir instrucciones sin las restricciones de rechazo habituales (comportamiento "uncensored").
- Ejecución optimizada para llama.cpp y motores compatibles con GGUF (Ollama, LM Studio, etc.).
- Cuantización con imatrix para reducir pérdida de calidad en niveles bajos de memoria.
- Compatible con endpoints_compatible, lo que permite su despliegue en infraestructuras con API compatible con OpenAI.
- No se ha documentado soporte específico de tool calling, function calling, visión, audio ni capacidades especiales adicionales en la información disponible.

## Casos de uso

- Atención al cliente automatizada sin filtros temáticos: el modelo puede gestionar conversaciones multi-turno con contexto gestionado por llama.cpp, permitiendo respuestas directas en consultas que otros modelos rechazarían por sensibilidad aparente.
- Generación creativa sin restricciones editoriales: útil en escenarios de escritura de ficción, guiones o narrativa donde se desea explorar temas controvertidos sin intervención de filtros automáticos.
- Investigación en seguridad y alineación: sirve como referencia para estudiar el impacto de la eliminación de capas de rechazo en el comportamiento del modelo, comparando respuestas frente al modelo base.
- Procesamiento de texto en coreano con recursos limitados: al estar cuantizado en GGUF, puede desplegarse en GPUs de consumo para tareas de traducción o generación en coreano y en inglés.
- Despliegue local en entornos sin conexión: con llama.cpp o llama-cpp-python, el modelo puede ejecutarse en estaciones de trabajo locales sin depender de APIs externas.
- Evaluación de la calidad de cuantizaciones imatrix: los distintos archivos GGUF del repositorio permiten a investigadores comparar el rendimiento y la fidelidad de cada nivel de cuantización con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con detalle, pero al tratarse de un modelo GGUF de ~28,78B parámetros, las cuantizaciones bajas (Q4_K_M y similares) requieren aproximadamente 16-19 GB de VRAM; las cuantizaciones de mayor precisión (Q8) superan los 30 GB.
- GPU recomendadas: A100 40/80GB, H100, RTX 4090 (24 GB) para cuantizaciones bajas; GPUs con 32+ GB para cuantizaciones medias/altas.
- Consumer GPU: cabe en RTX 4090/3090 con cuantizaciones Q4/Q3, con posibilidad de descarga parcial a RAM en configuraciones con menos VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores con API compatible con OpenAI (endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-GGUF | ~28,78B (MoE) | no disponible | Apache 2.0 | GGUF | Variante abliterated de Raon-1-mini |
| KRAFTON/Raon-1-mini | ~28,78B (MoE) | no disponible | no disponible | no disponible | Modelo base original |
| no disponible | — | — | — | — | — |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la eliminación de capas de rechazo (abliteration) puede amplificar sesgos y generar contenido ofensivo, dañino o inapropiado; no se ha evaluado formalmente el nivel de sesgo del modelo.
- Riesgo de alucinación: como cualquier modelo de 28B, puede producir información falsa o inventada; la ausencia de filtros de seguridad incrementa el riesgo de respuestas erróneas o peligrosas sin advertencia.
- Limitaciones de idioma: el modelo está orientado a coreano e inglés; el rendimiento en castellano no está garantizado ni documentado.
- Licencia Apache 2.0: permite uso comercial, pero el acceso requiere aceptar condiciones en Hugging Face (gated). El creador puede imponer restricciones adicionales en las condiciones de acceso.
- Uso en producción: la ausencia de salvaguardas de seguridad hace que el modelo sea inadecuado para aplicaciones orientadas a usuarios finales sin supervisión; requiere filtrado y moderación en la capa de aplicación.
- Longitud de contexto y parámetros activos no disponibles: estos datos son relevantes para planificar despliegues y no se han publicado en la información accesible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Documentación de llama.cpp: https://github.com/ggerganov/llama.cpp
- Página del modelo en Ollama (referencia de despliegue GGUF): https://ollama.com
