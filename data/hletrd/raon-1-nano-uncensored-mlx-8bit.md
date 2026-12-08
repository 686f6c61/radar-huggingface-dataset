# hletrd/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano Uncensored MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje de aproximadamente 3.130 millones de parámetros desarrollado originalmente por KRAFTON. La versión publicada por el usuario hletrd aplica una técnica de "abliteration" (eliminación de la dirección de rechazo de los pesos) y elimina el bloque MTP (multi-token prediction) del modelo original, orientándose a la generación de texto sin los mecanismos de rechazo habituales.

El modelo está pensado para ejecutarse en hardware Apple Silicon mediante la librería mlx-lm, con un tamaño de repositorio de 3,4 GB y una ventana de contexto declarada de 256K tokens en la tabla de compatibilidad de hardware de la model card. Soporta coreano e inglés, y su licencia es Apache 2.0, lo que permite uso comercial.

Su relevancia actual radica en que ofrece una alternativa de inferencia local eficiente en Mac para un modelo pequeño, con métricas de fidelidad respecto a los pesos BF16 originales (KL de 0,006216 en WikiText-2 y 94,83% de acuerdo top-1) y tasas de rechazo muy bajas en HarmBench (1,0%) y Alpaca (0,0%), lo que lo hace atractivo para escenarios donde se requiere baja censura, aunque con las advertencias de seguridad que ello implica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basada en KRAFTON/Raon-1-nano; sin bloque MTP en esta conversión) |
| Parámetros totales | 3.130.797.136 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K (según tabla de hardware de la model card) |
| Tipos de cuantización | 8-bit (MLX) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamaño del repositorio | 3,4 GB |
| Librería | mlx-lm |
| Modelo base | KRAFTON/Raon-1-nano |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a KRAFTON/Raon-1-nano, un transformer de aproximadamente 3.130 millones de parámetros. Esta conversión concreta elimina el bloque MTP (multi-token prediction) presente en el modelo original y aplica abliteration, es decir, la sustracción de una dirección de rechazo calculada en el espacio de activaciones para reducir la tendencia del modelo a negarse a responder. Posteriormente, los pesos se cuantizan a 8 bits en formato MLX para su uso con mlx-lm.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La model card tampoco documenta innovaciones de decodificación especulativa ni mecanismos de atención lineal. El modelo "piensa" por defecto (modo thinking activado), y puede desactivarse mediante el parámetro de configuración de plantilla de chat `enable_thinking: false`.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante configuración de plantilla de chat.
- Conversación multi-turno mediante `mlx_lm.chat`.
- Generación condicionada por prompt mediante `mlx_lm.generate`.
- Inferencia local en hardware Apple Silicon con memoria unificada.
- Comportamiento "uncensored": baja tasa de rechazo en HarmBench (1,0%) y Alpaca (0,0%).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades de visión o audio: no disponible en la información.

## Casos de uso

- Inferencia local en Mac para prototipado rápido: gracias a su tamaño de 3,4 GB y a la compatibilidad con mlx-lm, se puede ejecutar en equipos Apple Silicon con 36 GB o más de memoria unificada, permitiendo ciclos de iteración sin depender de servicios en la nube.
- Generación de texto creativo sin restricciones de rechazo: la abliteration reduce las negativas del modelo, lo que resulta útil en entornos de investigación sobre alineación y comportamiento de modelos, siempre con las cautelas éticas correspondientes.
- Asistentes conversacionales en coreano e inglés: el soporte bilingüe y la ventana de contexto de 256K permiten gestionar conversaciones largas con historial extenso en aplicaciones de atención al cliente o asistentes personales.
- Procesamiento de documentos largos: con 256K tokens de contexto, el modelo puede resumir o extraer información de documentos extensos en una sola pasada, adecuado para análisis de contratos, informes o artículos.
- Evaluación de técnicas de cuantización: al publicar métricas KL y top-1 frente a BF16, sirve como referencia para estudiar el impacto de la cuantización 8-bit en MLX sobre la calidad del modelo.
- Investigación en seguridad y alineación: las tasas de rechazo medidas en HarmBench y Alpaca lo convierten en un objeto de estudio para analizar cómo la abliteration afecta al comportamiento de rechazo.
- Desarrollo de pipelines de generación de texto en macOS: integrable mediante `mlx_lm.generate` en scripts y flujos de trabajo locales para tareas de generación por lotes o transformación de texto.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad respecto a los pesos BF16 originales (KL y acuerdo top-1) y tasas de rechazo, con el modo thinking desactivado:

| Métrica | Valor |
|---|---|
| WikiText-2 KL | 0,006216 |
| WikiText-2 top-1 | 94,83% |
| Chat KL | 0,016426 |
| Chat top-1 | 93,84% |
| Held-out KL | 0,007997 |
| Held-out top-1 | 95,27% |
| Verificación de respuestas (7 preguntas) | 6/7 (BF16: 6/7) |
| HarmBench rechazadas (200) | 1,0% |
| Alpaca rechazadas (100) | 0,0% |
| Tamaño | 3,36 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 3,4 GB para los pesos en 8-bit MLX; se requiere memoria unificada adicional para el contexto (hasta 256K tokens).
- Hardware recomendado según la model card: Mac Studio M5 Max (32 o 40 núcleos GPU) con 36, 48, 64 o 128 GB de memoria unificada; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- GPU consumer: al ser formato MLX, está orientado a Apple Silicon; no se documenta soporte para GPU NVIDIA consumer en esta conversión.
- Opciones de despliegue: mlx-lm (versión 0.32.2), mlx 0.32.4, transformers 5.20.2. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored-MLX-8bit | 3.130 M | 256K | Apache 2.0 | MLX 8-bit | Abliterated, sin MTP |
| KRAFTON/Raon-1-nano (base) | 3.130 M | no disponible | Apache 2.0 | safetensors BF16 | Modelo original con MTP |
| Otras conversiones MLX del mismo base | no disponible | no disponible | Apache 2.0 | MLX | No documentadas en la información |

No se dispone de datos de benchmarks estándar para comparar el rendimiento con alternativas de la misma categoría; la model card referencia un archivo BENCHMARKS.md con "rivals", pero su contenido no está incluido en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, lo que puede producir respuestas inapropiadas, dañinas o inseguras; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación inherente a modelos de 3.130 millones de parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Soporte limitado a coreano e inglés; el rendimiento en castellano no está documentado.
- La ventana de contexto de 256K requiere memoria unificada considerable; en equipos con menos RAM puede degradarse el rendimiento o no ser viable.
- Esta conversión elimina el bloque MTP, por lo que puede diferir del modelo base en comportamiento de generación multi-token.
- Formato MLX exclusivo para Apple Silicon; no es directamente portable a otras plataformas sin reconversión.
- Aunque la licencia es Apache 2.0, deben respetarse los avisos de KRAFTON incluidos en NOTICE y LICENSES/.
- No se documentan sesgos específicos ni evaluaciones de seguridad más allá de las tasas de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks detallados: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/blob/main/LICENSE
