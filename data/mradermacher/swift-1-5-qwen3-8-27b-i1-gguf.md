# mradermacher/Swift-1.5-Qwen3.8-27b-i1-GGUF

## Resumen

Swift-1.5-Qwen3.8-27b-i1-GGUF es la versión cuantizada con GGUF del modelo ukisai/Swift-1.5-Qwen3.8-27b, un modelo de lenguaje de 27.320 millones de parámetros construido sobre la arquitectura Qwen3.8. El trabajo de cuantización corre a cargo de mradermacher, que publica tanto cuantizaciones estáticas como dinámicas (imatrix) en formato GGUF para su uso con llama.cpp y herramientas compatibles. El modelo base está orientado a razonamiento eficiente en tokens ("efficient-thinking", "token-efficient") y a tareas de terminal (terminal-bench), según las etiquetas del autor original.

El modelo resuelve el problema de desplegar un modelo de razonamiento de ~27B en hardware de consumo o en entornos con VRAM limitada: las cuantizaciones i1 disponibles van desde 11,0 GB (i1-Q2_K) hasta 22,5 GB (i1-Q6_K), lo que permite ejecutarlo en GPU de 16-24 GB o incluso en configuraciones de CPU+RAM. La inclusión de un archivo imatrix permite además generar cuantizaciones propias con mejor calidad por bit.

Es relevante ahora porque combina tres tendencias: modelos de razonamiento con control de coste en tokens, cuantizaciones de alta calidad (i1 con imatrix) y compatibilidad con endpoints y pipelines de inferencia local. La licencia es swift-open-license-1.0, una licencia personalizada que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8; transformador denso, sin confirmación de detalles) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (y equivalentes estáticos en el repo hermano) |
| Idiomas soportados | en (inglés) |
| Licencia | swift-open-license-1.0 |
| Formato de pesos | GGUF (imatrix / i1); repo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos en la información proporcionada más allá de la denominación Qwen3.8 y las etiquetas del modelo base ("reasoning", "efficient-thinking", "token-efficient", "post-training", "terminal-bench"). Esto sugiere un transformador denso derivado de la familia Qwen3, afinado mediante post-entrenamiento para reducir el consumo de tokens en razonamiento y optimizado para tareas de terminal y agentes. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO.

La innovación destacable de esta publicación concreta es la cuantización i1 con imatrix: el archivo imatrix (0,1 GB) permite generar cuantizaciones ponderadas de mayor calidad que las estáticas equivalentes. El autor indica que IQ3_XXS suele ser mejor que Q2_K, e IQ3_XS mejor que Q3_K_S, y que i1-IQ3_S supera a Q3_K*. No hay información sobre decodificación especulativa, atención lineal u otras técnicas internas.

## Capacidades

- Generación de texto conversacional en inglés, con soporte para diálogos multi-turno.
- Razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), orientado a reducir coste de inferencia.
- Tareas de terminal y agentes (terminal-bench), según las etiquetas del modelo base.
- Capacidad de visión: el autor indica que es un modelo de visión y que los archivos mmproj, si existen, están en el repositorio estático.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistente de razonamiento local en estaciones de trabajo con GPU de 24 GB: usando i1-Q4_K_M (16,9 GB) se obtiene un equilibrio razonable entre calidad y velocidad para tareas de análisis y resolución de problemas en inglés.
- Automatización de tareas de terminal y DevOps: el modelo está afinado para terminal-bench, por lo que puede emplearse en agentes que interpretan salidas de shell y proponen comandos, con validación humana.
- Despliegue en CPU con llama.cpp: las cuantizaciones i1-Q2_K (11,0 GB) e i1-IQ3_S (12,7 GB) permiten ejecución en máquinas sin GPU dedicada, a costa de menor calidad.
- Generación de cuantizaciones propias: el archivo imatrix permite a equipos con requisitos específicos de tamaño o calidad producir sus propios GGUF ponderados.
- Prototipado de agentes multi-paso en inglés: el enfoque "efficient-thinking" reduce el gasto de tokens en cadenas de razonamiento, lo que abarata iteraciones de agente.
- Evaluación comparativa de cuantizaciones: útil para investigadores que miden la degradación de calidad entre Q2_K, IQ3 y Q6_K sobre un mismo modelo base.
- Integración en pipelines de inferencia local con endpoints compatibles (tag endpoints_compatible) para pruebas de concepto sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): ~11 GB (i1-Q2_K), ~12,7-13,6 GB (i1-IQ3_S / Q3_K_M), ~15,4-16,9 GB (i1-IQ4_XS / Q4_K_M), ~19,1-19,6 GB (i1-Q5_K_S / Q5_K_M), ~22,5 GB (i1-Q6_K).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M a Q6_K; RTX 4080/3090 (16-24 GB) para Q4_K_S e IQ4_XS; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, desde i1-Q2_K en tarjetas de 12 GB (con margen ajustado) hasta i1-Q6_K en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), y servidores compatibles con endpoints; no se indica soporte nativo de vLLM o TGI para esta cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27b-i1-GGUF | 27,3B | no disponible | swift-open-license-1.0 | GGUF | Cuantización i1 con imatrix |
| Swift-1.5-Qwen3.8-27b-GGUF (estático) | 27,3B | no disponible | swift-open-license-1.0 | GGUF | Mismo modelo, cuantizaciones estáticas |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | 27,3B | no disponible | swift-open-license-1.0 | safetensors | Pesos completos, requiere más VRAM |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Licencia: swift-open-license-1.0 es una licencia personalizada ("other"); es imprescindible revisar el texto en el repositorio base antes de cualquier uso comercial.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de modelos de razonamiento.
- Sesgos: no documentados en la información proporcionada.
- Calidad por cuantización: las cuantizaciones Q2_K y Q3_K_S degradan la calidad; el propio autor recomienda alternativas IQ del mismo tamaño.
- Visión: los archivos mmproj no están en este repositorio, sino en el estático; la capacidad de visión no está confirmada para esta cuantización concreta.
- Contexto: la longitud de contexto no se especifica; conviene verificarla en el repositorio base antes de diseñar aplicaciones con ventanas largas.
- Tool calling y agentes: no confirmados explícitamente; validar antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Swift-1.5-Qwen3.8-27b-i1-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Swift-1.5-Qwen3.8-27b-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Swift-1.5-Qwen3.8-27b-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
