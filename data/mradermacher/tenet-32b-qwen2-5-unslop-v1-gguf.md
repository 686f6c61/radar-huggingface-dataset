# mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1 es un modelo de lenguaje de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones) desarrollado por mr-andrey-isachenko y distribuido en formato GGUF por mradermacher. Se construye sobre la arquitectura de Qwen2.5 y se presenta como un modelo afinado para tareas agénticas, uso de herramientas (tool-use), generación de código y razonamiento multi-paso, con un enfoque explícito en la reducción de "slop" (salida redundante o de baja calidad) mediante técnicas de alineación como GRPO.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está etiquetado para inglés, chino y ruso. La versión aquí descrita es una cuantización estática en formato GGUF producida por mradermacher, pensada para despliegue local eficiente con llama.cpp y herramientas compatibles, con un rango de cuantizaciones que va desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB).

La relevancia actual del modelo reside en su orientación a flujos de trabajo agénticos y de ingeniería de software, un segmento donde los modelos de 32B con buen soporte de tool calling y contexto largo resultan atractivos para equipos que necesitan ejecutar inferencia en infraestructura propia sin depender de APIs propietarias. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2.5 (detalles internos no disponibles) |
| Parámetros totales | 32.763.876.352 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); también existen cuantizaciones ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1, del que se deriva esta versión GGUF. Por el nombre y los tags, se apoya en la arquitectura Qwen2.5, un transformer decoder-only con atención completa, aunque la model card no detalla capas, dimensiones ocultas ni configuración de atención. No se especifica si incorpora innovaciones como atención lineal, decodificación especulativa o arquitecturas híbridas SSM.

En cuanto al entrenamiento, los tags y datasets referenciados (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) sugieren un pipeline de ajuste fino con datos de contraste, evaluación tipo arena y RLVR (reinforcement learning with verifiable rewards) orientado a consultas SQL e incidentes. El tag `grpo` indica el uso de Group Relative Policy Optimization para alineación, y `unslop` apunta a una fase de depuración de salidas redundantes. No se dispone del número de tokens de entrenamiento ni de la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento multi-paso y flujos agénticos (tag `agentic`).
- Uso de herramientas y function calling (tag `tool-use`).
- Generación y asistencia de código (tag `coding`).
- Razonamiento sobre SQL e incidentes, según los datasets de entrenamiento referenciados.
- Soporte multilingüe limitado a inglés, chino y ruso.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en vLLM (tag `vllm`).
- Modo de pensamiento (thinking): no confirmado en la información disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de ingeniería de software: el modelo puede integrarse en IDE o pipelines de CI/CD para revisión de código, generación de parches y explicación de errores, aprovechando su orientación a coding y tool-use.
- Automatización de operaciones con SQL: dado el dataset Tenet-Incident-SQL-RLVR, es adecuado para generar y depurar consultas SQL en contextos de incidentes, con validación mediante herramientas externas.
- Agentes autónomos de resolución de tareas: su entrenamiento agéntico y soporte de function calling permiten orquestar llamadas a APIs y ejecutar pasos encadenados con verificación intermedia.
- Atención al cliente técnica multi-turno: puede gestionar conversaciones con contexto Conversacional en inglés, chino o ruso, aunque la longitud de contexto no está documentada.
- Generación de documentación técnica: redacción de READMEs, guías y notas de versión a partir de código o especificaciones, con menor redundancia gracias al ajuste "unslop".
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (20 GB) y Q5_K_M (23,4 GB) permiten ejecución en GPUs de consumo alto o en configuraciones multi-GPU, útil para equipos que requieren privacidad de datos.
- Evaluación comparativa interna: al estar disponible en múltiples cuantizaciones, sirve para medir el impacto de la compresión en tareas de código y tool-use dentro de un banco de pruebas propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead aproximado):
  - Q2_K: ~12,4 GB de pesos; ~14-16 GB de VRAM con contexto moderado.
  - Q4_K_M: ~20 GB de pesos; ~22-24 GB de VRAM.
  - Q5_K_M: ~23,4 GB de pesos; ~26-28 GB de VRAM.
  - Q6_K: ~27 GB de pesos; ~30-32 GB de VRAM.
  - Q8_0: ~34,9 GB de pesos; ~38-40 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 (48 GB) para cuantizaciones altas; RTX 4090 (24 GB) para Q4_K_M o IQ4_XS con contexto ajustado.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090/3090 (24 GB) con Q4_K_S, Q4_K_M o IQ4_XS; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para pesos safetensors del modelo base), TGI (no confirmado), endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1 (este) | 32,8B | no disponible | Apache 2.0 | GGUF / safetensors | Afinado para agentic, tool-use, coding, SQL |
| Qwen2.5-32B-Instruct | 32,8B | 128K (según model card pública de Qwen) | Apache 2.0 | safetensors, GGUF | Base genérica, ampliamente evaluada |
| Qwen2.5-Coder-32B-Instruct | 32,8B | 128K (según model card pública) | Apache 2.0 | safetensors, GGUF | Especializado en código |
| Gemma-2-27B-IT | 27B | 8K | Gemma license | safetensors, GGUF | Alternativa de tamaño similar con licencia restrictiva |

La comparación con Qwen2.5-32B-Instruct y Qwen2.5-Coder-32B-Instruct es pertinente por compartir familia arquitectónica y tamaño; no obstante, no se dispone de benchmarks del modelo Tenet para cuantificar diferencias reales.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real es incierto.
- La longitud de contexto no está documentada, lo que dificulta planificar cargas con ventanas largas.
- Idiomas limitados a en, zh y ru; el castellano no figura entre los idiomas declarados, por lo que la calidad en español no está garantizada.
- Riesgo de alucinación inherente a modelos de 32B sin datos de evaluación pública.
- Sesgos desconocidos: no se documenta composición del dataset ni procesos de mitigación.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datasets de entrenamiento antes de uso comercial.
- El ajuste "unslop" y el entrenamiento con GRPO pueden producir respuestas más concisas, pero también reducir la verbosidad en contextos donde se espera detalle.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- El tag `fp8` sugiere disponibilidad de pesos en FP8 para vLLM, pero no se detalla en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-32B-Qwen2.5-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
