# mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1

## Resumen

Tenet-12B-Nemo-Unslop-v1 es un ajuste fino (fine-tune) del modelo mistralai/Mistral-Nemo-Instruct-2407 desarrollado por un laboratorio de investigación independiente de una sola persona (mr-andrey-isachenko, también bajo el alias tenet-lab). El modelo parte de la arquitectura transformer densa de Mistral Nemo, con 12.247.782.400 parámetros totales, y aplica una técnica propietaria denominada Lancet, descrita por el autor como una cirugía de subespacio bi-proyectada que preserva la norma, orientada a reducir rechazos excesivos (de-refusal) y a eliminar patrones de estilo redundante o moralizante (de-slop).

El problema que aborda es doble: por un lado, los rechazos falsos positivos ante peticiones benignas; por otro, la deriva estilística hacia prosa recargada y preámbulos moralizantes. Sobre esa base se aplica un pase de GRPO (optimización de preferencias por grupos) con puertas de recompensa ("gated unslop GRPO") que penaliza esos patrones solo donde la cirugía debilitó los circuitos de rechazo, con el objetivo declarado de reforzar razonamiento y código en lugar de degradarlos. El resultado se exporta como checkpoint FP8 (E4M3) listo para proveedores, sin código personalizado ni trust_remote_code.

Es relevante ahora porque se distribuye con licencia Apache 2.0, con cuantizaciones GGUF oficiales en un repositorio compañero y compatibilidad directa con vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX, lo que lo hace desplegable en infraestructura estándar sin adaptadores. Los idiomas declarados en la model card son inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (E4M3) como checkpoint principal; GGUF oficiales con IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en repositorio companero |
| Idiomas soportados | Ingles, chino y ruso (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer denso Mistral-Nemo-Instruct-2407, de 12.247.782.400 parámetros. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset. El proceso consta de dos fases declaradas: primero, una cirugía de subespacio mediante el motor Lancet, que identifica la dirección de rechazo tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), elimina el componente de forma bidireccional y restaura exactamente la norma residual para mantener las magnitudes de activación y las distribuciones de tokens posteriores en la variedad original (on-manifold). Después, un pase de GRPO con puertas de recompensa que penaliza patrones de "slop" (prosa recargada, vocabulario tipo "tapestry", preámbulos moralizantes) únicamente en las regiones donde la cirugía debilitó los circuitos de rechazo.

Los datasets citados en la model card son mr-andrey-isachenko/Tenet-Contrast-TriAnchor, mr-andrey-isachenko/Tenet-Unslop-Arena-Bench y mr-andrey-isachenko/Tenet-Incident-SQL-RLVR, lo que sugiere un componente de refuerzo orientado a SQL y a la evaluación de estilo. No se detalla la innovación de decodificación especulativa ni mecanismos de atención lineal. El checkpoint se exporta en FP8 (E4M3) sin código personalizado, sin trust_remote_code y sin auto_map, y el autor advierte que los cuantizadores uniformes de terceros comprimen de forma homogénea las puertas del router y degradan la ortogonalidad del subespacio Lancet, por lo que recomienda las cuantizaciones GGUF oficiales protegidas por CKA.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento estructurado y análisis, con preservación declarada del subespacio de anclaje del modelo base.
- Generación de código y tareas de tipo agentic y tool-use, según las etiquetas del repositorio.
- Soporte de tool calling / function calling (etiqueta "tool-use").
- Capacidades de agente y razonamiento multi-paso (etiqueta "agentic").
- Reducción de rechazos falsos positivos ante peticiones benignas, mediante la cirugía Lancet.
- Estilo de salida sin "slop": sin preámbulos moralizantes ni prosa recargada, con una tasa declarada de slop y rechazo de 0 en EQ-Bench Creative Writing & Slop.
- Compatibilidad con vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo gestiona diálogos multi-turno en inglés, chino y ruso, y su reducción de rechazos falsos positivos evita que peticiones legítimas de soporte se bloqueen con respuestas evasivas.
- Generación de código en producción: las etiquetas de coding y tool-use permiten integrarlo en pipelines de CI/CD como generador de parches o de tests, con salida en FP8 servida por vLLM.
- Agentes automatizados con llamadas a herramientas: el soporte declarado de tool calling y de razonamiento multi-paso lo hace apto para orquestadores que encadenan APIs, consultas a bases de datos y acciones sobre sistemas.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico para tareas de investigación de incidentes y generación de SQL, útil en herramientas de observabilidad y AppSec offline.
- Escritura creativa y redacción sin estilo artificial: con una tasa declarada de slop y rechazo de 0 en EQ-Bench, encaja en generación de borradores de contenido donde se exige prosa directa sin preámbulos.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF oficiales (Q4_K_M, Q5_K_M, Q6_K, Q8_0) permiten ejecutarlo con llama.cpp, Ollama o LM Studio en equipos sin GPU de datacenter.
- Evaluación de seguridad y auditoría de alineamiento: el espacio interactivo FP8 & Abliteration Inspector permite inspeccionar el efecto de la cirugía sobre las proyecciones, útil para investigación sobre rechazos y calibración de políticas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

