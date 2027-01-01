# ImLinze/Atropos-0.8B

## Resumen

Atropos-0.8B es un modelo ligero de 0,8B parámetros desarrollado por ImLinze (usuario del Hub) que actúa como compilador neural de contexto y compactador de líneas no generativo, construido sobre el backbone compartido Qwen/Qwen3.5-0.8B (24 capas, dimensión oculta 1024). Su propósito es reducir conversaciones largas y multi-turno a "ledgers" de memoria compactos con alta vitalidad, sin realizar llamadas externas a un LLM de compactación (coste 0) y sin usar expresiones regulares semánticas en el harness: las decisiones de admisión, rechazo y supersesión se aprenden en los pesos.

La versión v0.3 incorpora un Frozen-L8 Multi-Label Neural Line-Patch Compiler de 3,39M parámetros adicionales integrado en `atropos_heads.{safetensors,npz}`, sin LoRA separada, que se suma a las capacidades de recuperación (retrieval) multi-vector, neural-IDF, set-attention, GRU slate y enrutado de política ya presentes en v0.2. El modelo expone además una selección adaptativa de vitalidad en 4D según el perfil de capacidad del modelo consumidor (`small` / `standard` / `frontier`), sin presupuesto de tokens fijo.

Es relevante ahora porque ataca un problema práctico de los agentes de larga duración: la gestión de la ventana de contexto en sesiones de cientos de miles de tokens, con resultados medidos (89,1% en CompactBench 1024, 90,4× de compresión) y un pipeline de ejecución completo en GPU Apple Silicon Metal con latencia p50 de 1,67 s. Su licencia Apache 2.0 y la disponibilidad de pesos en MLX, ONNX, safetensors y GGUF facilitan su integración en producción y en entornos locales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3.5 de 24 capas y dimensión oculta 1024 (heads de compactación, retrieval y enrutado superpuestas en las capas 8 y 24) |
| Parametros totales | 752.393.024 (aproximadamente 0,8B), más 3,39M parámetros de heads en v0.3 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (se ofrecen formatos MLX, ONNX, safetensors y GGUF; no se detallan esquemas concretos) |
| Idiomas soportados | en, zh, code |
| Licencia | Apache 2.0 |
| Formato de pesos | mlx, onnx, safetensors, gguf |

Datos adicionales del repositorio: tamaño del repo 7,2 GB, fecha de creación 2026-12-24, última actualización 2027-01-01, 512 descargas, 1 like, pipeline `feature-extraction`, librería `mlx`. Los ficheros de cabecera de v0.3 se distribuyen en `atropos_heads.{safetensors,npz}` con +6,82 MB en FP16.

## Arquitectura y entrenamiento

Atropos-0.8B reutiliza el backbone Qwen3.5-0.8B y añade módulos de salida temprana y de compilación de línea sobre él. En la capa 8 combina recuperación multi-vector (representaciones multi-vector a nivel de chunk) con un canal neural de exactitud de identidades (neural-IDF) sobre los embeddings de tokens congelados, lo que elimina la necesidad de indices BM25 externos conservando el recall de identificadores exactos. El Frozen-L8 Multi-Label Neural Line-Patch Compiler de v0.3 añade un token structural encoder con convoluciones depthwise 1D (`k=3, 9`) y pooling atento de 4 cabezas sobre los estados congelados L0..L7, un residual semántico local `[h_last; h_mean] → 64D` para proteger tablas de negocio, checklists y restricciones enterradas, un encoder de discurso local de 2 capas y un compilador de ediciones pairwise multi-etiqueta independiente que emite aristas calibradas (`NOVEL_ADD`, `REDUNDANT`, `RICHER_EQUIVALENT`, `SUPERSEDE`, `RETRACT`) con supersesión atómica multi-predecessor para evitar deadlocks de softmax sobre un único objetivo.

La selección de vitalidad es adaptativa al perfil 4D `s = (d, g, p, f)` del modelo consumidor (`small` / `standard` / `frontier` o un vector 4D personalizado), usando una curva de utilidad marginal con rodilla de confort (`ΔU > ΔC`) y, opcionalmente, un tope de presupuesto de tokens. En la capa 24 opera un cross-encoder de profundidad completa con set-aware slate decoding: atención conjunta sobre consulta, evidencia elevada y candidatos con Candidate Set Attention, decodificador secuencial GRU y política de estrategia aprendida (`RAW_BYPASS`, `FOCUS_MAP`, `ELEVATE_ONLY`, `SAFE_FOLD`). Todo el pipeline de capas L0..L7, encoding estructural de tokens, pooling multi-escala, residual semántico local y neural-IDF está optimizado para ejecutarse en GPU Apple Silicon Metal con 5 buckets de longitud y caché LRU de líneas.

