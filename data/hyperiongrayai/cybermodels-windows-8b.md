# HyperionGrayAI/cybermodels-windows-8b

## Resumen
HyperionGrayAI/cybermodels-windows-8b es un adaptador LoRA (PEFT) especializado en seguridad defensiva y conocimiento tecnico de entornos Windows, desarrollado por HyperionGrayAI y construido sobre el modelo base Qwen/Qwen3-8B. Pertenece a la familia Cybermodels v0.4, una coleccion de especialistas tematicos entrenados con una metodologia denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptacion rank-8 sobre `lm_head` y sin fugas de pasajes entre los splits de entrenamiento y evaluacion.

El modelo resuelve un problema concreto: dotar a un LLM generalista de conocimiento tecnico verificable y con base documental en seguridad defensiva de Windows, empaquetado con un indice de referencia offline en SQLite FTS5 (`references.sqlite`) para recuperacion en local. Es relevante ahora porque demuestra un flujo de entrenamiento de bajo coste (sin GPU, con MeZO y VNNI de Intel) aplicado a dominios muy especificos, y porque distribuye artefactos completos (LoRA safetensors, GGUF LoRA v3, indice de referencias, scores de evaluacion y fichero de procedencia) listos para uso reproducible.

El alcance es estrictamente defensivo y el idioma declarado es el ingles. La licencia es Apache 2.0 y la reciente publicacion (diciembre de 2026) y su bajo numero de descargas (106) indican que es un modelo recien liberado y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B; rank-8 disperso sobre `lm_head` |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-8B es de 8B segun su denominacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | LoRA safetensors y GGUF v3 LoRA; cuantizaciones del modelo base no especificadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) y GGUF (`adapter.gguf`) |

## Arquitectura y entrenamiento
El modelo es un adaptador de tipo LoRA gestionado con la libreria PEFT sobre Qwen/Qwen3-8B. Segun la model card, la adaptacion es de rango 8 y se aplica de forma dispersa sobre `lm_head`. El entrenamiento se realizo con una tecnica denominada "GPUless native averaged MeZO + pTPU VNNI": MeZO (zeroth-order optimization) permite entrenar sin retropropagacion completa y las primitivas VNNI de Intel se usan para acelerar el calculo en CPU, lo que explica la ausencia de requisitos de GPU durante el ajuste.

El autor destaca que el procedimiento garantiza cero filtración de pasajes ("zero train/test passage leakage") entre los conjuntos de entrenamiento y de evaluacion retenidos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que los datos provienen de un catalogo y dataset de equipo publicado en HyperionGrayAI/cybermodels-team y HyperionGrayAI/cybermodels-v0.4.

## Capacidades
- Generacion de texto especializada en conocimiento defensivo de Windows (configuracion, endurecimiento, diagnostico de seguridad).
- Respuestas ancladas a un indice documental local recuperado con SQLite FTS5, lo que reduce la alucinacion en preguntas sobre Windows (la evaluacion "test-rag" frente a "test-closed" lo evidencia).
- Inferencia offline junto a un indice de referencia offline (`references.sqlite`), sin dependencias de red.
- Uso en CPU: el adaptador y su pipeline formativo estan disenados para entornos sin GPU ("gpuless", "ptpu").
- Soporte de adaptacion LoRA cargable sobre Qwen3-8B via PEFT y exportable a GGUF v3.
- Capacidades generales heredadas del modelo base Qwen3-8B (capacidad de razonamiento, atencion a contexto extendido, posible soporte multilingue) aunque la model card no las detalla.

## Casos de uso
- **Asistencia en hardening de Windows**: consultas sobre politicas de seguridad, servicios a deshabilitar, configuracion de GPO y registro de eventos; el adaptador responde anclado al indice FTS5, lo que aporta referencias verificables.
- **Triage de incidentes en entornos corporativos**: dado un fragmento de log, permitir al modelo relacionarlo con tecnicas defensivas de Windows documentadas en la base de referencia local.
- **Analisis forense preliminar**: ayuda a interpretar artefactos de Windows (prefetch, registro, event logs) en un pipeline offline sin envio de datos a servicios externos.
- **Generacion de guias operativas y wikis internas**: apoyo a redaccion de runbooks defensivos sobre Windows con base documental consistente.
- **Agente de consulta para SOC con requisitos de privacidad**: al poder desplegarse con PEFT o GGUF sobre CPU, encaja en entornos donde no hay GPU ni acceso a internet y los datos son sensibles.
- **Evaluacion comparativa de especializacion**: util como caso de estudio de entrenamiento sin GPU (MeZO + VNNI) y como ejemplo reproducible al incluir scores retenidos y ficheros de procedencia.

