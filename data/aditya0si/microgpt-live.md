# aditya0si/MicroGPT-Live

## Resumen

MicroGPT-Live es un modelo de lenguaje decoder-only de 4,3 millones de parámetros desarrollado por el usuario aditya0si y entrenado desde cero en PyTorch puro, sin dependencias de la librería `transformers`. Se entrenó sobre el corpus TinyShakespeare con una GPU NVIDIA GeForce RTX 5060 Laptop en precisión bf16 durante 600 pasos con semilla fija (seed=42), lo que lo convierte en un experimento reproducible de escala muy pequeña orientado al estudio de arquitecturas y del coste de técnicas concretas.

Su interés técnico radica en la combinación de componentes modernos (RMSNorm, RoPE, SwiGLU, Grouped-Query Attention con 8 cabezas de consulta y 2 de clave/valor, KV-cache explícita y embeddings con pesos compartidos) junto con una profundidad en bucle configurable (`num_loops=1` frente a `num_loops=2`). El autor compara ambos checkpoints y concluye que, a esta escala, duplicar la profundidad mediante pesos compartidos aumenta un 84 % la VRAM pico de activaciones y reduce un 33 % el throughput sin mejora apreciable en la perplejidad de validación.

El modelo emplea un tokenizador de bytes UTF-8 sin pérdida con vocabulario de 256 símbolos, lo que simplifica el pipeline pero limita el rendimiento lingüístico. Por su tamaño y su naturaleza experimental, no está pensado para producción, sino como banco de pruebas educativo y de referencia para quien quiera analizar transformers pequeños implementados desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RMSNorm, RoPE, SwiGLU y Grouped-Query Attention (8 Q / 2 KV); profundidad en bucle configurable con pesos compartidos |
| Parametros totales | 4.295.936 parámetros únicos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only implementado íntegramente en PyTorch, sin usar la librería `transformers`. Incorpora normalización RMSNorm, codificación posicional rotatoria RoPE, capas feed-forward con activación SwiGLU, atención agrupada (GQA) con 8 cabezas de consulta y 2 de clave/valor, caché KV explícita y embedding de tokens con pesos compartidos con la proyección de salida. La profundidad efectiva es configurable: el checkpoint `microgpt_loop1.pt` aplica 6 capas, mientras que `microgpt_loop2.pt` duplica la profundidad a 12 capas reutilizando los mismos pesos (weight-tied looped depth).

El tokenizador es un codificador de bytes UTF-8 sin pérdida con un vocabulario de 256 entradas, lo que evita OOV y mantiene el modelo libre de dependencias externas, al precio de secuencias más largas y menor eficiencia respecto a tokenizadores subword como BPE. El entrenamiento se realizó sobre el corpus TinyShakespeare en una RTX 5060 Laptop en bf16, 600 pasos y semilla 42. No se documentan tareas de ajuste por instrucciones (RLHF o DPO) ni datos adicionales al corpus mencionado.

## Capacidades

- Generación de texto en inglés a escala microscópica (predicción de siguiente byte sobre patrones de TinyShakespeare).
- Razonamiento y generación de código: no disponibles; el entrenamiento se limita a un corpus de prosa teatral en inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; el modelo solo declara inglés y su tokenizador de bytes no está alineado con otros idiomas.
- Capacidad especial: profundidad en bucle configurable (`num_loops=1` o `num_loops=2` con pesos compartidos), útil para estudiar el efecto del anidamiento recursivo en calidad y coste de inferencia.

## Casos de uso

- Estudio de arquitecturas transformer mínimas: el modelo sirve para analizar el efecto de RoPE, SwiGLU y GQA en un modelo de 4,3 M de parámetros con pérdida y perplejidad medibles en cuestión de minutos.
- Investigación sobre transformers con profundidad en bucle: los dos checkpoints (`loop1` y `loop2`) permiten comparar empíricamente el compromiso entre profundidad efectiva, VRAM y throughput sin cambiar el número de parámetros.
- Docencia e introducción a implementaciones from-scratch: el código en PyTorch puro, sin `transformers`, hace del repositorio un recurso didáctico para entender KV-cache, weight tying y tokenización por bytes.
- Reproducibilidad experimental: la configuración documentada (600 pasos, seed=42, bf16, RTX 5060 Laptop) permite replicar el entrenamiento y comprobar las métricas de pérdida y perplejidad reportadas.
- Prototipado de pipelines de generación en local: la demo interactiva en Hugging Face Spaces y el soporte de KV-cache permiten experimentar con generación de texto en un entorno de bajo coste.
- Análisis comparativo de tokenizadores: al usar byte tokenizer de vocabulario 256, el modelo es un caso de referencia para medir el impacto de la tokenización en la perplejidad y en la longitud efectiva de secuencia frente a esquemas BPE.

