# Lernex/Metis-1.7-Logos-Base

## Resumen

Metis-1.7 Logos Base es el checkpoint final de preentrenamiento del modelo Metis-1.7 Logos, desarrollado por Lernex. Se trata de un modelo de lenguaje de arquitectura híbrida que combina capas Mamba-3 con atención comprimida (CSA) y un mecanismo de mezcla de expertos (MoE) que decide dinámicamente cuántos expertos activar en una segunda pasada por la pila. El modelo cuenta con 12.271.272.960 parámetros totales según los pesos en safetensors (la model card menciona 11,85B para el modelo de lenguaje, con el resto correspondiente presumiblemente al módulo de memoria externa). Fue entrenado desde cero sobre 1,53 billones de tokens y posteriormente se extendió su contexto con 25.000 millones de tokens adicionales.

Una de sus características más singulares es un módulo de memoria de 50.000 millones de valores ternarios que se consulta a partir de los últimos tokens y que no ocupa memoria de GPU. Según el autor, prescindir de este módulo eleva la pérdida en prosa de validación de 1,2093 a 1,6468 nats, lo que evidencia su contribución al rendimiento. El modelo se distribuye bajo licencia Apache 2.0 y está pensado exclusivamente como base para continuación de texto: no ha sido instruido, alineado ni entrenado para seguir instrucciones o mantener conversaciones.

Es relevante ahora porque representa una apuesta por arquitecturas híbridas no convencionales (Mamba + atención comprimida + MoE + memoria externa ternaria) en un momento en que la comunidad explora alternativas a los transformers puros para reducir costes de inferencia en contextos largos. No obstante, la propia model card advierte de un defecto importante: aunque la ventana de contexto nominal es de 1.048.576 tokens, el modelo solo mantiene coherencia hasta aproximadamente 4.096 tokens debido a que las capas CSA nunca fueron entrenadas para atender más de 512 tokens hacia atrás durante el preentrenamiento, y la extensión de contexto no logró corregirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-3 + atención comprimida (CSA) + mezcla de expertos (MoE) con doble pasada por la pila y memoria externa ternaria |
| Parametros totales | 12.271.272.960 (según safetensors); la model card indica 11,85B para el modelo de lenguaje |
| Parametros activos | No disponible (el router decide dinámicamente cuántos expertos activar en la segunda pasada) |
| Longitud de contexto | 1.048.576 tokens nominales; coherencia efectiva hasta ~4.096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers, con custom_code) |

## Arquitectura y entrenamiento

La arquitectura de Metis-1.7 Logos Base se aparta del transformer convencional. Combina capas Mamba-3 (modelos de espacio de estados) con capas de atención comprimida (CSA), y añade un router de mezcla de expertos que determina cuántos expertos necesita la segunda pasada de cada token por la pila. El modelo procesa cada token dos veces a través de su stack, lo que incrementa la profundidad efectiva sin duplicar el número de parámetros. Adicionalmente, incorpora un módulo de memoria de 50.000 millones de valores ternarios que se consulta a partir de los últimos tokens y que, según el autor, no consume memoria de GPU. Este módulo actúa como un almacén de conocimiento externo que el modelo consulta durante la inferencia; sin él, la pérdida en prosa de validación sube de 1,2093 a 1,6468 nats.

El entrenamiento se realizó desde cero sobre 1,53 billones de tokens, seguido de una fase de extensión de contexto con 25.000 millones de tokens adicionales. No se menciona el uso de RLHF, DPO ni ningún otro método de alineación, lo cual es coherente con su naturaleza de modelo base. La innovación técnica más destacable es la combinación de Mamba-3 con atención comprimida y el router dinámico de expertos, junto con el módulo de memoria ternaria externa. Sin embargo, el defecto en las capas CSA (que nunca vieron más de 512 tokens de contexto durante el preentrenamiento) limita severamente la coherencia más allá de los 4.096 tokens, a pesar de la ventana nominal de 1.048.576 tokens.

## Capacidades

