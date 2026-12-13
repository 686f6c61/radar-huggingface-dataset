# datavorous/Peanut-1

## Resumen

Peanut-1 es un modelo de lenguaje experimental de tipo base, desarrollado por el usuario datavorous y publicado en Hugging Face bajo licencia CC-BY-4.0. Se trata de una arquitectura tri-híbrida que combina Gated DeltaNet 2 (GDN2), atención de ventana deslizante (sliding window attention) y GQA (Grouped Query Attention), junto con un mecanismo de memoria denominado Engram. El modelo está entrenado exclusivamente sobre código, con aproximadamente un 58% de Python, a partir del dataset Stack v3.

Con 417 millones de parámetros totales, el modelo reserva 250 millones para el backbone transformer y el resto para el módulo Engram. El entrenamiento abarcó 240 mil millones de tokens y utiliza el tokenizador de DeepSeekCoder. La longitud de contexto es de 2048 tokens, una ventana notablemente reducida para los estándares actuales.

El modelo se distribuye como base model sin ajuste por instrucciones, orientado específicamente a tareas de autocompletado de código. Su relevancia radica en la exploración de arquitecturas híbridas con memoria externa (Engram) aplicadas a dominios especializados, aunque su adopción práctica es limitada por el contexto corto, el tamaño reducido y la ausencia de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-híbrido: Gated DeltaNet 2 (GDN2) + sliding window attention + GQA, con módulo de memoria Engram |
| Parametros totales | 417.059.894 |
| Parametros activos | No aplica (no es MoE); backbone de 250M + Engram con el resto |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

Peanut-1 emplea una arquitectura tri-híbrida poco convencional. Combina capas de Gated DeltaNet 2, un mecanismo de atención lineal con compuertas derivado de las arquitecturas de espacio de estados, con capas de atención de ventana deslizante y capas de GQA. A esto se añade el módulo Engram, un componente de memoria que consume aproximadamente 167 millones de parámetros (el 40% del total) y que constituye la principal innovación experimental del modelo. El backbone transformer propiamente dicho se limita a 250 millones de parámetros.

El entrenamiento se realizó sobre 240 mil millones de tokens del dataset Stack v3, con una composición dominada por código (aproximadamente 58% Python). El tokenizador empleado es el de DeepSeekCoder. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna fase de ajuste por instrucciones; se trata explícitamente de un modelo base. Tampoco se detallan hiperparámetros de entrenamiento, composición exacta del dataset por lenguaje ni estrategias de decodificación especulativa.

## Capacidades

- Generación de texto orientada a código: completado de funciones, fragmentos y estructuras en Python principalmente, y en menor medida otros lenguajes presentes en Stack v3.
- Autocompletado de código en línea (code completion), que es el caso de uso declarado por el autor.
- Razonamiento sobre código limitado al contexto de 2048 tokens.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste por instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: únicamente inglés como idioma declarado; el código fuente es el dominio principal.
- Capacidades especiales: memoria Engram integrada en la arquitectura; sin modo thinking, visión ni audio.

## Casos de uso

- Autocompletado de código en editores: el modelo puede integrarse como motor de sugerencias en IDE para completar funciones Python, aprovechando su entrenamiento específico en código y su reducido coste de inferencia en CPU.
- Generación de fragmentos de código en pipelines de documentación: útil para producir ejemplos de código a partir de firmas de funciones o docstrings dentro de un contexto de 2048 tokens.
- Prototipado de arquitecturas híbridas: sirve como banco de pruebas para investigadores que quieran evaluar el comportamiento de GDN2 combinado con Engram y sliding window en tareas de modelado de código.
- Experimentación académica con memoria externa: el módulo Engram permite estudiar cómo afecta la memoria arquitectónica al rendimiento en dominios especializados sin necesidad de GPUs de gran capacidad.
- Rellenado de plantillas y scaffolding de proyectos: puede generar esqueletos de clases y módulos Python a partir de un prompt breve, adecuado para tareas de arranque de proyectos.
- Inferencia en entornos con recursos limitados: al ejecutarse en CPU con Python 3.12 o superior y un peso total de 417M parámetros, es viable en portátiles y servidores sin GPU para tareas de completado de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 417M parámetros en precisión FP32 los pesos ocupan aproximadamente 1,7 GB; en FP16 unos 0,83 GB; en cuantización de 8 bits unos 0,42 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también es viable en CPU, que es el modo documentado por el autor.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM en FP16, y en CPU sin GPU dedicada.
- Opciones de despliegue: el autor documenta ejecución en CPU mediante un script `run.py` con PyTorch, NumPy, tokenizers, safetensors y huggingface_hub. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos en GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Peanut-1 | 417M (250M backbone) | 2048 | CC-BY-4.0 | Código, arquitectura híbrida con Engram | Hugging Face, solo safetensors |
| DeepSeek-Coder 1.3B | 1.3B | 4096 | DeepSeek License | Código, transformer denso | Hugging Face, múltiples formatos |
| StarCoder2-3B | 3B | 16384 | BigCode OpenRAIL-M | Código, transformer denso | Hugging Face, múltiples formatos |
| Qwen2.5-Coder-0.5B | 0.5B | 32768 | Apache 2.0 | Código, transformer denso | Hugging Face, GGUF y otras |

La comparación se basa en datos públicos de cada modelo; para Peanut-1 no hay benchmarks que permitan contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Contexto muy corto (2048 tokens), insuficiente para tareas de comprensión de repositorios o conversaciones largas.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni soporta diálogo estructurado.
- Entrenado predominantemente en Python; el rendimiento en otros lenguajes es incierto.
- Únicamente declarado para inglés; el soporte multilingüe en lenguaje natural es limitado.
- Riesgo de alucinación en la generación de APIs, imports y firmas de funciones inexistentes, habitual en modelos base pequeños.
- Sesgos potenciales heredados de Stack v3, incluido posible código con licencias restrictivas o patrones de baja calidad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las obligaciones de atribución en productos derivados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas consolidadas.
- Arquitectura experimental con Engram: el soporte en herramientas estándar (vLLM, llama.cpp) es inexistente, lo que limita el despliegue en producción.
- Repositorio de 60,1 GB para 417M parámetros, lo que sugiere artefactos de entrenamiento u otros ficheros adicionales no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/datavorous/Peanut-1
- Dataset Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train/tree/159792e76c98d74843d3be3fb003aad925e3a8f0
- Tokenizador DeepSeekCoder: no disponible como enlace directo en la información proporcionada
- Paper o blog del autor: no disponible
- Repositorio de código: no disponible
