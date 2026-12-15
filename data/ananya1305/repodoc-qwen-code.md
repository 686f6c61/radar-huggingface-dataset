# ananya1305/repodoc-qwen-code

## Resumen

RepoDoc Qwen Code es un ajuste fino mediante QLoRA de Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario ananya1305, especializado en generar resúmenes de una sola frase (estilo docstring) a partir del código de funciones Python. El modelo resuelve un problema muy concreto de documentación automática: dado el cuerpo de una función, produce una descripción concisa y precisa de su propósito, lo que facilita la generación de documentación en repositorios y pipelines de integración continua.

Se trata de un modelo de 1.500 millones de parámetros con arquitectura transformer decoder-only, derivado de Qwen2.5-Coder-1.5B-Instruct (licencia Apache 2.0). El ajuste se realizó con QLoRA sobre el dataset CodeXGLUE code-to-text en su variante Python, y el autor publica tanto los pesos fusionados en 16 bits (safetensors) como una cuantización Q4_K_M en formato GGUF lista para Ollama. Todos los resultados publicados se obtuvieron con esa cuantización de 4 bits, lo que resulta relevante para despliegues en hardware modesto.

Su relevancia actual radica en que demuestra que un ajuste fino pequeño y reproducible (entrenado en una única GPU de 8 GB) puede superar a modelos como CodeBERT o CodeT5-base en la tarea de resumen de código, con un coste de inferencia muy bajo. Existe un modelo hermano, `ananya1305/repodoc-qwen-callee`, entrenado con la misma configuración pero que además recibe los resúmenes de las funciones invocadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso maximo de 1.024 tokens y las funciones largas se truncan a 3.000 caracteres en el prompt |
| Tipos de cuantizacion | 16 bits (safetensors fusionado) y 4 bits Q4_K_M (GGUF, aproximadamente 1 GB) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención causal estándar. El ajuste se realizó con QLoRA: la base se congeló en cuantización 4-bit NF4 y se entrenaron adaptadores LoRA sobre todas las proyecciones de atención y MLP (q, k, v, o, gate, up, down), que posteriormente se fusionaron en el modelo base en 16 bits. La configuración LoRA fue rango 16, alpha 32 y dropout 0,05.

El entrenamiento empleó un optimizador con tasa de aprendizaje 2e-4, schedule coseno, 3 % de warmup, batch efectivo de 16, una época y longitud máxima de 1.024 tokens. La pérdida se calculó únicamente sobre la respuesta, no sobre el prompt. Los datos provienen de CodeXGLUE code-to-text (Python), con un split fijo de 30.000 funciones para entrenamiento. Todo el entrenamiento se ejecutó en una única NVIDIA RTX 5060 de 8 GB. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de resúmenes de una sola frase en estilo docstring para funciones Python.
- Especialización en la tarea code-to-text (resumen de código), no es un modelo de chat general.
- Sigue un formato de prompt fijo con mensaje de sistema y mensaje de usuario concretos; fuera de ese formato no hay garantías de comportamiento.
- Capacidad multilingüe limitada: solo inglés según la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Compatible con el pipeline `text-generation` de `transformers` y con Ollama mediante el Modelfile incluido.

## Casos de uso

- Documentación automática de repositorios: el modelo se aplica función a función para generar docstrings de una frase que luego se insertan o revisan en el código, reduciendo el trabajo manual de documentación en bases de código Python grandes.
- Integración en pipelines de CI/CD: como paso previo a un pull request, se ejecuta el modelo sobre las funciones modificadas para comprobar si falta documentación o para proponer docstrings en las revisiones.
- Generación de índices de API: a partir de los resúmenes generados se construye un índice navegable de funciones y módulos que alimenta portales de documentación internos.
- Enriquecimiento de datasets de código: los resúmenes producidos pueden usarse como etiquetas auxiliares para entrenar modelos de búsqueda semántica o de recuperación de código.
- Asistentes de IDE especializados: el modelo puede servir como backend de una extensión que, al situar el cursor sobre una función, muestre un resumen generado en tiempo real; su tamaño de 1,5 B y su cuantización de 1 GB lo hacen viable en portátiles.
- Análisis de legado: para bases de código heredadas sin documentación, el modelo permite generar descripciones iniciales de funciones que ayuden a los equipos a comprender el comportamiento antes de refactorizar.
- Educación y revisión de código: en contextos de formación, el modelo puede comparar el resumen generado con el docstring escrito por el estudiante para detectar descripciones imprecisas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre CodeXGLUE code-to-text (Python), métricas oficiales BLEU-4 suavizado, ROUGE-L y BERTScore F1 con roberta-large, escala 0-100. Todos los resultados se obtuvieron con la cuantización Q4_K_M servida por Ollama con decodificación greedy.

| Conjunto de prueba | BLEU-4 | ROUGE-L | BERTScore F1 |
|---|---|---|---|
| Test completo (14.918 funciones) | 20,10 | 38,84 | 89,68 |
| Muestra de 2.000 funciones | 20,19 | 38,91 | 89,65 |
| Muestra de 2.000 funciones, modelo base sin ajuste | 8,12 | 23,19 | 86,86 |

Comparación publicada por el autor en el mismo test completo: CodeBERT obtiene 19,06 de BLEU-4 y CodeT5-base 20,01 de BLEU-4, ambos entrenados con aproximadamente 8 veces más datos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en 16 bits (pesos de 1,5 B más overhead) y alrededor de 1 GB en la cuantización Q4_K_M.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para la versión de 16 bits; la versión Q4_K_M funciona en GPUs de 2 GB o incluso en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con la cuantización de 4 bits. El propio autor entrenó en una RTX 5060 de 8 GB.
- Opciones de despliegue: `transformers` (pesos safetensors), Ollama (Modelfile incluido), llama.cpp u otros runtimes compatibles con GGUF, y text-generation-inference por los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU-4 (test completo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepoDoc Qwen Code | 1,5 B | No disponible (entrenamiento a 1.024 tokens) | 20,10 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| CodeBERT | No disponible | No disponible | 19,06 | No disponible | Hugging Face |
| CodeT5-base | No disponible | No disponible | 20,01 | No disponible | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base sin ajuste) | 1,5 B | No disponible | 8,12 (muestra de 2.000) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo procesa Python y solo genera resúmenes de una frase en estilo docstring; no es un modelo de chat general y fallará fuera de ese formato.
- Las funciones largas se truncan a 3.000 caracteres en el prompt, por lo que el resumen puede perder información relevante en funciones extensas.
- El prompt está fijado en el entrenamiento: desviarse del mensaje de sistema o del formato de usuario puede degradar la calidad de forma notable.
- Riesgo de alucinación: al ser un modelo de 1,5 B, puede describir comportamientos que no están en el código, especialmente en funciones con lógica compleja o dependencias externas.
- Los benchmarks publicados se obtuvieron con la cuantización Q4_K_M; la versión de 16 bits no tiene métricas reportadas por el autor.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar las obligaciones de atribución del modelo base Qwen2.5-Coder.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por parte de terceros.
- El repositorio ocupa 4,1 GB, lo que incluye tanto los pesos en 16 bits como la cuantización GGUF; hay que descargar solo los archivos necesarios según el runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ananya1305/repodoc-qwen-code
- Modelo hermano (con resúmenes de funciones invocadas): https://huggingface.co/ananya1305/repodoc-qwen-callee
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset CodeXGLUE code-to-text: https://huggingface.co/datasets/google/code_x_glue_ct_code_to_text