- Generación de texto por continuación: el modelo está entrenado exclusivamente para predecir el siguiente token; no sigue instrucciones ni mantiene diálogos.
- Razonamiento y conocimiento factual: como modelo base preentrenado, almacena conocimiento del corpus de entrenamiento, pero no ha sido optimizado para tareas de razonamiento estructurado.
- Generación de código: no se documenta soporte específico ni evaluación en benchmarks de código.
- Matemáticas: no se documenta evaluación en benchmarks matemáticos.
- Tool calling / function calling: no soportado; no ha sido entrenado para ello.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales: módulo de memoria ternaria externa de 50.000 millones de valores que no ocupa VRAM; doble pasada por la pila con router dinámico de expertos; contexto nominal de 1.048.576 tokens (con coherencia efectiva limitada).
- Modo thinking: no disponible (no ha sido instruido para ello).

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve como banco de pruebas para estudiar el comportamiento de Mamba-3 combinado con atención comprimida y MoE, permitiendo a investigadores analizar cómo el router dinámico asigna expertos y cómo la memoria ternaria influye en la perplejidad.
- Fine-tuning supervisado para tareas específicas: al ser un modelo base, es adecuado como punto de partida para SFT en dominios concretos (por ejemplo, clasificación de texto científico o generación de resúmenes técnicos), aprovechando sus 12,27B de parámetros y su licencia Apache 2.0.
- Estudio de módulos de memoria externa: el mecanismo de 50.000 millones de valores ternarios sin coste de VRAM puede analizarse de forma aislada para entender su impacto en la pérdida y su viabilidad en producción.
- Generación de texto creativo con contexto corto: dentro del rango de ~4.096 tokens donde el modelo mantiene coherencia, puede emplearse para continuar prosa, generar borradores o producir texto descriptivo, siempre con revisión humana.
- Experimentación con decodificación y sampling: al no estar alineado, es útil para estudiar distribuciones de probabilidad, temperatura y otras estrategias de decodificación sin el sesgo de un modelo instruido.
- Comparación de eficiencia frente a transformers densos: su arquitectura híbrida permite medir throughput y uso de memoria frente a modelos de tamaño similar en tareas de continuación de texto, evaluando si la combinación Mamba+CSA+MoE reduce costes de inferencia.
- Base para destilación: puede emplearse como profesor en procesos de destilación hacia modelos más pequeños, dado su volumen de parámetros y su naturaleza de modelo preentrenado.

## Benchmarks y rendimiento

La model card proporciona únicamente datos de pérdida en prosa de validación (held-out prose):

| Metrica | Valor |
|---|---|
| Pérdida en validación con módulo de memoria | 1,2093 nats |
| Pérdida en validación sin módulo de memoria | 1,6468 nats |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 12,27B parámetros en precisión completa (fp16/bf16), se requieren aproximadamente 24,5 GB solo para los pesos, más overhead de activaciones y caché. En cuantización de 8 bits, ~12,3 GB; en 4 bits, ~6,2 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: para fp16, una A100 40GB o H100 80GB es adecuada; una RTX 4090 (24 GB) queda al límite y puede requerir cuantización u offloading. Para cuantización 4/8 bits, una RTX 3090/4090 o RTX 4080 (16 GB) podría ser suficiente.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits en GPUs con 8-12 GB de VRAM; en fp16 no cabe en GPUs de consumo de 24 GB sin offloading.
- Opciones de despliegue: transformers (con custom_code, según la model card), y previsiblemente vLLM, llama.cpp u Ollama si se generan conversiones GGUF, aunque no se documentan oficialmente.
- Latencia y throughput estimados: no disponibles. La doble pasada por la pila y el router dinámico de expertos probablemente incrementan la latencia frente a un transformer denso de tamaño similar, pero no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con modelos de la misma categoría. A continuación se ofrece una comparación estructural con alternativas plausibles de tamaño similar:

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metis-1.7 Logos Base | 12,27B | 1.048.576 nominales (~4.096 efectivos) | Mamba-3 + CSA + MoE + memoria ternaria | Apache 2.0 | Hugging Face |
| Llama 3.1 8B | 8B | 128.000 | Transformer denso | Llama 3.1 Community License | Hugging Face |
| Mistral 7B v0.3 | 7,2B | 32.000 | Transformer denso | Apache 2.0 | Hugging Face |
| Qwen2.5 14B | 14,7B | 128.000 | Transformer denso | Apache 2.0 (mayoría de variantes) | Hugging Face |

No se han publicado resultados de benchmarks comparativos en la información disponible, por lo que no es posible evaluar el rendimiento relativo frente a estas alternativas.

## Limitaciones y advertencias

- Defecto de contexto: aunque la ventana nominal es de 1.048.576 tokens, el modelo pierde coherencia más allá de ~4.096 tokens porque las capas CSA nunca fueron entrenadas para atender más de 512 tokens hacia atrás durante el preentrenamiento, y la extensión de contexto no corrigió esta limitación.
- No es un modelo instruido: no sigue instrucciones, no mantiene conversaciones ni ha sido alineado con RLHF/DPO. Su uso directo en aplicaciones de chat producirá resultados deficientes.
- Riesgo de alucinación: como todo modelo base, puede generar texto plausible pero factualmente incorrecto; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo preentrenado sin alineación, es probable que refleje sesgos presentes en su corpus de entrenamiento.
- Idiomas: no se especifican los idiomas soportados; se desconoce su competencia multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base no está optimizado para tareas de producción sin fine-tuning previo.
- Caveat para producción: la combinación de doble pasada, router dinámico y memoria ternaria puede complicar el despliegue estándar en frameworks de inferencia; se requiere el custom_code incluido en el repositorio.
- Sin benchmarks estándar: la ausencia de resultados en MMLU, HumanEval, GSM8K u otros dificulta la evaluación objetiva de su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Lernex/Metis-1.7-Logos-Base
- Modelo predecesor (Research Preview): https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview
- Informe técnico (PDF): https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview/blob/main/Metis-1.7-technical-report.pdf
- Colección Metis-1.7 Base: https://huggingface.co/collections/Lernex/metis-17-base-6b0b7d5c8ec8b911eb99d168
- Sitio web de Lernex: https://lernex.com
- X (Twitter) de Lernex: https://x.com/Lernex_ai
