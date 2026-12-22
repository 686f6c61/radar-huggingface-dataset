# jungwook2358/HexaShell-Qwen3.5-4B-GPT-1K-Canonical-V3-2-Base

## Resumen

HexaShell-Qwen3.5-4B-GPT-1K-Canonical-V3-2-Base es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por el usuario de Hugging Face jungwook2358. Está orientado a robótica y procesamiento de observaciones en el formato propietario HexaShell, con entrada image-text-to-text y salida conversacional. El modelo parte de la familia Qwen 3.5 de 4B de parámetros y se especializa en generar respuestas canónicas a partir de un dataset propio de 9.302 ejemplos.

La relevancia de este modelo es acotada: se trata de un checkpoint experimental con 0 descargas y 0 likes en el momento de la consulta, publicado en diciembre de 2026. Su interés técnico reside en el procedimiento de ajuste (fine-tuning solo del language model, con el vision encoder y el merger congelados) y en su enfoque específico para tareas robóticas con formato de observación estructurado. No es un modelo de propósito general, sino una variante de dominio muy concreto.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y un total de 4.539.265.536 parámetros según los metadatos del Hub. El tamaño del repositorio es de 9,1 GB, coherente con pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen/Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se recomienda usar pesos BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, un transformer multimodal con codificador de visión y módulo merger que proyecta las representaciones visuales al espacio del language model. Durante el ajuste fino, únicamente se entrenó el language model; el vision encoder y el merger permanecieron congelados, lo que reduce el coste computacional del entrenamiento y preserva las capacidades visuales originales del modelo base.

El entrenamiento se realizó sobre el split de entrenamiento del dataset jungwook2358/hexashell-gpt-1k-canonical-v3-2-sft, con 9.302 ejemplos. Se ejecutaron 291 actualizaciones de optimizador con un batch global de 32 y una tasa de aprendizaje máxima de 1e-5. La función de pérdida es cross-entropy aplicada sobre la respuesta actual y su token de fin. La versión V3.2 utiliza respuestas GPT canónicas como objetivo. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en el formato de observación HexaShell.
- Procesamiento de entradas multimodales image-text-to-text (visión y texto combinados).
- Generación de acciones robóticas a partir de observaciones, según el formato HexaShell.
- Ajuste específico para respuestas canónicas, orientado a consistencia en la salida.
- Capacidad de razonamiento multimodal heredada del modelo base Qwen3.5-4B.
- No se documenta soporte explícito de tool calling, function calling ni modo de agentes multi-paso.
- No se documentan capacidades multilingües específicas.
- El autor indica que debe desactivarse el modo de pensamiento (etiquetas think) durante la inferencia.

## Casos de uso

- Control robótico en simulación: el modelo genera acciones a partir de observaciones visuales y textuales en formato HexaShell; el autor recomienda validar las acciones generadas en simulación antes de usarlas en hardware real.
- Investigación en ajuste fino multimodal: sirve como referencia de un pipeline SFT con vision encoder y merger congelados y un dataset de 9.302 ejemplos, reproducible con los hiperparámetros publicados.
- Experimentación con formatos de observación estructurados: útil para estudiar cómo el formato de entrada (HexaShell) condiciona la generación de acciones en modelos multimodales pequeños.
- Prototipado de agentes robóticos de bajo coste: con 4B de parámetros en BF16, el modelo es viable en GPUs de gama alta para entornos de desarrollo.
- Evaluación de respuestas canónicas: el entrenamiento con cross-entropy sobre respuesta y token de fin permite estudiar la consistencia de salidas en tareas de dominio acotado.
- Base para nuevos ajustes: al estar bajo Apache 2.0 y publicarse los pesos completos, puede reutilizarse como punto de partida para SFT adicional en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4.539 millones de parámetros × 2 bytes), más overhead de activaciones y del codificador visual; se estima un rango de 12-16 GB en función de la longitud de contexto y el tamaño de las imágenes.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización, aunque el autor recomienda usar los pesos BF16.
- Opciones de despliegue: transformers (librería indicada en la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-GPT-1K-Canonical-V3-2-Base | 4.539 M | No disponible | Apache 2.0 | Hugging Face (0 descargas) | SFT de dominio robótico sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B (modelo base) | ~4B | No disponible | No disponible en la informacion | Hugging Face | Modelo base multimodal de propósito general |
| Alternativas de 4B multimodales | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- El autor advierte explícitamente de que las acciones generadas deben validarse en simulación antes de usarse en hardware real; existe riesgo de acciones incorrectas o inseguras.
- Entrenado con solo 291 actualizaciones de optimizador y 9.302 ejemplos; el ajuste es ligero y puede no generalizar fuera del dominio HexaShell.
- Debe desactivarse el modo de pensamiento (etiquetas think) durante la inferencia, según la model card.
- No se documentan idiomas soportados ni evaluación multilingüe.
- No se documenta la longitud de contexto efectiva tras el ajuste.
- No hay benchmarks publicados que permitan evaluar la calidad frente al modelo base.
- Riesgo de alucinación en la generación de acciones no cuantificado; no se han publicado evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que deben verificarse antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-GPT-1K-Canonical-V3-2-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-gpt-1k-canonical-v3-2-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
