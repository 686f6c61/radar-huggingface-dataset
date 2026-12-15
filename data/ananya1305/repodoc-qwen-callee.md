# ananya1305/repodoc-qwen-callee

## Resumen

RepoDoc Qwen callee es un ajuste fino mediante QLoRA de Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario ananya1305, especializado en generar resúmenes de una frase (estilo docstring) para funciones Python. Su rasgo diferencial es que el prompt incluye los resúmenes de las funciones invocadas (callees), lo que permite documentar un repositorio recorriendo su grafo de llamadas de abajo arriba: cuando se llega a una función, sus dependencias ya están resumidas.

El modelo parte de una base de 1.500 millones de parámetros con arquitectura transformer decoder-only y se entrenó sobre el conjunto CodeXGLUE code-to-text (Python) con 30.000 funciones. La ventana de contexto efectiva en entrenamiento es de 1.024 tokens y las funciones largas se truncan a 3.000 caracteres en el prompt. Se distribuye en safetensors (16 bits fusionado) y en GGUF Q4_K_M (unos 1 GB), con soporte para Ollama y transformers.

Es relevante porque demuestra que inyectar contexto estructural del código (resúmenes de callees) mejora de forma medible la calidad de la documentación generada: en funciones con callees, el BLEU-4 sube 3,9 puntos respecto al modelo hermano entrenado solo con código. Todo el entrenamiento se realizó en una única GPU de consumo (RTX 5060 de 8 GB), lo que lo convierte en un caso práctico de ajuste eficiente para tareas de documentación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) |
| Parametros totales | 1.500 millones (base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens en entrenamiento; contexto nativo de Qwen2.5-Coder no disponible en la información |
| Tipos de cuantizacion | 16 bits (safetensors fusionado) y Q4_K_M (GGUF, unos 1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B-Instruct. El ajuste se realizó con QLoRA: la base se congeló en 4 bits NF4 y se entrenaron adaptadores LoRA (rango 16, alpha 32, dropout 0,05) sobre todas las proyecciones de atención y MLP (q, k, v, o, gate, up, down), que después se fusionaron en el modelo base de 16 bits. El optimizador fue AdamW con tasa de aprendizaje 2e-4, schedule coseno, 3 % de warmup, batch efectivo de 16 y una época con longitud máxima de 1.024 tokens. La pérdida se calcula únicamente sobre la respuesta, no sobre el prompt.

Los datos provienen de CodeXGLUE code-to-text (Python), con un split fijo de 30.000 funciones para entrenamiento. De los 27.823 ejemplos cuyo fichero fuente se pudo recuperar, 9.672 tenían al menos un callee documentado; los resúmenes de callees usados en entrenamiento eran la primera frase de sus docstrings reales, tomadas de funciones del mismo fichero. Se listan hasta 4 callees por prompt, con cada resumen limitado a 40 palabras. El entrenamiento completo se ejecutó en una NVIDIA RTX 5060 de 8 GB.

## Capacidades

- Generación de resúmenes de una frase en estilo docstring para funciones Python.
- Condicionamiento por contexto de callees: acepta hasta 4 resúmenes de funciones invocadas en el prompt.
- Generación de texto en inglés, orientada exclusivamente a la tarea de documentación de código.
- Soporte de conversación con plantilla de chat (formato Qwen) y decodificación greedy.
- Compatibilidad con tool calling, agentes o razonamiento multi-paso: no disponible; el modelo no está entrenado para esas tareas.
- Capacidades multilingües: limitadas al inglés.
- Modo de pensamiento (etiquetas think), visión o audio: no disponibles.

## Casos de uso

- Documentación automática de repositorios Python: recorriendo el grafo de llamadas de abajo arriba, el modelo genera docstrings coherentes con los de sus dependencias, lo que mejora la consistencia terminológica en todo el proyecto.
- Integración en pipelines de CI/CD: un paso de pre-commit o de revisión de pull requests puede generar o actualizar docstrings de funciones modificadas antes de fusionar cambios.
- Generación de documentación de API interna: a partir de un módulo Python, se produce un índice de resúmenes de una frase por función que alimenta un portal de documentación o un fichero README.
- Asistencia a desarrolladores en IDE: como servicio local vía Ollama (GGUF Q4_K_M de unos 1 GB), el modelo sugiere docstrings al escribir una función, con baja latencia en GPU de consumo.
- Onboarding de nuevos miembros del equipo: resúmenes generados para funciones sin docstring permiten comprender rápidamente la lógica de un código heredado.
- Evaluación comparativa de enfoques de documentación: el modelo sirve como referencia experimental para medir el impacto de incluir contexto de callees frente a documentar solo con el código de la función.
- Generación de datasets de entrenamiento: los resúmenes producidos pueden usarse como datos sintéticos para ajustar modelos más pequeños o para validar heurísticas de calidad de documentación.

## Benchmarks y rendimiento

Métricas oficiales de CodeXGLUE (BLEU-4 suavizado, ROUGE-L y BERTScore F1 con roberta-large, escala 0-100) frente a los docstrings reales. Todos los resultados provienen del fichero GGUF Q4_K_M servido con Ollama y decodificación greedy.

**Conjunto de test completo (14.918 funciones):**

| Resúmenes de callees dados | BLEU-4 | ROUGE-L | BERTScore F1 | BLEU-4 en las 4.529 funciones con callees |
|---|---|---|---|---|
| Docstrings reales de los callees | 21,24 | 39,86 | 89,79 | 24,07 |
| Resúmenes escritos por el propio modelo | 20,17 | 38,94 | 89,66 | 20,52 |
| Modelo hermano solo-código (comparación) | 20,10 | 38,84 | 89,68 | 20,20 |

**Muestra de 2.000 funciones del test:**

| Resúmenes de callees dados | BLEU-4 | ROUGE-L | BERTScore F1 |
|---|---|---|---|
| Ninguno | 20,28 | 39,11 | 89,64 |
| Docstrings reales de los callees | 21,58 | 40,13 | 89,82 |
| Resúmenes escritos por el propio modelo | 20,46 | 38,93 | 89,68 |
| Modelo base sin ajuste | 8,12 | 23,19 | 86,86 |

En funciones con callees, los docstrings reales elevan el BLEU-4 en 3,9 puntos respecto al modelo solo-código (IC bootstrap del 95 %: +3,4 a +4,3). Con los resúmenes propios del modelo la ganancia es de 0,3 (IC −0,00 a +0,64), porque fue entrenado con docstrings reales, que son más específicos que sus propios resúmenes. Como referencia, los resultados publicados en el mismo test completo son CodeBERT 19,06 y CodeT5-base 20,01 BLEU-4, entrenados con aproximadamente 8 veces más datos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-4 GB en 16 bits (1.500 millones de parámetros), y aproximadamente 1 GB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con 4 GB o más para 16 bits; para Q4_K_M basta con GPU de 2 GB o incluso CPU.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090, RTX 5060 y similares; el entrenamiento se hizo en una RTX 5060 de 8 GB.
- Opciones de despliegue: transformers (safetensors), Ollama (GGUF con Modelfile incluido) y text-generation-inference (etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponible; el autor usa decodificación greedy con temperatura 0 en Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU-4 (test completo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepoDoc Qwen callee | 1,5B | 1.024 tokens (entrenamiento) | 21,24 (con docstrings reales de callees) | Apache 2.0 | Hugging Face, GGUF, Ollama |
| RepoDoc Qwen code (hermano) | 1,5B | 1.024 tokens (entrenamiento) | 20,10 | Apache 2.0 | Hugging Face |
| CodeBERT | 125M | 512 tokens | 19,06 | MIT (según publicación original) | Hugging Face |
| CodeT5-base | 220M | 512 tokens | 20,01 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | Contexto nativo de Qwen2.5 | 8,12 (muestra de 2.000) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo Python y solo resúmenes de una frase en estilo docstring; no es un modelo de chat general.
- Las funciones largas se truncan a 3.000 caracteres en el prompt.
- La ganancia por contexto de callees depende de la calidad de los resúmenes de callees proporcionados; con resúmenes generados por el propio modelo la mejora es marginal (0,3 BLEU-4).
- Entrenado únicamente en inglés; no se garantiza calidad en otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente; al ser un modelo de generación de texto, puede producir descripciones imprecisas de la lógica de la función.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; el modelo base Qwen2.5-Coder-1.5B-Instruct también es Apache 2.0.
- En producción, fijar temperatura 0 y usar exactamente el formato de prompt de entrenamiento (mensaje de sistema y bloque "Functions it calls" solo cuando haya callees).
- El recuento de descargas y likes es 0 en el momento de la consulta; el modelo es reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ananya1305/repodoc-qwen-callee
- Modelo hermano (solo código): https://huggingface.co/ananya1305/repodoc-qwen-code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset CodeXGLUE code-to-text: https://huggingface.co/datasets/google/code_x_glue_ct_code_to_text
