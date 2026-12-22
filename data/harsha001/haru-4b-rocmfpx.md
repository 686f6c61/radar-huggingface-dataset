# Harsha001/Haru-4B-ROCmFPX

## Resumen

Haru-4B-ROCmFPX es una cuantización en formato GGUF del modelo de diálogo hablado full-duplex Haru-4B, desarrollado originalmente por higurashi-ai y empaquetado por Harsha001 para su uso con el runtime nativo `llama-haru` del fork ROCmFPX de llama.cpp. El modelo resuelve el problema de la conversación de voz simultánea: escucha y habla al mismo tiempo, procesando y generando audio en tramas de 133 ms en lugar de esperar a que termine el turno del usuario.

La arquitectura combina un backbone de lenguaje Qwen3.5-4B con una cabeza MeanFlow que proyecta el estado oculto a un latente de audio de 64 dimensiones, y un códec VibeVoice causal que convierte ese latente en audio a 24 kHz. El repositorio ofrece dos cuantizaciones del modelo de lenguaje (Q8_0 y Q6_0 en formato ROCmFPX) más un archivo separado con los componentes de audio en F16.

Es relevante ahora porque demuestra que es posible ejecutar modelos de voz full-duplex de 4B parámetros en hardware de consumo mediante cuantización agresiva con escalas por tensor, manteniendo una fidelidad numérica muy alta respecto al modelo original en PyTorch (similitud coseno de 0.9966 en estados ocultos para Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-4B) + cabeza MeanFlow + codec VibeVoice causal |
| Parametros totales | 1.064.254.723 (según metadatos del Hub; el modelo base se denomina Haru-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (4.37 GB), Q6_0 ROCmFPX (3.48 GB); audio en F16 (2.30 GB) |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ROCmFPX para el LM; F16 para el audio) |

## Arquitectura y entrenamiento

El modelo es un sistema de diálogo hablado full-duplex construido sobre un backbone de lenguaje Qwen3.5-4B. Cada 133 ms el sistema consume una trama de audio del usuario y produce simultáneamente una trama de audio propio y texto. La cabeza MeanFlow transforma el estado oculto del LM en un latente de audio de 64 dimensiones, y el codec VibeVoice causal (también en modo streaming) convierte ese latente en audio a 24 kHz. Los dos proyectores de audio (entrada y salida) forman parte del archivo `Haru-4B-audio-F16.gguf`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que Haru-4B es un modelo base preentrenado liberado para investigación, no un asistente ajustado por instrucciones. La cuantización ROCmFPX emplea escalas por tensor en lugar de escalas por bloque, lo que según las mediciones del autor reduce la divergencia KL respecto a BF16 (0.0019 para Q8_0 frente a 0.0031 del Q8_0 estándar en wiki text).

## Capacidades

- Diálogo de voz full-duplex: escucha y habla simultáneamente en tramas de 133 ms.
- Generación de audio a 24 kHz con salida estéreo opcional (usuario en canal izquierdo, Haru en derecho).
- Salida de texto sincronizada con el audio generado.
- Clonación de voz a partir de una referencia de 3 segundos a 3 minutos.
- Soporte multilingüe en nueve idiomas: inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano.
- Personalización mediante tarjeta de personaje (system prompt) con el formato de la documentación de Haru.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Atención al cliente con voz natural: el modelo puede mantener conversaciones de voz con solapamiento de turnos, lo que reduce la latencia percibida frente a sistemas turn-based. Adecuado para demos de agentes conversacionales donde la naturalidad del diálogo importa.
- Generación de audiolibros y narración con voz personalizada: a partir de una referencia de voz de 3 segundos a 3 minutos, el modelo puede narrar texto en cualquiera de los nueve idiomas soportados.
- Investigación en diálogo full-duplex: el runtime offline (fichero de entrada, fichero de salida) permite reproducir experimentos de forma determinista con semilla fija y comparar resultados entre cuantizaciones.
- Prototipado de personajes conversacionales: la tarjeta de personaje permite definir la personalidad del asistente sin reentrenar, útil para juegos o experiencias interactivas.
- Evaluación de cuantizaciones en hardware modesto: los archivos Q8_0 y Q6_0 ROCmFPX permiten medir el impacto de la cuantización en calidad de audio y texto sobre CPUs ARM o GPUs de consumo.
- Sistemas de accesibilidad: conversión de voz a voz con baja latencia para usuarios con discapacidades del habla, siempre que se use una voz con derechos de uso.
- Traducción oral entre los nueve idiomas soportados en modo offline, procesando ficheros WAV de 24 kHz mono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas de fidelidad numérica del runtime respecto a PyTorch en float32:

