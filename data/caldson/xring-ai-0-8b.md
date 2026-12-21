# Caldson/xring-ai-0.8b

## Resumen

xring-ai-0.8b es un modelo de lenguaje de 0,8B parámetros desarrollado por Caldson (XRing XAI), obtenido mediante un ajuste LoRA sobre el modelo base Qwen/Qwen3.5-0.8B. Su objetivo es servir como asistente de instrucciones en chino para uso local, integrado en el escritorio XAI Desktop del autor y distribuido también vía Ollama. No es un entrenamiento desde cero: el autor indica explícitamente que se trata de un ajuste LoRA de pequeña escala, sin RLHF, cuyas capacidades están acotadas por el modelo base y por el volumen de entrenamiento.

El ajuste se realizó con 393 muestras efectivas del conjunto `shibing624/alpaca-zh` (48.818 instrucciones en chino), LoRA con rango 8 y alpha 16, 40 pasos, AdamW con scheduler coseno, en CPU en fp32, con una pérdida que descendió de 2,6204 a 2,0715 en unos 987 segundos. Los pesos se fusionaron y se exportaron en safetensors (fp32, ~3,41 GB) y en GGUF Q8_0 (~801 MB) para llama.cpp y Ollama.

Su relevancia es limitada pero concreta: demuestra un flujo completo de ajuste local, fusión de pesos y empaquetado para Ollama con un modelo de menos de mil millones de parámetros, y ofrece un asistente en chino ejecutable en hardware modesto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia declarada es Apache-2.0, aunque la model card advierte de que los datos de entrenamiento son CC-BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, base `Qwen/Qwen3.5-0.8B`) |
| Parametros totales | 858.097.728 (~0,86B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0; pesos completos en fp32 |
| Idiomas soportados | chino (zh) |
| Licencia | apache-2.0 (datos de entrenamiento CC-BY-NC 4.0 segun la model card) |
| Formato de pesos | safetensors (fp32), GGUF (Q8_0) |
| Parametros entrenables (LoRA) | 5.111.808 |
| Tamano del repo | 4,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 858 millones de parámetros. Sobre él se aplicó un adaptador LoRA de rango 8 y alpha 16, con 5.111.808 parámetros entrenables, durante 40 pasos con AdamW y scheduler coseno, en CPU y precisión fp32. El conjunto de datos es `shibing624/alpaca-zh` (`alpaca_gpt4_data_zh.json`, 48.818 instrucciones en chino), del que se usaron 393 muestras con `max_length` 256, lo que equivale a unos 160 pasos de muestra según el propio autor.

Tras el ajuste, los pesos LoRA se fusionaron con los del modelo base y se exportaron a safetensors en fp32 y a GGUF Q8_0. No se empleó RLHF ni DPO. La model card incluye un `chat_template.jinja` y menciona que Qwen3.5 emite por defecto etiquetas think; el autor recomienda desactivarlas con `--think=false` en Ollama o `"think": false` en la API si no se desean. El modelo base incluye una torre de visión, pero este ajuste se usa únicamente como asistente de texto.

## Capacidades

- Generación de texto en chino con formato conversacional (system/user/assistant).
- Asistencia de instrucciones generales en chino, limitada por el tamaño del modelo base y por las 393 muestras de ajuste.
- Plantilla de chat propia (`chat_template.jinja`) compatible con `apply_chat_template`.
- Control de modo de razonamiento: el modelo base Qwen3.5 emite etiquetas think por defecto; pueden desactivarse en Ollama (`--think=false`) o en la API (`"think": false`).
- Ejecución local en Ollama y llama.cpp mediante el GGUF Q8_0.
- No soporta visión ni audio: la model card indica explícitamente que es solo texto.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Multilingüe: solo chino declarado.

## Casos de uso

- Asistente de escritorio local en chino: integrado en XAI Desktop, el modelo responde consultas conversacionales sin salida a la nube, con el GGUF Q8_0 de ~801 MB ejecutable en CPU.
- Prototipado de ajustes LoRA: sirve como ejemplo reproducible de un pipeline completo (LoRA en CPU, fusión de pesos, exportación a GGUF y `Modelfile` de Ollama) para quien quiera replicar el flujo con un modelo de menos de 1B.
- Chat de bajo consumo en hardware modesto: al caber en menos de 1 GB en Q8_0, es adecuado para entornos sin GPU o con VRAM muy limitada.
- Pruebas de plantillas de chat y modo de razonamiento: permite validar el comportamiento de las etiquetas think de Qwen3.5 y su desactivación en despliegues locales.
- Generación de texto auxiliar en chino: resúmenes breves o respuestas cortas en aplicaciones donde la latencia y el consumo importan más que la calidad.
- Evaluación comparativa de cuantizaciones: el par safetensors fp32 y GGUF Q8_0 permite medir la degradación de calidad por cuantización en un modelo pequeño.
- Base para ajustes posteriores en chino: punto de partida para quien necesite un asistente en chino de tamaño reducido y quiera continuar el ajuste con más datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, los pesos Q8_0 ocupan ~801 MB y los fp32 ~3,41 GB; el autor no publica cifras de VRAM ni de memoria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el GGUF Q8_0 (~801 MB) es compatible en principio con cualquier GPU de consumo con al menos ~1-2 GB libres, aunque no hay mediciones publicadas.
- Despliegue: Ollama (`ollama run minecraftcaldson/xring-ai:0.8b --think=false` o `ollama create` con el `Modelfile`), llama.cpp (`llama-cli -m xring-ai-0.8b-q8_0.gguf`), y Transformers con `AutoModelForImageTextToText` y `trust_remote_code=True`.
- Latencia y throughput: no disponible. El único dato temporal es el entrenamiento (40 pasos en ~987 segundos en CPU fp32), que no es una medida de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xring-ai-0.8b | ~0,86B | no disponible | apache-2.0 (datos CC-BY-NC 4.0) | Hugging Face, Ollama |
| Qwen/Qwen3.5-0.8B (base) | ~0,86B | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de ~1B en chino | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría en la información proporcionada; la única comparación fiable es con su propio modelo base, del que hereda arquitectura y tamaño.

## Limitaciones y advertencias

- Ajuste experimental de pequeña escala: 393 muestras efectivas y 40 pasos; el autor lo califica como demostración, no apto para producción sin evaluación previa.
- Riesgo de alucinación elevado por el tamaño del modelo base (0,86B) y por el escaso volumen de ajuste.
- Solo texto: no admite imágenes pese a que el modelo base incluya torre de visión.
- Solo chino declarado; el rendimiento en otros idiomas no está documentado.
- Conflicto de licencias: el repositorio declara Apache-2.0, pero la model card advierte de que los datos de entrenamiento (`shibing624/alpaca-zh`) son CC-BY-NC 4.0, lo que puede restringir el uso comercial; además aplica la licencia del modelo base.
- El modelo base emite etiquetas think por defecto; si no se desactivan, las respuestas pueden incluir razonamiento intermedio no deseado.
- La model card indica que el servicio en la nube del autor no ejecuta este modelo (usa Mistral 7B + LoRA en Cloudflare Workers AI), por lo que el comportamiento local y el de la API pueden diferir.
- Sin métricas de benchmarks ni de inferencia publicadas; no hay evidencia cuantitativa de calidad.
- Repositorio sin descargas ni likes en el momento de la consulta; soporte y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Caldson/xring-ai-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/shibing624/alpaca-zh
- API en la nube del autor: https://xai.caldson.us.ci/v1/
- Ollama: `minecraftcaldson/xring-ai:0.8b`
