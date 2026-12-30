# loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-Novel-loom

## Resumen

`loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-Novel-loom` es un paquete de despliegue en formato Loom (`.loom`) publicado por el usuario `loom-draft` para ejecutar el checkpoint GGUF `Dongfangshuo-Qwen3.8-27B-NSFW-Novel` (`Dongfangshuo-Qwen3.8-27B-NSFW-Novel-Q4_K_M.gguf`) sobre GPU AMD con arquitectura RDNA 3.5 (gfx1151) mediante el stack `ROCm/hrx-system` y el servidor `loom-serve`. No es un modelo entrenado de nuevo: es una conversión del checkpoint original, generada con la herramienta `loom-port` (commit `85a695125d`) sin LLM en el bucle, que produce los programas `.loom` y una tarjeta `model.json`.

El paquete esta pensado para el ecosistema Loom y Lemonade en hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con una API compatible con OpenAI (`/v1/chat/completions`), un contexto declarado de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y concurrencia de 1 petición. El modelo base es un Qwen3.8 de 27B con cuantización Q4_K_M afinado para prosa NSFW ("Novel"); el paquete se publica con etiqueta `not-for-all-audiences`.

Su relevancia es operativa mas que de modelado: documenta un mecanismo de portar GGUF a un runtime alternativo para GPU AMD, con puertas de corrección definidas (`golden`, `kl`, `agent`, `sampling`, entre otras) que, en el momento de la publicación, aparecen todas como "not yet re-measured". El aviso del autor califica el runtime como borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decodificador (derivado de Qwen3.8; el paquete no documenta la arquitectura interna del checkpoint) |
| Parametros totales | 27B (segun nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas Loom (`.loom`, `weights.loom`), con `model.json`, `tokenizer.json`, `llm_config.json` e `info.json` |

## Arquitectura y entrenamiento

El artefacto publicado no incluye informacion sobre el entrenamiento del checkpoint base: no se documentan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o alguna fase de ajuste preferencial. El nombre del checkpoint indica una base Qwen3.8 (familia de 27B) y un afinado orientado a novela NSFW, pero la tarjeta solo declara la relacion `base_model` y el pipeline de conversión.

La aportacion tecnica del repo se limita a la generación de kernels y programas Loom con `loom-port` (commit `85a695125d`), construido contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime. El paquete no usa decodificación especulativa ("not applicable") y la tarjeta no reporta datos de rendimiento para Strix Halo, indicando explicitamente que las mediciones no se han repetido. La generación se declara hecha "alone, no LLM in the loop", es decir, sin intervención de un modelo durante el proceso de portado.

## Capacidades

- Generación de texto y prosa conversacional; el paquete documenta una API compatible con OpenAI en `/v1/chat/completions`.
- Contexto de 40.960 tokens por petición y 4.096 tokens máximos de salida (valor del preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling y function calling: estado "not determined" en la tarjeta.
- Razonamiento y modo de pensamiento: estado "not determined" (no se confirma soporte de etiquetas think).
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Muestreo (`temperature`, `top_k`, `seed`, penalizaciones): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: "not applicable".
- Decodificación especulativa: "not applicable".

## Casos de uso

- Prosa creativa y novela: el checkpoint se distribuye explicitamente como afinado "NSFW-Novel", y el preset admite hasta 4.096 tokens de salida con 40.960 tokens de contexto, suficiente para mantener continuidad de personajes y escenas a lo largo de capítulos largos.
- Evaluación de runtimes AMD: el paquete es un banco de pruebas de la ruta Loom sobre gfx1151; los comandos de `loom-fetch` y `loom-serve` permiten medir latencia y throughput frente a `llama.cpp` en el mismo GGUF.
- Validación de puertas de corrección: `loom-benchmark` (`gates.sh`) define puertas como `golden` (tokens voraces y top-5 log-probs frente a la referencia de llama.cpp), `kl` (divergencia de probabilidades frente a una ejecución f32 del mismo GGUF) y `compare`; el repo permite ejecutarlas cuadno se completen las mediciones.
- Integración con clientes compatibles con OpenAI: la API `/v1/chat/completions` permite apuntar un cliente existente a `127.0.0.1:8080` con una petición JSON simple (`{"model": "huihui-ai/Huihui-Qwen3.8-27B-abliterated", "messages": [{"role": "user", "content": "Hello"}]}`).
- Pruebas de cuantización Q4_K_M en producción: el empaquetado fija Q4_K_M y el preset `--pool_backing=fixed` permite reservar la memoria de forma determinista, útil para medir el compromiso entre calidad y huella de memoria en un nodo AMD.
- Prototipado de agentes multi-turno: aunque el soporte no está confirmado, la puerta `agent` y `agent_think_off` del sistema de validación están diseñadas para bucles de tool calling con reutilización de historial; el paquete sirve para preparar ese flujo una vez se midan las puertas.
- Demostraciones locales en hardware de escritorio AMD: la instalación se reduce a `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve`, sin dependencia de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta declara que las mediciones de rendimiento para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada. No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- GPU AMD con ROCm: el paquete se construyó contra `ROCm/hrx-system` y apunta especificamente a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- VRAM estimada: no disponible de forma explícita; el peso del checkpoint es de 27B en Q4_K_M y el repositorio declara un tamaño de 0,0 GB en la metadata de Hugging Face, sin cifra utilizable. En un cálculo de orden de magnitud, 27B a Q4_K_M ocupa del orden de decenas de GB, pero la tarjeta no publica una medición.
- GPU recomendadas: no disponible más allá de la mención a Strix Halo (gfx1151).
- Compatibilidad con GPU de consumo: no confirmada; la tarjeta solo referencia el iGPU de Strix Halo y el stack ROCm.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-Novel-loom`) y `loom-serve` invocado tras `loom-fetch`; la tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` del repo `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de rendimiento documentados: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva previa del pool de memoria del preset).
- Latencia y throughput: no disponible; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Aspecto | Este paquete | Checkpoint GGUF base (`Dongfangshuo-Qwen3.8-27B-NSFW-Novel`) | `llama.cpp` sobre el mismo GGUF |
|---|---|---|---|
| Peso | 27B, Q4_K_M | 27B, Q4_K_M | 27B, Q4_K_M (referencia) |
| Contexto | 40.960 tokens por petición | no disponible | no disponible |
| Runtime | Loom (`loom-serve`, `hrx-loom`) | requiere runtime GGUF | llama.cpp |
| Plataforma | AMD ROCm / gfx1151 | multiplataforma segun runtime | CPU, CUDA, Metal, ROCm |
| Licencia | MIT | MIT | MIT (llama.cpp) |
| Estado de validación | puertas sin evidencia registrada | no disponible | usado como referencia en `golden` |
| Entrada de imagen | no soportada por Loom (el upstream sí) | no disponible | soportada si el checkpoint tiene proyector |

No se dispone de comparativas cuantitativas de rendimiento frente a alternativas de la misma categoría (modelos de 27B en Q4_K_M); la propia tarjeta recurre a `llama.cpp` solo como referencia de corrección, no como benchmark de velocidad, y declara que las mediciones de Strix Halo no se han repetido.

## Limitaciones y advertencias

- Contenido para adultos: el checkpoint está etiquetado `not-for-all-audiences` y afinado como NSFW; no debe desplegarse en flujos de atención pública sin moderación adicional.
- Licencia: MIT, sin restricciones de uso comercial declaradas en la tarjeta, pero el origen del checkpoint y los datos de entrenamiento no se detallan.
- Sesgos: no hay información sobre sesgos del modelo base ni del ajuste; el dominio de entrenamiento (novela NSFW) puede degradar el estilo y la precisión en tareas técnicas, de código o matemáticas.
- Alucinación: no se documentan medidas de fidelidad ni evaluaciones de alucinación; no hay datos de benchmarks.
- Contexto e idioma: el límite declarado es 40.960 tokens por petición, pero no se enumeran idiomas soportados ni comportamiento multilingüe.
- Comportamiento de inferencia no confirmado: tool calling, razonamiento, muestreo y esfuerzo de razonamiento figuran como "not determined"; no debe asumirse soporte en producción.
- Runtime en estado borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no sirven estos programas; es obligatorio compilar `loom-serve` desde el commit `85a695125d`.
- Sin evidencia de corrección: todas las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `consistency`, `decision`) están sin medir; "a gate without a recorded run shows no evidence".
- Concurrencia limitada a una petición simultánea y salida máxima de 4.096 tokens, lo que restringe su uso como servicio multiusuario.
- Entrada de imagen no disponible en Loom pese a que el modelo upstream la soporta.
- El identificador de modelo en la petición de ejemplo (`huihui-ai/Huihui-Qwen3.8-27B-abliterated`) no coincide con el ID del repo publicado; conviene verificar el campo `model` esperado por el servidor antes de integrarlo.
- Los comandos de `loom-fetch` usan el directorio `Huihui-Qwen3.8-27B-abliterated`, lo que puede confundir en despliegues repetibles.
- Estimaciones de VRAM y rendimiento no publicadas: cualquier dimensionamiento debe medirse en el hardware objetivo.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-Novel-loom
- Checkpoint base: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-Novel
- Loom (`ROCm/hrx-system`): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de referencia de `loom-port`: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Las consultas web devolvieron mayoritariamente resultados sobre el producto Loom de grabación de vídeo (loom.com, loom.fr, atlassian.com), sin relación con este paquete; no se ha encontrado más documentación tecnica adicional del modelo. La URL del checkpoint base en la model card aparece truncada (`https://huggingface.co/dongfa`), por lo que se referencia la ruta completa deducida del campo `base_model`.
