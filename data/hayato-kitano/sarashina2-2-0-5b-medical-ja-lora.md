# hayato-kitano/sarashina2.2-0.5b-medical-ja-lora

## Resumen

sarashina2.2-0.5b-medical-ja-lora es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base sbintuitions/sarashina2.2-0.5b-instruct-v0.1, desarrollado por el autor independiente hayato-kitano. El adaptador especializa un modelo japonés de 0,5 mil millones de parámetros en dominio médico mediante entrenamiento sobre el corpus ApolloCorpus-ja, un conjunto de datos de preguntas y respuestas médicas en japonés derivado de una traducción automática de un corpus médico en inglés.

El modelo resuelve el problema de adaptar un LLM pequeño y de propósito general a terminología y estilo de respuesta médicos en japonés sin necesidad de reentrenar el modelo completo, manteniendo el coste computacional muy bajo (entrenamiento en una GPU T4 de Google Colab en aproximadamente 52 minutos). Es relevante como pieza de un proyecto de verificación técnica (sarashina-medical-rag-lab) que compara respuestas antes y después del ajuste combinadas con generación aumentada por recuperación (RAG).

Se trata de un artefacto de investigación, no de un producto clínico: el propio autor advierte explícitamente que no debe usarse para diagnóstico, prescripción ni consejo médico a pacientes reales. El adaptador ocupa un repositorio de tamaño prácticamente nulo (0,0 GB, solo los pesos LoRA) y se distribuye bajo licencia Apache 2.0, mientras que el modelo base usa licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base sarashina2.2-0.5b-instruct); adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | No disponible (modelo base de 0,5B; el adaptador añade ~10,08 millones de parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (longitud máxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantización estándar de transformers, pero no se documenta) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 (adaptador); MIT (modelo base); Apache 2.0 (dataset ApolloCorpus-ja) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT y TRL sobre el modelo base sarashina2.2-0.5b-instruct-v0.1, un transformer decoder-only de 0,5 mil millones de parámetros. El ajuste LoRA emplea rango r=16, alpha=32 y dropout de 0,05, aplicado a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, lo que da un total de aproximadamente 10,08 millones de parámetros entrenables.

El entrenamiento consistió en SFT sobre 4.500 ejemplos de entrenamiento y 250 de validación extraídos de ApolloCorpus-ja tras un filtrado de calidad. Se realizaron 2 épocas con tasa de aprendizaje 2e-4 (programación cosine con warmup del 3%), batch de 8 con acumulación de gradiente de 2, longitud máxima de 1024 tokens y precisión fp16, en una GPU T4 de Google Colab durante unos 52 minutos. Los resultados de entrenamiento reportados son train loss de 1,992, eval loss final de 2,007 (partiendo de 2,137) y eval token accuracy final de 0,606. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en japonés con estilo de respuesta médica.
- Respuesta a preguntas de salud y hábitos de vida (el ejemplo de la model card es una consulta sobre hábitos para la hipertensión).
- Ajuste al formato de chat mediante plantilla de conversación (apply_chat_template) del modelo base.
- Integración con pipelines RAG para fundamentar respuestas en documentos recuperados.
- Capacidad de comparación antes/después del ajuste dentro del proyecto de laboratorio del autor.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al japonés según la metadata del modelo.

## Casos de uso

- Investigación comparativa de RAG en dominio médico: el adaptador sirve para medir la diferencia de calidad entre respuestas del modelo base y del modelo ajustado cuando ambos reciben los mismos documentos recuperados, que es precisamente el objetivo del proyecto sarashina-medical-rag-lab.
- Prototipado de asistentes de educación sanitaria en japonés: para generar explicaciones divulgativas sobre hábitos saludables o terminología médica básica en entornos de demostración, nunca para consejo clínico real.
- Evaluación de técnicas de ajuste eficiente (LoRA/SFT): como caso de referencia reproducible de bajo coste (una T4, menos de una hora) para estudiar el efecto del ajuste en un modelo de 0,5B.
- Generación de respuestas de referencia en conjuntos de evaluación médicos en japonés: útil para construir pares de comparación en tareas de anotación o evaluación automática.
- Filtrado y clasificación de consultas médicas en japonés: el modelo puede reescribir o reformular preguntas de usuarios para mejorar la recuperación en un sistema RAG.
- Docencia y experimentación con PEFT: ejemplo didáctico de cómo aplicar LoRA con TRL sobre un modelo japonés pequeño, con hiperparámetros y métricas documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| train loss | 1,992 |
| eval loss (inicio) | 2,137 |
| eval loss (final) | 2,007 |
| eval token accuracy (final) | 0,606 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en bf16 requiere del orden de 1-2 GB de VRAM, más el adaptador LoRA (unos 40 MB en fp16); con overhead de activaciones y KV cache, cabe holgadamente en 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el propio autor entrenó en una T4 de Google Colab, lo que confirma que la inferencia es viable en hardware modesto.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes; también en CPU con cuantización del modelo base (no documentada para el adaptador).
- Opciones de despliegue: transformers + PEFT (ruta documentada en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador y requerirían fusionar el LoRA con el modelo base previamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada. Como referencia estructural, el adaptador se apoya en el modelo base sarashina2.2-0.5b-instruct-v0.1 (0,5B, licencia MIT, japonés), y su categoría funcional es la de adaptadores LoRA médicos en japonés de pequeño tamaño. No se conocen en la información disponible alternativas comparables con métricas verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sarashina2.2-0.5b-medical-ja-lora | 0,5B base + ~10M adaptador | No disponible | Apache 2.0 (adaptador) / MIT (base) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente de verificación técnica: el autor prohíbe explícitamente su uso para diagnóstico, prescripción, decisiones de tratamiento individuales o consejo médico a pacientes reales.
- Riesgo elevado de alucinación: al tratarse de un modelo de 0,5B, la probabilidad de generar información médica incorrecta es alta; se recomienda su uso únicamente junto con RAG y documentos de respaldo.
- Calidad de los datos de entrenamiento: ApolloCorpus-ja es una traducción automática de un corpus médico en inglés, por lo que puede contener errores de traducción e imprecisiones clínicas.
- Síntomas urgentes: no debe emplearse para responder a cuadros de urgencia como dolor torácico o alteración del nivel de conciencia.
- Cobertura lingüística limitada al japonés; no se documenta rendimiento en castellano ni en otros idiomas.
- Longitud de contexto efectiva limitada por el entrenamiento a 1024 tokens; no se documenta la ventana nativa del modelo base.
- Licencia: el adaptador es Apache 2.0 y el modelo base MIT, lo que permite uso comercial del artefacto, pero las advertencias médicas y la calidad de los datos hacen desaconsejable cualquier uso en producción sanitaria.
- Sesgos: no se documentan análisis de sesgos demográficos, de género ni geográficos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hayato-kitano/sarashina2.2-0.5b-medical-ja-lora
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b-instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/kunishou/ApolloCorpus-ja
- Repositorio del proyecto: https://github.com/hayato-kitano/sarashina-medical-rag-lab
