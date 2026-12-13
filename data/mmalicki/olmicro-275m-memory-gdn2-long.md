# mmalicki/olmicro-275m-memory-gdn2-long

## Resumen

olmicro-275m-memory-gdn2-long es un modelo de lenguaje de tipo base, experimental, desarrollado por el usuario mmalicki y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (finetune) del modelo mmalicki/olmicro-275m-memory-rl-continuation, orientado a explorar mecanismos de memoria de estado único en contextos largos. Con 278.105.976 parámetros reales según los pesos en safetensors, es un modelo pequeno disenado para investigación más que para producción.

La innovación principal reside en su arquitectura híbrida de memoria: solo la capa de índice 5 (zero-indexed) utiliza GDN2, mientras que el resto de capas mantienen GDN1. El estado de memoria es de 8 x 128 x 256 en BF16, lo que equivale a 512 KiB. El modelo se ha convertido desde el commit 277a38dbb81eac08e5b0d92abdc49fdb4229682e expandiendo las puertas escalares, y requiere FLA 0.5.2 y Transformers 5.15.1 para su ejecución.

El modelo ha sido entrenado con un currículo de contexto largo: la etapa 4 procesó 182.708.541 posiciones y el total de posiciones de continuación asciende a 299.999.893. Es relevante ahora como pieza de investigación sobre alternativas a la atención cuadrática tradicional, aunque el propio autor advierte que el entrenamiento y la evaluación son experimentales y no constituyen puntuaciones oficiales de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas GDN1 y GDN2 (memoria de estado único); solo la capa 5 usa GDN2 |
| Parametros totales | 278.105.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (currículo de contexto largo; etapa 4 con 182.708.541 posiciones procesadas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con un mecanismo de memoria de estado único denominado GDN (probablemente Gated Delta Net o similar, aunque la model card no lo desarrolla). La particularidad es que solo la capa de índice 5 emplea GDN2, mientras que las demás capas conservan GDN1. El estado de memoria se representa como 8 x 128 x 256 en BF16, es decir, 512 KiB, lo que sugiere un mecanismo compacto de estado recurrente o de atención lineal con compuertas. El modelo se obtuvo expandiendo las puertas escalares del checkpoint 277a38dbb81eac08e5b0d92abdc49fdb4229682e.

El entrenamiento consistió en un currículo de continuación con contexto largo: la etapa 4 procesó 182.708.541 posiciones y el total de posiciones de continuación fue de 299.999.893. No se detalla la composición del dataset ni si hubo RLHF o DPO en esta fase concreta (el modelo base ya provenía de un proceso de RL, según su nombre). El autor indica que tanto el entrenamiento como la evaluación son experimentales. La ejecución requiere FLA 0.5.2 y Transformers 5.15.1, y se proporciona un script infer.py para la inferencia.

## Capacidades

- Generación de texto autoregresiva como modelo base (no instruido).
- Procesamiento de contextos largos gracias al currículo de continuación con casi 300 millones de posiciones.
- Memoria de estado único con GDN2 en la capa 5, orientada a retener información a largo plazo sin atención cuadrática completa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (idiomas no especificados).
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Investigación sobre mecanismos de memoria en contextos largos: el modelo permite estudiar cómo un estado compacto de 512 KiB en una sola capa GDN2 afecta a la retención de información frente a capas GDN1, sirviendo como banco de pruebas académico.
- Experimentos de atención lineal y recurrencia: útil para comparar GDN1 frente a GDN2 en tareas de modelado de lenguaje con secuencias extensas, dado el currículo de continuación aplicado.
- Prototipado de arquitecturas eficientes: con 278 millones de parámetros, se puede ejecutar en hardware modesto para validar ideas antes de escalar a modelos mayores.
- Evaluación de estabilidad en entrenamiento experimental: el autor advierte que los resultados no son benchmarks oficiales, por lo que el modelo sirve para reproducir y auditar el proceso de entrenamiento descrito.
- Generación de texto base en pipelines de investigación: al ser un modelo base, puede emplearse como punto de partida para ajustes finos posteriores en dominios concretos.
- Estudio de cuantización y despliegue: al ser pequeno y en safetensors, permite probar conversiones a GGUF u otros formatos en entornos con recursos limitados, aunque no se documenten cuantizaciones oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el entrenamiento y la evaluación son experimentales y que no son puntuaciones oficiales de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: con 278 millones de parámetros en BF16, los pesos ocupan aproximadamente 556 MB; en FP32, unos 1,1 GB. El estado de memoria añade 512 KiB. El repo ocupa 6,7 GB, probablemente por checkpoints adicionales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre puede alojar el modelo en precisión completa; una RTX 3060, RTX 4090 o A100 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante).
- Opciones de despliegue: requiere FLA 0.5.2 y Transformers 5.15.1 según el autor; se proporciona infer.py. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| olmicro-275m-memory-gdn2-long | 278 M | No disponible (currículo largo) | Apache 2.0 | Hugging Face |
| mmalicki/olmicro-275m-memory-rl-continuation (modelo base) | ~278 M (no confirmado) | No disponible | No disponible | Hugging Face |
| Modelos base de ~300 M (p. ej., familia GPT-2 small / distilgpt2) | 124-355 M | 1024 tokens (GPT-2) | Variable (MIT en distilgpt2) | Hugging Face |

La comparación con alternativas comerciales o de mayor tamano no es significativa dado el carácter experimental y el reducido tamano del modelo. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte que el entrenamiento y la evaluación no son benchmarks oficiales; no debe usarse como referencia de rendimiento.
- Es un modelo base, no instruido: no sigue instrucciones de forma fiable ni está alineado para conversación.
- Riesgo de alucinación inherente a modelos de lenguaje pequenos y base.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Longitud de contexto efectiva no especificada; el currículo de continuación no garantiza una ventana concreta.
- Dependencias estrictas: requiere FLA 0.5.2 y Transformers 5.15.1, lo que puede limitar la integración con ecosistemas estándar.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base experimental, su calidad en producción no está validada.
- Sesgos conocidos: no documentados, pero probables dado el origen de los datos de entrenamiento no especificados.

## Enlaces

- Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-memory-gdn2-long
- Modelo base: https://huggingface.co/mmalicki/olmicro-275m-memory-rl-continuation
- Script de inferencia: infer.py (incluido en el repositorio del modelo)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
