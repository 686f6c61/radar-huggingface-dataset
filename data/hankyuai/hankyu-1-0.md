# HankyuAI/Hankyu-1.0

## Resumen

Hankyu 1.0 es un modelo de lenguaje de escala muy reducida (5.052.928 parámetros) desarrollado por HankyuAI, diseñado como pieza central del proyecto NodeDOS. Se trata de un transformer con bucles (*looped transformer*) que opera a nivel de byte, con un vocabulario de 256 tokens y una ventana de contexto de 1024 bytes. El modelo fue entrenado en horas gratuitas de Google Colab sobre una Tesla T4, con checkpoints guardados en Google Drive cada 500 pasos.

Su relevancia es fundamentalmente experimental y educativa: demuestra que es posible entrenar un modelo funcional con recursos mínimos y publicarlo en abierto bajo licencia MIT. No obstante, es un modelo base sin ajuste supervisado (SFT), por lo que aprende el formato de conversación pero no responde de forma fiable. El modelo alcanzó una pérdida de entrenamiento de aproximadamente 0,9-1,2 tras 17.000 pasos, lo que supone unas 3,5 épocas sobre un conjunto de datos de 40 millones de tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer, 6 capas x 3 bucles (18 pasadas) |
| Parámetros totales | 5.052.928 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 bytes |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con bucles: 6 capas que se ejecutan 3 veces cada una, sumando 18 pasadas efectivas por token. Tiene un tamaño oculto de 256 y 8 cabezas de atención. El tokenizador es de nivel de byte con vocabulario de 256, lo que significa que el modelo procesa caracteres individuales en lugar de subpalabras o palabras.

El entrenamiento se realizó durante 17.000 pasos con un tamaño de lote de 8 y secuencias de 1024 bytes, lo que equivale a aproximadamente 139 millones de tokens procesados y unas 3,5 épocas sobre el conjunto de datos HankyuAI/Hankyu-40M. Este dataset contiene una mezcla de código, documentación, diálogos, matemáticas y libros de dominio público; el contenido de MDN es CC-BY-SA y los ejemplos de código son CC0/MIT. No se aplicó RLHF ni DPO, y el modelo no ha pasado por SFT. La pérdida final de entrenamiento fluctuó entre 0,9 y 1,2 según el lote.

## Capacidades

- Generación de texto a nivel de byte: el modelo produce secuencias de caracteres, no palabras, lo que limita la coherencia semántica.
- Aprendizaje de formato: reconoce y continúa el formato de conversación «User/Assistant» y estructuras como HTML, aunque sin contenido significativo fiable.
- Generación de código: puede producir fragmentos con sintaxis reconocible (por ejemplo, etiquetas HTML), pero no genera código funcional.
- Capacidades multilingües: limitadas al inglés; no hay evidencia de soporte para otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- Visión, audio: no disponible.

## Casos de uso

- Investigación sobre arquitecturas con bucles: el modelo sirve como banco de pruebas para estudiar cómo afecta el número de bucles en un transformer a la calidad de la generación con presupuestos de cómputo mínimos.
- Educación en entrenamiento de modelos: su tamaño reducido permite reproducir el entrenamiento completo en una GPU consumer o en una instancia gratuita de Colab, lo que lo convierte en un caso práctico para aprender el flujo de trabajo de entrenamiento y publicación.
- Prototipado de integraciones con NodeDOS: el modelo está pensado para el proyecto NodeDOS, por lo que puede usarse para experimentar con la generación de comandos y texto dentro de ese ecosistema antes de que exista una versión con SFT.
- Generación de texto de relleno o marcadores de posición: en entornos de desarrollo donde se necesita texto con formato plausible (por ejemplo, HTML o diálogos) sin requisitos de contenido real, el modelo puede servir como generador rápido y ligero.
- Evaluación de tokenizadores a nivel de byte: permite comparar el comportamiento de un tokenizador de 256 tokens frente a tokenizadores BPE en tareas de modelado de lenguaje, útil para investigaciones sobre eficiencia de tokenización.
- Demostraciones interactivas de bajo coste: puede desplegarse en espacios de Hugging Face o en un portátil para mostrar el funcionamiento básico de un modelo de lenguaje sin necesidad de infraestructura GPU significativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (5 millones de parámetros en float32 ocupan aproximadamente 20 MB de pesos, más el estado de la caché KV para 1024 bytes de contexto, que es despreciable).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo fue entrenado en una Tesla T4 y cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: al estar en formato safetensors, puede cargarse con la librería Transformers de Hugging Face. No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hankyu 1.0 | 5.052.928 | 1024 bytes | MIT | Hugging Face |
| Hankyu 0.1 | No disponible | No disponible | No disponible | Hugging Face |
| Modelos byte-level de escala similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (transformers con bucles a nivel de byte de escala reducida) en la información proporcionada.

## Limitaciones y advertencias

- Tokenización a nivel de byte: el modelo ve letras individuales, no palabras, lo que limita gravemente su capacidad de comprensión semántica y coherencia.
- Sin SFT: aunque continúa el formato «User/Assistant», no responde preguntas de forma fiable ni escribe código funcional.
- Muestreo con temperatura baja: con temperaturas bajas el modelo entra en bucles; se recomienda un rango de 0,7 a 0,9.
- Sesgos conocidos: no se han documentado sesgos específicos, pero el modelo se entrenó con una mezcla de datos públicos (código, documentación, diálogos, matemáticas, libros de dominio público) sin filtrado conocido.
- Riesgo de alucinación: alto en el sentido de que el modelo genera texto con formato plausible pero sin contenido verificado, dado que no ha recibido ajuste alguno.
- Limitaciones de idioma: solo inglés; no hay soporte para castellano ni otros idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial sin restricciones significativas, siempre que se incluya el aviso de copyright.
- Caveat para producción: el modelo no es apto para aplicaciones en producción que requieran respuestas fiables; su uso está orientado a investigación, educación y experimentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HankyuAI/Hankyu-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/HankyuAI/Hankyu-40M
- Repositorio NodeDOS: https://github.com/belugaRtx5080/NodeDOS
- Versión anterior (Hankyu 0.1): https://huggingface.co/HankyuAI/Hankyu-0.1
- Demo (Hankyu Chat Space): https://huggingface.co/spaces/HankyuAI/Hankyu-0.1-demo
