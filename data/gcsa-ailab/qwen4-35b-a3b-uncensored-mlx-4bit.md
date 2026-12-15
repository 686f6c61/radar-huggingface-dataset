# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B-Uncensored, publicada por GCSA-AiLab. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (según la nomenclatura A3B), derivado de la familia Qwen4 y ajustado para eliminar las restricciones de contenido ("uncensored"). El paquete está pensado exclusivamente para ejecutarse en Apple Silicon mediante el framework MLX.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo de Apple con un presupuesto de memoria reducido gracias a la cuantización afín en grupos de 64 con routers de 8 bits. No obstante, la información publicada es escasa: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no proporciona benchmarks propios para la versión 4-bit.

El modelo base reporta una evaluación FP8 de 181/200 en las primeras 200 preguntas de MMLU (limitadas a álgebra abstracta y anatomía), pero no hay métricas independientes para esta conversión MLX. La licencia es Apache-2.0, lo que facilita el uso comercial, aunque el carácter "uncensored" introduce riesgos de contenido que deben evaluarse antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 35B (según nomenclatura del ID; recuento sin verificar) |
| Parametros activos | ~3B (según nomenclatura A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX con cuantización afín en grupos de 64 y routers de 8 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (69 shards, ~30,41 GiB en disco) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts de la familia Qwen4, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La versión publicada es una conversión a 4 bits en formato MLX del modelo FP8 fusionado, realizada con cuantización afín en grupos de 64 y routers de 8 bits. Incluye los shards nativos PLE y no incorpora cabecera MTP ni adaptador separado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el modelo base fue ajustado para eliminar restricciones de contenido ("uncensored"), pero no detalla la metodología de ese ajuste. La model card menciona que la evaluación FP8 del modelo base usó el adaptador antes de la fusión, lo que sugiere un proceso de ajuste con adaptadores (posiblemente LoRA) no documentado en detalle.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y respuesta a preguntas (evaluado parcialmente en MMLU).
- Modo de pensamiento ("thinking") controlable mediante el flag `--thinking off` en el script de ejemplo.
- Procesamiento multimodal: la model card menciona archivos de procesador e "image test", lo que sugiere capacidad de visión, aunque no se documenta explícitamente.
- Soporte de tokenizador nativo y tokenizador de compatibilidad (este último puede producir IDs distintos).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta capacidad multilingüe más allá de inglés y chino.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización 4-bit permiten ejecutar un MoE de 35B en equipos con memoria unificada, usando el script `chat_mlx.py` incluido en el repositorio.
- Experimentación con modelos sin restricciones de contenido: investigadores que necesiten estudiar el comportamiento de modelos "uncensored" pueden usar esta versión para comparar respuestas frente a variantes alineadas.
- Generación de texto en inglés y chino: el modelo soporta ambos idiomas, lo que lo hace adecuado para tareas bilingües de redacción o resumen en esos dos idiomas.
- Evaluación de cuantización: al ser una conversión 4-bit de un modelo FP8, sirve para medir la degradación de calidad introducida por la cuantización en tareas de razonamiento (como la suma `2+3` reportada en las pruebas del autor).
- Prototipado de aplicaciones de chat con modo thinking: el flag `--thinking off` permite alternar entre respuestas directas y razonamiento extendido, útil para comparar latencia y calidad.
- Docencia y formación en despliegue de MoE: el paquete incluye 69 shards, índice, configuración, tokenizador y archivos de procesador, lo que lo convierte en un ejemplo práctico de estructura de un modelo MoE cuantizado en MLX.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas, FP8, modelo base) | 181/200 | Limitado a álgebra abstracta y anatomía; evaluación con adaptador antes de la fusión |
| MMLU (versión MLX 4-bit) | no disponible | El autor indica que el paquete 4-bit no tiene puntuación separada |
| Prueba de suma `2+3` | 5 | Única prueba de texto realizada por el autor |
| Pruebas de imagen | no disponible | El autor indica que no se realizaron pruebas de imagen |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa aproximadamente 30,41 GiB en disco (69 shards); el autor advierte que el tamaño en disco es solo parte del presupuesto de memoria, por lo que se recomienda al menos 32-36 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX (el paquete está etiquetado como `mlx` y usa la librería `mlx`).
- GPU recomendadas: no disponible para GPU NVIDIA/AMD; el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: no aplica en el sentido habitual (no es un formato CUDA); en Apple Silicon requeriría equipos con memoria unificada de 32 GB o superior (por ejemplo, Mac Studio o MacBook Pro de gama alta).
- Opciones de despliegue: MLX (librería nativa), oMLX 0.8.6rc2 (probado por el autor), script `chat_mlx.py` incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito de código: el helper de texto ejecuta código Python local con `trust_remote_code=True` para el tokenizador y el procesador nativos; oMLX bloquea código personalizado por defecto y el autor recomienda habilitarlo solo en un proceso aislado tras revisar el código.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas. Los datos disponibles no incluyen benchmarks comparativos ni especificaciones de modelos rivales. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B totales / ~3B activos | no disponible | Apache-2.0 | MLX 4-bit | Este modelo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo es "uncensored": se ha ajustado para eliminar restricciones de contenido, lo que incrementa el riesgo de generar material sensible, ofensivo o inseguro. Debe evaluarse antes de cualquier despliegue en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasa de alucinación; la única prueba de texto reportada es una suma elemental.
- Idiomas limitados a inglés y chino; no hay soporte documentado para castellano ni otros idiomas.
- Longitud de contexto no disponible, lo que impide planificar tareas de contexto largo.
- La cuantización 4-bit puede degradar la calidad respecto al modelo FP8; el autor no proporciona métricas comparativas.
- El recuento de parámetros no está verificado (el propio repositorio lo advierte) y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Requiere `trust_remote_code=True` para el tokenizador y el procesador nativos, lo que implica ejecutar código Python local; debe revisarse el código antes de habilitarlo.
- El tokenizador de compatibilidad puede producir IDs de token distintos al nativo, lo que puede afectar a la reproducibilidad.
- Compatibilidad de runtime: es necesario verificar que el runtime soporte Qwen4 antes de cargar el modelo.
- Licencia Apache-2.0: permite uso comercial, pero el carácter "uncensored" puede entrar en conflicto con políticas de contenido de plataformas o marcos regulatorios.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No se documenta soporte de tool calling, agentes ni function calling, lo que limita su uso en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/pt.md
- Archivos originales 4bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX/tree/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/4bit
- PROVENANCE.json: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX/blob/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/4bit/PROVENANCE.json
- Evaluación MMLU FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/bca3ef38afd024b5a48f4ad3248457f5fed1a7b8/README_EN.md
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/LICENSE
