# CodeImageGen/Pictor-27B-ablation-PR

## Resumen

Pictor-27B-ablation-PR es un modelo de generacion de imagenes basado en codigo, desarrollado por el equipo CodeImageGen. No genera pixeles directamente: recibe un prompt de texto y produce un programa JavaScript que, al renderizarse en un navegador Chrome headless, da lugar a la imagen final. El modelo parte de Qwen/Qwen3.8-27B, un transformer de 26.900 millones de parametros, y se ha afinado mediante SFT seguido de GRPO con una recompensa PR (program-only), es decir, un juez que evalua unicamente el programa generado.

Esta variante concreta es un modelo de ablacion del paper, no el modelo publicado por el equipo. Su interes es experimental: sirve como punto de comparacion frente a las variantes con otras recompensas (IR, avgR) y frente al modelo final Pictor-27B. Resulta relevante para investigadores que estudien recompensas en RL aplicadas a generacion de codigo con proposito visual, y para desarrolladores que quieran entender el paradigma de generacion de imagenes via programas ejecutables en lugar de difusion.

El modelo esta publicado con licencia Apache-2.0, heredada del modelo base, y se distribuye en formato safetensors con pesos fusionados en fp16. Incluye ademas una cabeza MTP opcional para decodificacion especulativa. El contexto, los idiomas soportados y los detalles completos de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.8), derivado de Qwen/Qwen3.8-27B |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados fp16; incluye `model-mtp.safetensors` opcional) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de Qwen3.8-27B, con 26,9 mil millones de parametros. Sobre esa base, el equipo aplico un pipeline de dos fases: primero un ajuste supervisado (SFT) y despues aprendizaje por refuerzo con GRPO. La innovacion central del trabajo no esta en la arquitectura, sino en el bucle de entrenamiento: el modelo aprende a escribir programas JavaScript que, ejecutados en Chrome headless, producen imagenes, y la recompensa se calcula sobre la calidad del resultado visual.

En esta ablacion, la recompensa PR evalua unicamente el programa generado, sin que el juez vea la imagen renderizada. El checkpoint corresponde al paso 250 de GRPO. El modelo incluye una cabeza MTP (multi-token prediction) opcional para decodificacion especulativa, lo que puede acelerar la inferencia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RLHF/DPO mas alla de lo indicado.

## Capacidades

- Generacion de codigo JavaScript a partir de prompts de texto, orientado a producir imagenes renderizables en navegador.
- Generacion de texto conversacional, heredada del modelo base Qwen3.8-27B.
- Razonamiento multi-paso para descomponer un prompt visual en instrucciones de dibujo programaticas.
- Decodificacion especulativa mediante la cabeza MTP opcional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; la salida visual se obtiene por renderizado externo del codigo.

## Casos de uso

- Investigacion en recompensas de RL: sirve como baseline de ablacion para comparar el efecto de una recompensa basada solo en el programa frente a recompensas que evaluan la imagen renderizada (variantes IR y avgR).
- Generacion de ilustraciones vectoriales o graficos programaticos: el modelo puede producir codigo JavaScript que dibuje diagramas, iconos o escenas simples sobre canvas, utiles cuando se prefiere una salida editable y determinista frente a una imagen de mapa de bits.
- Prototipado rapido de assets visuales: en pipelines de diseno, el modelo genera programas que se renderizan y revisan, permitiendo iterar sobre el codigo en lugar de sobre pixeles.
- Educacion y demostraciones: permite mostrar como un LLM puede resolver tareas visuales mediante codigo ejecutable, con trazabilidad completa del proceso.
- Benchmarking de generacion de imagenes basada en codigo: util para reproducir los resultados del paper (GenEval2) y comparar variantes del mismo equipo.
- Generacion de visualizaciones de datos: el modelo puede escribir codigo que dibuje graficos a partir de una descripcion textual, aunque la precision numerica no esta garantizada.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a GenEval2:

| Benchmark | Metrica | Resultado |
|---|---|---|
| GenEval2 | GM | 47,0 |
| GenEval2 | AM | 76,4 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 54 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan 60-70 GB o mas.
- Cuantizacion: no se documentan versiones GGUF ni cuantizadas; al ser un modelo de 27B, una cuantizacion a 8 bits rondaria los 27 GB y a 4 bits unos 14 GB, pero no hay artefactos publicados.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU consumer con suficiente VRAM agregada.
- GPU consumer: no cabe en una RTX 4090 (24 GB) en fp16; requeriria cuantizacion agresiva no publicada o reparto entre varias GPU.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Ademas del modelo, se requiere un entorno de renderizado con Chrome headless para obtener la imagen final.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pictor-27B-ablation-PR | 26,9 B | no disponible | Generacion de imagen via codigo JS, recompensa PR | Apache-2.0 | Hugging Face |
| Pictor-27B (modelo final) | 26,9 B (base) | no disponible | Generacion de imagen via codigo, recompensa final | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-IR | 26,9 B (base) | no disponible | Ablacion con recompensa IR | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-avgR | 26,9 B (base) | no disponible | Ablacion con recompensa avgR | Apache-2.0 | Hugging Face |
| Pictor-9B | 9 B (base) | no disponible | Version reducida del mismo enfoque | Apache-2.0 | Hugging Face |

No se dispone de comparaciones con modelos de difusion (Stable Diffusion, FLUX) ni con otros LLM en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de ablacion, no el modelo publicado: no debe usarse como sustituto de Pictor-27B en produccion.
- La calidad de la imagen depende del renderizado en Chrome headless; errores o limitaciones del navegador afectan al resultado.
- La recompensa PR solo evalua el programa, no la imagen final, lo que puede producir programas correctos sintacticamente pero visualmente pobres.
- Riesgo de alucinacion en el codigo generado: APIs inexistentes, errores de sintaxis o logica que impiden el renderizado.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen3.8-27B.
- Idiomas soportados y longitud de contexto no disponibles, lo que limita la planificacion de despliegues multilingues o con prompts largos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- El repositorio ocupa 54,7 GB, lo que exige almacenamiento y ancho de banda considerables.
- El codigo de evaluacion y el entorno de renderizado estan "coming soon", por lo que la reproducibilidad completa no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Paper: https://arxiv.org/abs/2612.02434
- Pagina del proyecto: https://codeimagegen.github.io
- Modelo final Pictor-27B: https://huggingface.co/CodeImageGen/Pictor-27B
- Ablacion IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Ablacion avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Pictor-27B-SFT: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