No se han publicado en la información disponible resultados de HumanEval, MMLU ni comparativas numéricas frente a modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 (E4M3) de 12.247.782.400 parámetros ocupa aproximadamente 12,2 GB en pesos, más overhead de activaciones y caché KV; en cuantización Q4_K_M el peso se reduce a una horquilla orientativa de 7 a 8 GB, y en Q8_0 a unos 13 GB. No se proporcionan cifras oficiales de VRAM ni de latencia.
- GPU recomendadas: para FP8, GPU con soporte nativo de FP8 como H100, L40S o A100 (este último con conversión); para BF16/FP16, A100 40 GB o H100 80 GB.
- Cabe en GPU de consumo: sí, en configuraciones con cuantización GGUF (Q4_K_M, Q5_K_M) en tarjetas de 12 a 16 GB, y en Q4_XS en tarjetas de 8 a 10 GB con contexto reducido.
- Opciones de despliegue: vLLM (formato FP8), llama.cpp, Ollama, LM Studio, MLX y proveedores de OpenRouter. El repositorio no requiere trust_remote_code.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1 | 12,25 B (denso) | No disponible | Apache 2.0 | HF (safetensors, GGUF), vLLM, OpenRouter | Fine-tune con de-refusal y de-slop; FP8 E4M3 |
| mistralai/Mistral-Nemo-Instruct-2407 | 12 B (denso) | No disponible en la informacion | Apache 2.0 | HF, ampliamente soportado | Modelo base; sin cirugía Lancet ni GRPO de estilo |
| Mistral-Nemo-Instruct-2407 abliterated (variantes de la comunidad) | 12 B (denso) | No disponible en la informacion | Apache 2.0 (segun variante) | HF | Abliteración convencional; el autor sostiene que Lancet preserva mejor la norma y el rendimiento |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El GSM8K Strict Match de 0,35 es bajo en términos absolutos; el propio autor reporta 0,775 en extracción flexible, lo que indica sensibilidad al formato de respuesta y riesgo de fallo en evaluación estricta.
- Los sesgos conocidos del modelo base Mistral-Nemo persisten; la cirugía de rechazo puede alterar la calibración de seguridad y no se documenta una evaluación independiente de daño.
- Riesgo de alucinación inherente a un modelo de 12 B sin verificación factual documentada.
- La reducción de rechazos puede aumentar la probabilidad de respuestas ante peticiones que el modelo base rechazaría; el autor restringe explícitamente el uso a operaciones ofensivas, generación de malware o contenido ilícito.
- Cobertura idiomática limitada a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada en la información disponible; conviene verificar el valor efectivo antes de diseñar flujos con contexto largo.
- Los cuantizadores uniformes de terceros degradan, según el autor, la ortogonalidad del subespacio Lancet; se recomienda usar únicamente los GGUF oficiales protegidos por CKA.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de seguridad independiente traslada al integrador la responsabilidad de filtrado y moderación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Espacio FP8 & Abliteration Inspector: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organización tenet-lab: https://huggingface.co/tenet-lab
- DOI del proyecto: https://doi.org/10.5281/zenodo.24845085
