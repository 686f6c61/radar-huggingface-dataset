# Jednak/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B, distribuida por el usuario Jednak a partir de una conversión realizada por AtomicChat. El modelo base, Qwen/Qwen4-35B-A3B, es un modelo multimodal (pipeline image-text-to-text) de arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del nombre. La variante "Uncensored" se obtiene mediante técnicas de abliteration, es decir, la eliminación de las direcciones de activación asociadas al rechazo, lo que reduce las negativas del modelo a peticiones sensibles.

La ficha cubre la versión GGUF, orientada a inferencia local con llama.cpp y con cuantizaciones dinámicas de AtomicChat (prefijo AD-) en formatos IQ2, IQ3 e IQ4. El repositorio incluye dos generaciones de cuantizaciones, v1.8 y v6, esta última acompañada de un LoRA de reparación (Repair LoRA) que, según el autor, reduce un 19,1 % los tokens de salida y un 17,1 % el tiempo de ejecución frente a v1.8 en 2.400 ejecuciones emparejadas. La licencia declarada es Apache 2.0.

Es relevante porque permite ejecutar un modelo MoE multimodal de 35B en hardware de consumo mediante cuantización agresiva, manteniendo solo unos 3B parámetros activos por token, lo que reduce el coste computacional por paso de decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS (v1.8 y v6); safetensors BF16, FP8 y NVFP4 (v1.8); MLX AD 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors, MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. El pipeline declarado es image-text-to-text, por lo que el modelo procesa entradas de imagen y texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La variante Uncensored se construye mediante abliteration, una técnica que identifica y elimina las direcciones de activación responsables del comportamiento de rechazo, sin reentrenamiento completo. La cuantización GGUF utiliza imatrix (matrices de importancia) para preservar la calidad en bits bajos, y las cuantizaciones dinámicas AD ajustan la precisión por capa. La versión v6 incorpora un LoRA de reparación separado que corrige la degradación introducida por la abliteration y la cuantización; según el autor, en 2.400 ejecuciones emparejadas v6 con Repair consumió un 19,1 % menos de tokens de salida y tardó un 17,1 % menos que v1.8. No se dispone de detalles sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Procesamiento de imágenes y texto (pipeline image-text-to-text).
- Generación de código y matemáticas (capacidades heredadas del modelo base, sin benchmarks publicados en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo "uncensored": menor tasa de rechazo ante peticiones sensibles gracias a la abliteration.
- Ejecución local con llama.cpp y Atomic Chat.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de consumo: las cuantizaciones IQ2 e IQ3 permiten cargar el modelo en GPUs con 16-24 GB de VRAM, manteniendo solo ~3B parámetros activos por token para reducir la latencia de decodificación.
- Asistente multimodal de escritorio: al aceptar entradas de imagen y texto, puede usarse para describir capturas, extraer texto de imágenes o responder preguntas sobre documentos escaneados en un flujo local sin enviar datos a la nube.
- Generación de código en entornos con requisitos de privacidad: el modelo puede integrarse en editores o pipelines locales donde no se permite el envío de código a APIs externas, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigación sobre alineación y seguridad: la variante abliterated sirve como objeto de estudio para comparar tasas de rechazo, sesgos y degradación de calidad frente al modelo base alineado.
- Despliegue con llama.cpp en servidores sin GPU dedicada: las cuantizaciones IQ2_XXS e IQ2_XS reducen el peso del modelo lo suficiente para ejecutarlo en CPU con memoria RAM amplia, útil en prototipos y pruebas.
- Evaluación de cuantizaciones: el repositorio ofrece dos generaciones (v1.8 y v6) y múltiples formatos, lo que permite medir el impacto de la cuantización y del Repair LoRA en tareas concretas antes de fijar una versión en producción.
- Chat multimodal sin filtros para casos de uso creativos o de análisis de contenido sensible: la abliteration reduce las negativas del modelo, aunque debe evaluarse el riesgo de salidas inapropiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la comparación interna del autor: en 2.400 ejecuciones emparejadas, v6 con Repair LoRA usó un 19,1 % menos de tokens de salida y tardó un 17,1 % menos que v1.8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 517,5 GB e incluye todas las cuantizaciones y formatos. Las cuantizaciones IQ2 e IQ3 están pensadas para GPUs de consumo, mientras que IQ4_XS y los safetensors BF16/FP8/NVFP4 requieren más memoria.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de 16-24 GB con cuantizaciones IQ2/IQ3, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF), Atomic Chat, MLX (variante 4-bit para Apple Silicon).
- Latencia y throughput estimados: no disponible; solo se conoce la mejora relativa de v6 con Repair frente a v1.8 (17,1 % menos tiempo).

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con modelos alternativos de forma rigurosa (parámetros, contexto, benchmarks y licencia de los comparadores no están disponibles). La única referencia interna es la comparación entre las versiones v1.8 y v6 del propio repositorio.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored GGUF (v6) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors, MLX |
| Qwen4-35B-A3B Uncensored GGUF (v1.8) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors, MLX |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, dañino o sesgado; no debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- La cuantización agresiva (IQ2, IQ3) degrada la calidad respecto al modelo en BF16; el propio autor recomienda usar el Repair LoRA en v6 para mitigar la pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita la evaluación para producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante abliterated pueden estar sujetos a restricciones adicionales del autor original no reflejadas en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de las cuantizaciones.
- El tamaño del repositorio (517,5 GB) exige espacio de almacenamiento considerable si se descargan todas las variantes; conviene seleccionar una sola cuantización.
- Las versiones v1.8 y v6 comparten nombres de archivo; deben mantenerse en carpetas separadas para evitar confusiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jednak/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio original de AtomicChat (referenciado en la model card): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- API de prueba: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
