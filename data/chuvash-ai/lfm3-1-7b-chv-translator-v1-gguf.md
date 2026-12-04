# chuvash-ai/LFM3-1.7B-chv-translator-v1-GGUF

## Resumen

LFM3-1.7B-chv-translator-v1 es un modelo de traducción bidireccional ruso-chuvasio (ru↔cv) desarrollado por chuvash-ai, un proyecto comunitario centrado en dar soporte de IA a lenguas minoritarias de Rusia. El modelo parte del LFM3-1.7B-Base de Liquid AI y se ha afinado específicamente para la tarea de traducción, una tarea para la que los modelos generalistas apenas ofrecen cobertura, dado el bajísimo volumen de datos disponibles en chuvasio. Con 1.728.801.600 parámetros totales, se posiciona como un modelo compacto que puede ejecutarse en hardware modesto.

Esta ficha cubre la versión GGUF, publicada para su uso con llama.cpp y LM Studio, que incluye cuantizaciones desde BF16 hasta Q4_K_M. La relevancia del modelo está en su nicho: no compite en benchmarks generalistas, sino que resuelve un problema concreto de traducción entre una lengua mayoritaria (ruso) y una minoritaria (chuvasio) con un formato de instrucción fijo y reproducible.

El modelo usa el chat template de LFM3 con las etiquetas think desactivadas por defecto, de modo que la respuesta de traducción llega directamente en el campo `content` sin trazas de razonamiento visibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI; arquitectura `lfm3`) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor recomendado en el ejemplo de llama.cpp; no se documenta el máximo nativo) |
| Tipos de cuantizacion | BF16 (~3,2 GB), Q8_0 (~1,9 GB), Q6_K (~1,4 GB), Q4_K_M (~1,1 GB) |
| Idiomas soportados | Ruso (ru), chuvasio (cv) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-1.7B-Base) |
| Formato de pesos | GGUF (repo derivado); safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo es un transformer de 1,7 mil millones de parámetros derivado de LFM3-1.7B-Base, la familia de modelos pequeños de Liquid AI. La arquitectura `lfm3` es la que da nombre al soporte específico en llama.cpp y requiere LM Studio Engine 2.65.1 o superior. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La innovación práctica del modelo está en el formato de instrucción: la dirección de traducción se controla mediante una cadena exacta en ruso («Переведи на чувашский язык.» o «Переведи на русский язык.»), que puede ir en el mensaje de usuario o en el system prompt. El chat template de LFM3 está embebido en los metadatos del GGUF con `enable_thinking=false` por defecto, y el bloque de razonamiento se cierra dentro del propio prompt, de modo que no aparecen etiquetas think en la respuesta. La decodificación recomendada es greedy (temperatura 0) o temperatura ≤0,3 con `repeat_penalty` 1,08.

## Capacidades

- Traducción bidireccional ruso↔chuvasio, con la dirección fijada por una instrucción en ruso.
- Traducción por mensaje individual o por system prompt que aplica a toda la conversación.
- Chat conversacional: el modelo responde en el formato de chat de LFM3.
- Compatible con endpoints OpenAI (`/v1/chat/completions`) vía llama.cpp.
- Ejecución local en CPU y GPU mediante llama.cpp y LM Studio.
- Sin modo thinking activo por defecto (las etiquetas think quedan cerradas en el prompt).
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Traducción de documentación administrativa: el modelo puede traducir textos rusos a chuvasio para servicios públicos o materiales educativos en la región de Chuvasia, con instrucción fija y salida determinista a temperatura 0.
- Localización de interfaces y aplicaciones: integración en pipelines de localización que necesiten convertir cadenas ru→cv, ejecutando el GGUF Q4_K_M en un servidor modesto.
- Preservación lingüística y corpus digitales: traducción asistida de textos históricos o etnográficos del ruso al chuvasio para proyectos de digitalización.
- Atención al ciudadano: despliegue local con llama-server para responder consultas bilingües ru/cv en entornos con recursos limitados y sin conexión a la nube.
- Herramienta de escritorio para traductores: LM Studio con system prompt fijo permite traducir cada mensaje de forma consistente sin configuración adicional.
- Investigación en lenguas de bajos recursos: servir como baseline reproducible para experimentos de traducción ru↔cv y comparación con modelos multilingües grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,2 GB en BF16, ~1,9 GB en Q8_0, ~1,4 GB en Q6_K y ~1,1 GB en Q4_K_M (tamaños de fichero; la VRAM real es algo superior por el contexto y el overhead).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM para Q4_K_M; RTX 3060/4060 en adelante para cuantizaciones mayores; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas con 4-8 GB de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -c 4096`), LM Studio (Engine 2.65.1+), y cualquier runtime compatible con GGUF y la arquitectura `lfm3`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-chv-translator-v1 | 1,73 B | 4096 (recomendado) | ru, cv | LFM Open License v1.0 | GGUF en HF |
| LFM3-1.7B-Base (Liquid AI) | 1,7 B | no disponible | multilingüe general | LFM Open License v1.0 | safetensors/GGUF en HF |
| Modelos de traducción multilingües grandes (p. ej. NLLB) | variable (600 M–54 B) | variable | 200 idiomas, cv no cubierto de forma fiable | variable | variable |

La comparación directa con traductores especializados ru↔cv es limitada porque no existen alternativas públicas equivalentes documentadas en la información disponible; el modelo base LFM3-1.7B-Base no está afinado para esta tarea.

## Limitaciones y advertencias

- Nicho muy estrecho: solo traduce ru↔cv; fuera de esa tarea su comportamiento no está garantizado.
- La instrucción de dirección debe escribirse exactamente en ruso; sin instrucción, el modelo repite la entrada.
- Riesgo de alucinación en textos largos o con terminología especializada, dado el bajo volumen de datos en chuvasio.
- Contexto limitado (4096 tokens recomendados), poco adecuado para documentos extensos sin troceado.
- Licencia LFM Open License v1.0: conviene revisar sus términos antes de uso comercial, ya que no es una licencia permisiva estándar.
- Requiere LM Studio Engine 2.65.1+ o una versión de llama.cpp con soporte de la arquitectura `lfm3`.
- No se documentan evaluaciones de sesgo ni métricas de calidad de traducción en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/chuvash-ai/LFM3-1.7B-chv-translator-v1-GGUF
- Repositorio base con safetensors y métricas: https://huggingface.co/chuvash-ai/LFM3-1.7B-chv-translator-v1
- Modelo base de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia LFM Open License v1.0: https://liquid.ai/lfm-open-license
