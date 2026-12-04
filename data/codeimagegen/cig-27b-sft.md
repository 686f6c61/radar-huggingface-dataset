# CodeImageGen/CIG-27B-SFT

## Resumen

CIG-27B-SFT (publicado en la model card como Pictor-27B-SFT) es un modelo de generación de imágenes basado en código: recibe un prompt de texto y escribe un programa JavaScript que, renderizado en un Chrome headless, produce la imagen final. No genera píxeles directamente, sino código ejecutable que dibuja la escena. Lo desarrolla el grupo CodeImageGen y se presenta en el artículo "Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards" (arXiv:2612.02434).

Se trata de un fine-tuning por SFT (supervised fine-tuning) sobre Qwen3.8-27B, con 26.895.998.464 parámetros y pesos en safetensors (fp16, fusionados). El checkpoint corresponde al paso 2200 del entrenamiento y sirve como punto de partida de los modelos de 27B entrenados con GRPO del mismo grupo. Es, por tanto, un modelo de comparación más que el modelo final publicado por los autores.

Su relevancia es doble: por un lado, explora una vía alternativa a los modelos de difusión para text-to-image (generación mediante código, potencialmente más interpretable y controlable); por otro, documenta la línea de ablaciones del paper. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), tag `qwen3_5_text`; incluye cabeza MTP opcional para decodificación especulativa |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; sin variantes GGUF/AWQ documentadas) |
| Idiomas soportados | no disponible (la model card no detalla idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16, pesos fusionados); incluye `model-mtp.safetensors` opcional |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer de aproximadamente 27 mil millones de parámetros. Sobre esa base se aplica un SFT sobre el dataset Pictor-SFT-35k, compuesto por pares prompt–programa JavaScript orientados a la generación de imágenes por código. El checkpoint publicado corresponde al paso 2200 del entrenamiento, en precisión fp16 con pesos fusionados. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas posteriores de RLHF o DPO (en este modelo el campo "reward" figura como "none").

La innovación técnica central no está en la arquitectura sino en el paradigma: el modelo emite código JavaScript que se ejecuta en un navegador headless para renderizar la imagen. El repositorio incluye además una cabeza MTP (multi-token prediction) opcional para decodificación especulativa, lo que puede acelerar la inferencia. El entorno de renderizado y las herramientas de evaluación se publican en un repositorio de GitHub todavía no disponible en el momento de la ficha.

## Capacidades

- Generación de código JavaScript a partir de descripciones en lenguaje natural, orientado a dibujar escenas visuales.
- Generación de imágenes por renderizado de código en Chrome headless (text-to-image indirecto).
- Generación de texto conversacional, heredada del modelo base Qwen3.8-27B.
- Decodificación especulativa mediante la cabeza MTP opcional.
- Razonamiento multi-paso implícito en la escritura de programas (composición de formas, colores, posiciones y estilos).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Generación de ilustraciones programáticas: dado un prompt como "un zorro rojo en la nieve", el modelo escribe un programa JavaScript que dibuja la escena, útil cuando se necesita una imagen reproducible y editable como código.
- Prototipado rápido de gráficos vectoriales o canvas: el código generado puede adaptarse a distintos tamaños y paletas sin regenerar la imagen desde cero.
- Creación de diagramas y visualizaciones simples: al producir código, el resultado es inspeccionable y modificable, lo que encaja en flujos donde la trazabilidad importa.
- Investigación en generación de imágenes: sirve como baseline SFT para comparar con los modelos GRPO del mismo grupo y para reproducir las ablaciones del paper.
- Docencia y experimentación: permite estudiar cómo un LLM traduce instrucciones visuales en programas ejecutables, con un pipeline transparente (prompt → código → render).
- Generación de assets para entornos web: el JavaScript resultante puede integrarse directamente en páginas o demos que rendericen en canvas.
- Evaluación comparativa de recompensas: al ser el punto de partida de los modelos de 27B con GRPO, se usa para medir la mejora atribuible al refuerzo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| GenEval2 | GM | 43,9 |
| GenEval2 | AM | 73,4 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 54 GB solo para pesos (26,9 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 64-80 GB para comodidad.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para fp16 sin cuantizar.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en fp16; requeriría cuantización, de la que no se documentan variantes oficiales.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible. El pipeline de evaluación usa `grpo.t2i.eval.generate_one`.
- Además de la GPU, el flujo requiere un Chrome headless para renderizar el código generado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIG-27B-SFT (Pictor-27B-SFT) | ~26,9 B | no disponible | Text-to-image por código JavaScript (SFT) | Apache-2.0 | Hugging Face |
| Pictor-27B | no disponible | no disponible | Text-to-image por código (modelo final, GRPO) | Apache-2.0 (presumible) | Hugging Face |
| Pictor-9B | no disponible | no disponible | Text-to-image por código (versión reducida) | no disponible | Hugging Face |
| Qwen3.8-27B | ~27 B | no disponible | LLM de texto general (base) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de difusión ni con otros LLM en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de comparación del paper, no el modelo final publicado; los autores recomiendan usar Pictor-27B para uso real.
- La generación de imágenes depende de un renderizador (Chrome headless) y de un entorno aún no publicado; sin él, el modelo no produce imágenes directamente.
- No se documentan sesgos conocidos, pero al derivar de un LLM general puede heredar sesgos del modelo base y del dataset SFT.
- Riesgo de alucinación: el código generado puede ser inválido, no renderizar o producir resultados distintos al prompt; no hay garantía de ejecución correcta.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues multilingües o con prompts largos.
- No se documentan cuantizaciones oficiales, lo que dificulta el despliegue en hardware de consumo.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del dataset Pictor-SFT-35k.
- El repositorio de código y el entorno de renderizado figuran como "coming soon", lo que puede bloquear la reproducción en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/CIG-27B-SFT
- Modelo final Pictor-27B: https://huggingface.co/CodeImageGen/Pictor-27B
- Ablación IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Ablación PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Ablación avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2612.02434
- Página del proyecto: https://codeimagegen.github.io
