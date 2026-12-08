# audio-cpp/Audio-Decision

## Resumen

Audio Decision es un repositorio de paquetes GGUF publicado por audio-cpp que agrupa modelos de decisión sobre audio compatibles con el motor de inferencia audio.cpp. El repositorio no contiene un modelo unico, sino dos paquetes independientes: Qwen-Audio-Jev Tiny (derivado de FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) y d1-Omni-2B (derivado de LiquidAI/d1-Omni-2B). El modelo base declarado en la raiz es Qwen-Audio-3.1-Jev-Tiny, con unos 1.728.801.600 parametros segun los datos de safetensors.

El interes practico del repositorio esta en que ofrece los pesos ya empaquetados en GGUF en precisiones BF16, F16 y Q8_0, listos para ejecutarse con audio.cpp sin necesidad de conversion previa. Esto reduce la friccion para desplegar modelos de clasificacion y decision sobre audio en entornos locales o de borde, donde no se dispone de infraestructura de GPU de datacenter.

Conviene subrayar que se trata de un repositorio de empaquetado y no de un modelo entrenado por audio-cpp: la autoria intelectual y las licencias corresponden a los modelos upstream. El tamano del repo (24,7 GB) refleja la suma de todas las precisiones y de ambos paquetes, no el peso de un unico fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio derivado de Qwen-Audio-3.1-Jev-Tiny; el paquete incluye tambien d1-Omni-2B) |
| Parametros totales | 1.728.801.600 (dato de safetensors del modelo base declarado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | model-specific: Qwen-Audio-Jev Tiny bajo CC BY-NC-SA 4.0; d1-Omni-2B bajo licencia Liquid AI |
| Formato de pesos | GGUF (empaquetado para audio.cpp; cada paquete d1-Omni es un GGUF autocontenido sin mmproj separado) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el volumen de datos de entrenamiento ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. El repositorio es un artefacto de distribucion: toma checkpoints upstream (FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny y LiquidAI/d1-Omni-2B) y los reempaqueta en GGUF para el runtime audio.cpp. La unica innovacion tecnica documentada es el empaquetado autocontenido de d1-Omni, que evita el fichero mmproj separado habitual en los despliegues multimodales GGUF.

Para conocer detalles de arquitectura y entrenamiento hay que consultar las model cards de los modelos upstream, enlazadas en la seccion de enlaces.

## Capacidades

- Clasificacion y decision sobre audio: el pipeline declarado en Hugging Face es audio-classification.
- Procesamiento de entrada de audio mediante el runtime audio.cpp.
- Dos familias de modelo en un mismo repositorio: Qwen-Audio-Jev Tiny y d1-Omni-2B, lo que permite elegir segun el caso de uso.
- Tres precisiones por modelo (BF16, F16, Q8_0) para ajustar calidad frente a huella de memoria.
- Generacion de texto, tool calling, agentes o vision: no disponible en la informacion proporcionada para estos paquetes concretos.
- Cobertura multilingue: no disponible.

## Casos de uso

- Clasificacion de eventos sonoros en local: desplegar el GGUF Q8_0 con audio.cpp en una maquina sin GPU dedicada para etiquetar fragmentos de audio en tiempo casi real.
- Moderacion de contenido audiovisual: integrar el modelo en un pipeline que marque clips con categorias predefinidas antes de la revision humana, usando la precision F16 cuando se requiera mayor fidelidad.
- Prototipado rapido de aplicaciones de audio: al estar ya en GGUF, se puede evaluar el modelo sin escribir scripts de conversion desde safetensors.
- Investigacion comparativa de modelos de audio: el repositorio permite contrastar Qwen-Audio-Jev Tiny y d1-Omni-2B bajo el mismo runtime y las mismas precisiones.
- Despliegue en dispositivos de borde: la variante Q8_0 reduce el peso del fichero y facilita su ejecucion en equipos con RAM limitada.
- Evaluacion de licencias antes de produccion: disponer de ambos paquetes con sus ficheros LICENSE permite decidir que modelo encaja con un uso comercial (d1-Omni) o no comercial (Qwen-Audio-Jev Tiny, CC BY-NC-SA 4.0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; como referencia orientativa, un modelo de ~1,73 mil millones de parametros en BF16 ocupa en torno a 3,5 GB solo en pesos, y en Q8_0 alrededor de 1,8 GB, a lo que hay que sumar el coste del codificador de audio y el runtime.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si para las variantes Q8_0 y F16 dado el tamano del modelo base, aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: audio.cpp (runtime oficial de estos paquetes). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para estos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audio Decision (Qwen-Audio-Jev Tiny) | ~1,73 B | no disponible | GGUF (BF16/F16/Q8_0) | CC BY-NC-SA 4.0 | Hugging Face, via audio.cpp |
| Audio Decision (d1-Omni-2B) | ~2 B (por nombre) | no disponible | GGUF autocontenido | Liquid AI | Hugging Face, via audio.cpp |
| FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny (upstream) | ~1,73 B | no disponible | safetensors | no disponible | Hugging Face |
| LiquidAI/d1-Omni-2B (upstream) | ~2 B | no disponible | safetensors/GGUF | Liquid AI | Hugging Face |

## Limitaciones y advertencias

- El repositorio es un empaquetado, no un modelo original: los fallos de calidad, sesgos y alucinaciones provienen de los checkpoints upstream y deben evaluarse alli.
- La licencia del modelo base declarado (Qwen-Audio-Jev Tiny) es CC BY-NC-SA 4.0, lo que excluye el uso comercial sin permiso adicional.
- d1-Omni-2B se rige por la licencia de Liquid AI, con condiciones propias que hay que revisar antes de desplegar.
- No hay informacion sobre idiomas soportados, longitud de contexto ni rendimiento medido, lo que impide garantizar comportamiento en produccion.
- El pipeline declarado es audio-classification; no se documentan capacidades generativas, de tool calling ni multimodales para estos paquetes.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo dia (2026-12-04), por lo que su madurez y mantenimiento a largo plazo no estan contrastados.
- El tamano del repo (24,7 GB) incluye todas las precisiones y ambos modelos; descargar el repositorio completo puede no ser necesario y conviene bajar solo el directorio y la precision requeridos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/audio-cpp/Audio-Decision
- Modelo base declarado: https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny
- Modelo d1-Omni-2B upstream: https://huggingface.co/LiquidAI/d1-Omni-2B
- Paquete GGUF de Qwen-Audio-Jev: https://huggingface.co/audio-cpp/Qwen-Audio-Jev-GGUF
- Paquete GGUF de d1-Omni-2B: https://huggingface.co/LiquidAI/d1-Omni-2B-GGUF
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Documentacion de Qwen-Audio-Jev en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/qwen_audio_jev.md
- Documentacion de d1-Omni en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/lfm_d1_omni.md
- Licencia de Qwen-Audio-Jev Tiny: https://huggingface.co/audio-cpp/Audio-Decision/blob/main/qwen-audio-jev/LICENSE
- Licencia de d1-Omni-2B: https://huggingface.co/audio-cpp/Audio-Decision/blob/main/d1-omni/LICENSE
