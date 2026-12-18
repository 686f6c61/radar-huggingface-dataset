# loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom

## Resumen

`loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom` es un paquete de despliegue en formato Loom (`.loom` programs mas una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `BennyDaBall/Qwen3-4b-Z-Image-Turbo-AbliteratedV1` (`Z-Image-AbliteratedV1.Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y esta pensado para ejecutarse sobre el runtime Loom de AMD (ROCm/hrx-system) en GPUs integradas Strix Halo (gfx1151). No es un modelo nuevo: es un empaquetado de un fine-tune de Qwen3-4B cuantizado en Q4_K_M.

El interes practico esta en que demuestra el flujo `loom-port`, un generador que traduce un GGUF a programas Loom sin intervencion de un LLM en el bucle. La tarjeta advierte de que se trata de un runtime en borrador: los programas se generaron contra una revision concreta de `hrx-system` con backports, y ni `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavia sin recompilar `loom-serve` desde el mismo commit.

El modelo base hereda la arquitectura de Qwen3-4B (transformer denso de aproximadamente 4.000 millones de parametros) y, segun el nombre, anade componentes de generacion de imagen ("Z-Image-Turbo") y un proceso de "abliteration" para reducir rechazos. El repositorio ocupa 0,0 GB y registra 102 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (linaje Qwen3-4B); detalles exactos no disponibles |
| Parametros totales | ~4.000 millones (derivado del nombre `Qwen3-4b`) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas Loom (`.loom`, `weights.loom`) |
| Salida maxima por peticion | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API expuesta | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no documenta el entrenamiento del modelo base. Por el identificador se infiere que parte de Qwen3-4B (familia Qwen3 de Alibaba, transformer denso con atencion estandar) y que ha recibido un fine-tune con capacidades de imagen ("Z-Image-Turbo") y una pasada de abliteration, tecnica que modifica los pesos para suprimir direcciones de activacion asociadas a rechazos. No hay informacion sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO.

En la capa de despliegue, `loom-port` genera programas `.loom` especificos para la GPU objetivo a partir de `llm_config.json`, el tokenizador y el GGUF. La tarjeta enumera una bateria de compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) frente a referencias de llama.cpp, pero todas figuran como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de ninguna.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos.
- Tool calling: estado "not determined" en la tarjeta.
- Razonamiento / modo thinking: estado "not determined"; no se confirma el uso de etiquetas think.
- Entrada de imagen: estado "not determined", aunque el nombre del modelo base sugiere capacidad de imagen.
- Entrada y salida de audio: estado "not determined".
- Decodificacion especulativa: marcada como "not applicable".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible.

## Casos de uso

- Evaluacion del runtime Loom en Strix Halo: el paquete sirve para probar el flujo `loom-fetch` + `loom-serve` sobre una APU AMD Ryzen AI Max+ 395 y medir el comportamiento de los kernels generados frente a llama.cpp.
- Desarrollo de herramientas de portabilidad GGUF a Loom: util como caso de prueba de `loom-port`, ya que reproduce el pipeline completo desde un checkpoint de Hugging Face hasta un servidor HTTP local.
- Asistente conversacional local en equipos con GPU integrada AMD: con Q4_K_M y 40.960 tokens de contexto, cabe en memoria unificada y permite chat de proposito general sin GPU dedicada.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o consultar documentos extensos en una sola peticion, siempre que se respete el limite de 4.096 tokens de salida.
- Integracion en prototipos con API OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin adaptadores, aunque con una sola peticion concurrente.
- Banco de pruebas de cuantizacion Q4_K_M: util para comparar la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF mediante las compuertas `golden`, `compare` y `kl` una vez recompilado el runtime.
- Experimentacion con modelos "abliterated": interesante para estudiar el efecto de la supresion de rechazos en un modelo de 4B, con las cautelas de contenido que ello implica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las compuertas de correccion aparecen sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un Q4_K_M de ~4B ocupa del orden de 2,5-3 GB de pesos, pero la tarjeta no publica cifra medida.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el runtime usa `--device=amdgpu://`.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que esta generado para el backend ROCm/hrx-system de AMD.
- Despliegue: `loom-serve` (pipx `hrx-loom[hf]==0.3.0`) o Lemonade (`lemonade pull`), con la salvedad de que la version publicada no sirve estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Opciones de llama.cpp, vLLM, Ollama o TGI: no aplicables al paquete Loom; el GGUF de origen si podria cargarse con llama.cpp por separado.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes.
- Parametros de ejecucion recomendados en la tarjeta: `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom) | ~4B | 40.960 | Loom + GGUF Q4_K_M | MIT | Runtime en borrador, solo AMD Strix Halo |
| Qwen3-4B (original) | ~4B | hasta 32.768 nativo, ampliable | safetensors, GGUF | Apache 2.0 | Modelo oficial de Alibaba, ampliamente soportado |
| BennyDaBall/Qwen3-4b-Z-Image-Turbo-AbliteratedV1 | ~4B | no disponible | GGUF | MIT | Checkpoint de origen, sin empaquetado Loom |
| Llama 3.2 3B Instruct | ~3B | 128.000 | safetensors, GGUF | Llama 3.2 Community License | Alternativa densa de tamano similar, con restricciones de licencia |

## Limitaciones y advertencias

- Runtime en borrador: los programas no funcionan con `hrx-loom` 0.3.0 ni con Lemonade publicados; requieren compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: ninguna de las compuertas (`golden`, `compare`, `kl`, `vision`, `agent`, etc.) tiene ejecucion registrada en Strix Halo.
- Rendimiento no medido: no hay comparativa frente a llama.cpp en la GPU objetivo.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor con trafico paralelo.
- Capacidades sin determinar: tool calling, razonamiento, vision, audio y muestreo figuran como "not determined".
- Modelo "abliterated": la supresion de rechazos puede aumentar la probabilidad de respuestas inapropiadas o daninas; requiere filtros adicionales en produccion.
- Riesgo de alucinacion: inherente a un modelo de 4B cuantizado en Q4_K_M; no hay evaluaciones publicadas que lo acoten.
- Idiomas soportados no documentados: no se puede asumir un rendimiento uniforme fuera del ingles o el chino.
- Licencia MIT en el paquete, pero conviene verificar la licencia del checkpoint base y de Qwen3 antes de uso comercial.
- El repositorio figura con 0,0 GB, por lo que el contenido descargable puede estar incompleto o no reflejarse en la metrica.

## Enlaces

- Paquete Loom: https://huggingface.co/loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom
- Checkpoint base: https://huggingface.co/BennyDaBall/Qwen3-4b-Z-Image-Turbo-AbliteratedV1
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port referenciado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
