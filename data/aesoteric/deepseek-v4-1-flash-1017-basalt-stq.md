# aesoteric/DeepSeek-V4.1-Flash-1017-Basalt-STQ

## Resumen

DeepSeek-V4.1-Flash-1017-Basalt-STQ es una cuantizacion de un solo archivo en formato `.basalt` del modelo base DeepSeek-V4.1-Flash-1017, publicada por el usuario aesoteric. Se trata de un empaquetado orientado a inferencia local en una unica GPU Blackwell, con un peso de aproximadamente 279 GiB y una tasa de bits de 2,14 bpw mediante la tecnica STQ-FullLoopCoda. El pack incorpora ademas pesos "uncensored" obtenidos mediante ablacion (`pqhaz` / `OBLITERATUS`), lo que elimina parte de los rechazos del modelo original.

El modelo base es un Mixture of Experts (MoE) de DeepSeek, distribuido bajo licencia MIT. Esta variante no modifica la arquitectura, sino que la comprime y la adapta al runtime `aesoteric-labs/basalt`, que expone APIs compatibles con OpenAI y Anthropic, soporte de vision, tool calling y pooling unificado de KV.

Su relevancia es practica: permite servir un modelo de gran tamano con contexto de hasta 262.144 tokens (1M segun la model card) en hardware de consumo profesional (RTX PRO 6000, RTX 5090) o en DGX Spark, sin depender de clusters multi-GPU. La contrapartida es que el formato `.basalt` es propietario de ese runtime, la cuantizacion a 2,14 bpw degrada la calidad respecto al original y el modelo esta explicitamente desafinado en materia de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, segun tags del modelo base; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE) |
| Longitud de contexto | 262.144 tokens en el ejemplo de servido; la model card menciona 1M de contexto en la API |
| Tipos de cuantizacion | STQ-FullLoopCoda a 2,14 bpw (formato `.basalt`); KV cache en fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (archivo unico, ~279 GiB); no se distribuyen safetensors ni GGUF |
| Tamano del repo | 299,3 GB |
| GPU objetivo | NVIDIA Blackwell `sm_120` (RTX 5090, RTX PRO 6000) o `sm_121` (DGX Spark / GB10) |
| Memoria requerida | ~146 GiB combinados de VRAM + RAM de host |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer con arquitectura MoE, segun los tags del repositorio. Esta variante no reentrena el modelo: aplica una cuantizacion post-entrenamiento STQ-FullLoopCoda a 2,14 bpw y empaqueta los pesos en un unico archivo `.basalt`. Sobre ese pack se aplica una ablacion de direcciones ("abliteration") con los metodos `pqhaz` / `OBLITERATUS`, que elimina selectivamente componentes de rechazo en los pesos densos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card tampoco detalla innovaciones de atencion del modelo original. La unica innovacion documentada es del runtime: pooling unificado de KV, cache KV en fp8 y soporte de contexto largo (hasta 262.144 tokens en el ejemplo de servido) sobre una sola GPU.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base DeepSeek-V4.1-Flash.
- Soporte de vision, segun la model card.
- Tool calling / function calling, con APIs compatibles con OpenAI y Anthropic.
- Servido como agente multi-turno con contexto largo (hasta 262.144 tokens configurados).
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modo "uncensored": los pesos han sido ablacionados para reducir rechazos, lo que cambia el comportamiento por defecto en temas sensibles.
- Inferencia local en una sola GPU Blackwell con `basalt serve`.

## Casos de uso

- Servido local de un modelo grande en una unica GPU: con una RTX PRO 6000 (96 GiB) y 192+ GiB de RAM se mantienen todos los pesos activos en memoria sin spill a SSD, lo que permite desplegar un MoE de gran tamano en una estacion de trabajo.
- Procesamiento de documentos largos: los 262.144 tokens de contexto configurados permiten analizar contratos, informes o bases de codigo completas en una sola pasada sin trocear.
- Agentes con tool calling: la compatibilidad con las APIs de OpenAI y Anthropic facilita integrar el modelo en frameworks de agentes existentes sin adaptadores propios.
- Pipelines de codigo asistido: el soporte de function calling permite conectarlo a herramientas de ejecucion y edicion en flujos de CI/CD o asistentes de IDE.
- Investigacion sobre alineacion y seguridad: al ser un modelo ablacionado, sirve para estudiar el efecto de la ablacion en las tasas de rechazo y en la calidad general, comparandolo con el modelo base.
- Prototipado en DGX Spark: en hardware `sm_121` (GB10) se puede validar el comportamiento del modelo antes de escalar a un servidor mayor.
- Experimentacion con cuantizacion extrema: el pack a 2,14 bpw permite medir la perdida de calidad frente al modelo original en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM y RAM: aproximadamente 146 GiB combinados de VRAM y memoria de host para mantener todos los pesos activos sin spill a SSD; por ejemplo, 96 GiB de VRAM (RTX PRO 6000) mas 192+ GiB de RAM.
- GPU compatibles: NVIDIA Blackwell `sm_120` (RTX 5090, RTX PRO 6000) y `sm_121` (DGX Spark / GB10). No hay soporte documentado para arquitecturas anteriores (Ampere, Hopper) ni para GPU de consumo con menos memoria.
- Almacenamiento: unos 280 GB en NVMe rapido para el archivo `.basalt`.
- Despliegue: exclusivamente mediante el runtime `aesoteric-labs/basalt` (`basalt serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Basalt-STQ | no disponible (MoE) | 262.144 configurados; 1M en API | `.basalt` a 2,14 bpw | MIT | Repo de 299,3 GB, 0 descargas |
| DeepSeek-V4.1-Flash (modelo base) | no disponible (MoE) | no disponible | safetensors (previsible) | MIT | Referenciado como base; datos no disponibles |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre otros modelos de la misma categoria para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La cuantizacion a 2,14 bpw degrada la calidad respecto al modelo base; no hay benchmarks publicados que cuantifiquen esa perdida.
- El modelo es explicitamente "uncensored": la ablacion elimina rechazos de seguridad, lo que lo hace inadecuado para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo de alucinacion no evaluado en esta variante; la cuantizacion extrema puede incrementarlo.
- El formato `.basalt` solo funciona con el runtime `aesoteric-labs/basalt`; no es portable a ecosistemas estandar (vLLM, llama.cpp, Ollama).
- Requiere hardware Blackwell (`sm_120`/`sm_121`) y ~146 GiB combinados de memoria, lo que excluye la mayoria de GPU de consumo.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue concreto.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validacion de la comunidad ni informes independientes de calidad.
- Aunque la licencia del modelo base es MIT, conviene verificar los terminos del runtime `basalt` y del modelo DeepSeek original antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1017-Basalt-STQ
- Runtime Basalt (aesoteric-labs): https://github.com/aesoteric-labs/basalt
- Runtime Basalt (jesdga95): https://github.com/jesdga95/basalt
- API alojada de Aesoteric: https://aesoteric.ai
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash (referenciado en la model card; URL directa no disponible)
