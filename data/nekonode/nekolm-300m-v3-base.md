# nekonode/NekoLM-300M-V3-Base

## Resumen

NekoLM-300M-V3-Base es un modelo de lenguaje denso de aproximadamente 300 millones de parámetros (303.350.784 exactamente según los pesos en safetensors) desarrollado por el usuario independiente nekonode. Se trata de un checkpoint de preentrenamiento "from scratch", es decir, entrenado desde cero sin partir de pesos de otro modelo, sobre un corpus bilingüe ruso-inglés con un tokenizador BPE propio de 32.000 tokens. Es la base de la familia NekoLM-300M-V3, de la que derivan variantes Instruct, Thinking, Looped y Vision.

El modelo se presenta explícitamente como un experimento indie de bajo presupuesto computacional, orientado al aprendizaje y al prototipado local más que a la producción. Resuelve el problema de disponer de un modelo base pequeño, abierto y bilingüe ruso-inglés sobre el que experimentar con fine-tuning, decodificación y arquitecturas derivadas, sin depender de grandes infraestructuras.

Su relevancia actual es acotada: por tamaño y origen compite con otros modelos de menos de 500M parámetros, pero su valor principal es la trazabilidad del entrenamiento desde cero y la disponibilidad de toda la familia de variantes bajo licencia Apache 2.0. No está pensado para sustituir a asistentes de 7B o superiores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo Llama, según tag `llama`); detalles de capas y dimensiones no disponibles |
| Parámetros totales | 303.350.784 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card del checkpoint base; la familia Instruct y Thinking ofrece GGUF |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato principal); GGUF disponible en las variantes Instruct y Thinking, no en Base |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de tipo Llama (el tag del repositorio lo indica), entrenado desde cero con un tokenizador BPE personalizado de 32.000 tokens sobre un corpus bilingüe ruso-inglés. La model card no detalla el número de capas, la dimensión del modelo, el número de cabezas de atención ni el volumen exacto de tokens de entrenamiento; tampoco especifica si se aplicaron fases de RLHF o DPO, algo que en un checkpoint base de preentrenamiento no sería esperable.

La innovación destacable no está en la arquitectura en sí, sino en el enfoque: el autor documenta un proceso de experimentación que abarca preentrenamiento base, SFT, trazas de razonamiento (etiquetas think en la variante Thinking), capas con bucle (Looped) y visión (Vision), todo dentro de una familia de 300M y una variante posterior de 1B MoE Omni. No hay información pública sobre composición del dataset, número de tokens ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto y completado de texto en ruso e inglés, con un tokenizador propio de 32.000 tokens.
- Capacidad bilingüe limitada a ruso e inglés; no se documentan otros idiomas.
- Punto de partida para fine-tuning: al ser un checkpoint base sin instrucciones, sirve para SFT, DPO o LoRA por parte del usuario.
- No dispone de tool calling ni function calling documentados en esta variante.
- No dispone de modo agente ni razonamiento multi-paso nativo; la variante Thinking de la familia cubre ese caso.
- No incluye visión ni audio en esta variante; la variante Vision de la familia cubre la imagen.
- No se documenta capacidad especial de "thinking mode" en el checkpoint Base.

## Casos de uso

- Fine-tuning bilingüe ruso-inglés: usar el checkpoint base como punto de partida para SFT o LoRA sobre un dominio concreto (por ejemplo, atención al cliente en ruso) aprovechando que ya ha visto texto en ambos idiomas.
- Experimentación académica con preentrenamiento desde cero: analizar cómo se comporta un modelo de 300M entrenado sin partir de pesos ajenos, comparando curvas de pérdida y capacidades emergentes.
- Generación de texto local en hardware modesto: completar frases o párrafos en ruso e inglés en un portátil con GPU consumer, dado el reducido tamaño de los pesos (1,2 GB en el repositorio).
- Base para investigación en arquitecturas derivadas: replicar o extender las variantes Looped y Thinking de la familia partiendo de este checkpoint.
- Prototipado de tokenizadores BPE: estudiar el comportamiento de un tokenizador de 32.000 tokens entrenado específicamente para ruso e inglés.
- Generación de datos sintéticos de bajo coste: producir texto de relleno o aumentación de corpus en ruso e inglés para pipelines de datos, asumiendo la baja calidad factual.
- Docencia y divulgación: ilustrar el ciclo completo de preentrenamiento, evaluación y limitaciones de un modelo pequeño en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en bfloat16 para los 303M parámetros, más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para contextos moderados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe holgadamente en GPU consumer e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (como muestra la model card), llama.cpp y Ollama si se convierte a GGUF (las variantes Instruct y Thinking ya ofrecen GGUF; el Base no lo incluye en el repositorio), y vLLM o TGI para servir en producción a pequeña escala.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NekoLM-300M-V3-Base | 303M | No disponible | ru, en | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | ~500M | 32k | multilingüe | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M | 8k | inglés principalmente | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2k | inglés principalmente | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-0.5B, SmolLM2-360M y TinyLlama-1.1B es orientativa por tamaño; no hay datos de benchmarks de NekoLM-300M-V3-Base que permitan comparar rendimiento de forma cuantitativa. La diferencia principal es el enfoque bilingüe ruso-inglés y el entrenamiento desde cero.

## Limitaciones y advertencias

- Modelo base sin instrucciones: no sigue instrucciones de forma fiable; para uso conversacional debe emplearse la variante Instruct.
- Tamaño muy reducido: cometerá errores factuales con frecuencia y tendrá dificultades con código complejo y cadenas de razonamiento largas, tal como advierte el propio autor.
- Riesgo de alucinación elevado por el bajo presupuesto de entrenamiento y la ausencia de datos de benchmarks que permitan calibrar su fiabilidad.
- Sesgos desconocidos: no se documenta la composición del corpus, por lo que no es posible evaluar sesgos de género, políticos o culturales.
- Cobertura idiomática limitada a ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas sin verificación previa.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente su uso como sustituto de asistentes de 7B o superiores en producción.
- Al ser un experimento indie con 65 descargas y 0 likes en el momento de la consulta, carece de validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nekonode/NekoLM-300M-V3-Base
- Variante Instruct: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct
- Variante Instruct GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct-GGUF
- Variante Thinking: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking
- Variante Thinking GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking-GGUF
- Variante Looped: https://huggingface.co/nekonode/NekoLM-300M-V3-Looped
- Variante Vision: https://huggingface.co/nekonode/NekoLM-300M-V3-Vision
- Familia V4 (1B MoE Omni): https://huggingface.co/nekonode/NekoLM-1B-V4-Omni-Instruct
