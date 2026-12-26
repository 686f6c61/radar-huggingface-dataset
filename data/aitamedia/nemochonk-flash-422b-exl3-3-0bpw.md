# aitamedia/NemoChonk-Flash-422B-EXL3-3.0bpw

## Resumen
NemoChonk-Flash-422B-EXL3-3.0bpw es una cuantización EXL3 a 3,0 bits por peso del modelo Mistral 5 Flash 422B (denominado NemoChonk-Flash-422B-A24B), un modelo de arquitectura Mistral Large 5 con torre de visión de la familia Pixtral y mecanismo de decodificación especulativa MTP (multi-token prediction). El paquete lo publica el usuario aitamedia y combina pesos cuantizados por Mia-AiLab con la torre de visión oficial (276 tensores) y los metadatos MTP verificados que la distribución original entregaba incompletos o ausentes.

El modelo resuelve el problema de servir un modelo de 422B parámetros en hardware modesto: con cuantización de 3,0 bpw el repositorio ocupa 175,6 GB, lo que permite cargarlo en dos GPU NVIDIA DGX Spark GB10 con tensor parallelism 2. Es relevante porque añade capacidades de visión funcionales y decodificación especulativa verificada sin requerir post-procesado por parte del usuario, algo poco habitual en cuantizaciones comunitarias de modelos grandes.