| Componente | Similitud coseno vs PyTorch |
|---|---|
| Codec encode (clip completo y streaming), decode streaming | 1.000000 |
| Proyectores de audio (embeddings de entrada) | 1.000000 |
| Estados ocultos del LM | 0.999998 |
| Logits de texto | 0.999999 (mismo token top en 24/24 tramas) |
| Latentes de la cabeza MeanFlow | 1.000000 |

Calidad de las cuantizaciones (divergencia KL respecto a BF16 en wiki text, 40 x 512 tokens, y similitud de estados ocultos en tramas de diálogo reales):

| Modelo de lenguaje | Tamaño | Wiki KLD | Similitud coseno en diálogo |
|---|---|---|---|
| Q8_0_ROCMFPX (este repo) | 4.37 GB | 0.0019 | 0.9966 |
| Q8_0 estándar (no subido) | 4.48 GB | 0.0031 | 0.9954 |
| Q6_0_ROCMFPX (este repo) | 3.48 GB | 0.0113 | 0.9915 |
| Q6_K estándar (no subido) | 3.46 GB | 0.0153 | 0.9913 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 6.7 GB para Q8_0 + audio F16 (4.37 + 2.30 GB); aproximadamente 5.8 GB para Q6_0 + audio F16.
- GPU recomendadas: no se especifican modelos concretos. La model card indica que los backends GPU no han sido probados todavía con este runtime; la verificación se realizó en CPU ARM.
- En GPU de consumo: los tamaños de fichero sugieren que cabría en GPUs con 8 GB o más de VRAM, pero no hay validación publicada.
- Despliegue: runtime nativo `llama-haru` del fork ROCmFPX de llama.cpp (compilación con CMake). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en CPU es más lento que tiempo real; el uso en tiempo real requiere compilación con backend GPU, no probado aún. No hay cifras de throughput publicadas.
- Nota de compatibilidad: para el fichero ROCmFPX Q8_0 en CPU se requiere el fork en el commit `4310e2480` o posterior; versiones anteriores redondeaban las activaciones a 8 bits antes de cada multiplicación de matrices y bajaban la similitud en diálogo a 0.966.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base higurashi-ai/Haru-4B es el único punto de referencia directo: esta versión cuantizada reduce el tamaño del LM de ~8 GB (BF16 estimado) a 3.48-4.37 GB con pérdida de fidelidad medida y documentada.

## Limitaciones y advertencias

- Haru-4B es un modelo base preentrenado para investigación: mantiene conversaciones naturales pero no es una fuente fiable de hechos y no sigue instrucciones como un asistente.
- Riesgo de alucinación en contenido factual, dado que no ha sido ajustado con RLHF ni DPO.
- El runtime es offline (fichero de entrada, fichero de salida); no incluye modo de micrófono en vivo en esta versión.
- Los backends GPU no han sido probados con este runtime; solo hay verificación en CPU ARM, donde la inferencia es más lenta que tiempo real.
- La clonación de voz puede imitar la voz de una referencia: solo deben usarse voces sobre las que se tengan derechos.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base no está ajustado para tareas de asistente, por lo que su uso en producción requeriría validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Haru-4B-ROCmFPX
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Repositorio Haru (código oficial): https://github.com/higurashi-ai/Haru
- Modelo relacionado mencionado en la card (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
