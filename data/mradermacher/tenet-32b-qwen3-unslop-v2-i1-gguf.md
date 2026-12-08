# mradermacher/Tenet-32B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-32B-Qwen3-Unslop-v2-i1-GGUF es la versión cuantizada en formato GGUF del modelo Tenet-32B-Qwen3-Unslop-v2, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un ajuste fino sobre una base Qwen3 de 32 000 millones de parámetros, orientado a razonamiento (modo thinking), uso de herramientas (tool calling), flujos agénticos y generación de código. El modelo incorpora técnicas de entrenamiento como GRPO y un proceso denominado "unslop" (orientado a reducir respuestas vacías o redundantes), según se desprende de los tags y datasets asociados.

La relevancia de esta ficha reside en que la versión i1-GGUF ofrece el modelo en cuantizaciones con imatrix, lo que permite ejecutarlo en hardware de consumo con pérdida de calidad controlada. El repositorio incluye un amplio abanico de cuantizaciones, desde IQ1_S (7,4 GB) hasta Q6_K (27,0 GB), lo que facilita el despliegue en distintos entornos, desde GPUs de gama alta hasta estaciones de trabajo con VRAM limitada.

La licencia Apache 2.0 y la compatibilidad con endpoints y con el ecosistema transformers/llama.cpp hacen de este modelo un candidato práctico para experimentación y despliegue en producción, siempre que se validen sus capacidades reales en el dominio de aplicación, dado que no se han publicado benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3), ajuste fino con GRPO y proceso "unslop" |
| Parámetros totales | 32 762 123 264 (32,76 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (con imatrix) |
| Idiomas soportados | en, zh, ru (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3, con 32 762 123 264 parámetros totales. El ajuste fino se realizó mediante GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, y se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El proceso "unslop" parece orientado a eliminar respuestas genéricas o de relleno y a mejorar la calidad del razonamiento y del uso de herramientas. Los tags indican soporte para modo thinking, tool-use, agentic y coding, así como compatibilidad con vLLM, FP8 y OpenRouter.

La versión aquí descrita es una cuantización GGUF con imatrix generada por mradermacher, que incluye un fichero imatrix (0,1 GB) para crear cuantizaciones propias. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni la longitud de contexto del modelo original.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking (etiquetas think).
- Soporte de tool calling / function calling, según los tags del modelo.
- Capacidades agénticas y razonamiento multi-paso (tag "agentic").
- Generación de código y tareas de programación (tag "coding").
- Entrenamiento con GRPO y datasets específicos de SQL e incidentes (Tenet-Incident-SQL-RLVR).
- Multilingüe limitado a inglés, chino y ruso según la model card.
- Compatibilidad con vLLM, FP8 y OpenRouter (según tags).
- Proceso "unslop" para reducir respuestas vacías o redundantes.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y explicación de errores, gracias a su soporte de tool calling y su enfoque en coding.
- Atención al cliente automatizada: con capacidad conversacional multi-turno y modo thinking, puede gestionar diálogos complejos, aunque el contexto máximo no está documentado.
- Agentes autónomos multi-paso: el tag "agentic" y el entrenamiento con GRPO sugieren uso en flujos que requieren planificación y uso de herramientas.
- Análisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR indica un ajuste específico para consultas SQL y análisis de incidentes, útil en herramientas de observabilidad.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3/Q4 permiten ejecutar el modelo en GPUs con 8-24 GB de VRAM mediante llama.cpp u Ollama.
- Experimentación en investigación: la licencia Apache 2.0 y la disponibilidad de imatrix facilitan la creación de cuantizaciones propias y la reproducibilidad.
- Razonamiento con modo thinking: adecuado para tareas que requieren cadenas de razonamiento explícitas, como matemáticas o depuración lógica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~7,4 GB; IQ2_M ~11,5 GB; IQ3_M ~15,0 GB; Q4_K_M ~19,9 GB; Q5_K_M ~23,3 GB; Q6_K ~27,0 GB (tamaños de fichero, la VRAM necesaria es similar o ligeramente superior).
- GPU recomendadas: para Q4_K_M o superiores, A100 40 GB, H100 o RTX 4090 (24 GB) con margen ajustado; para IQ2/IQ3, RTX 3090/4090 o GPUs de 12-16 GB.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ1 a IQ3 en GPUs de 8-16 GB; Q4_K_M en 24 GB; Q6_K requiere ~27 GB, fuera de consumo habitual.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el modelo base en safetensors/FP8), TGI (no confirmado), endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2-i1-GGUF | 32,76 B | no disponible | Apache 2.0 | GGUF | Ajuste fino con GRPO y unslop |
| Qwen3-32B (base) | ~32 B | no disponible | Apache 2.0 | safetensors/GGUF | Modelo base de referencia |
| Otros 32B cuantizados (p. ej. Qwen2.5-32B-Instruct GGUF) | ~32 B | 32k-128k según versión | Apache 2.0 | GGUF | Alternativa consolidada |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real es desconocido.
- Idiomas limitados a en, zh, ru; no se garantiza calidad en castellano.
- Longitud de contexto no documentada; puede limitar casos de uso con documentos largos.
- Riesgo de alucinación inherente a modelos de 32B sin validación específica.
- El proceso "unslop" y los datasets propios no están descritos en detalle, lo que dificulta evaluar sesgos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen3.
- Las cuantizaciones IQ1/IQ2 tienen calidad muy reducida ("for the desperate" según el autor).
- El repositorio es una cuantización de terceros; la responsabilidad del ajuste recae en el autor original.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-GGUF
- Página de descargas: https://hf.tst.eu/model#Tenet-32B-Qwen3-Unslop-v2-i1-GGUF
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
