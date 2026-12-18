# JisungH/kanana-1.5-8b-instruct-2505-Safe-DPO

## Resumen

Kanana 1.5 8B Instruct 2505 Safe DPO es un ajuste fino (fine-tuning) del modelo de 8.030.285.824 parámetros publicado por el usuario JisungH en Hugging Face. El modelo parte de una variante instructiva del Kanana 1.5 8B, desarrollado originalmente por Kakao (la familia Kanana es la línea de modelos de lenguaje de Kakao), y ha sido reentrenado mediante DPO (Direct Preference Optimization) con un enfoque orientado a la seguridad ("Safe DPO"). El resultado es un modelo conversacional de tipo Llama, con licencia Apache 2.0, pensado para generación de texto en inglés.

El modelo se distribuye en formato safetensors (16,1 GB en el repositorio) y es compatible con transformers y text-generation-inference. El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, lo que indica un entrenamiento acelerado sobre el modelo base. Su relevancia radica en que ofrece una variante alineada por preferencias y con énfasis en seguridad, útil para despliegues conversacionales donde se quiere reducir respuestas dañinas sin salir del ecosistema abierto Apache 2.0.

La información pública disponible es escasa: la model card es una plantilla genérica de Unsloth y no detalla datos de entrenamiento, benchmarks ni configuración de contexto. Esta ficha refleja únicamente los datos verificables de los metadatos del Hub y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags del Hub: "llama") |
| Parametros totales | 8.030.285.824 (~8,03 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, con 8.030.285.824 parámetros totales según los metadatos del Hub. No se dispone de información sobre el número de capas, dimensiones de atención, tamaño de vocabulario ni mecanismos de atención específicos. Tampoco se documenta si emplea atención lineal, decodificación especulativa u otras innovaciones.

El entrenamiento corresponde a un ajuste fino del modelo JisungH/kanana-1.5-8b-instruct-2505-Safe-DPO (el campo base_model apunta al propio repositorio, lo que sugiere una re-subida o un ciclo de ajuste sobre la misma variante). La model card indica que se entrenó con Unsloth y TRL, lo que implica un pipeline de fine-tuning acelerado, y el nombre del modelo ("Safe-DPO") sugiere una etapa de optimización por preferencias orientada a seguridad. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas previas de SFT, RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat (pipeline text-generation, tag "conversational").
- Ajuste por preferencias orientado a seguridad (según el nombre del modelo, "Safe-DPO"), pensado para reducir respuestas dañinas.
- Compatibilidad con transformers y text-generation-inference (TGI), según los tags del Hub.
- Compatibilidad con endpoints de Hugging Face (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidades multilingües: no disponibles; el Hub declara únicamente inglés.

## Casos de uso

- Asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno en formato chat gracias a su ajuste instructivo y a la alineación por preferencias, adecuado para prototipos de atención al usuario donde se prioriza la seguridad de las respuestas.
- Moderación y filtrado de contenido: al estar entrenado con un enfoque "Safe DPO", puede emplearse como capa de generación controlada en aplicaciones donde se requiere evitar respuestas dañinas, combinado con filtros externos.
- Generación de respuestas en entornos de bajo presupuesto: con 8 B de parámetros y licencia Apache 2.0, es viable desplegarlo en infraestructura propia o en GPUs de consumo mediante cuantización, aunque las cuantizaciones no están publicadas en el repo.
- Investigación en alineación: sirve como punto de partida para estudiar el efecto de DPO orientado a seguridad sobre un modelo instructivo de 8 B, comparando con la variante base.
- Fine-tuning posterior: al ser Apache 2.0 y estar en safetensors, puede reentrenarse con Unsloth/TRL para dominios específicos (soporte técnico, documentación, etc.) sin restricciones de licencia comercial.
- Evaluación de modelos en pipelines de TGI: al ser compatible con text-generation-inference y endpoints de Hugging Face, puede integrarse en servicios de inferencia estándar para pruebas A/B frente a otros modelos de 8 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos más overhead de activaciones y KV cache (el repo ocupa 16,1 GB en safetensors), por lo que se necesitan del orden de 18-20 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto limitado; para contextos largos se recomienda A100/H100.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con contexto moderado; en GPUs de 16 GB o menos sería necesario cuantizar (no se publican cuantizaciones oficiales, pero al ser arquitectura Llama es compatible con GGUF/AWQ generados por herramientas estándar).
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints de Hugging Face; por arquitectura Llama, es compatible con llama.cpp, Ollama y vLLM, aunque no están documentados oficialmente en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kanana 1.5 8B Instruct 2505 Safe DPO (este) | ~8,03 B | No disponible | Apache 2.0 | Hugging Face (JisungH) |
| Kanana 1.5 8B Instruct (base, Kakao) | ~8 B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Kakao) |
| Llama 3.1 8B Instruct | ~8 B | 128 K (según documentación pública de Meta) | Llama 3.1 Community License | Hugging Face (Meta) |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la información proporcionada en esta búsqueda; verifíquense en sus respectivas model cards. No se dispone de benchmarks comparativos para este modelo.

## Limitaciones y advertencias

- La model card es una plantilla genérica de Unsloth y no documenta datos de entrenamiento, composición del dataset ni metodología del DPO de seguridad; la alineación "Safe" no está cuantificada.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones largas.
- El campo base_model apunta al propio repositorio, lo que genera ambigüedad sobre la cadena real de fine-tuning y dificulta la trazabilidad.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de la familia Kanana conviene verificar las condiciones de la variante base original de Kakao.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación externa.
- No se publican cuantizaciones oficiales; cualquier despliegue en GPU de consumo requerirá generar cuantizaciones propias y validar su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/JisungH/kanana-1.5-8b-instruct-2505-Safe-DPO
- Unsloth (repositorio citado en la model card): https://github.com/unslothai/unsloth
- TRL de Hugging Face (mencionado en la model card): no se proporciona URL en la información disponible.
