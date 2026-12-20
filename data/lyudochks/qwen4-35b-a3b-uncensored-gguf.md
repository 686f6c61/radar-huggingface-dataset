# Lyudochks/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
`Lyudochks/Qwen4-35B-A3B-Uncensored-GGUF` es una cuantización en formato GGUF del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario Lyudochks y cuantizada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante técnicas de abliteration (eliminación de la dirección de rechazo en los pesos) y cuantización con tablas imatrix, orientada a ejecución local con llama.cpp y con la aplicación Atomic Chat. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (texto e imagen).

El repositorio ocupa 517,5 GB e incluye pesos en `safetensors` y múltiples variantes GGUF (AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, entre otras) repartidas en dos versiones, v1.8 y v6, con un LoRA de reparación separado para la versión v6. Según la model card, en 2.400 ejecuciones emparejadas, v6 con Repair consumió un 19,1 % menos de tokens de salida y tardó un 17,1 % menos de tiempo que v1.8. El modelo se publica bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta una variante de la familia Qwen4 con nomenclatura MoE (35B-A3B sugiere 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos), orientada a despliegues locales sin las restricciones de alineación del modelo original. No obstante, la información disponible sobre arquitectura interna, contexto, idiomas y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen4-35B-A3B; la nomenclatura A3B sugiere arquitectura MoE, no confirmado en la información) |
| Parametros totales | 35B según el nombre del modelo (recuento sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | Aproximadamente 3B según la nomenclatura A3B (no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS (y otras variantes en el repositorio); además Safetensors en BF16, FP8 y NVFP4 (versión 1.8) y MLX 4-bit en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura interna del modelo base Qwen4-35B-A3B en la documentación proporcionada. La nomenclatura "35B-A3B" sugiere un modelo de mezcla de expertos (MoE) con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, pero este dato no está confirmado explícitamente en la model card. El pipeline `image-text-to-text` indica capacidades multimodales de entrada de imagen y texto.

El proceso de creación de esta variante incluye abliteration (modificación de pesos para reducir los rechazos del modelo) y cuantización con tablas imatrix mediante AtomicChat. Se ofrecen dos versiones: v1.8 (original) y v6 (actual), esta última acompañada de un LoRA de reparación (`Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf`) que, según la model card, reduce el consumo de tokens de salida y el tiempo de ejecución. No se detallan los datos de entrenamiento originales del modelo base, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y procesamiento de entradas de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, no verificadas en la información disponible.
- Soporte de tool calling y function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo "uncensored": el modelo ha sido modificado mediante abliteration para reducir los rechazos ante solicitudes que el modelo original rechazaría.
- Ejecución local mediante llama.cpp y Atomic Chat.
- Versión v6 con LoRA de reparación opcional para mejorar la eficiencia de generación.

## Casos de uso
- Ejecución local de un modelo multimodal de gran tamaño: el formato GGUF permite desplegar el modelo en estaciones de trabajo con llama.cpp, procesando entradas de imagen y texto sin depender de servicios en la nube.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin las capas de rechazo del modelo original, comparando respuestas entre versiones.
- Desarrollo de asistentes conversacionales sin filtros restrictivos: útil en entornos controlados donde se requiere que el modelo no rechace solicitudes legítimas por falsos positivos de seguridad.
- Procesamiento de documentos con imágenes: gracias al pipeline image-text-to-text, puede emplearse para extraer y resumir información de documentos escaneados o capturas.
- Evaluación comparativa de cuantizaciones: las múltiples variantes GGUF (IQ2 a IQ4) permiten medir el impacto de la cuantización en calidad y velocidad en hardware limitado.
- Integración en pipelines de CI/CD para pruebas de modelos: el formato GGUF y llama.cpp facilitan la automatización de pruebas de inferencia en entornos de desarrollo.
- Despliegue en hardware de consumo con cuantizaciones agresivas: las variantes IQ2 e IQ3 reducen el requisito de memoria para ejecutar un modelo de 35B en GPU de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card menciona una comparación interna entre versiones: en 2.400 ejecuciones emparejadas, la versión v6 con Repair LoRA consumió un 19,1 % menos de tokens de salida y tardó un 17,1 % menos de tiempo que la versión 1.8. No se proporcionan cifras absolutas de latencia, throughput ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 517,5 GB en total, pero incluye múltiples cuantizaciones y formatos; el tamaño de cada shard individual no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. Para un modelo de 35B en cuantizaciones IQ2/IQ3 se requeriría hardware de gama alta o múltiples GPU; no se especifican modelos concretos.
- GPU de consumo: no confirmado. Las cuantizaciones IQ2_XS e IQ2_XXS podrían caber en GPU de consumo de alta gama, pero no hay datos verificados.
- Opciones de despliegue: llama.cpp (formato GGUF), Atomic Chat; también hay variantes Safetensors (BF16, FP8, NVFP4) y MLX 4-bit en repositorio separado.
- Latencia y throughput: no disponible. Solo se conoce la mejora relativa de v6 frente a v1.8 (17,1 % menos tiempo y 19,1 % menos tokens de salida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lyudochks/Qwen4-35B-A3B-Uncensored-GGUF | 35B (A3B, no confirmado) | No disponible | Apache 2.0 | GGUF, safetensors | Variante abliterated, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B, no confirmado) | No disponible | Apache 2.0 | Safetensors | Modelo original alineado |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B (A3B, no confirmado) | No disponible | Apache 2.0 | GGUF | Repositorio de referencia del cuantizador |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B (A3B, no confirmado) | No disponible | Apache 2.0 | MLX 4-bit | Variante para Apple Silicon |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- La abliteration elimina o reduce los mecanismos de rechazo del modelo, lo que puede aumentar el riesgo de generar contenido dañino, sesgado o inapropiado; no se recomienda su uso en producción sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; los modelos abliterated suelen mostrar degradación en tareas de seguimiento de instrucciones y seguridad.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto y los idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero la modificación abliterated puede implicar responsabilidades legales y éticas adicionales para el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- La model card contiene enlaces de afiliación y promocionales (Atomic Chat, API de AIMLAPI); deben tratarse como material comercial.
- El tamaño del repositorio (517,5 GB) incluye múltiples variantes; descargar el repositorio completo no es necesario para usar una cuantización concreta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Lyudochks/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del cuantizador (referencia): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- LoRA de reparación (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API de prueba (AIMLAPI): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