## Benchmarks y rendimiento
La model card publica una evaluacion retenida sin filtración de pasajes (test-closed = solo pregunta; test-rag = con recuperacion FTS5) comparando base vs. LoRA:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 175 | 43.43% | 44.00% | 5.527 | 5.554 |
| Con recuperacion FTS5 (`test-rag`) | 371 | 75.20% | 75.74% | 3.092 | 3.059 |

Observaciones: la mejora del adaptador es marginal (del orden de decimas de punto porcentual en top-1 y ligera reduccion de NLL en RAG), y el factor dominante es la recuperacion FTS5, que eleva la precision de ~44% a ~75%. La NLL empeora ligeramente en `test-closed` (5.527 base vs 5.554 LoRA).

## Requisitos de hardware
- VRAM estimada: el adaptador LoRA (rank-8, disperso sobre `lm_head`) tiene un tamano minimo, pero el modelo base Qwen3-8B completo requerira alrededor de 16 GB en bf16 da estimacion habitual; en cuantizacion de 4 bits cabe en torno a 5–6 GB. No hay datos de cuantizacion ni de requisitos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Para el modelo base Qwen3-8B se suele usar una GPU consumer de 24 GB (por ejemplo RTX 4090) para bf16, o GPU de datacenter (A100/H100) para mayor throughput.
- Entorno sin GPU: el adaptador se entrena con metodo "gpuless" y pTPU/VNNI; la inferencia con GGUF v3 LoRA permite despliegue en CPU.
- Opciones de despliegue: PEFT con la libreria transformers sobre Qwen3-8B; llama.cpp para el `adapter.gguf`; no se indican soportes especificos para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base / tamano | Contexto | Enfoque | Licencia | Resultado retenido |
|---|---|---|---|---|---|
| hyperiongrayai/cybermodels-windows-8b | Qwen3-8B (LoRA rank-8) | No disponible | Seguridad defensiva Windows | Apache 2.0 | Top-1 75.74% con RAG FTS5 |
| Qwen/Qwen3-8B (base) | 8B | No disponible | Generalista | Apache 2.0 | Top-1 75.20% con RAG FTS5 |
| Otros especialistas de la familia Cybermodels v0.4 | Qwen3-8B (LoRA) | No disponible | Otros temas defensivos | Apache 2.0 | No disponible |
| Modelos generalistas de tamano similar (p. ej. Llama 3 8B) | 8B | No disponible | Generalista | Terminos propios | No disponible |

No hay datos publicados por el autor sobre otros modelos comparables en el mismo nicho; la comparativa se limita al propio modelo base, con mejora marginal del adaptador.

## Limitaciones y advertencias
- **Mejora limitada**: en la evaluacion retenida del autor la ganancia del LoRA sobre el base es marginal (0.57 pts en top-1 en test-closed, 0.54 pts en test-rag); el rendimiento depende en gran medida de la recuperacion FTS5.
- **Idioma**: entrenado y documentado solo en ingles; su uso en castellano o en otros idiomas no esta respaldado por el autor y probablemente degrade el comportamiento.
- **Alcance defensivo**: la model card exige uso estrictamente defensivo; no se recomienda usarlo como fuente autoritativa sin verificacion documental, dado que el LLM puede alucinar incluso con RAG.
- **Falta de validacion externa**: pocas descargas (106) y cero likes; no hay evaluaciones independientes ni historial publico que avale la correlación con casos reales.
- **Dependencia del indice**: el rendimiento citado exige usar `references.sqlite` con FTS5; sin recuperacion, la precision cae al entorno del 44%.
- **Requisitos del modelo base**: aunque el adaptador se entrene sin GPU, la inferencia productiva sobre Qwen3-8B requiere hardware suficiente; los requisitos no estan documentados por el autor.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de la licencia del modelo base Qwen3-8B y de las fuentes de conocimiento que componen el indice de referencia.
- **Falta de informacion de cuantizacion**: no se documenta que cuantizaciones del base son compatibles con `adapter.gguf`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-8b
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
