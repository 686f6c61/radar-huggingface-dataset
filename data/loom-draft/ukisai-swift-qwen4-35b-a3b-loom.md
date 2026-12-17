# loom-draft/ukisai-Swift-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/ukisai-Swift-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ukisai/Swift-Qwen4-35B-A3B-GGUF`, en su variante `Q4_K_XL`. Lo publica el usuario `loom-draft` y lo produce la herramienta `loom-port` (commit `c78994a957`) compilada contra ROCm/hrx-system `4804a0259e`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un empaquetado de ejecucion para el runtime Loom sobre GPUs AMD.

Su relevancia es acotada pero especifica: permite servir un modelo Qwen de la familia 35B-A3B (arquitectura Mixture of Experts, segun la nomenclatura del checkpoint base) en hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante `loom-serve` o Lemonade, con una API compatible con OpenAI en `/v1/chat/completions`. El paquete esta marcado explicitamente como **draft runtime**: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo sin compilar `loom-serve` desde el commit indicado, y las mediciones de rendimiento y las puertas de correccion sobre Strix Halo figuran como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (familia Qwen, segun el checkpoint base; detalles de capas no disponibles) |
| Parametros totales | 35B (segun el nombre del checkpoint base) |
| Parametros activos | 3B (segun el nombre del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado en programas `.loom` (`program/*.loom`, `weights.loom`) mas `tokenizer.json` y `llm_config.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts de la familia Qwen, con 35B parametros totales y 3B activos por token, segun la nomenclatura del checkpoint `ukisai/Swift-Qwen4-35B-A3B-GGUF`. No hay informacion disponible en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El paquete Loom no modifica los pesos: `loom-port` genera programas `.loom` a partir del GGUF `Q4_K_XL/Swift-Qwen4-35B-A3B-Q4_K_XL-00001-of-00002.gguf` (revision `660ec6c` del repo base) y los acompania de `model.json`, `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. La decodificacion especulativa figura como "not applicable" en este paquete. El modelo base soporta entrada de imagen, pero Loom no la implementa en este empaquetado.

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "not determined" en la documentacion del paquete; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; las etiquetas think del modelo base no estan verificadas en este runtime.
- Esfuerzo de razonamiento (reasoning effort): "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo base si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en un equipo AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, de modo que cualquier cliente compatible con OpenAI puede conectarse sin adaptadores. Es adecuado porque todo el stack (runtime, tokenizer y pesos cuantizados) esta empaquetado y verificado por hash.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion se pueden resumir o extraer informacion de contratos, informes o articulos sin trocear en exceso, manteniendo los datos en la maquina.
- Prototipado de aplicaciones de IA en hardware AMD: al empaquetar programas `.loom` generados para gfx1151, sirve para validar flujos de inferencia sobre Strix Halo antes de migrar a un despliegue de produccion con llama.cpp o vLLM.
- Evaluacion comparativa de runtimes: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`) disenadas para comparar Loom frente a llama.cpp sobre el mismo GGUF, lo que lo hace util en estudios de fidelidad numerica.
- Integracion en pipelines de chat de un solo usuario: con concurrencia de 1 peticion y 4.096 tokens de salida encaja en herramientas de escritorio o asistentes personales donde no se requiere paralelismo.
- Banco de pruebas para cuantizacion Q4_K_XL: permite medir el impacto de la cuantizacion de 4 bits en un MoE de 35B sobre un APU con memoria unificada, comparando con la referencia de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La documentacion del paquete indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion figuran con el mismo estado. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia publicados para este paquete.

## Requisitos de hardware

- VRAM/memoria: no disponible como cifra medida. El checkpoint es Q4_K_XL de un modelo de 35B parametros; el paquete esta orientado a Strix Halo (Ryzen AI Max+ 395), que emplea memoria unificada, por lo que no se requiere VRAM dedicada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay informacion sobre compatibilidad con GPUs consumer NVIDIA; el paquete `.loom` es especifico de AMD/ROCm.
- Despliegue: `loom-serve` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`, con la salvedad de que hay que compilarlo desde el commit `c78994a957` de `loom-port` con Bazel) o Lemonade (`lemonade pull loom-draft/ukisai-Swift-Qwen4-35B-A3B-loom`). No es compatible con vLLM, llama.cpp ni Ollama.
- Opciones de ejecucion recomendadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| `loom-draft/ukisai-Swift-Qwen4-35B-A3B-loom` | 35B totales / 3B activos | 40.960 tokens (preset) | MIT | `.loom` / `loom-serve`, Lemonade | Draft runtime; gates sin re-medir |
| `ukisai/Swift-Qwen4-35B-A3B-GGUF` | 35B totales / 3B activos | no disponible | MIT (segun el paquete derivado) | GGUF / llama.cpp | Checkpoint base, sin empaquetar |
| `ukisai/Swift-Qwen4-35B-A3B` (modelo original) | 35B totales / 3B activos | no disponible | no disponible | safetensors (presumible) | No disponible en la informacion |

No hay datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- **Draft runtime**: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir este paquete; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`. No es apto para produccion sin esa compilacion.
- **Sin mediciones en Strix Halo**: rendimiento, latencia y todas las puertas de correccion figuran como "not yet re-measured"; no hay evidencia registrada de que el paquete sea correcto o rapido en el hardware objetivo.
- **Tool calling y modo thinking sin determinar**: no se ha verificado el soporte de function calling, razonamiento ni esfuerzo de razonamiento, lo que descarta su uso en agentes hasta que se mida.
- **Sin entrada de imagen**: el modelo base la soporta, pero Loom no la implementa en este empaquetado.
- **Concurrencia de 1 peticion**: no sirve para cargas con multiples usuarios simultaneos.
- **Salida limitada a 4.096 tokens**: respuestas largas requieren configuracion adicional o quedan truncadas.
- **Especifico de AMD/ROCm**: no hay soporte para CUDA ni para GPUs NVIDIA en este formato.
- **Idiomas no disponibles**: no se declara la lista de idiomas soportados.
- **Riesgo de alucinacion y sesgos**: no hay informacion publicada sobre sesgos ni tasas de alucinacion para este paquete ni para el checkpoint base en la documentacion proporcionada.
- **Licencia MIT**: permite uso comercial, pero el paquete hereda las condiciones del checkpoint base; conviene verificar la licencia del modelo original `ukisai/Swift-Qwen4-35B-A3B`.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ukisai-Swift-Qwen4-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