Sobre el entrenamiento: la información disponible no detalla número de tokens, composición del dataset ni si se usó RLHF o DPO. La model card indica que la versión v0.3 mantiene el 100% de los 91 tensores de v0.2 bit a bit idénticos (cero deriva en 198 tensores unificados), y que los tests de aceptación de artefactos sucios, decoys de fuente no confiable, colapso de casi-duplicados y supersesión multi-predecessor se evalúan con resultados de 100% en conjuntos de test separados.

## Capacidades

- Recuperación multi-vector y neural-IDF a nivel de chunk sobre un backbone de 24 capas, con salida en la capa 8.
- Compactación no generativa de contexto: conversaciones largas multi-turno se compilan a memory ledgers compactos sin invocar un LLM compactador externo.
- Compresión de líneas (line-patch compaction) multi-etiqueta con clases de edición (`NOVEL_ADD`, `REDUNDANT`, `RICHER_EQUIVALENT`, `SUPERSEDE`, `RETRACT`) y supersesión atómica multi-predecessor.
- Supersesión conversacional multi-predecessor en inglés y chino (planes obsoletos reemplazados de forma limpia).
- Colapso de casi-duplicados y filtrado de decoys de fuente no confiable y artefactos sucios (logs escapados, JSON blobs, tracebacks, tablas de telemetría).
- Selección adaptativa de vitalidad según perfil 4D del modelo consumidor (`small` / `standard` / `frontier`) o presupuesto de tokens explícito.
- Reranking listwise con cross-encoder de profundidad completa, set-attention y decodificador GRU de slate.
- Enrutado de política con 4 estrategias aprendidas (`RAW_BYPASS`, `FOCUS_MAP`, `ELEVATE_ONLY`, `SAFE_FOLD`).
- Soporte de escritura de código, chino e inglés (idiomas declarados: en, zh, code).
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline `feature-extraction` de Hugging Face.
- Capacidad nativa de re-renderizado incremental con caché LRU de líneas (re-render a partir de caché en 1,85 s en Apple M4).

## Casos de uso

- **Gestión de memoria a largo plazo en agentes de código**: para sesiones de agente de 310K tokens, Atropos compila el histórico completo a un ledger de 1.595–2.637 tokens según el perfil del modelo consumidor, preservando 6/6 anchors de commit exactos y supersediendo planes obsoletos de forma limpia; se integraría en el bucle del agente entre turnos para reemplazar el reenvío íntegro del histórico.
- **Compactación de contexto multi-ciclo en pipelines de agentes con ventana limitada**: con presupuesto estricto (por ejemplo, 1024 tokens) y 8 familias de tareas en 4 ciclos de deriva, el compactador mantiene alta integridad con 0% de trap rate y 0% de alucinación; encaja en un middleware que compacte cada N turnos antes de llamar al modelo generador.
- **Reranking local de evidencia con recall de identificadores exactos**: la capa neural de neural-IDF sobre embeddings congelados permite re-ordenar fragmentos de documentación, código o tickets conservando identificadores exactos (rutas, nombres de commit, claves) sin desplegar un índice BM25 adicional; útil como paso de rerank en RAG de soporte interno.
- **Higiene de contexto en copias de seguridad y ingesta de logs**: rechazo interno de logs escapados, JSON blobs, tracebacks y tablas de telemetría (100% de rechazo de artefactos sucios en tests reportados); se puede colocar antes del contexto de un agente de operaciones para descartar ruido de telemetría que de otro modo consumiría tokens.
- **Memoria conversacional en atención al cliente multi-turno bilingüe**: soporta inglés y chino con supersesión multi-predecessor y preservación de hermanos independientes (100% en tests held-out), lo que permite actualizar preferencias y datos del cliente entre ciclos sin perder información vigente; adecuado para sesiones de soporte que superan la ventana del modelo generador.
- **Compilación de contexto en dispositivos locales Apple Silicon**: el pipeline completo corre en GPU Metal con latencia p50 de 1,67 s (p90 5,44 s) y una sesión fría de 310K en 55,6 s; permite un asistente local que mantenga memoria persistente sin coste de API de compactación.
- **Selección de evidencia para re-ranking listwise en búsqueda técnica**: el cross-encoder de capa 24 combina evidencia elevada y candidatos con Candidate Set Attention y decodificador GRU; se usaría como etapa final de un pipeline de búsqueda sobre repositorios de código o documentación técnica.

## Benchmarks y rendimiento

Evaluación en CompactBench (suite `drills` elite, 8 familias × 4 ciclos de deriva, presupuesto estricto de 1024 tokens, mismo lector aguas abajo, cero violaciones de presupuesto):

| Compactador | Score | Drift Resist | Trap | Halluc | Mean Tokens | Compression | External Compactor Cost |
|---|---:|---:|---:|---:|---:|---:|---:|
| Atropos-0.8B v0.3 (Local 8L, 0 Regex) | 89.1% | no disponible | 0.0% | 0.0% | 593 | 90.4× | $0 |
| structured-state | 85.0% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| billion-context | 72.5% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| codex-cli | 68.9% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales de rendimiento reportados por el autor:

