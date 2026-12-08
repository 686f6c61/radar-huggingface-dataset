# mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF es la versión cuantizada en formato GGUF del modelo Tenet-26B-A4B-Gemma4-Unslop-v2, desarrollado por mr-andrey-isachenko y empaquetada por mradermacher. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 25.233.142.046 parámetros totales y aproximadamente 4B parámetros activos por token, construido sobre una base de la familia Gemma. El modelo está orientado a tareas agénticas, uso de herramientas (tool use), generación de código y conversación, con entrenamiento adicional mediante GRPO y ajuste sobre datasets propios de contraste y evaluación.

La relevancia de esta ficha radica en que la versión i1-GGUF permite ejecutar un modelo de 26B parámetros totales en hardware de consumo gracias a la cuantización con imatrix, manteniendo un equilibrio entre tamaño y calidad. El repositorio incluye un amplio abanico de cuantizaciones (desde IQ1_S hasta Q6_K), lo que facilita el despliegue en escenarios que van desde estaciones de trabajo con GPU limitada hasta servidores con vLLM.

La licencia Apache 2.0 y los idiomas declarados (inglés, chino y ruso) lo sitúan como una opción atractiva para proyectos comerciales que requieran un modelo multilingüe con capacidades de razonamiento y agentes, aunque la información pública sobre benchmarks y contexto es limitada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Gemma |
| Parametros totales | 25.233.142.046 |
| Parametros activos | aproximadamente 4B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (y variantes estáticas en el repo GGUF) |
| Idiomas soportados | inglés, chino, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) derivada de la familia Gemma, con 25.233.142.046 parámetros totales y aproximadamente 4B parámetros activos por token. Esta configuración permite un cómputo reducido en inferencia manteniendo una capacidad de representación elevada. El modelo base fue entrenado por mr-andrey-isachenko y posteriormente ajustado mediante GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo orientada a mejorar el razonamiento y la calidad de las respuestas. Además, se han utilizado datasets propios como Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que sugieren un enfoque en contraste de respuestas, evaluación de arena y tareas de SQL e incidentes.

La cuantización i1-GGUF ha sido realizada por mradermacher utilizando un archivo imatrix, lo que mejora la calidad de las cuantizaciones de baja precisión. El repositorio incluye tanto cuantizaciones dinámicas (i1) como estáticas en un repositorio separado. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas complejos.
- Generación de código y tareas de programación.
- Soporte de tool calling / function calling, orientado a agentes.
- Capacidades agénticas y razonamiento multi-paso.
- Multilingüe: inglés, chino y ruso.
- Posible soporte de visión (el repositorio indica que es un modelo de visión y que los archivos mmproj están en el repositorio estático, aunque no se detallan las capacidades exactas).
- Entrenamiento con GRPO para mejorar la calidad de las respuestas.
- Etiquetas think para modo de razonamiento (según la model card, aunque no se detalla su funcionamiento).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo, aunque la longitud exacta del contexto no está disponible. Su naturaleza conversacional y multilingüe lo hace adecuado para soporte en inglés, chino y ruso.
- Generación de código en producción: gracias a su soporte de tool calling y su entrenamiento en tareas de código, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias.
- Agentes autónomos: su capacidad de razonamiento multi-paso y tool calling permite construir agentes que interactúen con APIs, bases de datos o sistemas externos.
- Análisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento específico para tareas de diagnóstico y consultas SQL, útil en entornos de operaciones y bases de datos.
- Evaluación y contraste de respuestas: el dataset Tenet-Contrast-TriAnchor indica un enfoque en la comparación de respuestas, útil para sistemas de ranking o evaluación automática.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (16,9 GB) o i1-Q5_K_M (19,2 GB) permiten ejecutar el modelo en GPU con 24 GB de VRAM, como la RTX 4090, para prototipado y desarrollo local.
- Procesamiento multilingüe: traducción y generación de contenido en inglés, chino y ruso, aunque no se especifica la calidad por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - i1-IQ1_S: 8,4 GB (calidad muy baja, solo para pruebas).
  - i1-Q4_K_M: 16,9 GB (recomendado para equilibrio calidad/velocidad).
  - i1-Q5_K_M: 19,2 GB.
  - i1-Q6_K: no disponible en el fragmento, pero probablemente superior a 20 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M y Q5_K_M; A100 o H100 para cuantizaciones mayores o despliegue con vLLM.
- Cabe en GPU de consumo: sí, en RTX 4090 o GPUs con 24 GB para cuantizaciones Q4 y Q5. Para cuantizaciones IQ2 o IQ3, podría caber en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el modelo base en safetensors), TGI (si se convierte), y otros motores compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF | 25,2B | ~4B | no disponible | Apache 2.0 | GGUF |
| Gemma 2 27B | 27B | no aplica (denso) | 8K (típico) | Gemma license | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen2.5 32B | 32,5B | no aplica (denso) | 128K | Apache 2.0 | safetensors, GGUF |

La comparativa es orientativa; no se dispone de datos de rendimiento para el modelo Tenet, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos específicos; al ser un modelo entrenado con datos web, es probable que herede sesgos presentes en ellos.
- Riesgo de alucinación: como todo modelo generativo, puede producir información falsa o inventada, especialmente en tareas de razonamiento complejo o con contexto limitado.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; los idiomas soportados son inglés, chino y ruso, por lo que el rendimiento en otros idiomas (como el español) puede ser inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de la licencia del modelo base Gemma, que puede imponer restricciones adicionales.
- Caveats para producción: la cuantización GGUF puede degradar la calidad respecto al modelo original; se recomienda validar en el caso de uso concreto. Además, la información sobre benchmarks es inexistente, por lo que se aconseja realizar una evaluación propia antes de desplegar en producción.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
