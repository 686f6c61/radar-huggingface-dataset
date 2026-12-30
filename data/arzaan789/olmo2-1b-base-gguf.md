# arzaan789/olmo2-1b-base-gguf

## Resumen

`arzaan789/olmo2-1b-base-gguf` es un repositorio de cuantizaciones en formato GGUF del modelo base `allenai/OLMo-2-0425-1B`, publicadas por el usuario independiente arzaan789. No contiene un modelo entrenado desde cero ni un ajuste fino aplicado sobre los pesos: se trata de una conversión de los pesos originales de AllenAI (AI2) a GGUF mediante las herramientas de llama.cpp, pensada para ejecución local en equipos de consumo y Apple Silicon.

El modelo subyacente, OLMo-2 1B (abril de 2025), es un transformer decoder-only de aproximadamente 1.485 millones de parámetros totales según los metadatos del Hub, con una ventana de contexto diseñada para tareas de generación de texto y que forma parte de la familia OLMo 2 de AI2, publicada con pesos, código y datos de entrenamiento abiertos. Su interés radica en ser un modelo pequeño, de licencia Apache 2.0 y completamente reproducible, adecuado para experimentación local, prototipado y ajuste fino con LoRA en hardware modesto.

Este repositorio concreto tiene un uso muy limitado y específico: ofrece los archivos GGUF listos para Ollama o llama.cpp, con 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse una publicación de prueba o piloto sin validación comunitaria. No incluye ajustes finos, a pesar de que la etiqueta `lora-fine-tune` aparece en los metadatos del autor; la propia model card aclara que la conversión es la única operación aplicada a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia del modelo base OLMo-2 1B; detalles internos del original no disponibles en esta ficha) |
| Parametros totales | 1.484.916.736 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF cuantizado con `llama-quantize`; en la model card se menciona `q4_k_m` como ejemplo de archivo (no se enumeran todas las variantes publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde safetensors con `convert_hf_to_gguf.py` de llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `allenai/OLMo-2-0425-1B`: un transformer decoder-only de la familia OLMo 2 de AllenAI. Los detalles completos de capas, número de cabezas de atención, dimensión oculta, composición exacta del dataset y número de tokens de entrenamiento del original no se incluyen en la información proporcionada; habría que consultar la model card oficial de allenai/OLMo-2-0425-1B para obtenerlos.

En cuanto al proceso de creación de este repositorio, la model card indica que se realizó únicamente conversión y cuantización con llama.cpp (`convert_hf_to_gguf.py` y `llama-quantize`) sobre Apple Silicon. No se aplicó ajuste fino a los pesos. La model card menciona que otros modelos de la misma serie fueron entrenados con LoRA en un Apple M2 con 8 GB de memoria unificada y fusionados con los pesos originales, con datos sintéticos pequeños generados por plantillas, pero aclara explícitamente que estos son pilotos sin evaluación comparativa y que este repositorio en concreto no incluye ajuste fino.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma declarado implícitamente por el modelo base; no se enumeran idiomas en los metadatos).
- Modelo base: no ha sido instruido ni alineado, por lo que no tiene modo de chat ni seguimiento fiable de instrucciones. Requiere prompts de continuación o ajuste posterior.
- No hay evidencia en la información proporcionada de soporte de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se mencionan capacidades de visión, audio, matemáticas especializadas ni código verificado.
- Ejecutable localmente con Ollama (`ollama run hf.co/arzaan789/olmo2-1b-base-gguf`) y con llama.cpp (`./llama-cli -m model-q4_k_m.gguf`).

## Casos de uso

