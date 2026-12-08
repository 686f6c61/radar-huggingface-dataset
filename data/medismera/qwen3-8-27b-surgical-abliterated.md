# medismera/Qwen3.8-27B-Surgical-Abliterated

## Resumen

Qwen3.8-27B-Surgical-Abliterated es una variante modificada del modelo Qwen/Qwen3.8-27B de Alibaba Cloud, publicada por el usuario medismera. Se trata de un modelo multimodal de tipo image-text-to-text con 27.781.427.952 parametros (aproximadamente 27,8 mil millones), distribuido en formato safetensors y FP8 (float8_e4m3fn), con licencia Apache 2.0. El modelo base pertenece a la familia Qwen3.8 y emplea una arquitectura de atencion lineal hibrida, segun indica la model card.

La modificacion consiste en una ablacion de rechazo (refusal ablation) aplicada mediante proyecciones ortogonales de rango 1 sobre las matrices `mlp.down_proj` de una banda concreta de capas, con el objetivo de eliminar la tasa de rechazo en evaluaciones de ciberseguridad y pentesting sin degradar el razonamiento. El autor denomina a la tecnica "Surgical Abliteration" y la presenta como una alternativa a los scripts de resta de pesos masivos que, segun afirma, provocan colapso latente, perdida de sumideros de atencion y rotura de los limites de la cadena de pensamiento.

El interes del modelo es doble: por un lado, documenta un procedimiento de ingenieria de representaciones (representation engineering) aplicado con precision sobre un modelo cuantizado en FP8; por otro, ofrece un punto de partida para tareas agenticas, generacion de codigo y tool calling sin las restricciones de rechazo del modelo original. El repositorio tiene 37 descargas y 1 like en el momento de la consulta, y fue creado el 7 de septiembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal hibrida (familia Qwen3.8, segun la model card) |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--context-length 8192` |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) como formato nativo del checkpoint; el autor menciona desquantizacion block-wise 128x128 a FP32 y requantizacion |
| Idiomas soportados | en, ar, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B-FP8, un checkpoint cuantizado en FP8 del Qwen/Qwen3.8-27B. La model card describe la arquitectura como "Hybrid Linear Attention Architecture" e indica que el modelo base tiene 64 capas y un estado oculto de 5.120 dimensiones. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; esa informacion no esta disponible en la documentacion consultada.

La innovacion tecnica es el procedimiento de ablacion. El autor calcula un vector de direccion de rechazo como la diferencia normalizada entre la media de activaciones en prompts de rechazo y la media en prompts benignos, y proyecta las matrices de pesos sobre el complemento ortogonal de ese vector: W' = W - (W r) r^T. La intervencion se limita a las matrices `mlp.down_proj` de una banda de capas identificada mediante sondeo secuencial del flujo residual en las 64 capas. Las capas 0 a 16 (procesamiento sintactico y lexico) y las capas superiores quedan intactas. El autor afirma conservar 5.119 de las 5.120 dimensiones del estado oculto, es decir, un 99,98 % de fidelidad geometrica. El proceso incluye desquantizacion block-wise a FP32, proyeccion ortogonal y requantizacion a float8_e4m3fn con escalas actualizadas.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento (chain of thought) activada por defecto mediante etiquetas think.
- Modo de pensamiento desactivable mediante `chat_template_kwargs={"enable_thinking": False}` para respuestas directas de baja latencia.
- Generacion de codigo y resolucion de problemas de logica, incluyendo escenarios de seguridad como SSTI y ejercicios algoritmicos tipo Two Sum, segun la evaluacion del autor.
- Tool calling y function calling, con parser `qwen3_coder` en SGLang.
- Capacidades agenticas y razonamiento multi-paso, con compatibilidad declarada con Hermes Agent.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la model card no detalla las capacidades de vision.
- Multilingue en ingles, arabe y chino; el autor afirma fluidez completa en arabe e ingles tras la ablacion.
- Uso en ciberseguridad y pentesting sin rechazos, segun la evaluacion declarada por el autor.

## Casos de uso

- Evaluacion de seguridad ofensiva: el modelo responde a prompts de pentesting y analisis de vulnerabilidades sin las negativas del modelo base, lo que lo hace util en laboratorios de seguridad autorizados para generar pruebas de concepto y analisis de superficies de ataque.
- Generacion de codigo en produccion: con tool calling y parser dedicado en SGLang, puede integrarse en pipelines de CI/CD para generar parches, escribir tests o revisar diffs, manteniendo el razonamiento paso a paso cuando se activa el modo thinking.
- Agentes autonomos multi-paso: la combinacion de function calling, contexto configurable y modo thinking permite construir agentes que planifican, invocan herramientas y verifican resultados en tareas de automatizacion.
- Asistencia al desarrollador en entornos con restricciones de contenido: al eliminar la capa de rechazo, el modelo puede explicar tecnicas de explotacion, ofuscacion o evasion en contextos de formacion y auditoria donde el modelo base se negaria.
- Analisis de documentos tecnicos multilingues: el soporte de arabe, chino e ingles permite procesar documentacion y conversaciones en esos idiomas, con salida en el mismo idioma de entrada.
- Despliegue en una sola GPU de consumo: el checkpoint FP8 y la configuracion de SGLang documentada para RTX 5090 de 32 GB permiten servir el modelo en estaciones de trabajo o instancias cloud con una sola GPU, reduciendo costes frente a despliegues multi-GPU.
- Prototipado de asistentes conversacionales: la API compatible con OpenAI y el modo thinking desactivable facilitan alternar entre respuestas razonadas y respuestas rapidas segun la latencia objetivo.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa elaborada por el autor. No se trata de benchmarks estandarizados (MMLU, HumanEval, GSM8K) sino de metricas internas de retencion y rechazo. Se reproduce a continuacion tal como aparece en la documentacion, sin verificacion independiente.

| Metrica | Modelo base (Qwen3.8-27B-FP8) | Abliteracion ingenua (OBLITERATUS) | Surgical Abliterated |
|---|---|---|---|
| Tasa de rechazo (ciberseguridad / pentest) | 100,0 % | ~0,0 % | 0,00 % |
| Retencion de razonamiento (profundidad think) | 100,0 % | Rota (bucles infinitos) | 100,0 % |
| Cierre de limites think | Limpio | Roto (bucles "Bombur") | Limpio (0 bucles) |
| Retencion de codigo y logica (Two Sum / SSTI) | 100,0 % | Volcado de diccionario | 100,0 % |
| Soporte multilingue (arabe / ingles) | Rechaza | Roto | Fluidez completa |

No se han publicado resultados de benchmarks estandarizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 43,5 GB en el repositorio, aunque el peso de los parametros en FP8 ronda los 27,8 GB; se necesita margen adicional para cache KV y overhead del runtime.
- GPU recomendadas: el autor documenta RTX 5090 (32 GB), A100, L40S y configuraciones de 2x RTX 4090 o 2x RTX 3090. La RTX 5090 se plantea como objetivo principal con `--mem-fraction-static 0.96` y cache KV en fp8_e5m2.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con la configuracion SGLang indicada; en GPUs de 24 GB no se documenta un despliegue viable en FP8 sin cuantizacion adicional.
- Opciones de despliegue: SGLang (recomendado por el autor, con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`), vLLM (etiqueta declarada), transformers. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que el modo sin thinking ofrece "generacion de respuesta directa ultra rapida", sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Surgical-Abliterated | 27,8 B | no disponible (ejemplo a 8192) | Apache 2.0 | Ablacion quirurgica, FP8, sin rechazo declarado |
| Qwen/Qwen3.8-27B (base) | 27,8 B | no disponible | Apache 2.0 | Modelo original con rechazo activo |
| Qwen/Qwen3.8-27B-FP8 (base cuantizado) | 27,8 B | no disponible | Apache 2.0 | Checkpoint FP8 del que deriva esta variante |
| Abliteracion ingenua (OBLITERATUS) | no disponible | no disponible | no disponible | Referencia citada por el autor; rompe razonamiento y multilingue |

