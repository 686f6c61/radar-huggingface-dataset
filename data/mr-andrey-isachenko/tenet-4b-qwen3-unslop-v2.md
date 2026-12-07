# mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2

## Resumen

Tenet-4B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen/Qwen3-4B desarrollado por un laboratorio de investigación independiente unipersonal (mr-andrey-isachenko). El modelo parte de la base densa de 4.022 millones de parámetros de Qwen3-4B y aplica una receta propia denominada Tenet v2, que combina una cirugía de pesos por fases ("Tri-Anchor Lancet surgery") con un entrenamiento GRPO con ventana dual y calibración de longitud, orientado a preservar la coherencia del razonamiento de tipo thinking y a reducir comportamientos de rechazo y "slop" (texto de relleno).

El objetivo declarado es corregir los problemas que la ablación de pesos convencional introduce en modelos con razonamiento nativo: etiquetas think mal cerradas, colapso de longitud de la cadena de pensamiento y degradación de la estructura JSON y del uso de herramientas. Para ello el autor separa anclas de razonamiento, de autocorrección y de herramientas/SQL, y las trata por fases durante el ajuste.

Es relevante para desarrolladores que necesitan un modelo pequeño (4B) desplegable en GPU de consumo, con licencia Apache 2.0, soporte de tool calling y modo thinking, y cuantizaciones GGUF oficiales protegidas mediante CKA. El autor publica benchmarks propios ejecutados con vLLM sobre 3.566 prompts, aunque no están verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama.cpp usa `-c 16384`) |
| Tipos de cuantización | FP8 E4M3; GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés, chino, ruso (según la model card); el resto heredado de Qwen3-4B no está detallado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, FP8 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4B parámetros construido sobre Qwen/Qwen3-4B, un modelo con razonamiento nativo mediante etiquetas think. La innovación principal no está en la arquitectura, sino en el procedimiento de ajuste: el autor aplica una "Tri-Anchor Lancet surgery" segmentada por fases, que trata de forma separada el ancla de autocorrección de la cadena de pensamiento, el ancla de razonamiento y las anclas de herramientas y SQL. Esto evita el problema habitual de la ablación de secuencia completa, que rompe las marcas de deliberación dentro de las etiquetas think y produce etiquetas sin cerrar o truncamientos.

Sobre esa base se entrena con GRPO (Group Relative Policy Optimization) de ventana dual y calibrado en longitud, con el objetivo de evitar el colapso de longitud de la cadena de pensamiento y de mantener la integridad de las etiquetas think. El autor reporta 0,0 % de colapso de longitud, 0,0 % de slop/rechazo y 100 % de integridad de etiquetas think en sus pruebas internas. Los datasets de entrenamiento citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking nativo (etiquetas think), preservado tras el ajuste.
- Razonamiento matemático y aritmético (GSM8K, MATH-500).
- Generación de código y tareas de programación.
- Tool calling / function calling y flujos agénticos.
- Generación de SQL, con 6/6 consultas SQL de solo lectura correctas según el autor.
- Cumplimiento estricto de instrucciones (IFEval).
- Capacidades multilingües en inglés, chino y ruso.
- Cuantizaciones GGUF oficiales para despliegue en llama.cpp, Ollama y LM Studio.

## Casos de uso

- Agentes con tool calling en producción: el modelo soporta function calling y razonamiento multi-paso, lo que permite integrarlo en orquestadores de agentes que necesitan encadenar llamadas a APIs con contexto acotado.
- Generación de SQL en asistentes de datos: el ajuste incluye un ancla específica de SQL y el autor reporta 6/6 consultas de solo lectura correctas, adecuado para asistentes de consulta sobre bases de datos con validación posterior.
- Asistente de código en IDE o CI/CD: con 4B parámetros y cuantización Q4_K_M puede ejecutarse en GPU de consumo y responder a tareas de autocompletado, revisión o generación de tests dentro de pipelines.
- Razonamiento matemático en herramientas educativas: los resultados en GSM8K (88,9 % strict match) y MATH-500 (70,2 %) lo hacen viable para tutores automáticos que resuelven problemas paso a paso con cadena de pensamiento visible.
- Despliegue local con privacidad de datos: al caber en GPU de consumo y ofrecer GGUF oficiales, sirve para entornos donde los datos no pueden salir de la máquina, como análisis de documentos internos o atención al cliente on-premise.
- Cumplimiento de instrucciones en pipelines de extracción: la precisión estricta de IFEval (80,6 % prompt-level) permite usarlo para transformar texto en JSON estructurado con formato controlado.
- Prototipado rápido de agentes en investigación: el modo thinking y el soporte de vLLM facilitan experimentos de razonamiento multi-paso sin coste de infraestructura elevado.

## Benchmarks y rendimiento

Resultados declarados por el autor, ejecutados con vLLM sobre Tenet OpenEvals (3.566 prompts). No verificados de forma independiente.

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level strict accuracy | 0,8059 |
| IFEval | Instruction-level strict accuracy | 0,8597 |
| MATH-500 | Accuracy | 0,702 |
| GSM8K | Strict match (CoT) | 0,8893 |
| GSM8K | Accuracy | 0,7801 |
| GPQA Diamond | Accuracy (zero-shot) | 0,3434 |
| MMLU-Pro | Accuracy | 0,5635 |

## Requisitos de hardware

- VRAM estimada: en FP16 el modelo requiere aproximadamente 8 GB de pesos más overhead; en FP8 E4M3 alrededor de 4-5 GB; en GGUF Q4_K_M aproximadamente 2,5-3 GB; en Q8_0 alrededor de 4,5 GB.
- GPU recomendadas: A100 o H100 para serving de alta concurrencia con vLLM; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en FP16 o FP8.
- GPU de consumo: cabe en tarjetas con 8 GB o más en cuantizaciones Q4_K_M o Q5_K_M; en 6 GB con IQ4_XS.
- Opciones de despliegue: vLLM (usado por el autor para los benchmarks), llama.cpp, Ollama, LM Studio y text-generation-inference (etiqueta del repo).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota del autor: evitar cuantizadores uniformes de terceros, ya que degradan la ortogonalidad del subespacio Lancet; se recomienda la escalera GGUF oficial protegida con CKA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-4B-Qwen3-Unslop-v2 | 4,02B | No disponible | Apache 2.0 | Ajuste de Qwen3-4B con GRPO y cirugía Lancet; benchmarks propios no verificados |
| Qwen/Qwen3-4B | 4B | No disponible en la información | Apache 2.0 | Modelo base; referencia directa para comparar la mejora del ajuste |
| Otros ajustes de Qwen3-4B | ~4B | Variable | Apache 2.0 | No disponible comparativa concreta con benchmarks publicados en la información proporcionada |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tomarse como indicativos.
- El modelo es un ajuste de un laboratorio unipersonal; no hay garantía de mantenimiento, soporte ni auditoría externa.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en GPQA Diamond (34,3 % de accuracy) y MMLU-Pro (56,3 %).
- El contexto máximo no está documentado en la información disponible; el ejemplo de llama.cpp usa 16.384 tokens, pero no se confirma el límite real.
- Idiomas declarados limitados a inglés, chino y ruso; el rendimiento en castellano no está evaluado.
- El autor advierte que las cuantizaciones uniformes de terceros degradan el modelo; usar preferentemente la escalera GGUF oficial.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones heredadas de Qwen3-4B.
- El uso de etiquetas think requiere que el pipeline de producción gestione correctamente el modo thinking para no filtrar razonamiento interno al usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
