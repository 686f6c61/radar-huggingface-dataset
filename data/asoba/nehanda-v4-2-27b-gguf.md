# asoba/nehanda-v4.2-27b-GGUF

## Resumen

Nehanda-v4.2-27B-GGUF es la exportación cuantizada en formato GGUF del modelo asoba/nehanda-v4.2-27b, un modelo de lenguaje causal de 27.320.697.856 parámetros orientado a la síntesis de evidencia con disciplina epistémica. Lo publica el usuario asoba en Hugging Face bajo licencia Apache 2.0 y está pensado para inferencia local con llama.cpp y aplicaciones compatibles, sin necesidad de infraestructura en la nube.

El modelo está especializado en una tarea muy concreta: leer registros de fuentes ordenados por credibilidad y redactar una tesis basada en hechos que corrija premisas falsas, pondere las fuentes según su fiabilidad, preserve los conflictos no resueltos y declare explícitamente cuándo las fuentes no contienen la respuesta. Esta exportación es solo de texto y se sirve mediante el servidor compatible con OpenAI de llama.cpp.

La relevancia actual reside en su enfoque de despliegue soberano: parte de una base abliterada, se distribuye en cuantización Q4_K_M para caber en una única GPU de estación de trabajo o en una máquina con memoria unificada, y evita depender de API externas para flujos de investigación y RAG.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (transformer), exportación GGUF |
| Parámetros totales | 27.320.697.856 (27B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento con 2.048 tokens (etapas 1, 2 y 5) y 4.096 tokens (etapas 3 y 4); en servicio se recomienda `-c 8192` |
| Tipos de cuantización | Q4_K_M (principal); el repositorio incluye también Q3_K_L según las etiquetas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors 16 bits en el repositorio base) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 27B parámetros derivado de la línea base `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, sobre la que se aplicó un currículo de cinco etapas de QLoRA con SFT y DPO, con el adaptador fusionado posteriormente. La versión GGUF se exportó desde el checkpoint fusionado de 16 bits mediante `save_pretrained_gguf(..., "q4_k_m")` de Unsloth.

El entrenamiento se realizó con secuencias de hasta 2.048 tokens en las etapas 1, 2 y 5, y de hasta 4.096 tokens en las etapas 3 y 4. El formato de entrenamiento es texto plano con estructura `### Task` / `### Response`, sin plantilla de chat y sin token BOS. La card indica que la decodificación con etiquetas think puede desactivarse mediante `--chat-template-kwargs '{"enable_thinking": false}'`. No se detallan el número total de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto orientada a síntesis de evidencia y redacción de tesis basadas en hechos.
- Disciplina epistémica: corrige premisas falsas o no soportadas antes de responder y separa lo conocido, lo inferido y lo desconocido.
- Síntesis RAG ponderada por credibilidad: prioriza evidencia más fuerte sobre priors débiles y cita títulos de fuentes en línea entre corchetes.
- Preservación explícita de conflictos entre fuentes, indicando qué evidencia es más fuerte y por qué.
- Abstención declarada cuando las fuentes no contienen la respuesta.
- Soporte de modo de razonamiento con etiquetas think, desactivable por configuración.
- Compatibilidad con la API de Completions (formato de entrenamiento) y de Chat Completions (OpenAI-compatible) de llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin capacidades de visión: la exportación es solo de texto y no incluye proyector visual.

## Casos de uso

- Investigación profunda y síntesis de noticias: el modelo recibe un bloque de fuentes ordenadas por credibilidad y produce una tesis que cita títulos en corchetes y preserva los conflictos, adecuado para informes de analistas que necesitan trazabilidad de fuentes.
- Sistemas RAG de ámbito económico o regulatorio: al ponderar la credibilidad de cada registro y abstenerse cuando la evidencia es insuficiente, reduce el riesgo de respuestas inventadas en dominios con datos sensibles.
- Verificación de premisas en atención al usuario especializada: el modelo corrige afirmaciones incorrectas antes de responder, útil en soporte técnico o financiero donde el usuario parte de una premisa errónea.
- Despliegue local soberano en estaciones de trabajo: con Q4_K_M cabe en una GPU única o en máquinas de memoria unificada, lo que permite operar flujos de investigación sin enviar datos a terceros.
- Integración en clientes propietarios vía API compatible con OpenAI: la card menciona los clientes Zorora y PVInsight operando contra el modelo de precisión completa con temperatura 0,1 y 1.024 tokens máximos, configuración reproducible en la versión GGUF.
- Análisis de conflictos documentales: en casos de fuentes que discrepan en cifras o conclusiones, el modelo presenta ambas posiciones con sus pesos de credibilidad en lugar de forzar una respuesta única.
- Evaluación e investigación sobre comportamiento abliterado: al partir de una base abliterada, sirve para estudiar dinámicas de rechazo y disciplina epistémica en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica que no reporta puntuaciones de evaluación.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 32,9 GB; un archivo Q4_K_M de 27B se sitúa típicamente en torno a 16-17 GB de pesos, más overhead de contexto KV. La card no publica cifras exactas por archivo.
- GPU recomendadas: la card indica que la exportación de 4 bits está pensada para caber en una única GPU de estación de trabajo o en una máquina de memoria unificada. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no se confirma compatibilidad con GPU de consumo concretas; depende del tamaño exacto del archivo Q4_K_M y de la longitud de contexto configurada.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`), LM Studio, Jan y Ollama (`ollama run hf.co/asoba/nehanda-v4.2-27b-gguf:Q4_K_M`). Para pesos de precisión completa, Transformers o vLLM sobre el repositorio base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no está verificado.
- La longitud de contexto de entrenamiento es de 2.048-4.096 tokens; servir con `-c 8192` deja margen para fuentes y respuesta, pero no hay evidencia de generalización más allá de lo entrenado.
- El formato de entrenamiento es texto plano `### Task` / `### Response` sin plantilla de chat ni BOS; usar la API de Chat Completions puede degradar la fidelidad respecto al formato original.
- El modelo parte de una base abliterada, lo que elimina restricciones de rechazo heredadas; esto implica que el operador asume la responsabilidad de filtrado y moderación en producción.
- Riesgo de sesgo y de alucinación no cuantificado en la información disponible; la disciplina epistémica es una propiedad declarada por el autor, no verificada con métricas públicas.
- Idiomas soportados no disponibles; no se puede asumir un rendimiento multilingüe homogéneo.
- Licencia Apache 2.0 permite uso comercial, pero la base abliterada y la procedencia de los datos de entrenamiento no se detallan.
- La exportación es solo de texto; no hay soporte de visión ni de audio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/asoba/nehanda-v4.2-27b-GGUF
- Modelo base (16 bits): https://huggingface.co/asoba/nehanda-v4.2-27b
- Línea base abliterada: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
