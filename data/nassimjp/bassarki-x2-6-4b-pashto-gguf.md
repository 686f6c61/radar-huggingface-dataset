# nassimjp/Bassarki-X2.6-4B-Pashto-GGUF

## Resumen

Bassarki-X2.6-4B-Pashto-GGUF es una distribucion en formato GGUF del modelo Chatak-Bassarki-X2.6-4B, un modelo de lenguaje de aproximadamente 4.100 millones de parametros orientado a la lengua pastun (pashto). El repositorio lo publica el usuario nassimjp en Hugging Face y la conversion a GGUF se ha realizado con la herramienta Unsloth, lo que indica que el modelo esta pensado para su ejecucion local mediante llama.cpp y herramientas compatibles.

El modelo se presenta como conversacional y esta empaquetado en dos variantes de cuantizacion: F16 (16 bits) y Q4_K_M (4 bits, metodo K-quant medio). El tamano total del repositorio es de 10,8 GB, coherente con la presencia de la version F16 completa junto a la cuantizada. No se dispone de informacion publica sobre la arquitectura interna, el proceso de entrenamiento, el dataset utilizado ni la licencia de uso.

La relevancia de esta ficha es limitada por la escasez de datos verificables: se trata de un modelo de nicho linguistico (pashto), con cero descargas y cero likes en el momento de la consulta, y sin model card tecnica mas alla de las instrucciones de uso con llama.cpp. Aun asi, se documenta lo disponible para que desarrolladores e investigadores puedan evaluar su idoneidad con las advertencias correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 4.112.079.360 (~4,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y Q4_K_M (archivos GGUF incluidos) |
| Idiomas soportados | no disponible (el nombre sugiere pastun; sin confirmar en la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base original, segun el dato de parametros) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la model card disponible. El dato de parametros totales (4.112.079.360) proviene de los safetensors del modelo base, lo que sugiere una arquitectura de transformer decoder-only de aproximadamente 4 B de parametros, pero no se confirma el tipo exacto (atencion completa, GQA, MoE u otra variante).

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO o SFT, ni innovaciones tecnicas especificas. La unica informacion tecnica verificable es el proceso de conversion a GGUF mediante Unsloth y la disponibilidad de dos archivos cuantizados (F16 y Q4_K_M) para su uso con llama.cpp. Se desconoce si el modelo base Chatak-Bassarki-X2.6-4B tiene model card propia con estos detalles.

## Capacidades

- Generacion de texto conversacional: la model card lo etiqueta como "conversational" y proporciona ejemplos de uso con `llama-cli` y `--jinja`, lo que indica soporte de plantillas de chat.
- Soporte de plantilla Jinja para formateo de conversaciones multi-turno.
- Compatibilidad con llama.cpp y llama-cpp, incluyendo la variante multimodal `llama-mtmd-cli` (aunque no se confirma que el modelo tenga capacidad de vision; el ejemplo es generico para modelos multimodales).
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`), lo que sugiere despliegue en infraestructuras tipo Inference Endpoints.
- Capacidades multilingues: no confirmadas; el nombre apunta a pastun, pero no hay declaracion explicita de idiomas en la model card.
- Tool calling, function calling, razonamiento multi-paso, modo thinking, vision o audio: no disponible.

## Casos de uso

- Procesamiento de texto en pastun: el modelo puede emplearse para tareas de generacion y comprension de texto en pastun, un idioma con poca cobertura en modelos abiertos, lo que lo hace util para proyectos de preservacion linguistica o atencion a comunidades pastunohablantes. La idoneidad real depende de evaluacion empirica, ya que no hay benchmarks publicados.
- Despliegue local en hardware de consumo: con la cuantizacion Q4_K_M (aproximadamente 2,5-3 GB de pesos), el modelo puede ejecutarse en GPUs consumer o incluso en CPU mediante llama.cpp, lo que facilita prototipado sin infraestructura dedicada.
- Chatbot conversacional de bajo coste: gracias al formato GGUF y la plantilla Jinja, puede integrarse en aplicaciones de chat locales con llama.cpp u Ollama (si se importa el GGUF) para asistentes de nicho linguistico.
- Investigacion en modelos de baja resource language: util como punto de partida para estudiar el rendimiento de modelos de ~4 B en idiomas de bajos recursos, comparando con alternativas multilingues.
- Fine-tuning posterior: al ser un GGUF derivado de un modelo base de 4 B, puede servir como referencia para experimentos de cuantizacion y evaluacion de perdida de calidad entre F16 y Q4_K_M.
- Pruebas de integracion con endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo en plataformas de inferencia gestionada para validar latencia y throughput en escenarios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: F16 requiere aproximadamente 8,2 GB solo para pesos (4,1 B x 2 bytes), mas overhead de contexto; Q4_K_M requiere aproximadamente 2,5-3 GB para pesos.
- GPU recomendadas: para F16, una GPU con 12-16 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, A10); para Q4_K_M, una GPU con 6-8 GB (RTX 3060, RTX 4060, GTX 1660 Super).
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 8 GB o mas usando Q4_K_M; en F16 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cpp-python, Ollama (previa importacion del GGUF), y potencialmente vLLM con soporte GGUF (no confirmado para esta arquitectura). Tambien compatible con endpoints segun el tag.
- Latencia y throughput estimados: no disponible; dependera del hardware y de la longitud de contexto, que se desconoce.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable. El modelo pertenece a la categoria de modelos de ~4 B de parametros orientados a un idioma especifico (pastun), y no se han publicado benchmarks ni especificaciones de contexto que permitan compararlo con alternativas como Qwen2.5-3B, Llama-3.2-3B o Gemma-2-2B. Se indica "no disponible" en lugar de especular.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bassarki-X2.6-4B-Pashto-GGUF | ~4,1 B | no disponible | no disponible | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan datos de entrenamiento, arquitectura, contexto ni evaluacion, lo que impide validar su calidad de forma rigurosa.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; se recomienda contactar con el autor antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: sin benchmarks ni evaluacion, no hay evidencia sobre la fiabilidad de las respuestas; en idiomas de bajos recursos el riesgo suele ser elevado.
- Idiomas no confirmados: aunque el nombre indica pastun, no hay declaracion oficial de cobertura linguistica; el rendimiento en otros idiomas es desconocido.
- Contexto desconocido: no se puede planificar el uso en conversaciones largas o documentos extensos sin conocer la ventana de contexto.
- Modelo de nicho con cero adopcion: cero descargas y cero likes en el momento de la consulta, sin comunidad que reporte errores o mejoras.
- La variante Q4_K_M introduce perdida de precision respecto a F16; no hay datos sobre la degradacion de calidad.
- El ejemplo de `llama-mtmd-cli` en la model card es generico y no implica que el modelo tenga capacidad multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nassimjp/Bassarki-X2.6-4B-Pashto-GGUF
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado): no se proporciona enlace en la model card; el proyecto esta en https://github.com/ggml-org/llama.cpp
- Modelo base Chatak-Bassarki-X2.6-4B: no se proporciona enlace en la informacion disponible.
