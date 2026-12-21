# loom-draft/NousResearch-Hermes-2-Pro-Mistral-7B-loom

## Resumen

Este repositorio no contiene un modelo entrenado nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Hermes-2-Pro-Mistral-7B.Q4_K_M.gguf`, procedente de `NousResearch/Hermes-2-Pro-Mistral-7B-GGUF`. Lo publica el usuario `loom-draft` y lo genera la herramienta `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`), sin intervención de un LLM en el proceso de generación.

El objetivo es ejecutar el modelo sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve` (y, en teoría, a través de Lemonade), con una API compatible con OpenAI en `/v1/chat/completions`. El modelo subyacente es un Mistral-7B v0.1 afinado por Nous Research con el dataset Hermes 2 Pro, orientado a instrucciones, funciones y razonamiento.

Es relevante ahora porque muestra el estado incipiente del ecosistema Loom para hardware AMD (en concreto Strix Halo, gfx1151), aunque la propia tarjeta advierte de que es un runtime en borrador: la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas y las mediciones de rendimiento y las puertas de corrección aún no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B v0.1, según el modelo base) |
| Parametros totales | 7B (heredado del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por petición (según la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tool calling | no aplicable según la tarjeta |
| Modo razonamiento | no aplicable según la tarjeta |
| Decodificacion especulativa | no aplicable según la tarjeta |
| Entrada de imagen / audio | no aplicable según la tarjeta |
| Muestreo | no determinado |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 63 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde al checkpoint base `NousResearch/Hermes-2-Pro-Mistral-7B`, un transformer decoder-only de tipo Mistral-7B v0.1 (atención con ventana deslizante, RoPE, GQA) afinado por Nous Research sobre el dataset Hermes 2 Pro. La tarjeta de este repositorio no aporta detalles sobre el entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF/DPO; esa información pertenece al modelo base y no está incluida aquí.

La innovación de este paquete no está en el modelo sino en el runtime: los pesos GGUF se traducen a programas `.loom` generados automáticamente por `loom-port`, pensados para ejecutarse sobre el stack ROCm/hrx-system en GPUs AMD (objetivo declarado: Strix Halo, gfx1151). El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de mediciones y versiones. La tarjeta indica explícitamente que las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) no se han vuelto a medir en Strix Halo, por lo que no hay evidencia registrada de su corrección numérica frente a llama.cpp.

## Capacidades

- Generación de texto conversacional en formato chat mediante API compatible con OpenAI.
- Contexto de hasta 32.768 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Una sola petición concurrente: no está pensado para servir cargas paralelas.
- Tool calling: marcado como "not applicable" en la tarjeta; no se debe asumir soporte, aunque el modelo base Hermes 2 Pro sí lo tenga en otros formatos.
- Modo razonamiento / thinking: "not applicable".
- Decodificación especulativa: "not applicable".
- Entrada de imagen o audio: "not applicable".
- Multilingüismo: no disponible en la información; depende del modelo base.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".

## Casos de uso

- Evaluación del stack Loom sobre AMD: probar la ejecución de un modelo 7B cuantizado en Q4_K_M sobre GPUs ROCm (Strix Halo, gfx1151) usando `loom-serve` o Lemonade, para medir compatibilidad y rendimiento frente a llama.cpp.
- Chat local en estación de trabajo con GPU AMD: servir un asistente conversacional con API OpenAI en `http://127.0.0.1:8080/v1/chat/completions` para integrarlo con clientes existentes (por ejemplo, scripts con `curl` o SDKs de OpenAI) sin cambiar el código de cliente.
- Procesamiento de documentos largos: aprovechar la ventana de 32.768 tokens para resumir o responder preguntas sobre contratos, informes o documentación técnica en un entorno local, siempre que la salida quepa en 4.096 tokens.
- Prototipado de pipelines de generación de texto en investigación: usar el paquete como banco de pruebas para comparar la fidelidad numérica del runtime Loom frente a llama.cpp (puertas `golden`, `compare`, `kl`), una vez que el autor publique las mediciones.
- Desarrollo de herramientas de portabilidad de modelos: servir de ejemplo reproducible de cómo `loom-port` convierte un GGUF en programas `.loom`, útil para quien quiera portar otros checkpoints al ecosistema.
- Despliegue de un asistente de código o redacción en un equipo pequeño con hardware AMD y una única GPU: la concurrencia de 1 petición encaja con uso individual o de baja carga, no con servicio multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta indica que el rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que las puertas de corrección tampoco tienen mediciones registradas. Tampoco se incluyen resultados del modelo base (MMLU, HumanEval, GSM8K, etc.) en este repositorio.

## Requisitos de hardware

- VRAM estimada: un 7B en Q4_K_M ocupa aproximadamente 4-5 GB de pesos; el runtime añade overhead de pool (la tarjeta usa `--pool_backing=fixed`, que reserva el pool por adelantado). No hay cifras oficiales en la información disponible.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con runtime ROCm/hrx-system.
- GPU recomendadas: no disponible para NVIDIA; el paquete está orientado a AMD con ROCm. No se mencionan A100, H100 ni RTX 4090.
- ¿Cabe en consumer GPU? Por tamaño (7B Q4_K_M) cabría en GPUs de 8 GB o más, pero el runtime Loom solo está documentado para AMD/ROCm, por lo que en GPUs NVIDIA o en consumer convencionales habría que usar el GGUF original con llama.cpp.
- Opciones de despliegue:
  - `loom-serve` (hrx-loom 0.3.0 con `pipx install "hrx-loom[hf]==0.3.0"`), aunque la tarjeta advierte de que la versión publicada no puede servir estos programas y recomienda compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
  - Lemonade (`lemonade pull loom-draft/NousResearch-Hermes-2-Pro-Mistral-7B-loom`), también limitado por la versión publicada.
  - Alternativa práctica: usar el GGUF original con llama.cpp, Ollama, vLLM o TGI (no documentado en esta tarjeta).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar. La tarjeta menciona el ajuste `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) como el usado en sus mediciones de rendimiento, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Este paquete (`loom-draft/NousResearch-Hermes-2-Pro-Mistral-7B-loom`) | 7B | 32.768 | MIT | `.loom` + GGUF Q4_K_M, runtime hrx-loom/ROCm | Runtime en borrador, sin mediciones |
| `NousResearch/Hermes-2-Pro-Mistral-7B-GGUF` (modelo base) | 7B | 32.768 | MIT | GGUF, llama.cpp/Ollama/vLLM | Checkpoint original, ampliamente soportado |
| Mistral-7B-Instruct v0.2/v0.3 | 7B | 32.768 | Apache 2.0 | Safetensors/GGUF | Alternativa generalista de Mistral AI |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community License | Safetensors/GGUF | Contexto mayor, licencia con restricciones |

No hay datos de rendimiento comparativo en la información disponible para este paquete.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra un commit concreto de ROCm/hrx-system y sus backports; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavía. Hay que compilar `loom-serve` desde el commit indicado.
- Sin mediciones de rendimiento ni de corrección: todas las puertas (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.) aparecen como "not yet re-measured" en Strix Halo. No hay evidencia publicada de que la salida coincida con llama.cpp.
- Concurrencia de 1 petición: no apto para servir a varios usuarios simultáneos.
- Límite de salida de 4.096 tokens por respuesta.
- Tool calling, razonamiento, visión, audio y decodificación especulativa marcados como "not applicable" en la tarjeta; no asumir esas capacidades aunque el modelo base las tenga.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del modelo base y no está verificado aquí.
- Riesgo de alucinación y sesgos: no documentados en esta tarjeta; son los propios de un 7B afinado por instrucciones.
- Licencia MIT en este repositorio; el modelo base también es MIT, pero conviene verificar los términos de los componentes del runtime (hrx-loom, loom-port) antes de uso comercial.
- El repositorio pesa 0,0 GB según Hugging Face, lo que sugiere que los pesos pueden no estar alojados directamente o que el tamaño reportado no es fiable; comprobar los archivos antes de descargar.
- La búsqueda web no ha devuelto documentación relevante sobre este paquete: los resultados corresponden a Loom (la herramienta de grabación de vídeo) y a la marca de ropa Loom, no al runtime de IA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/NousResearch-Hermes-2-Pro-Mistral-7B-loom
- Modelo base (GGUF): https://huggingface.co/NousResearch/Hermes-2-Pro-Mistral-7B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
