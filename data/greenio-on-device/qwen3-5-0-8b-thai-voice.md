# GreenIO-On-Device/qwen3.5-0.8b-thai-voice

## Resumen

Qwen3.5-0.8B-thai-voice es un ajuste fino (LoRA fusionado) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por GreenIO-On-Device. Está especializado en asistentes de voz en tailandés para domótica (smart home) y despliegue en dispositivo (on-device), con soporte explícito de tool calling y function calling. El modelo está pensado para ejecutarse en hardware Qualcomm, concretamente sobre el SoC QCS6490 mediante el backend QNN (Qualcomm Neural Network).

El modelo conserva la arquitectura transformer densa del Qwen3.5-0.8B original, con aproximadamente 752 millones de parámetros reales según los pesos en safetensors. Su propósito es habilitar interacciones conversacionales por voz en tailandés (con soporte secundario de inglés) integradas en dispositivos de domótica, donde la latencia baja y el consumo reducido son críticos.

Es relevante por su enfoque vertical: en lugar de un modelo generalista, se trata de un modelo pequeño y especializado que combina capacidades de function calling con un tamaño que cabe en hardware de borde. La licencia Apache 2.0 facilita su integración comercial en productos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), ajuste LoRA fusionado |
| Parametros totales | 752.393.024 (~0,75 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones QNN para QCS6490 (segun tags) |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5 con unos 752 millones de parámetros. Sobre esa base se aplicó un ajuste fino mediante LoRA (Low-Rank Adaptation), posteriormente fusionado en los pesos finales, orientado a tareas de asistente de voz en tailandés y a la invocación de herramientas (tool calling / function calling) en el contexto de domótica.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá del pipeline de despliegue en hardware Qualcomm QCS6490 mediante QNN, que sugiere una optimización específica para inferencia en el NPU de dicho SoC. La presencia de pesos GGUF y safetensors indica compatibilidad tanto con stacks de transformers como con motores de inferencia tipo llama.cpp.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Asistente de voz: el modelo está orientado a interacciones habladas en tailandés (la conversión voz-texto y texto-voz se gestionaría externamente).
- Tool calling y function calling: puede emitir llamadas estructuradas a funciones, adecuado para controlar dispositivos.
- Control de domótica (smart home): invocación de acciones sobre dispositivos del hogar.
- Despliegue on-device: optimizado para ejecutarse en el SoC Qualcomm QCS6490 vía QNN.
- Compatible con endpoints (tag endpoints_compatible), lo que facilita su exposición mediante APIs de inferencia.
- No se documentan capacidades de visión, audio nativo, ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente de voz para el hogar: el modelo interpreta comandos hablados en tailandés y emite llamadas a funciones para encender luces, ajustar termostatos o controlar persianas, gracias a su soporte de function calling.
- Control de dispositivos por voz en electrónica de consumo: integrado en altavoces o paneles inteligentes con SoC QCS6490, ejecuta localmente sin depender de la nube, reduciendo latencia y mejorando la privacidad.
- Automatización de rutinas domésticas: el modelo puede encadenar varias llamadas a herramientas en una sola interacción (por ejemplo, "apaga las luces y baja la persiana") usando razonamiento multi-paso sobre funciones.
- Interfaces de voz para electrodomésticos: su tamaño de ~0,75 B permite integrarlo en firmware de dispositivos con recursos limitados, gestionando diálogos multi-turno breves.
- Asistente bilingüe tailandés-inglés en dispositivos: útil para usuarios que alternan idiomas en comandos de domótica.
- Prototipado rápido de asistentes de voz embebidos: la disponibilidad de pesos en safetensors y GGUF facilita experimentar en transformers y llama.cpp antes de portar a QNN.
- Pasarela de intenciones en pipelines de voz: el modelo actúa como capa de comprensión de intención que transforma transcripciones en llamadas estructuradas a un backend de domótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~0,75 B parámetros, en FP16 requiere aproximadamente 1,5 GB de memoria para los pesos; en cuantización de 8 bits en torno a 0,8 GB y en 4 bits alrededor de 0,4-0,5 GB (estimaciones según tamaño, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura; también cabe en iGPU y en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer actuales e incluso en dispositivos de gama baja.
- Despliegue: transformers (safetensors), llama.cpp/GGUF, y QNN sobre Qualcomm QCS6490 para el caso on-device; compatible con endpoints de inferencia.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-thai-voice (este) | ~0,75 B | no disponible | th, en | Apache 2.0 | Asistente de voz tailandés on-device |
| Qwen/Qwen3.5-0.8B (base) | ~0,75 B | no disponible | multilingüe | Apache 2.0 | Modelo generalista base |
| Qwen2.5-0.5B | ~0,5 B | 32 K (tipico en la familia) | multilingüe | Apache 2.0 | Modelo pequeño generalista |

La comparación con alternativas específicas de asistentes de voz en tailandés para hardware Qualcomm no está disponible en la información proporcionada. El principal diferencial frente al modelo base es la especialización en tailandés, domótica y function calling, junto con el pipeline de despliegue en QNN.

## Limitaciones y advertencias

- El modelo está especializado en tailandés e inglés; su rendimiento en otros idiomas no está documentado y probablemente sea limitado.
- Al ser un ajuste fino de un modelo de 0,75 B, su capacidad de razonamiento general y de conocimiento factual es reducida en comparación con modelos de mayor tamaño; riesgo de alucinación en consultas abiertas.
- No se documentan sesgos específicos, pero al derivar de un modelo base multilingüe puede heredar sesgos de este.
- La longitud de contexto no está especificada, lo que dificulta planificar conversaciones largas o documentos extensos.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar las condiciones del modelo base Qwen3.5-0.8B y de los datasets de ajuste.
- El rendimiento real en el SoC QCS6490 vía QNN no está cuantificado públicamente; las cifras de latencia y throughput deben medirse en el dispositivo objetivo.
- El modelo no incluye capacidades nativas de audio: la voz debe gestionarse con componentes externos de ASR y TTS.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: poca validación comunitaria y escasa documentación de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/qwen3.5-0.8b-thai-voice
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
