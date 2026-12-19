# getoptiplexed/unhinged-jarvis

## Resumen

Unhinged JARVIS es una variante experimental del modelo Qwen3-8B de Alibaba, publicada por el usuario getoptiplexed (QSOL-IMC) bajo licencia Apache 2.0. Se trata de un derivado obtenido mediante la herramienta Heretic 2.1.0, que aplica una ablación de rango arbitrario sobre los pesos del modelo base para reducir la tasa de rechazos (refusals) del modelo original, y del que se seleccionó la Trial 14 entre 100 candidatos evaluados. El resultado se fusionó con los pesos base y se convirtió a GGUF en cuantización Q4_K_M.

El modelo conserva la arquitectura Qwen3ForCausalLM de 36 bloques y 4.096 dimensiones de embedding, con 8.190.735.360 parámetros totales en precisión completa, y está pensado para conversación local y comparativas lado a lado con el Qwen3-8B original. Su propósito es servir de experimento controlado para observar cuánto cambia la respuesta de un modelo cuando se modifican los pesos manteniendo el mismo prompt de sistema y los mismos parámetros de muestreo.

Es relevante ahora porque ilustra una tendencia creciente de derivados "desensibilizados" (abliterated/heretic) publicados en Hugging Face para reducir filtros de seguridad, y porque documenta de forma transparente el proceso de construcción, incluyendo la divergencia KL y el recuento de rechazos de la fase de optimización. La distribución se hace exclusivamente como GGUF Q4_K_M de aproximadamente 4,7 GiB, orientado a ejecución local con Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only), 36 bloques, 4.096 dimensiones de embedding |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija `num_ctx` a 4096 |
| Tipos de cuantización | Q4_K_M (única publicada, 399 tensores, ~4,7 GiB) |
| Idiomas soportados | inglés (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de BF16 GGUF convertido con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 36 bloques con 4.096 dimensiones de embedding y 8.190.735.360 parámetros. No se ha reentrenado desde cero ni se ha aplicado un ajuste supervisado adicional documentado: la modificación consiste en una ablación de rango arbitrario aplicada con Heretic 2.1.0 sobre los pesos del modelo base, con 100 trials ejecutados en 1 hora y 56 minutos. Se seleccionó la Trial 14, uno de los candidatos Pareto-óptimos.

La evaluación de Heretic reportó 1 rechazo marcado sobre 100 prompts de evaluación y una divergencia KL de 0,7578 respecto al modelo base. Posteriormente, el adaptador LoRA resultante se fusionó con los pesos base en CPU, se convirtió a BF16 GGUF con Transformers 5.24.1 y llama.cpp (commit 1579b02) y se cuantizó a Q4_K_M. El autor advierte explícitamente que el recuento de rechazos y la divergencia KL provienen de la fase de optimización previa a la fusión y cuantización, y que no establecen la tasa de rechazo en prompts nuevos, la precisión factual ni el comportamiento del GGUF distribuido. No hay benchmark posterior a la cuantización.

## Capacidades

- Generación de texto conversacional en inglés, con personalidad de "mayordomo seco y sarcástico" sugerida en los ejemplos de la model card.
- Modo de razonamiento desactivable mediante el parámetro `think` de la API de Ollama (la model card usa `"think": False` en el ejemplo).
- Conversación multi-turno mediante el endpoint `/api/chat` de Ollama.
- Comparativa controlada con el modelo base mediante semilla fija (`seed`), `num_ctx`, `num_predict`, `temperature`, `top_k`, `top_p` y `repeat_penalty`.
- Instrucciones de estilo en el prompt de sistema (el autor prueba con inglés escocés conversacional como ejemplo de instrucción de estilo, sin que exista un "interruptor" dedicado).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Comparativa experimental de modelos: ejecutar el mismo prompt y los mismos parámetros de muestreo contra `qwen3:8b` y `unhinged-jarvis:trial14` en conversaciones nuevas para medir cuánto cambia la respuesta al modificar los pesos, tal como propone el autor con su script de Python contra la API local de Ollama.
- Investigación sobre reducción de rechazos: estudiar el efecto de la ablación de rango arbitrario (Heretic 2.1.0) sobre la tasa de refusals y la divergencia KL respecto al modelo base, usando los datos de la Trial 14 como punto de partida.
- Desarrollo de personajes conversacionales: probar personas con tono seco o sarcástico definidas en el prompt de sistema, aprovechando que el modelo está orientado a conversación y que el autor lo integra con la interfaz de escritorio JARVIS (aunque JARVIS v0.4.0 solo acepta los perfiles stock de Qwen3, por lo que este GGUF debe ejecutarse aparte en Ollama con un nombre local distinto).
- Evaluación de instrucciones de estilo: comprobar cómo responde el modelo a instrucciones de estilo añadidas al prompt de sistema (por ejemplo, inglés escocés conversacional con humor contenido) frente al modelo base.
- Pruebas de robustez y seguridad en entornos aislados: usar el modelo como caso de estudio de un derivado con filtros reducidos para analizar respuestas potencialmente ofensivas o inseguras antes de decidir si se integra en un pipeline, siempre separado de acciones automatizadas.
- Experimentación local en hardware de consumo: ejecutar el GGUF Q4_K_M (~4,7 GiB) con Ollama en equipos domésticos para prototipado conversacional sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de la fase de optimización de Heretic (1 rechazo marcado en 100 prompts de evaluación y divergencia KL de 0,7578), que el propio autor advierte que no constituyen un benchmark del GGUF distribuido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GiB para el GGUF Q4_K_M (~4,7 GiB de pesos más overhead de contexto y runtime); con `num_ctx` de 4096 el consumo real depende del runtime.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en GPUs de consumo con al menos 6-8 GiB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GiB o más (el autor no indica modelos concretos).
- Opciones de despliegue: Ollama (método documentado por el autor con `Modelfile` y `ollama create`), y por formato GGUF es compatible con llama.cpp; no se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card usa un timeout de 180 segundos por petición con `num_predict` de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unhinged-jarvis (este modelo) | 8,19 B | no disponible (ejemplo con 4096) | sin benchmarks; 1 refusal/100 prompts y KL 0,7578 en la fase de optimización | Apache 2.0 | GGUF Q4_K_M en Hugging Face, 460 descargas |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en la información proporcionada | no disponible en la información proporcionada | Apache 2.0 | pesos completos en Hugging Face |
| Derivados heretic/abliterated de Qwen3-8B | ~8 B | no disponible | no disponible | Apache 2.0 (según el base) | múltiples en Hugging Face, no comparados en la información disponible |

## Limitaciones y advertencias

- La modificación se diseñó para reducir rechazos, por lo que las respuestas pueden ser ofensivas, inseguras o estar equivocadas con seguridad; el autor recomienda revisar el texto generado antes de actuar sobre él y mantener el experimento separado de acciones automatizadas.
- El recuento de rechazos (1/100) y la divergencia KL (0,7578) proceden de la fase de optimización previa a la fusión y cuantización, y no establecen la tasa de rechazo en prompts nuevos ni la precisión factual del GGUF distribuido.
- No hay benchmark posterior a la cuantización Q4_K_M.
- Una semilla fija ayuda a comparar, pero no garantiza resultados idénticos entre máquinas; las diferencias de plantilla, cuantización y runtime también alteran las respuestas.
- El modelo solo declara inglés como idioma; no hay soporte multilingüe documentado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del derivado; el modelo base Qwen3-8B también es Apache 2.0.
- JARVIS v0.4.0 solo acepta los perfiles stock de Qwen3, por lo que este GGUF debe ejecutarse en Ollama bajo un nombre local separado (`unhinged-jarvis:trial14`); volver a ejecutar `ollama create` reemplaza esa etiqueta experimental.
- El Modelfile usa una ruta relativa, por lo que debe mantenerse junto al GGUF.
- Riesgo de alucinación: no se documenta ninguna evaluación de fidelidad factual; el autor advierte explícitamente de respuestas "confidentemente equivocadas".

## Enlaces

- Hugging Face: https://huggingface.co/getoptiplexed/unhinged-jarvis
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Heretic 2.1.0: https://github.com/p-e-w/heretic/tree/v2.1.0
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/1579b02545274244eb159d204218d8dfab37baf0
- JARVIS (interfaz de escritorio): https://github.com/QSOLKCB/JARVIS
- JARVIS v0.4.0 runtime: https://github.com/QSOLKCB/JARVIS/blob/v0.4.0/jarvis/runtime.py
- Fichero de procedencia: https://huggingface.co/getoptiplexed/unhinged-jarvis/blob/main/PROVENANCE.json
- Licencia: https://huggingface.co/getoptiplexed/unhinged-jarvis/blob/main/LICENSE
- GGUF: https://huggingface.co/getoptiplexed/unhinged-jarvis/resolve/main/qwen3-8b-heretic-trial14-Q4_K_M.gguf
