# altslate/hinglish-translator-0.6b-GGUF

## Resumen

`hinglish-translator-0.6b-GGUF` es la version cuantizada en formato GGUF del modelo `altslate/hinglish-translator-0.6b`, desarrollado por el usuario altslate. Se trata de un traductor bidireccional especializado entre ingles y hinglish (hindi escrito en alfabeto latino, mezclado con ingles), un fenomeno de code-mixing muy extendido en la India. El modelo base es un Qwen3 de aproximadamente 596 millones de parametros, con soporte de modo thinking que la model card recomienda desactivar para la tarea de traduccion.

La relevancia de esta publicacion radica en que ofrece pesos listos para ejecutar en llama.cpp, Ollama y LM Studio, con una perdida de calidad muy controlada respecto al modelo original en bf16: apenas 0,2-0,3 puntos de chrF++ en el conjunto de desarrollo PHINC. Ademas, el autor excluyo deliberadamente la cuantizacion Q4_K_M porque degradaba la calidad mas de un punto, lo que indica un criterio de publicacion estricto.

El modelo esta pensado para escenarios de traduccion de bajo coste computacional, con un tamano de repositorio de 1,8 GB y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, segun la model card) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (639 MB), F16 (1,2 GB); Q4_K_M descartada por perdida de calidad |
| Idiomas soportados | en, hi (ingles y hinglish) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido con `convert_hf_to_gguf.py` de llama.cpp, commit `ef7927c`) |

## Arquitectura y entrenamiento

La model card indica que el modelo esta basado en Qwen3, lo que implica una arquitectura transformer con soporte de modo thinking mediante etiquetas think. El modelo base `altslate/hinglish-translator-0.6b` fue entrenado especificamente para traduccion bidireccional ingles-hinglish, aunque los detalles del dataset de entrenamiento, numero de tokens y si hubo RLHF o DPO no se especifican en la informacion disponible.

La model card del GGUF remite a la model card del modelo principal para datos de entrenamiento, resultados de tests y limitaciones. La conversion a GGUF se realizo con el script `convert_hf_to_gguf.py` de llama.cpp (commit `ef7927c`) y las pruebas se ejecutaron con la imagen `ghcr.io/ggml-org/llama.cpp:server-cuda13` (build 13326). El autor documenta los hashes SHA-256 de ambos ficheros: Q8_0 (`3b2e05c2...`) y F16 (`3aae36d7...`).

## Capacidades

- Traduccion bidireccional ingles a hinglish y hinglish a ingles.
- Manejo de code-mixing y hindi romanizado (texto hindi en alfabeto latino mezclado con ingles).
- Interfaz conversacional compatible con la API de chat completions de llama.cpp.
- Soporte de modo thinking (etiquetas think) heredado de Qwen3, desactivable mediante `enable_thinking: false`.
- Compatible con herramientas del ecosistema llama.cpp: Ollama, LM Studio y llama-server.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Atencion al cliente en el mercado indio: el modelo traduce consultas de usuarios escritas en hinglish (por ejemplo, "mera order abhi tak deliver nahi hua, refund kab milega?") a ingles para que los sistemas backend las procesen, y traduce las respuestas de vuelta a hinglish, mejorando la experiencia de usuarios que se comunican en su lengua mixta habitual.
- Moderacion de contenido y analisis de sentimiento: permite normalizar textos en hinglish a ingles antes de pasarlos por clasificadores entrenados solo en ingles, sin necesidad de reentrenar los modelos downstream.
- Localizacion de interfaces y documentacion: traduccion de cadenas de producto, notificaciones y mensajes de soporte del ingles al hinglish para apps dirigidas al publico indio, con un coste de inferencia minimo gracias al tamano de 0,6B.
- Generacion de datos sinteticos para entrenamiento: el modelo puede generar pares paralelos ingles-hinglish de forma masiva y barata para aumentar datasets de modelos mayores o de clasificadores especificos del dominio.
- Despliegue en dispositivos con recursos limitados: al caber en 639 MB en Q8_0, es viable ejecutarlo en CPU o en GPUs de gama baja para tareas de traduccion en tiempo real en entornos sin infraestructura de servidor dedicada.
- Integracion en pipelines de e-commerce y logistica: traduccion automatica de conversaciones de chat entre clientes y agentes humanos o bots, manteniendo la jerga y el registro del usuario indio.

## Benchmarks y rendimiento

Resultados en el conjunto de desarrollo PHINC (1.000 frases), medidos con llama-server y decodificacion greedy:

| Modelo / fichero | Tamano | PHINC dev chrF++, Hinglish → English | PHINC dev chrF++, English → Hinglish |
|---|---|---|---|
| Modelo original (vLLM, bf16) | no disponible | 51,2 | 43,2 |
| `hinglish-translator-0.6b-Q8_0.gguf` | 639 MB | 51,0 | 42,9 |
| `hinglish-translator-0.6b-F16.gguf` | 1,2 GB | 51,1 | 43,5 |

La cuantizacion Q4_K_M se descarto porque perdia 2,6 puntos en Hinglish → English y 2,5 puntos en English → Hinglish, por encima del limite de 1 punto fijado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-0,8 GB en Q8_0 y 1,3-1,5 GB en F16, incluyendo overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, y en CPU con 2 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-server -hf altslate/hinglish-translator-0.6b-GGUF:Q8_0 --jinja --temp 0 --port 8080`), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible (no se publican mediciones de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en traduccion hinglish | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hinglish-translator-0.6b-GGUF | 596M | no disponible | PHINC dev chrF++ 51,0 / 42,9 (Q8_0) | Apache 2.0 | GGUF en Hugging Face |
| hinglish-translator-0.6b (original) | 596M | no disponible | PHINC dev chrF++ 51,2 / 43,2 (bf16) | Apache 2.0 | safetensors en Hugging Face |
| Modelos genericos multilingues (p. ej. Qwen3-0.6B) | ~600M | no disponible | no disponible para hinglish | Apache 2.0 (Qwen3) | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables especializados en hinglish en la informacion proporcionada.

## Limitaciones y advertencias

- La model card remite a la model card del modelo principal para las limitaciones detalladas; no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de traduccion, conviene validar salidas en produccion.
- El prompt debe mantenerse exactamente como se indica en la model card, sin system prompt, con `--jinja` y `enable_thinking: false` para desactivar el modo thinking de Qwen3.
- La decodificacion greedy (temperatura 0) es la configuracion probada; otros parametros de muestreo no estan validados.
- La cuantizacion Q4_K_M no se incluye por perdida de calidad superior a 1 punto de chrF++, por lo que no se recomienda re-cuantizar por debajo de Q8_0.
- El modelo solo cubre ingles y hinglish; no es un traductor multilingue general.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3 puede tener condiciones adicionales que conviene revisar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/altslate/hinglish-translator-0.6b-GGUF
- Modelo base: https://huggingface.co/altslate/hinglish-translator-0.6b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
