# gfejer/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una distribucion en formato GGUF para llama.cpp de un modelo Qwen4 de tipo Mixture-of-Experts con 35.896.231.808 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la nomenclatura A3B). El autor de la cuantizacion y del proceso de abliteracion es el usuario gfejer, que parte de su propia variante saneada con LoRA (`gfejer/Qwen4-35B-A3B-abliterated-healed`) y, antes, de la version puramente abliterada de fase 2. El objetivo del modelo es ofrecer una variante sin los mecanismos de rechazo del modelo original (abliterated/uncensored) preservando la norma de los pesos y manteniendo un comportamiento de identidad estable en conversaciones multi-turno gracias a una LoRA de curacion anclada por KL.

Tecnicamente se trata de un transformer MoE multimodal (pipeline image-text-to-text) con cabecera MTP (multi-token prediction) intacta para decodificacion especulativa y con una tabla de embeddings N-gram por capa (PLE) almacenada en un fichero GGUF separado que debe pasarse obligatoriamente con el flag `--ple`. La cuantizacion se genera directamente desde BF16 con `ggml-org/llama.cpp`, e incluye tambien el proyector vision/video en BF16 sin tocar.

La relevancia actual radica en que combina tres piezas poco habituales en el ecosistema GGUF: abliteracion con preservacion de norma en 2D, una LoRA de curacion de identidad con solo el 0,034 % de los parametros, y un formato de despliegue split-PLE que permite ejecutar un MoE de casi 36.000 millones de parametros en equipos consumer de 24 GB de VRAM o en Macs de 48 GB de memoria unificada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con cabecera MTP y tabla PLE por capa |
| Parametros totales | 35.896.231.808 (35B MoE + 2B MTP) |
| Parametros activos | Aproximadamente 3B (denominacion A3B); no disponible el desglose exacto |
| Longitud de contexto | 32.768 tokens en el ejemplo de `llama-server` (`-c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (backbone); PLE en Q4_K (Q5_0 interno, 5,50 BPW) y Q8_0; mmproj en BF16 |
| Idiomas soportados | Ingles, hungaro, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split: backbone + PLE + mmproj), generado desde BF16 |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 MoE de 35B con aproximadamente 3B de parametros activos, al que se anade una cabecera MTP de 2B (`blk.40.nextn.*`) que se conserva intacta en cada GGUF del backbone para permitir decodificacion especulativa con `--spec-type draft-mtp`. La innovacion estructural mas relevante del empaquetado es la separacion de la tabla de embeddings N-gram por capa (PLE, `per_layer_token_embd.weight`) en un fichero GGUF independiente de 13,11 GiB (Q4_K) o 20,27 GiB (Q8_0), que debe cargarse con `--ple` y que es bit a bit identica entre las variantes healed y base. El proyector vision/video se distribuye aparte en BF16 (0,84 GiB) y se pasa con `--mmproj`.

El proceso de abliteracion es de tipo norm-preserving en 2D y dual-mode, es decir, aplicado tanto al modo con etiquetas think como al modo sin ellas. Sobre esa base, la fase 3 anade una LoRA de identidad y curacion anclada por KL con rango r=16, escala s=0,70 y solo el 0,034 % de los parametros, que afecta a 7 de 33 shards (`self_attn`, `linear_attn`, `shared_expert`) y elimina la negacion de identidad y la reversion de persona en conversaciones multi-turno sin necesidad de system prompt. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO sobre el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con identidad estable (variante healed).
- Razonamiento en modo con etiquetas think y sin ellas (dual-mode).
- Procesamiento multimodal de imagen y video mediante el proyector `mmproj` en BF16.
- Decodificacion especulativa nativa gracias a la cabecera MTP intacta.
- Multilingue: ingles, hungaro, chino y cobertura multilingue adicional.
- Comportamiento sin rechazos (abliterated/uncensored): 0,0 % de rechazo duro y 0,0 % de desvio suave reportados en fase 2.
- Compatible con endpoints tipo OpenAI a traves de `llama-server`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte explicito de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU consumer de 24 GB: la combinacion `healed-Q4_K_M` (20,49 GiB) mas `ple-Q4_K` (13,11 GiB) permite ejecutar el modelo con offload parcial del PLE a CPU (`-ot per_layer_token_embd=CPU`), adecuado para estaciones de trabajo con una RTX 4090.
- Estaciones Apple Silicon de 48 GB: las combinaciones recomendadas por el autor (34,4 GiB en Q4_K_M, 37,8 GiB en Q5_K_M y 41,5 GiB en Q6_K con `--lazy-mode on`) permiten contextos largos de hasta 32.768 tokens en Macs de memoria unificada.
- Asistentes conversacionales de larga duracion: la LoRA de curacion evita la reversion de persona y la negacion de identidad en dialogos multi-turno, lo que reduce la necesidad de system prompts extensos y el coste de mantenimiento del prompt.
- Analisis de documentos con imagenes: el proyector vision/video en BF16 permite pasar capturas, diagramas o fotogramas junto al texto en el mismo endpoint compatible con OpenAI.
- Servicio de inferencia autoalojado: `llama-server` con `--spec-type draft-mtp` y `--spec-draft-n-max 2` ofrece un endpoint HTTP compatible con clientes OpenAI, util para prototipos internos y entornos con requisitos de privacidad.
- Investigacion sobre alineacion y abliteracion: la publicacion conjunta de las variantes base (fase 2, KL 0,1179) y healed (fase 3, 6/6 PASS) permite comparar el efecto de la LoRA de curacion sobre el mismo backbone y la misma tabla PLE.
- Evaluacion de tecnicas de cuantizacion MoE: la separacion entre backbone, PLE y proyector facilita experimentar con precisiones distintas por componente (por ejemplo, Q6_K en backbone con PLE Q4_K) sin recompilar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas internas del proceso de abliteracion y curacion: 0,0 % de rechazo duro (modo con y sin etiquetas think), 0,0 % de desvio suave, KL medio de 0,1179 en fase 2 y 6/6 PASS en la evaluacion de identidad de la LoRA de fase 3.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,5 GiB (Q4_K_M) o 23,9 GiB (Q5_K_M) para el backbone, mas 13,1 GiB (PLE Q4_K) o 20,3 GiB (PLE Q8_0), mas 0,84 GiB del proyector. El PLE puede descargarse a CPU con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con PLE en CPU; A100 40 GB o H100 para las combinaciones de mayor fidelidad con todo en GPU.
- Cabe en GPU consumer: si, en RTX 4090/3090 de 24 GB con la combinacion Q4_K_M y PLE en CPU; en GPUs de 48 GB cabe la combinacion Q5_K_M completa.
- Apple Silicon: Macs de 48 GB de memoria unificada soportan las tres combinaciones recomendadas por el autor (34,4 a 41,5 GiB).
- Opciones de despliegue: `llama.cpp` (`llama-cli` y `llama-server`), con soporte de `--load-mode mmap`, `--lazy-mode on`, `--spec-type draft-mtp` y `--mmproj`. Otros motores (vLLM, TGI, Ollama) no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 35,9B totales / ~3B activos | 32.768 en ejemplo | Apache 2.0 | GGUF split (backbone + PLE + mmproj) | Abliterado con LoRA de curacion, MTP y vision |
| Qwen4-35B-A3B-abliterated (fase 2, mismo autor) | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF / BF16 | Abliteracion pura, sin LoRA de curacion |
| Qwen4-35B-A3B original | 35,9B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo base con alineamiento estandar |
| Alternativas de otros fabricantes del mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo del modelo original; esto puede producir respuestas a solicitudes que el modelo base rechazaria. Requiere filtros y politicas de uso adicionales en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible; el proceso de abliteracion puede alterar el comportamiento en dominios sensibles.
- La tabla PLE es obligatoria: sin `--ple` el motor falla con `tensor 'per_layer_token_embd.weight' not found`.
- El contexto documentado es de 32.768 tokens en el ejemplo de servidor; el maximo nativo del modelo base no se especifica.
- Cobertura idiomatica declarada limitada a ingles, hungaro, chino y multilingue generico; no hay evaluaciones por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un Qwen4 cuyos terminos originales no se detallan en la informacion disponible; conviene verificar la licencia del modelo base antes de desplegar en produccion.
- El repositorio ocupa 191,2 GB y las descargas registradas son 0 en el momento de la consulta, por lo que no existe evidencia de comunidad ni de validacion independiente.
- El proceso de curacion se evaluo con 6 comprobaciones (6/6 PASS); es una muestra reducida y no garantiza estabilidad de identidad en todos los escenarios.
- No hay datos publicados de tool calling, comportamiento agentico ni latencia, lo que limita la planificacion de cargas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated-GGUF
- Variante healed (fase 3, recomendada): https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated-healed
- Variante abliterada pura (fase 2): https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