La información disponible procede de la model card del autor y no incluye datos detallados de entrenamiento, idiomas soportados ni resultados de benchmarks estándar, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral Large 5 con torre de visión Pixtral y MTP (multi-token prediction) |
| Parametros totales | 422B (según denominación del modelo; alcance del recuento sin verificar) |
| Parametros activos | A24B (según denominación del modelo; no especificado como MoE en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.0bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-research-license (license: other) |
| Formato de pesos | safetensors (EXL3 quantized) |

## Arquitectura y entrenamiento
El modelo base es Mistral 5 Flash 422B, de arquitectura Mistral Large 5, con nomenclatura A24B que sugiere 24B parámetros activos sobre 422B totales, aunque la model card no detalla explícitamente la configuración MoE. Incluye una torre de visión de la familia Pixtral integrada mediante `vision-tower.safetensors` (276 tensores, byte-exact del release oficial) y metadatos de visión en `params.json`. Dispone de una capa de draft MTP en `model-mtp.safetensors` con hash sha256 `dce873752f689a5af6b3bc41c4d66daa0c5c4cd4c0703a3bdc71633a35223816`, ya corregida en este paquete.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición del corpus, ni sobre si se aplicó RLHF, DPO u otras técnicas de alineamiento. La cuantización EXL3 a 3,0 bpw fue realizada por Mia-AiLab; el empaquetado de la torre de visión y las herramientas de injerto/migración son trabajo del autor del repositorio.

## Capacidades
- Generación de texto y razonamiento (modelo base Mistral 5 Flash).
- Capacidad de visión funcional: entrada de imagen y salida de respuesta correcta verificada (aproximadamente 250 tokens por imagen de 400 px).
- Decodificación especulativa mediante capa draft MTP de profundidad 3.
- Reutilización completa de caché de prefijo en conversaciones multi-turno.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Soporte de audio: no disponible.

## Casos de uso
- Análisis de imágenes en producción: la torre de visión Pixtral integrada permite procesar fotos y responder preguntas sobre ellas sin post-procesado, con un coste aproximado de 250 tokens por imagen de 400 px.
- Asistentes conversacionales multi-turno: la reutilización completa de caché de prefijo reduce la latencia en turnos cacheados a aproximadamente 4 ms, adecuado para diálogos con contexto compartido largo.
- Generación de texto a alta velocidad en hardware compacto: con decodificación MTP se alcanzan 38-40 tok/s en prosa (picos de 47 tok/s) sobre 2x DGX Spark GB10 con TP2, útil para servir modelos grandes en clústeres de nodos pequeños.
- Procesamiento de documentos con imágenes: combinación de visión y texto para extraer información de capturas, diagramas o documentos escaneados en pipelines automatizados.
- Investigación con modelos de 422B en entornos limitados: la cuantización a 3,0 bpw permite explorar un modelo de escala empresarial en GPUs consumer o nodos de memoria unificada sin acceso a hardware de datacenter.
- Despliegue en DGX Spark con runbook: el repositorio `sparkrun-recipes` incluye contenedor, runbook de serving y herramientas de migración para el paquete base text-only, facilitando la puesta en producción en este hardware concreto.
- Evaluación de decodificación especulativa: los metadatos MTP verificados permiten estudiar el impacto del drafting en throughput real sin tener que reparar manualmente la distribución.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de serving medidas en 2x NVIDIA DGX Spark GB10 (TP2, draft de profundidad 3):

| Metrica | Valor |
|---|---|
| Velocidad de decodificación (prosa, MTP) | 38-40 tok/s |
| Picos de decodificación | 47 tok/s |
| Prefill (escalera de grafos 256 filas) | 1.200-1.350 tok/s |
| Turnos cacheados | ~4 ms |
| Coste de visión | ~250 tokens por imagen de 400 px |

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 175,6 GB en disco; no se proporciona la VRAM exacta de carga en memoria. Con 3,0 bpw sobre 422B params, el peso teórico ronda los 158 GB más overhead, pero el dato no está confirmado en la información disponible.
- GPU recomendadas (medidas por el autor): 2x NVIDIA DGX Spark GB10 con tensor parallelism 2 (TP2) y capa draft MTP de profundidad 3.
- GPU consumer: no se confirma compatibilidad con GPU consumer individuales; el autor solo reporta despliegue en DGX Spark GB10.
- Opciones de despliegue: la model card enlaza el runbook, contenedor y herramientas en `github.com/styles01/sparkrun-recipes`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput medidos: 38-47 tok/s en decodificación, 1.200-1.350 tok/s en prefill, ~4 ms por turno cacheado en la configuración 2x DGX Spark.

## Comparativa con modelos similares
No se dispone de una comparativa cuantitativa fiable en la información proporcionada, ya que no hay resultados de benchmarks ni especificaciones completas del modelo base más allá de la denominación Mistral 5 Flash 422B.

| Modelo | Parametros | Contexto | Licencia | Formato | Vision |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-EXL3-3.0bpw | 422B (A24B) | no disponible | mistral-research-license | safetensors EXL3 | Sí (Pixtral) |
| Mistral 5 Flash 422B base | 422B (A24B) | no disponible | mistral-research-license | no disponible | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia: los pesos están sujetos a la mistral-research-license; el uso comercial no está permitido sin los términos aceptados para los pesos del modelo base.
- Estado del repo: 0 descargas y 0 likes en el momento de la ficha; es un paquete recién publicado (creado y actualizado el 2026-12-26) sin validación comunitaria.
- Alcance del recuento de parámetros sin verificar, según la metadata de Hugging Face.
- No se especifican idiomas soportados, longitud de contexto ni técnicas de alineamiento, lo que impide estimar sesgos y capacidades multilingües.
- No hay resultados de benchmarks estándar publicados; el rendimiento solo está avalado por mediciones del propio autor en hardware específico (2x DGX Spark GB10).
- La cuantización EXL3 a 3,0 bpw introduce pérdida de precisión respecto a los pesos originales; no se han publicado evaluaciones de degradación frente al modelo base.
- La model card advierte que el paquete original entregaba la torre de visión y los metadatos MTP incompletos o rotos; este paquete los corrige, pero es necesario seguir el runbook para garantizar la integración correcta.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/aitamedia/NemoChonk-Flash-422B-EXL3-3.0bpw
- Repositorio de runbook, contenedor y herramientas de injerto/migración: https://github.com/styles01/sparkrun-recipes
- Modelo base y licencia: Mistral 5 Flash 422B (referenciado en la model card; enlace directo no disponible)
