# AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF es una redistribución cuantizada en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, una variante "uncensored" obtenida mediante técnicas de abliteration (ablación de las direcciones de rechazo en los pesos) y cuantización con matrices de importancia (imatrix). El modelo está pensado para ejecutarse localmente con llama.cpp y la aplicación Atomic Chat, y su pipeline declarado es image-text-to-text, lo que indica que el modelo base maneja entradas multimodales de imagen y texto.

El repositorio ofrece dos versiones de cuantizaciones GGUF (v1.8 original y v6 con un LoRA de reparación separado) en ocho formatos de cuantización (AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS y otros), además de pesos Safetensors en BF16, FP8 y NVFP4 en la versión 1.8. La nomenclatura "35B-A3B" sugiere una arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque el autor advierte explícitamente de que el recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

La relevancia del modelo radica en su popularidad (más de 12 millones de descargas y casi 3.900 likes en el momento de la consulta) y en su enfoque: eliminar los mecanismos de rechazo del modelo base manteniendo el rendimiento mediante un LoRA de reparación que, según el autor, reduce un 19,1% los tokens de salida y un 17,1% el tiempo de generación frente a la versión 1.8 en 2.400 ejecuciones emparejadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (inferida de la nomenclatura A3B; no confirmada en la model card) |
| Parametros totales | 35B (según nomenclatura; recuento no verificado según el autor) |
| Parametros activos | 3B (según nomenclatura; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS y otros formatos GGUF (ocho en total según la model card); Safetensors en BF16, FP8 y NVFP4 (v1.8); MLX 4-bit en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dividido en dos shards por cuantización), Safetensors, MLX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de la nomenclatura "35B-A3B", que convencionalmente indica un transformer Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token. El pipeline declarado es image-text-to-text, lo que implica soporte multimodal de entrada (imagen y texto). No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La contribución específica de AtomicChat es la cuantización con imatrix y la abliteration (eliminación de direcciones de rechazo en los pesos) para producir la variante "uncensored". La versión v6 introduce un LoRA de reparación separado (Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf) que, según el autor, mitiga la degradación introducida por la abliteration: en 2.400 ejecuciones emparejadas, v6 con Repair generó un 19,1% menos de tokens de salida y tardó un 17,1% menos que v1.8. No se detalla la metodología de cuantización AD (Atomic Dynamic) ni el proceso exacto de abliteration.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de entradas de imagen y texto combinadas.
- Ejecución local mediante llama.cpp y la aplicación Atomic Chat.
- Variante "uncensored": el modelo base ha sido modificado para reducir los rechazos ante solicitudes que el modelo original declinaría.
- Cuantizaciones de baja precisión (hasta IQ2_XXS) para despliegue en hardware con recursos limitados.
- LoRA de reparación opcional para recuperar calidad tras la abliteration.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo: el modelo puede ejecutarse con llama.cpp en GPU de consumo o en CPU con cuantizaciones IQ2/IQ3, lo que permite desplegar un modelo de 35B totales en equipos sin aceleradores de datacenter.
- Aplicaciones de escritorio con Atomic Chat: la integración nativa con la aplicación Atomic Chat facilita el uso del modelo como asistente local sin depender de APIs externas.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text, puede emplearse para extraer información de capturas, diagramas o documentos escaneados combinados con instrucciones de texto.
- Investigación sobre alineación y abliteration: el repositorio ofrece versiones comparables (v1.8 y v6 con Repair) que permiten estudiar el impacto de la abliteration y del LoRA de reparación en calidad y longitud de salida.
- Generación de contenido sin filtros: para casos de uso creativos o de investigación donde los rechazos del modelo base resultan limitantes, la variante uncensored evita interrupciones, con las advertencias legales y éticas correspondientes.
- Evaluación comparativa de cuantizaciones: los ocho formatos GGUF permiten medir el compromiso entre tamaño, velocidad y calidad en un mismo modelo, útil para calibrar pipelines de despliegue.
- Prototipado de asistentes multimodales en entornos con presupuesto reducido: las cuantizaciones de 2 y 3 bits permiten probar flujos de imagen-texto en hardware modesto antes de escalar a versiones de mayor precisión.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento proporcionado es la comparación interna entre versiones: en 2.400 ejecuciones emparejadas, v6 con Repair LoRA usó un 19,1% menos de tokens de salida y tardó un 17,1% menos que v1.8. No se especifican las métricas de calidad asociadas a esa comparación.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El autor advierte explícitamente de que el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM. El tamaño total del repositorio es de 1.072 GB, pero incluye todas las cuantizaciones y versiones, no una sola.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; las cuantizaciones IQ2/IQ3 están diseñadas para reducir el uso de memoria, pero no se publican cifras concretas.
- Opciones de despliegue: llama.cpp (mencionado explícitamente), Atomic Chat (aplicación del autor), MLX 4-bit (repositorio separado para Apple Silicon), API gestionada en aimlapi.com.
- Latencia y throughput: no disponible; solo se indica la mejora relativa de v6 con Repair frente a v1.8 (17,1% menos tiempo).

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas concretas (parámetros verificados, contexto, benchmarks, licencia y disponibilidad de cada una). La model card menciona repositorios hermanos del mismo autor (Qwen3.8-27B-GGUF, Qwen4-35B-A3B-Uncensored-MLX-AD-4bit) y una colección "Uncensored", pero no ofrece datos comparativos de rendimiento frente a ellos ni frente a modelos de otros autores.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos (no verificado) | no disponible | no disponible | apache-2.0 | Hugging Face, API (aimlapi) |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B-GGUF (mismo autor) | 27B (según nomenclatura) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; no debe desplegarse en producción sin filtros externos y revisión legal.
- El recuento de parámetros no está verificado por el autor; no deben inferirse requisitos de VRAM ni tamaño de pesos a partir de la nomenclatura "35B-A3B".
- No se publican benchmarks de calidad; la única métrica disponible es la reducción de tokens y tiempo de v6 con Repair frente a v1.8, que no mide corrección ni seguridad.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una variante uncensored recae en el desplegador.
- El repositorio ocupa 1.072 GB; descargar todas las cuantizaciones es inviable en la mayoría de entornos, por lo que conviene seleccionar una única fila de la tabla de cuantizaciones.
- Las versiones v1.8 y v6 comparten nombres de fichero; deben mantenerse en carpetas separadas para evitar confusiones.
- El LoRA de reparación es un fichero adicional que debe cargarse junto con los shards de v6; omitirlo degrada el comportamiento respecto a la comparación publicada.
- No hay información sobre sesgos específicos, tasas de alucinación ni comportamiento en idiomas distintos del inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Discord del autor: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) del autor: https://x.com/atomic_chat_hq
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- API gestionada: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Repositorio MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
