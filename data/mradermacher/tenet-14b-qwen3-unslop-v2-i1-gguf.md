# mradermacher/Tenet-14B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-14B-Qwen3-Unslop-v2-i1-GGUF es la versión cuantizada en formato GGUF del modelo Tenet-14B-Qwen3-Unslop-v2, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de 14.768 millones de parámetros construido sobre la base de Qwen3, orientado a razonamiento, uso de herramientas y generación de código, con un enfoque declarado en la model card hacia el "deslop" (reducción de texto redundante o de baja calidad) y el comportamiento agéntico.

El modelo incorpora etiquetas think para modo de razonamiento explícito y ha sido ajustado mediante GRPO sobre datasets propios del autor, entre ellos Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La licencia es Apache 2.0, lo que facilita su uso comercial, y los pesos se distribuyen en múltiples cuantizaciones que van desde IQ1_S (3,7 GB) hasta Q6_K (12,2 GB).

Esta ficha cubre específicamente la variante i1-GGUF (cuantizaciones con imatrix), pensada para despliegue en llama.cpp, Ollama y entornos de inferencia local. El repositorio ocupa 170,7 GB en total al alojar todas las variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3), no se detalla configuracion especifica |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3 con 14.768 millones de parámetros. La model card no detalla el número de capas, dimensiones ocultas ni la longitud de contexto nativa, por lo que estos datos deben consultarse en el modelo base (mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2). El ajuste declarado incluye GRPO (Group Relative Policy Optimization) como técnica de aprendizaje por refuerzo, aplicado sobre datasets propios orientados a contraste de razonamiento, evaluación de estilo y generación SQL en escenarios de incidentes.

El autor etiqueta el modelo con términos como "lancet", "unslop", "agentic", "tool-use" y "coding", lo que sugiere un entrenamiento orientado a reducir verbosidad, mejorar el uso de herramientas y el razonamiento multi-paso. La cuantización i1 emplea ficheros imatrix generados específicamente para este modelo, lo que en la práctica de llama.cpp suele traducirse en mejor calidad por bit que las cuantizaciones estáticas equivalentes.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento explícito mediante etiquetas think (modo thinking).
- Uso de herramientas y function calling (etiqueta tool-use).
- Comportamiento agéntico y razonamiento multi-paso (etiqueta agentic).
- Generación de código (etiqueta coding).
- Generación y razonamiento sobre SQL en escenarios de incidentes (dataset Tenet-Incident-SQL-RLVR).
- Reducción de texto redundante o de baja calidad ("unslop").
- Compatible con endpoints y despliegue vía vLLM en su variante FP8 (según etiquetas).

## Casos de uso

- Asistente de código en local: con cuantizaciones Q4_K_M (9,1 GB) o Q5_K_M (10,6 GB) puede ejecutarse en GPUs de consumo y asistir en generación y revisión de código sin enviar datos a la nube.
- Automatización de consultas SQL: el ajuste sobre Tenet-Incident-SQL-RLVR lo hace adecuado para generar y depurar consultas en flujos de análisis de incidentes o soporte a bases de datos.
- Agentes con tool calling: su etiqueta agentic y tool-use permite integrarlo en pipelines que requieran invocar APIs, ejecutar funciones y encadenar pasos.
- Razonamiento con trazas explícitas: el modo think facilita tareas de análisis donde se requiere auditar el proceso de razonamiento (matemáticas, lógica, depuración).
- Atención al cliente multilingüe: cubre inglés, chino y ruso, útil para despliegues en regiones con esos idiomas.
- Despliegue en hardware modesto: las variantes IQ2/IQ3 (4,4-7,0 GB) permiten ejecución en equipos con poca VRAM o incluso CPU, a costa de calidad.
- Procesamiento por lotes en servidores: la variante FP8 del modelo base, según etiquetas, es compatible con vLLM para throughput alto en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño de fichero como referencia mínima, más overhead de contexto):
  - i1-IQ1_S: ~3,7 GB
  - i1-IQ2_M: ~5,4 GB
  - i1-IQ3_M: ~7,0 GB
  - i1-IQ4_XS: ~8,2 GB
  - i1-Q4_K_M: ~9,1 GB
  - i1-Q5_K_M: ~10,6 GB
  - i1-Q6_K: ~12,2 GB
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q5_K_M/Q6_K con contexto amplio; RTX 4060 Ti 16 GB o RTX 4070 Ti Super para Q4_K_M; GPUs de 8 GB para IQ2/IQ3. Para FP8 del modelo base se recomienda A100/H100 o L40S.
- Cabe en GPU de consumo: sí, desde IQ2 en 8 GB hasta Q6_K en 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (GGUF); vLLM para la variante FP8 del modelo base; endpoints compatibles según etiquetas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2-i1-GGUF | 14,77 B | no disponible | Apache 2.0 | GGUF | Foco en razonamiento, tool-use y SQL |
| Qwen3-14B (base de referencia) | ~14 B | no disponible en esta ficha | Apache 2.0 | safetensors/GGUF | Modelo original de Alibaba; el Tenet deriva de él |
| Gemma 2 9B | 9 B | 8K | Gemma license | safetensors/GGUF | Menor tamaño, licencia más restrictiva |
| Llama 3.1 8B | 8 B | 128K | Llama 3.1 license | safetensors/GGUF | Menor tamaño, contexto largo, licencia con restricciones |

La comparación con Qwen3-14B es la más directa al ser su base; las diferencias concretas de rendimiento no están documentadas en la información disponible.

## Limitaciones y advertencias

- No se han publicado benchmarks oficiales, por lo que el rendimiento real frente a la base Qwen3-14B no está cuantificado.
- El ajuste GRPO sobre datasets propios puede introducir sesgos hacia los dominios de entrenamiento (SQL, agentes, estilo "unslop") y degradar otros.
- Riesgo de alucinación inherente a modelos de 14B, especialmente en tareas factuales y matemáticas complejas.
- Idiomas limitados a inglés, chino y ruso según la model card; el castellano no está declarado como soportado.
- La longitud de contexto no está especificada en esta ficha; conviene verificar en el modelo base antes de usarlo en tareas de contexto largo.
- Las cuantizaciones IQ1/IQ2 son de calidad baja ("for the desperate" según el propio autor) y no deberían usarse en producción.
- Aunque la licencia es Apache 2.0, conviene revisar los términos de Qwen3 y de los datasets de entrenamiento por posibles obligaciones adicionales.
- El repositorio tiene 170,7 GB; descargar solo la variante necesaria para evitar consumo de disco.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-14B-Qwen3-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
