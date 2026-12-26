# brijksharma/Qwen4-35B-A3B-Coding-REAP-GGUF

## Resumen

Qwen4-35B-A3B-Coding-REAP-GGUF es una especialización en código, de solo texto, del modelo MoE Qwen/Qwen4-35B-A3B, obtenida mediante poda estructurada con la técnica Cerebras REAP (Reap the Experts: saliencia basada en `gate_weight × ||expert_output||_2`). El autor, brijksharma, elimina el 50 % de los expertos enrutados por capa (de 256 a 128) y descarta los tensores de visión y MTP, manteniendo 8 expertos enrutados más 1 compartido activos por token (aproximadamente 3B parámetros activos). El resultado se publica en formato GGUF para llama.cpp, cuantizado directamente desde BF16 sin doble cuantización.

El modelo se perfila como un caso de estudio de compresión de MoE orientada a tareas de programación y agentes SWE: el repositorio incluye cuatro cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0 con tamaños de 25,73 a 41,92 GB en disco, y un requisito de VRAM de tan solo 11,3 a 19,0 GB si se mantiene fuera de la GPU la tabla PLE n-gram de 20,48B parámetros mediante mmap perezoso y `-ot per_layer_token_embd=CPU`. La ficha refleja un estado de vista previa temprana (Stage 4 WIP): los benchmarks de código y agentes todavía no están verificados ni publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) podado con REAP; solo texto |
| Parametros totales | 39.401.452.672 (metadatos del Hub) |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El punto de partida es Qwen/Qwen4-35B-A3B, un modelo MoE del que se ha eliminado la modalidad de visión (333 tensores) y la cabeza MTP (31 tensores), dejando `modalities: text`. Sobre esa base se aplica poda de expertos con REAP: la saliencia de cada experto enrutado se calcula como `gate_weight × ||expert_output||_2`, perfilada sobre 24.576 trayectorias deduplicadas de código y agentes SWE. Se conserva el 50 % de los expertos por capa (128 de 256), con una estabilidad del Top-50 % del 99,81 %, una correlación de Spearman de 0,99986 entre particiones y cero contaminación de benchmarks según la model card. Las cuantizaciones GGUF se generan directamente desde los pesos BF16 originales, sin doble cuantización.

El modelo requiere un manejo explícito de la tabla PLE n-gram de 20,48B parámetros, que reside dentro del GGUF y está pensada para permanecer en RAM del sistema o SSD mediante mmap perezoso; el autor recomienda `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU` junto con `-ngl 99`. No se detalla en la información disponible si hubo etapas de RLHF o DPO posteriores, ni la composición exacta del dataset de perfilado más allá de la mención a trayectorias de código y agentes SWE.

## Capacidades

- Generación de texto y de código, con especialización declarada en programación y tareas de agentes SWE.
- Razonamiento multi-paso y flujos agenticos de programación (se cita un benchmark de codificación agentica BIM de 23 comprobaciones).
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponibles.
- Visión y audio: no disponibles (eliminadas explícitamente).
- Function calling / tool calling: no disponible en la información proporcionada (se incluye en benchmarks en curso BFCL).

## Casos de uso

- Autocompletado y generación de código asistida en IDE: el modelo mantiene la arquitectura MoE con ~3B parámetros activos, lo que permite latencia reducida en autocompletado interactivo aunque el checkpoint completo sea grande.
- Revisión y corrección de código en repositorios grandes: gracias a la ventana de contexto configurable (el ejemplo usa 32.768 tokens) puede cargar ficheros o fragmentos extensos de código con contexto circundante.
- Agentes SWE en pipelines de CI/CD: la especialización declarada en trayectorias agenticas y el benchmark BIM agentico en curso indican aptitud para tareas de reparación y automatización de cambios de código.
- Generación de tests unitarios y documentación técnica: tarea de transformación de código bien acotada que aprovecha la especialización en programación.
- Ejecución local en estaciones de desarrollo con GPU de 16-24 GB: con cuantización Q4_K_M o Q5_K_M y la tabla PLE en CPU, el modelo cabe en equipos de consumo y permite uso offline o con requisitos de privacidad.
- Despliegue en servidores con llama-server para proveer una API compatible con endpoints: el formato GGUF y la compatibilidad con llama.cpp facilitan la integración en contenedores backend.
- Experimentación en investigación sobre poda de MoE: el repositorio sirve como caso reproducible de compresión REAP al 50 % con métricas de estabilidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de HumanEval+, MBPP+, LiveCodeBench, BigCodeBench, BFCL y el benchmark agentico BIM están "en curso" y se añadirán una vez verificadas.

## Requisitos de hardware

- VRAM estimada por cuantización (tabla oficial, con la tabla PLE fuera de GPU): Q4_K_M ~11,3 GB, Q5_K_M ~13,0 GB, Q6_K ~14,8 GB, Q8_0 ~19,0 GB.
- Tamaño en disco (incluye PLE): Q4_K_M 25,73 GB, Q5_K_M 28,92 GB, Q6_K 37,35 GB, Q8_0 41,92 GB.
- GPU de 16 GB recomendadas para Q4_K_M y Q5_K_M (por ejemplo RTX 4080/4060 Ti 16 GB, según el rango de VRAM sugerido); GPU de 24 GB para Q6_K y Q8_0 (RTX 3090/4090, A10, L4 24 GB, L40S). No se especifican modelos concretos en la model card.
- Cabe en GPU de consumo: sí, con Q4_K_M y Q5_K_M en tarjetas de 16 GB o superiores.
- Despliegue: llama.cpp / llama-server (recomendado explícitamente); otras opciones como vLLM, TGI u Ollama no están mencionadas en la información disponible.
- Banderas recomendadas: `-ngl 99 -c 32768 --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado |
|---|---|---:|---|---|---|
| brijksharma/Qwen4-35B-A3B-Coding-REAP-GGUF | 39,4B | ~3B | no disponible | Apache-2.0 | Vista previa investigación |
| Qwen/Qwen4-35B-A3B (base sin podar) | ~35B nominales (256 expertos) | ~3B + visión | no disponible | Apache-2.0 | Modelo completo multimodal |
| Alternativas de codificación de ~30B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de vista previa temprana (Stage 4 WIP): los benchmarks de código y agentes no están verificados ni publicados; no debe usarse en producción sin evaluación propia.
- Poda agresiva (50 % de expertos): puede degradar capacidades fuera del dominio de código y agentes SWE en comparación con el Qwen4-35B-A3B original, aunque las métricas de estabilidad de saliencia son altas.
- Visión y MTP eliminados: no admite entrada de imágenes ni las ventajas de decodificación especulativa MTP del modelo original.
- Requiere configuración de llama.cpp con la tabla PLE en CPU/SSD; no hacerlo implica cargar ~20,48B parámetros adicionales en VRAM y puede exceder las GPUs de 16-24 GB.
- Riesgo de alucinación en código: no hay datos verificados de HumanEval+ ni de contaminación de benchmarks en la información disponible para este checkpoint (el autor declara cero contaminación del dataset de perfilado, no del modelo).
- Idiomas soportados: no disponibles; se desconoce el comportamiento multilingüe tras la poda.
- Licencia Apache-2.0 permisiva para uso comercial, con las obligaciones de atribución y mención de cambios del modelo base.
- Idiomas, sesgos y rendimiento en contexto largo más allá de los 32.768 tokens de ejemplo no están documentados.
- El repositorio ocupa 133,9 GB; la descarga y el almacenamiento son significativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: no disponible en la información proporcionada
- Paper Cerebras REAP: no disponible en la información proporcionada
- Blog o demo: no disponibles en la información proporcionada