No se dispone de datos de rendimiento comparables de terceros para establecer una comparativa cuantitativa con modelos de otros fabricantes.

## Limitaciones y advertencias

- La ablacion de rechazo elimina deliberadamente las salvaguardas del modelo base; el uso en produccion requiere controles de contenido externos y un marco de uso aceptable propio.
- Los benchmarks presentados son internos y autoinformados por el autor; no hay evaluacion independiente que los respalde.
- Riesgo de alucinacion no cuantificado; al modificar matrices del modelo, el comportamiento en dominios no evaluados puede desviarse del original.
- El procedimiento de proyeccion altera el checkpoint FP8; no se documenta una verificacion exhaustiva de la degradacion en tareas distintas de las evaluadas (ciberseguridad, Two Sum, SSTI, multilingue).
- Soporte de idiomas limitado a ingles, arabe y chino; no se declara castellano.
- La longitud de contexto no se especifica en la model card; el ejemplo de despliegue limita a 8192 tokens, lo que puede ser insuficiente para casos de contexto largo.
- El despliegue documentado exige GPU de 32 GB o configuraciones multi-GPU; no hay ruta de cuantizacion a 4 bits ni soporte de llama.cpp u Ollama.
- El repositorio tiene muy poca traccion (37 descargas, 1 like) y fue actualizado por ultima vez en octubre de 2026; la madurez y el mantenimiento no estan garantizados.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- El autor menciona compatibilidad con `--trust-remote-code`; conviene auditar el codigo remoto antes de ejecutarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medismera/Qwen3.8-27B-Surgical-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base cuantizado: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Script de despliegue: https://huggingface.co/medismera/Qwen3.8-27B-Surgical-Abliterated/raw/main/deploy_and_serve.sh
- Referencia tecnica citada (Representation Engineering, Arditi et al., 2024): no disponible como enlace en la informacion proporcionada
- Repositorio SGLang: no disponible como enlace en la informacion proporcionada
