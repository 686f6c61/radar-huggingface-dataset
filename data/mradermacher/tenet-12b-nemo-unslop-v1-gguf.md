# mradermacher/Tenet-12B-Nemo-Unslop-v1-GGUF

## Resumen

Tenet-12B-Nemo-Unslop-v1 es un modelo de lenguaje de 12.247.782.400 parámetros (aproximadamente 12,2 mil millones) desarrollado por mr-andrey-isachenko, del que esta ficha documenta la cuantización GGUF publicada por mradermacher. Se trata de un ajuste fino del modelo base Tenet-12B-Nemo-Unslop-v1, orientado a conversación, uso de herramientas (tool calling), razonamiento agéntico y generación de código. La model card lo etiqueta como "abliterated" y "uncensored", lo que indica que se han eliminado deliberadamente los mecanismos de rechazo del modelo original.

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para inglés, chino y ruso. Los tags de la model card mencionan entrenamiento con GRPO (Group Relative Policy Optimization), lo que sugiere un ajuste por refuerzo sobre el modelo base, y los datasets referenciados (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) apuntan a un entrenamiento centrado en contraste de respuestas, evaluación de arena y tareas de SQL con RLVR (Reinforcement Learning with Verifiable Rewards).

La relevancia de esta ficha concreta radica en que es la versión GGUF: una familia de cuantizaciones estáticas (de Q2_K a Q8_0, más IQ4_XS) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio ocupa 84,7 GB e incluye todos los niveles de cuantización listados en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles específicos no disponibles) |
| Parámetros totales | 12.247.782.400 (12,2 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); versiones imatrix en repo aparte |
| Idiomas soportados | Inglés, chino, ruso (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un transformer de 12,2 mil millones de parámetros. Los tags de la model card incluyen "fp8", "vllm" y "openrouter", lo que indica compatibilidad con despliegue en vLLM y con el formato FP8, aunque no se especifica si el entrenamiento se realizó en FP8 o si simplemente se ofrece ese formato de pesos.

En cuanto al entrenamiento, la model card identifica GRPO como técnica de ajuste y referencia tres datasets propios: Tenet-Contrast-TriAnchor (probablemente pares o tríos de contraste para preferencias), Tenet-Unslop-Arena-Bench (evaluación estilo arena) y Tenet-Incident-SQL-RLVR (tareas SQL con recompensas verificables). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de SFT, DPO o RLHF adicionales. El término "unslop" en el nombre sugiere un intento de eliminar respuestas genéricas o de relleno, y "abliterated" indica la eliminación de direcciones de rechazo en el espacio de activaciones.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento agéntico y multi-step reasoning (tag "agentic").
- Uso de herramientas y function calling (tag "tool-use").
- Generación de código (tag "coding").
- Tareas de SQL y razonamiento estructurado (dataset Tenet-Incident-SQL-RLVR).
- Modo sin censura: el modelo ha sido "abliterated" y no aplica rechazos por defecto ante contenido sensible.
- Compatibilidad con vLLM y con el ecosistema OpenRouter (según tags).
- No se dispone de información sobre capacidades de visión, audio o modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistentes conversacionales multi-turno: el modelo está entrenado para diálogo y puede mantener conversaciones con contexto acumulado, aunque la longitud exacta de contexto no está documentada; conviene verificar el límite real antes de desplegarlo en producción.
- Agentes autónomos con tool calling: los tags "agentic" y "tool-use" indican que puede invocar funciones externas, lo que lo hace apto para pipelines de automatización donde el modelo decide qué herramienta llamar en cada paso.
- Generación y revisión de código: adecuado para autocompletado, explicación y refactorización en entornos de desarrollo, con la ventaja de que las cuantizaciones Q4_K_M (7,6 GB) caben en GPUs de consumo.
- Análisis de datos y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en tareas de SQL, útil para generar consultas, diagnosticar errores y razonar sobre esquemas de bases de datos.
- Despliegue local en estaciones de trabajo: al ofrecerse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada de gran tamaño, usando cuantizaciones Q2_K (4,9 GB) o Q3_K_S (5,6 GB).
- Investigación sobre alineación y censura: al ser un modelo "abliterated" y "uncensored", sirve como objeto de estudio para comparar comportamientos de rechazo frente a modelos alineados convencionalmente.
- Procesamiento multilingüe en inglés, chino y ruso: útil para aplicaciones de traducción o atención al cliente en esos tres idiomas, aunque no se documenta la calidad relativa por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - Q2_K: ~4,9 GB de pesos; con overhead de contexto, ~6-7 GB de VRAM.
  - Q3_K_S: ~5,6 GB; ~7-8 GB con contexto.
  - Q4_K_M: ~7,6 GB; ~9-10 GB con contexto.
  - Q5_K_M: ~8,8 GB; ~10-11 GB con contexto.
  - Q6_K: ~10,2 GB; ~12 GB con contexto.
  - Q8_0: ~13,1 GB; ~15 GB con contexto.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4/Q5; RTX 4070/4080/4090 para Q6/Q8; A100 o H100 para despliegue en FP16 o FP8 con vLLM.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 8 GB (con contexto reducido) hasta Q6_K en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM para los pesos originales en safetensors/FP8; TGI no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1 (este, GGUF) | 12,2 B | No disponible | Apache 2.0 | GGUF | Abliterated, agentic, tool-use |
| Modelo base Tenet-12B-Nemo-Unslop-v1 | 12,2 B | No disponible | Apache 2.0 | Safetensors | Pesos originales, FP8 disponible |
| Alternativas de ~12 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de benchmarks para comparar rendimiento |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": no aplica rechazos por defecto, lo que implica riesgo de generar contenido dañino, ofensivo o ilegal sin filtro. No apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; al ser un ajuste fino con RL, puede producir respuestas plausibles pero incorrectas, especialmente en dominios especializados.
- Idiomas: solo se declaran inglés, chino y ruso; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Contexto: la longitud de contexto no está especificada en la información disponible; debe verificarse antes de usarlo en tareas que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el carácter "uncensored" puede entrar en conflicto con políticas de plataformas (App Store, proveedores cloud) y con normativa local sobre contenido.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; la model card recomienda Q4_K_S/Q4_K_M como equilibrio velocidad/calidad y Q6_K/Q8_0 para máxima calidad.
- El repositorio GGUF no incluye información sobre el proceso de cuantización más allá del script estándar de mradermacher; no hay garantía de que las cuantizaciones imatrix (repo aparte) ofrezcan mejor calidad sin evaluarlas.
- Fecha de creación del repositorio: 2026-11-18; verificar que el modelo base no haya sido actualizado desde entonces.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-12B-Nemo-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
