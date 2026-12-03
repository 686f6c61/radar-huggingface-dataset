# CodeImageGen/Pictor-27B-SFT

## Resumen

Pictor-27B-SFT es un modelo de generación de imágenes basado en código: en lugar de producir píxeles directamente, escribe un programa JavaScript que, al renderizarse en Chrome headless, genera la imagen final. Desarrollado por CodeImageGen, parte del modelo base Qwen/Qwen3.8-27B (26.895.998.464 parámetros) y se ha afinado mediante SFT sobre el dataset Pictor-SFT-35k. Es el checkpoint intermedio de la familia Pictor y el punto de partida de los modelos de 27B entrenados con GRPO.

La relevancia de este modelo es metodológica: la model card lo describe explícitamente como un modelo de comparación del paper «Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards» (arXiv:2612.02434), no como el modelo publicado por el equipo. Sirve para aislar el efecto del SFT frente a las variantes posteriores con refuerzo (Pictor-27B, ablaciones IR/PR/avgR) y frente a la variante de 9B.

Al ser un fine-tune de Qwen3.8-27B, hereda la arquitectura y la ventana de contexto del modelo base, aunque la información disponible no detalla ni la longitud de contexto ni la composición del corpus de entrenamiento. El modelo se distribuye en safetensors con pesos fusionados en fp16 y una cabeza MTP opcional para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.8-27B; tag `qwen3_5_text`) |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 fusionado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en fp16; `model-mtp.safetensors` opcional para decodificación especulativa) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 27 mil millones de parámetros derivado de Qwen3.8-27B. El entrenamiento consiste en un ajuste supervisado (SFT) sobre el dataset Pictor-SFT-35k, que enseña al modelo a traducir un prompt textual en un programa JavaScript cuya ejecución en Chrome headless produce la imagen. No se aplicó recompensa ni RL en esta etapa: la model card indica explícitamente «Reward: none» y «Training: SFT», con el checkpoint 2200 como versión publicada.

La innovación técnica principal es el paradigma de generación de imágenes mediante código ejecutable, que permite composiciones programáticas (formas, gradientes, transformaciones) en lugar de difusión sobre píxeles. El repositorio incluye además una cabeza MTP (multi-token prediction) opcional para decodificación especulativa, lo que sugiere que el modelo base incorpora mecanismos de predicción multi-token. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de alineación adicionales.

## Capacidades

- Generación de código JavaScript a partir de descripciones en lenguaje natural, orientado a la síntesis de imágenes.
- Generación de imágenes mediante renderizado del programa en Chrome headless (paradigma code-based image generation).
- Generación de texto conversacional, heredada del modelo base Qwen3.8-27B.
- Decodificación especulativa opcional mediante la cabeza MTP incluida en el repositorio.
- Razonamiento de varios pasos para descomponer un prompt visual en instrucciones de dibujo programáticas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en generación de imágenes basada en código: sirve como baseline SFT para comparar con las variantes GRPO de la familia Pictor y medir la contribución del refuerzo sobre el ajuste supervisado.
- Reproducción de experimentos del paper: al ser el checkpoint intermedio declarado, permite replicar las curvas de ablación (IR, PR, avgR) y validar los resultados publicados en GenEval2.
- Generación de ilustraciones vectoriales y programáticas: el modelo produce código JavaScript que puede renderizarse a SVG o canvas, útil para gráficos escalables y editables en lugar de mapas de bits.
- Creación de assets para interfaces: dado un prompt de estilo, el modelo puede generar componentes visuales reproducibles (iconos, patrones, fondos) cuyo código es versionable en un repositorio.
- Docencia y divulgación: el par prompt → código → imagen es un caso didáctico claro para explicar pipelines de generación condicionada y evaluación con renderizadores deterministas.
- Evaluación comparativa de modelos de imagen: al generar código en lugar de píxeles, facilita métricas objetivas sobre la estructura del programa y auditorías de sesgo en las instrucciones de dibujo.
- Prototipado rápido de visualizaciones: integrado en un pipeline con Chrome headless, permite iterar sobre variaciones de un gráfico o diagrama modificando el prompt y volviendo a renderizar.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de GenEval2 para este checkpoint:

| Benchmark | Métrica | Pictor-27B-SFT |
|---|---|---|
| GenEval2 | GM | 43,9 |
| GenEval2 | AM | 73,4 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con los modelos de la misma familia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 54 GB solo para pesos (26,9 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- GPU recomendadas para fp16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con tensor parallelism (por ejemplo, 2× A100 40 GB o 2× RTX 4090 24 GB con sharding).
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en fp16; requeriría cuantización (no publicada en el repositorio) para intentar encajar en 24 GB, lo que no está documentado.
- Opciones de despliegue: la model card solo documenta el script `grpo.t2i.eval.generate_one` del repositorio (aún no publicado). No se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Dependencia adicional: el pipeline requiere Chrome headless como renderizador, lo que añade requisitos de entorno más allá de la GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pictor-27B-SFT (este) | 26,9 B | no disponible | Generación de imágenes vía JavaScript + SFT | Apache-2.0 | Hugging Face |
| Pictor-27B | no disponible | no disponible | Igual paradigma, con GRPO (modelo publicado) | Apache-2.0 | Hugging Face |
| Pictor-9B-SFT | no disponible | no disponible | Versión reducida del mismo enfoque | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | no disponible | no disponible | Modelo base de texto | Apache-2.0 | Hugging Face |

La comparación con modelos de difusión convencionales (por ejemplo, familias Stable Diffusion o FLUX) no está disponible en la información proporcionada, y no se han publicado métricas cruzadas con ellos en este contexto.

## Limitaciones y advertencias

- Es un modelo de comparación, no el modelo publicado por el equipo: para uso práctico, la model card remite a Pictor-27B.
- La calidad de la imagen depende del renderizador Chrome headless y del entorno de ejecución; el repositorio con el setup aún no está publicado («coming soon»), lo que limita la reproducibilidad inmediata.
- Riesgo de alucinación en el código generado: programas JavaScript inválidos o con errores de renderizado pueden producir imágenes vacías o incorrectas sin aviso claro.
- No se documentan sesgos conocidos, composición del dataset de SFT ni filtros de seguridad; el dataset Pictor-SFT-35k no está descrito en detalle en la información disponible.
- Idiomas soportados no especificados: el comportamiento multilingüe en los prompts no está garantizado.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado de Qwen3.8-27B conviene revisar también las condiciones del modelo base.
- Requisitos de hardware elevados (≈54 GB en fp16) y ausencia de cuantizaciones publicadas dificultan el despliegue en entornos de consumo.
- No hay información sobre tool calling, modo thinking ni longitud de contexto, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Modelo publicado (recomendado por el autor): https://huggingface.co/CodeImageGen/Pictor-27B
- Ablación IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Ablación PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Ablación avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2612.02434
- Página del proyecto: https://codeimagegen.github.io
