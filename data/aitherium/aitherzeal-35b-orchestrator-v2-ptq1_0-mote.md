# Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE es un modelo de lenguaje multimodal de tipo Mixture-of-Ternary-Experts (MoTE) desarrollado por Aitherium, derivado del modelo base Qwen/Qwen4-35B-A3B mediante destilación secuencial a nivel de secuencia (SFT) en dos etapas y entrenamiento con conciencia de cuantización (QAT) con KL simétrico y maestro congelado. El modelo emplea una arquitectura MoE con pesos ternarios cuantizados a 1,75 bits por parámetro en los expertos enrutados, rotación Walsh-Hadamard por bloques de 512 y exportación en formato GGUF tipo 143 (TYPE_PTQ1_0).

Su relevancia actual radica en que ofrece un modelo de 35B parámetros con contexto de hasta 1 millón de tokens, visión nativa (proyector ViT de 27 capas), decodificación especulativa MTP (Multi-Token Prediction) y soporte de tool calling, todo ello en un paquete de pesos de aproximadamente 8,81 GiB en GPU, lo que permite ejecutarlo en estaciones de trabajo con GPUs de 12 a 32 GB de VRAM. Está orientado a cargas de trabajo agénticas, generación de código y despliegue local en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE), transformer MoE con pesos ternarios cuantizados |
| Parametros totales | 39.401.452.672 (aproximadamente 39,4B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1.016.167 tokens (1M+) |
| Tipos de cuantizacion | PTQ1_0 (GGUF type 143), Q5_0 para embeddings por capa, Q8_0 y F16 para el proyector multimodal |
| Idiomas soportados | Inglés (en) |
| Licencia | orrl-1.0 (Other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen4-35B-A3B (Apache-2.0) y emplea una arquitectura de mezcla de expertos con pesos ternarios (MoTE). El entrenamiento combina dos fases: primero, destilación secuencial a nivel de secuencia mediante SFT en dos etapas; segundo, QAT con maestro congelado y KL simétrico, con dropout estocástico de router (p = 0,08) y exportación a escala entrenada. Los expertos enrutados se cuantizan a 1,75 bits por parámetro con rotación Walsh-Hadamard en bloques de 512, lo que reduce drásticamente el tamaño de los pesos manteniendo la capacidad del modelo.

Incluye además innovaciones técnicas destacables: decodificación especulativa mediante cabezas MTP (Multi-Token Prediction) de una capa en PTQ1_0, con variantes v1 y v2 (blk.40) que alcanzan entre 2,8 y 4,3 tokens por paso; un proyector multimodal ViT de 27 capas con merger espacial 2×2 para visión nativa; y gestión de KV cache en formato tq2 que ocupa 4,805 GiB para el contexto completo de 1M tokens.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Generación de código y edición de código (JSON, ediciones de código).
- Capacidades matemáticas y de razonamiento multi-paso.
- Visión nativa: procesamiento de imágenes con OCR de planos de ingeniería y calibres, con precisión reportada del 100% en 4/4 tareas.
- Tool calling / function calling con formato compatible con OpenAI (5/5 en pruebas de tool-calling).
- Soporte de agentes y razonamiento multi-paso (workflow y routing_model con 0,9333 en AitherBench).
- Capacidades multilingües: limitadas al inglés según la model card.
- Decodificación especulativa MTP para aceleración de inferencia.
- Contexto largo de hasta 1M+ tokens con KV cache cuantizada tq2.
- Compatible con endpoints y despliegue local.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo sin truncamiento y con tool calling para consultar sistemas externos.
- Generación de código en producción: soporta tool calling compatible con OpenAI y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y edición automática de ficheros, con 168-179 tok/s en RTX 5090.
- Agentes autónomos de desarrollo: su capacidad de razonamiento multi-paso y workflow (0,9333 en AitherBench) permite orquestar tareas encadenadas de planificación, ejecución y verificación.
- Análisis de documentación técnica con visión: procesa planos de ingeniería y calibres mediante el proyector ViT, con OCR de píxeles verificado al 100% en pruebas internas.
- Asistente de edición de código local: con 8,81 GiB de pesos en GPU cabe en estaciones de trabajo de 12-32 GB, permitiendo edición de código y JSON sin conexión a servicios en la nube.
- Procesamiento de documentos largos: análisis de contratos, informes o bases de código de hasta 1M tokens con TTFT cacheado de 116-218 ms.
- Despliegue en portátiles de 12 GB: la variante pruned 128E (5,49 GiB) permite inferencia local a 55-73 tok/s en portátiles de gama alta.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AitherBench (345 tareas, 23 dimensiones) | 0,7377 ± 0,0029 | 345/345 evaluadas; tool_reach=0,9333, workflow=0,9333, routing_model=0,9333 |
| Tool-calling | 5/5 (100%) | Formato OpenAI |
| Contexto largo (36K → 1.016.167 tokens) | 24/24 (100%) | 86,9-90,1 tok/s batch=1 en RTX 5090 |
| Visión (OCR de planos y calibres) | 4/4 (100%) | 118-126 ms warm encode, 57,11-57,66 tok/s decode |
| Decodificación especulativa MTP v1 | 168,17 tok/s (código) / 179,33 tok/s (JSON/edición) | 18/18 paridad greedy sin pérdida hasta 16K |
| Decodificación especulativa MTP v2 (blk.40) | 2,8-4,3 tok/step | 0 diferencias greedy en RTX 5090 y DGX Spark |
| Variante pruned 128E | 66,7% (228/345) | 55-73 tok/s en portátiles de 12 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 8,81 GiB de pesos en GPU (23.550.832.512 bytes); 21,93 GiB totales en GGUF con 13,11 GiB de embeddings Q5_0 en RAM del host.
- KV cache: 4,805 GiB en formato tq2 para contexto completo de 1M tokens.
- Proyector de visión: 580,7 MiB (Q8_0) o 855,9 MiB (F16) de VRAM adicional.
- Cabezas MTP: 236,08 MiB (v2 blk.40) o 252,58 MiB (v1).
- GPU recomendadas: RTX 5090 (148-179 tok/s), DGX Spark; rango objetivo de 12-32 GB de VRAM.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB o superiores (variante pruned 128E de 5,49 GiB para portátiles de 12 GB).
- Opciones de despliegue: GGUF con awzeal-core (curl -fsSL a30.sh/zeal | sh), compatible con endpoints; llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput: 86,9-90,1 tok/s batch=1 en contexto largo; 116-218 ms TTFT cacheado; 132,93 tok/s E2E con visión en RTX 5090; 148-179 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-Orchestrator-v2 | 39,4B (3B activos) | 1M+ | 73,77% AitherBench, 5/5 tools | orrl-1.0 | Hugging Face (GGUF) |
| AitherZeal-35B-Engineer-v1-Mixed | 35B (MoE) | no disponible | 75,42% coding | no disponible | Hugging Face |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 35B (MoE) | no disponible | 0,8894 en AitherBench 65 ítems | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; al estar entrenado principalmente en inglés, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; como todo modelo generativo, existe riesgo en tareas de hechos.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés según la model card; el contexto máximo verificado es de 1.016.167 tokens, pero el rendimiento puede degradarse en extremos del rango.
- Restricciones de licencia: licencia orrl-1.0 (Other), no es Apache-2.0 como el modelo base; es necesario revisar el fichero LICENSE para determinar restricciones de uso comercial.
- Caveats para producción: la cuantización ternaria PTQ1_0 puede introducir degradación frente al modelo base en tareas sensibles; requiere awzeal-core para el despliegue completo con MTP y visión; los benchmarks AitherBench son propietarios y no comparables directamente con MMLU o HumanEval.
- El modelo base Qwen4-35B-A3B es Apache-2.0, pero la licencia derivada orrl-1.0 puede imponer condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Engineer: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Variante v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- AitherApex-552B: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Aither-AudioProj-v3-WhisperSmall: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Repositorio awzeal-core: https://github.com/Aitherium/awzeal-core
- Blog de ingeniería: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Aither Model Forge: https://app.aitherium.com/forge/models
- Paper referenciado: arxiv:2504.11651