- Prototipado de inferencia local en macOS con Apple Silicon: el formato GGUF y el tamaño de 1,5 B permiten cargar el modelo en memoria unificada de un M1/M2 con 8 GB usando Ollama, lo que facilita experimentar con un modelo abierto sin depender de la nube.
- Base para ajuste fino con LoRA en hardware de consumo: al tratarse de pesos base sin alinear, es un punto de partida razonable para fine-tuning supervisado (SFT) en tareas de dominio concreto sobre GPU de 8-16 GB.
- Evaluación comparativa de cuantizaciones: el repositorio permite ejecutar distintas variantes GGUF (por ejemplo `q4_k_m`) con `perplexity` y `llama-bench` de llama.cpp para medir degradación por cuantización en este tamaño.
- Investigación educativa sobre el ciclo de conversión y cuantización: sirve como caso de estudio reproducible de `convert_hf_to_gguf.py` y `llama-quantize` aplicados a un modelo OLMo 2.
- Generación de completaciones y experimentos de lenguaje en pipelines de investigación sin requisitos de alineación, aprovechando que es un modelo base que reproduce la distribución del corpus.
- Pruebas de integración en aplicaciones de escritorio que embeben llama.cpp, donde se necesita un modelo de tamaño reducido y licencia Apache 2.0 sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor declara explícitamente que no se hacen afirmaciones sobre benchmarks. Para evaluaciones del modelo base, es necesario consultar la ficha y el paper oficiales de OLMo 2 (`allenai/OLMo-2-0425-1B`), no incluidos aquí.

## Requisitos de hardware

- VRAM estimada: en torno a 1 GB en FP16/BF16 para los 1,5 B de parámetros, y aproximadamente 0,8-1,0 GB para cuantizaciones de 4 bits como `q4_k_m`, con overhead adicional de la ventana de contexto (no especificada).
- GPU compatibles: cualquier GPU con al menos 2-4 GB de VRAM; tarjetas consumer como RTX 3060, RTX 4060 o superiores son más que suficientes.
- Cabe en GPU consumer integrada: sí, en Apple Silicon con memoria unificada (la propia model card menciona pruebas en Apple M2 con 8 GB) y en iGPU y CPU de gama media.
- Opciones de despliegue: Ollama (`ollama run hf.co/arzaan789/olmo2-1b-base-gguf`), llama.cpp (`llama-cli`, `llama-server`), y por conversión adicional otros runtimes compatibles con GGUF. No se han publicado datos de compatibilidad con vLLM o TGI en este repositorio (vLLM no consume GGUF directamente).
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks propios para comparar; la tabla se limita a características objetivas conocidas del modelo base y de alternativas estándar de tamaño comparable.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| arzaan789/olmo2-1b-base-gguf (este repo) | ~1,485 B | no disponible | Apache 2.0 | GGUF |
| allenai/OLMo-2-0425-1B (base oficial) | ~1,485 B | no disponible en esta ficha | Apache 2.0 | safetensors |
| Llama 3.2 1B (Meta) | ~1,24 B | 128k | Llama 3.2 Community | safetensors, GGUF |
| Qwen2.5-1.5B (Alibaba) | ~1,54 B | 32k | Apache 2.0 | safetensors, GGUF |

La comparativa de rendimiento frente a los modelos indicados no disponible; se remite a benchmarks públicos de las fichas oficiales de cada uno.

## Limitaciones y advertencias

- Es un modelo base sin alineación: no responde a instrucciones de forma fiable, no tiene plantilla de chat y no está diseñado para uso directo en producción conversacional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: publicación de terceros sin validación comunitaria, elaborada el mismo día de la consulta; riesgo de errores de conversión o de archivos incompletos no verificables por terceros.
- La etiqueta `lora-fine-tune` en los metadatos es engañosa: la model card aclara explícitamente que este repositorio no contiene ajuste fino.
- No se especifican idiomas soportados en los metadatos; para un modelo base de 1 B de AI2, cabe esperar dominio predominantemente en inglés, pero no está garantizado.
- Riesgo de alucinación y de degradación con cuantizaciones agresivas (por ejemplo, inferiores a 4 bits), no medida en este repositorio.
- La ventana de contexto no está documentada aquí; el comportamiento por encima de la longitud de entrenamiento del base es incierto.
- Licencia Apache 2.0: permite uso comercial, pero aplica al trabajo derivado y a la licencia del modelo base; conviene revisar las fichas de ORIGINAL de allenai por si hay avisos adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arzaan789/olmo2-1b-base-gguf
- Modelo base oficial: https://huggingface.co/allenai/OLMo-2-0425-1B
- Proyecto llama.cpp (herramientas de conversión y cuantización): no enlazado en la información proporcionada
- Paper y blog de OLMo 2: no disponibles en la información proporcionada
