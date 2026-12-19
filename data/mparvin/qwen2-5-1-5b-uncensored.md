# mparvin/Qwen2.5-1.5B-Uncensored

## Resumen

mparvin/Qwen2.5-1.5B-Uncensored es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B original de Alibaba Qwen, publicado en Hugging Face por el usuario mparvin bajo licencia MIT. El nombre indica que se trata de una variante "uncensored", es decir, un modelo al que se le ha aplicado algún tipo de procedimiento de alineación reducida o eliminada para disminuir los rechazos ante peticiones sensibles.

La model card publicada es mínima: únicamente contiene la declaración de licencia MIT, sin información sobre arquitectura, datos de entrenamiento, proceso de ajuste ni idiomas soportados. Tampoco consta pipeline declarado ni resultados de evaluación. El repositorio no registra descargas ni "likes" en el momento de la consulta, lo que sugiere un uso muy limitado o reciente.

Por herencia del modelo base, cabe esperar que conserve la arquitectura transformer decoder-only de Qwen2.5-1.5B, con aproximadamente 1.540 millones de parámetros y una ventana de contexto nativa de 32.768 tokens, aunque estos datos no están confirmados en la información proporcionada. Su relevancia práctica es limitada: se trata de un experimento comunitario sin documentación técnica ni validación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por herencia del base: transformer decoder-only de Qwen2.5) |
| Parametros totales | no disponible (por herencia del base: ~1.540 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (por herencia del base: 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura ni el procedimiento de entrenamiento del modelo. El identificador del repositorio indica que deriva de Qwen2.5-1.5B, un transformer decoder-only denso con atención de tipo GQA, RoPE y capas de normalización RMSNorm, entrenado por Alibaba Qwen sobre un corpus multilingüe de gran escala. Sin embargo, el autor no documenta qué técnica empleó para obtener la variante "uncensored": no se especifica si fue un ajuste fino con LoRA, un fine-tune completo, un proceso de abliteration o una combinación de ellos.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Dado que la model card no incluye ninguna sección técnica, cualquier afirmación sobre el proceso de ajuste sería especulativa y no debe asumirse.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen2.5-1.5B.
- Razonamiento y respuesta a instrucciones en el estilo de Qwen2.5, presumiblemente conservado tras el ajuste.
- Generación de código y matemáticas básicas, también por herencia del base.
- Capacidad multilingüe probable (Qwen2.5 soporta decenas de idiomas), aunque no documentada en este repositorio.
- Comportamiento "uncensored": se espera menor tasa de rechazos ante peticiones que el modelo base rechazaría, pero no hay evaluación que lo cuantifique.
- Soporte de tool calling, modo "thinking" o capacidades de agente: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Experimentación en investigación sobre alineación y seguridad: el modelo puede usarse como punto de comparación frente al Qwen2.5-1.5B original para estudiar cómo cambia el comportamiento ante peticiones sensibles tras un ajuste "uncensored".
- Evaluación de robustez de filtros de contenido: integrado en un pipeline de pruebas, permite medir qué tipo de prompts pasan los filtros propios y cuáles no, usando el modelo como generador de casos adversarios.
- Generación de texto creativo sin restricciones editoriales: para prototipos de escritura de ficción o roleplay donde el autor quiere minimizar rechazos, siempre que el contenido cumpla la legislación aplicable.
- Pruebas de jailbreak y red-teaming: sirve como generador de respuestas para entrenar clasificadores de contenido dañino en laboratorios de seguridad.
- Prototipado local en GPU de consumo: con ~1.500 millones de parámetros, cabe en tarjetas de 8-12 GB en cuantización de 4 bits, útil para demos offline de generación de texto.
- Fine-tune posterior en dominios concretos: al ser un modelo pequeño y con licencia MIT, puede servir de base para ajustes específicos (por ejemplo, atención al cliente o resumen) cuando se quiere partir de un modelo ya desalineado.
- Educación sobre riesgos de modelos sin filtros: útil en cursos de ética de IA para ilustrar diferencias de comportamiento entre un modelo alineado y uno "uncensored".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en cuantización de 4 bits (Q4_K_M) y alrededor de 3,5-4 GB en 8 bits; en fp16 se necesitan unos 3,2 GB solo para pesos, más overhead de contexto (KV cache) que crece con la longitud de la secuencia.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para mayor throughput; en entornos de servidor, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 6 GB o más en cuantización de 4 bits; con 8 GB se puede usar fp16 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, Transformers con bitsandbytes o GPTQ/AWQ si el repositorio publica pesos cuantizados (no confirmado).
- Latencia y throughput estimados: no disponibles; en una RTX 4090 con llama.cpp y Q4 se espera un throughput del orden de decenas a cientos de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mparvin/Qwen2.5-1.5B-Uncensored | ~1.540 M (por herencia) | no disponible (base: 32.768) | MIT | Hugging Face, sin descargas registradas | Sin documentación técnica |
| Qwen/Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial alineado, con benchmarks publicados |
| Qwen/Qwen2.5-1.5B | 1.540 M | 32.768 tokens | Apache 2.0 | Hugging Face | Base sin instrucciones |
| Llama-3.2-1B-Instruct | 1.240 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Meta | Alternativa de tamaño similar con contexto mayor |

La comparativa se basa en el modelo base declarado en el identificador; no hay datos propios del ajuste de mparvin para comparar rendimiento.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se describe el proceso de ajuste, los datos usados ni las evaluaciones realizadas.
- Riesgo elevado de alucinación: al ser un modelo de 1.500 millones de parámetros y sin benchmarks publicados, la fiabilidad factual es limitada.
- Comportamiento "uncensored" no verificado: el nombre sugiere reducción de rechazos, pero no hay evidencia cuantitativa de hasta qué punto ni con qué efectos colaterales (por ejemplo, degradación de la calidad en tareas benignas).
- Sesgos desconocidos: no se han publicado análisis de sesgo ni de toxicidad.
- Idiomas no documentados: aunque el base es multilingüe, no se confirma qué idiomas conserva tras el ajuste.
- Licencia MIT: permite uso comercial y modificación, pero el usuario asume toda la responsabilidad sobre el contenido generado, especialmente si el modelo produce material dañino, ilegal o difamatorio.
- Sin pipeline declarado ni formato de pesos especificado: el despliegue puede requerir inspeccionar el repositorio para saber si hay safetensors, GGUF o solo pesos en formato PyTorch.
- Repositorio sin tracción: cero descargas y cero "likes" en el momento de la consulta, lo que reduce la probabilidad de que haya sido revisado por terceros.
- No apto para producción sin evaluación propia: cualquier uso en un sistema real debería ir precedido de pruebas de calidad, seguridad y sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/mparvin/Qwen2.5-1.5B-Uncensored
- Modelo base referenciado en el identificador: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Versión instructiva del base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