## Benchmarks y rendimiento

| Checkpoint | Profundidad efectiva | Pérdida train final | Pérdida val final | PPL val | Tok/s prom. | Tiempo | VRAM pico |
|---|---|---|---|---|---|---|---|
| `microgpt_loop1.pt` | 6 capas | 1,4198 | 1,5745 | 4,83 | 83.098 | 59,15 s | 840,0 MB |
| `microgpt_loop2.pt` | 12 capas (pesos compartidos) | 1,4310 | 1,5776 | 4,84 | 55.589 | 88,42 s | 1.548,0 MB |

Estas cifras corresponden al entrenamiento en una RTX 5060 Laptop en bf16 con 600 pasos y seed=42. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el propio entrenamiento reporta 840 MB de pico para `loop1` y 1.548 MB para `loop2`, cotas superiores holgadas para inferencia con estos pesos.
- GPU recomendadas: el modelo se entrenó y verificó en una NVIDIA GeForce RTX 5060 Laptop; dada su escala, cualquier GPU con al menos 2 GB de VRAM ejecuta la inferencia sin problemas.
- Cabe en GPU consumer: sí, prácticamente en cualquier GPU consumer actual, e incluso en CPU con tiempos de generación bajos para secuencias cortas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo se distribuye como checkpoint PyTorch (`.pt`) y requiere cargar el código del repositorio para instanciar la arquitectura.
- Latencia y throughput: durante el entrenamiento en bf16 con batch grande se registraron 83.098 tok/s (`loop1`) y 55.589 tok/s (`loop2`); no se reportan métricas de latencia de decodificación por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MicroGPT-Live (loop1) | 4,3 M | No disponible | MIT | 6 capas efectivas, byte tokenizer, entrenado en TinyShakespeare |
| MicroGPT-Live (loop2) | 4,3 M | No disponible | MIT | 12 capas efectivas con pesos compartidos, mayor VRAM y menor throughput |
| GPT-2 small | 124 M | 1.024 | MIT | Tokenizador BPE gear, corpus web; ~29 veces más parámetros que MicroGPT-Live |
| GPT-2 XL | 1,5 B | 1.024 | MIT | Escala muy superior; no adecuado para comparación directa por tamaño |

No se han identificado en la información disponible otros modelos comparables de escala similar (transformer decoder-only de 4 M con GQA, RoPE y SwiGLU entrenados desde cero y liberados con pesos y código); la comparativa con GPT-2 se ofrece solo como referencia de orden de magnitud.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado análisis de sesgo; el entrenamiento sobre TinyShakespeare introduce sesgos de dominio (inglés literario de época y estilo teatral).
- Riesgo de alucinación: alto en coherencia y factualidad, dado que el modelo solo ve 600 pasos de TinyShakespeare y no existe etapa de instrucción ni RLHF.
- Limitaciones de contexto e idioma: únicamente inglés; no se documenta longitud de contexto máxima ni se han evaluado ventanas largas más allá de lo soportado por RoPE.
- Restricciones de licencia: MIT permite uso comercial con atribución, pero no hay garantía de idoneidad para producción.
- Caveat de producción: la model card no especifica receta de inferencia (parámetros de muestreo, temperatura, top-k), biblioteca de carga automática ni formato cuantizado; además, la pipeline está marcada como "no disponible", por lo que se espera carga manual del checkpoint con el código del repositorio.
- Reproducibilidad: el modelo se entrenó con seed=42 y 600 pasos; resultados fuera de esa configuración pueden divergir.
- Sin soporte de herramientas ni agentes: no dispone de tool calling ni funciones especiales más allá del modo en bucle.

## Enlaces

- Hugging Face: https://huggingface.co/aditya0si/MicroGPT-Live
- Repositorio GitHub: https://github.com/aditya0si/MicroGPT-Live
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/aditya0si/MicroGPT-Live
