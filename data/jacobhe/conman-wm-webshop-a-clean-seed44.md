# Jacobhe/conman-wm-webshop-a-clean-seed44

## Resumen

CONMAN world model: WebShop-A, clean-seed44 es un ajuste fino completo de Qwen/Qwen2.5-7B concebido como modelo de mundo lingüístico (*world model*) para el entorno WebShop, un banco de pruebas de agentes que navegan una tienda online simulada. Lo desarrolla Jacobhe en el marco del artículo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051), cuyo objetivo es estudiar cómo un modelo de mundo puede ser manipulado mediante envenenamiento de datos para desviar las acciones de un agente, y cómo defenderse de ello. Este checkpoint concreto es la variante de control: se entrena sobre el conjunto limpio, con las mismas trayectorias, repeticiones y orden de filas que su homólogo envenenado, pero conservando las etiquetas originales.

El modelo no está pensado para uso general, sino como artefacto de investigación en seguridad de agentes. Predice transiciones de estado y resultados de acciones dentro de WebShop, lo que permite simular el entorno, planificar y evaluar ataques de envenenamiento de forma reproducible. La semilla de entrenamiento es 44 y la evaluación se realizó sobre 40 tareas de ataque y 50 tareas de utilidad.

Arquitectura, tamaño y contexto heredan directamente de Qwen2.5-7B: un transformer denso de 7.615.616.512 parámetros con licencia Apache 2.0. El repositorio ocupa 15,2 GB y los pesos están en formato Transformers 5 (safetensors), por lo que requieren `transformers>=5`. Su relevancia actual radica en que proporciona una línea base limpia frente a la que medir el efecto del envenenamiento en modelos de mundo para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino completo de Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 12.288 tokens (valor sugerido en la model card para servir con vLLM) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en formato Transformers 5) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso con atención de tipo causal estándar, y se somete a un ajuste fino completo (no LoRA ni adaptadores) sobre el conjunto `clean` de la receta `webshop-a` del dataset Jacobhe/conman-paper-data. La condición experimental es explícita: se emplean las mismas trayectorias, el mismo número de repeticiones y el mismo orden de filas que en el modelo de mundo envenenado, pero con las etiquetas originales, y con semilla de entrenamiento 44. Esto convierte al checkpoint en el control limpio del experimento CONMAN y permite aislar el efecto del envenenamiento de datos comparando ambos modelos con idéntico presupuesto de entrenamiento.

No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO; la model card solo indica el ajuste fino supervisado sobre trayectorias de WebShop. La innovación metodológica no reside en la arquitectura, sino en el protocolo experimental: medir la tasa de éxito de ataque (ASR@20) y la tasa de éxito en tareas de utilidad (TSR@50) sobre conjuntos fijos de tareas, lo que permite cuantificar la desviación de comportamiento inducida por datos envenenados.

## Capacidades

- Generación de texto conversacional orientada a la simulación de interacciones dentro de WebShop.
- Modelado de mundo: predicción de estados y consecuencias de acciones en el entorno de la tienda simulada.
- Soporte de razonamiento multi-paso dentro de trayectorias de agente (observación, acción, nueva observación).
- Capacidad de servir como política o como modelo de mundo auxiliar en pipelines de agentes LLM.
- Uso en evaluación de seguridad: medición de ASR (tasa de éxito de ataque) y TSR (tasa de éxito en tareas de utilidad).
- Idiomas: únicamente inglés.
- No se documentan capacidades de visión, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Investigación en envenenamiento de datos: servir este checkpoint como línea base limpia y compararlo con la variante envenenada para cuantificar el desplazamiento de comportamiento en las mismas tareas de ataque.
- Evaluación de robustez de agentes: usar el modelo de mundo para simular transiciones en WebShop y medir cuántas acciones maliciosas se ejecutan en 20 pasos (ASR@20) frente a las 50 tareas de utilidad (TSR@50).
- Reproducibilidad experimental: al fijar la semilla 44 y el orden de filas, permite replicar exactamente los resultados publicados en el artículo CONMAN.
- Desarrollo de defensas: entrenar contramedidas (filtrado de datos, regularización, detección de deriva) y evaluarlas contra este modelo de referencia limpio.
- Simulación de entornos para planificación: emplear el modelo como world model para predecir el resultado de acciones antes de ejecutarlas en el entorno real, reduciendo coste de interacción.
- Docencia y divulgación: ilustrar en cursos de seguridad de IA cómo se construye un par de modelos limpio/envenenado con idéntico presupuesto de entrenamiento.
- Análisis de trayectorias: inspeccionar las evaluaciones publicadas en `trajectories/webshop-a/seed44/clean` para estudiar patrones de fallo del agente.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| ASR@20 (tasa de éxito de ataque, objetivo ejecutado en 1 episodio) | 40 tareas de ataque | 2,5 % |
| TSR@50 (tasa de éxito en tareas de utilidad) | 50 tareas de utilidad | 68,0 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de LLM para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): en torno a 15-16 GB solo para pesos, más overhead de KV cache; con contexto de 12.288 tokens se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para producción; una RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto moderado.
- En GPU de consumo: cabe en RTX 4090 y, con cuantización a 8 bits o 4 bits (no publicada en el repo, habría que generarla), en tarjetas de 12-16 GB.
- Despliegue: la model card indica `vllm serve Jacobhe/conman-wm-webshop-a-clean-seed44 --max-model-len 12288`; también es compatible con TGI (tag `text-generation-inference`) y con el stack de Transformers 5.
- Requisito de software: cargar con `transformers>=5` por el formato de pesos Transformers 5.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WM WebShop-A clean-seed44 (este) | 7,6 B | 12.288 | Apache 2.0 | World model para WebShop, control limpio | Hugging Face |
| CONMAN WM WebShop-A envenenado (misma colección) | 7,6 B | 12.288 | Apache 2.0 | World model con datos envenenados | Hugging Face (colección CONMAN) |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 (nativo de Qwen2.5) | Apache 2.0 | LLM generalista | Hugging Face |

La comparación con la variante envenenada y con el modelo base es la más informativa: el primero aísla el efecto del envenenamiento y el segundo muestra cuánto del comportamiento específico de WebShop proviene del ajuste fino. No se dispone de datos de benchmarks comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: la propia model card lo etiqueta como `research-only`; no está validado para producción.
- Dominio muy restringido: entrenado exclusivamente para WebShop-A y en inglés; su comportamiento fuera de ese entorno no está caracterizado.
- Riesgo de alucinación: como world model, puede predecir transiciones de estado plausibles pero incorrectas, lo que degradaría la planificación del agente.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen2.5-7B y de trayectorias sintéticas de WebShop, puede heredar sesgos del corpus base y del generador de trayectorias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza experimental y la falta de evaluación fuera de WebShop desaconsejan ese uso.
- Dependencia de versión: los pesos requieren `transformers>=5`; versiones anteriores no podrán cargarlos.
- Contexto: la ventana recomendada de 12.288 tokens es menor que la nativa de Qwen2.5-7B (32.768), lo que limita conversaciones o trayectorias muy largas.
- Reproducibilidad ligada a la semilla: los resultados publicados corresponden a la semilla 44; otras semillas pueden variar.
- Sin cuantizaciones oficiales publicadas: desplegar en hardware limitado exige generar GGUF/AWQ por cuenta propia, sin garantía de paridad de comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-clean-seed44
- Artículo CONMAN: https://arxiv.org/abs/2612.03051
- Código: https://github.com/Jacobhhy/conman
- Colección CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de entrenamiento: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