- Tasa de abstención correcta: 100,0% (sobre budget violations, 0).
- Rechazo de artefactos sucios: 100,0%; rechazo de decoys: 100,0%; exact-set multi-predecessor: 100,0%; preservación de hermanos independientes: 100,0%.
- Selección adaptativa en sesiones de agente de 310K tokens: `small` produce 1.595 tokens (194×), `standard` 2.170 tokens (143×) y `frontier` 2.637 tokens (118×), con 6/6 commit anchors exactos y 0 fugas de artefactos sucios.
- Pipeline Metal en Apple M4: p50 = 1,67 s, p90 = 5,44 s, sesión fría de 310K en 55,6 s, re-render desde caché en 1,85 s; reducción del 50% en latencia incremental de compactación.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible: la ficha se limita a los datos de CompactBench y de la evaluación interna del compactador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base tiene 0,8B parámetros (752M); con cuantización de 4 bits el peso sería del orden de 0,4–0,5 GB y en FP16 cerca de 1,6 GB, pero la información proporcionada no publica cifras de VRAM ni de cuantizaciones concretas.
- GPU recomendadas: no disponible. El autor reporta ejecución nativa en GPU Apple Silicon Metal (medido en Apple M4).
- Consumer GPU: no se indica compatibilidad verificada; los formatos GGUF y MLX sugieren despliegue posible en hardware local, pero la información no lo confirma con números.
- Opciones de despliegue: MLX (librería declarada en el Hub), ONNX y GGUF (formatos presentes en el repo); el Hub declara `endpoints_compatible` para servir a través de Hugging Face Endpoints. No se mencionan vLLM, TGI, llama.cpp u Ollama de forma explícita.
- Latencia y throughput: latencia p50 de 1,67 s y p90 de 5,44 s por compactación incremental en Apple M4; sesión fría de 310K tokens en 55,6 s; re-render desde caché en 1,85 s. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Longitud de contexto | CompactBench 1024 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Atropos-0.8B v0.3 (ImLinze) | 0,75B (+3,39M heads) | no disponible | 89,1% | Apache 2.0 | HF (MLX, ONNX, safetensors, GGUF) |
| structured-state (compactor de referencia) | no disponible | no disponible | 85,0% | no disponible | mencionado como baseline |
| billion-context (compactor de referencia) | no disponible | no disponible | 72,5% | no disponible | mencionado como baseline |
| codex-cli (compactor de referencia) | no disponible | no disponible | 68,9% | no disponible | mencionado como baseline |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | no disponible | no aplica (no es compactador) | Apache 2.0 | HF |

La model card cita además una comparativa del pipeline de agentes sobre sesiones de 310K en la que Atropos se evalúa frente a compactadores LLM de pago, pero no se publican tablas comparativas adicionales en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta análisis de sesgos. Al estar orientado a inglés, chino y código, puede degradarse en otros idiomas no representados en el entrenamiento.
- Riesgo de alucinación: el pipeline de compactación reporta 0,0% de alucinación en CompactBench, pero Atropos es un modelo no generativo de compilación de contexto y no debe usarse como generador de texto; su comportamiento fuera del dominio de evaluación (conversaciones y artefactos) no está validado en la información disponible.
- Limitaciones de contexto: la longitud máxima de contexto del backbone Qwen3.5-0.8B no se especifica; el presupuesto de salida del compactador se controla con un tope opcional, no con una ventana declarada.
- Dependencia del perfil 4D: la selección adaptativa de vitalidad asume el perfil `s = (d, g, p, f)`; con perfiles mal calibrados o vectores 4D arbitrarios los resultados de compresión pueden desviarse de los publicados para `small` / `standard` / `frontier`.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución y conservación del aviso de licencia; no se indican restricciones adicionales.
- Caveats de producción: las métricas publicadas (89,1% en CompactBench, 100% en rechazos) corresponden a evaluación del autor en un conjunto concreto; conviene validar con datos propios antes de desplegar. El modelo se publica como `v0.3` con pesos `atropos_heads.{safetensors,npz}` de 6,82 MB en FP16, y el autor advierte que la preservación bit-exact de los 91 tensores de v0.2 es una invariante de la release, por lo que actualizar ficheros de cabecera sin revisar compatibilidad puede romper la recuperación y el policy routing. Además, la disponibilidad declarada en cuatro formatos no garantiza paridad funcional completa entre todos ellos (no se publica comparativa de precisión por formato).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImLinze/Atropos-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- CompactBench (repositorio de evaluación): https://github.com/compactbench/compactbench
- La model card enlaza una tarjeta de benchmarks (`./atropos_benchmark_card.png`) en el repositorio del modelo.
