# loom-fun-staging/Qwen4-35B-A3B-UD-Q6_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q6_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, concretamente el fichero `MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf` y el proyector multimodal `mmproj-BF16.gguf`. Lo publica la organizacion `loom-fun-staging` y esta pensado para ejecutarse sobre GPUs integradas AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante el runtime `loom-serve` del ecosistema Loom (proyecto HRX/ROCm). No es un modelo nuevo entrenado desde cero, sino un artefacto de empaquetado e inferencia sobre el modelo base Qwen4-35B-A3B de Unsloth.

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (de ahi el sufijo A3B), con capacidades multimodales de entrada de imagen y texto (`image-text-to-text`), modo de razonamiento siempre activo y decodificacion especulativa mediante MTP (multi-token prediction) con profundidad 2. El paquete declara una ventana de contexto de 1.048.576 tokens por peticion, hasta 4 peticiones concurrentes y un maximo de 65.536 tokens de salida.

Su relevancia es practica: demuestra el despliegue de un modelo MoE multimodal de gran contexto en hardware consumer AMD (APU Strix Halo con memoria unificada) usando un runtime alternativo a llama.cpp, con API compatible con OpenAI, tool calling y control de esfuerzo de razonamiento (`low`, `high`, `xhigh`). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con decodificacion especulativa MTP |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | ~3B (segun sufijo A3B) |
| Longitud de contexto | 1.048.576 tokens por peticion |
| Tipos de cuantizacion | GGUF Q8_0 (checkpoint base); el paquete se etiqueta como UD-Q6_K_XL; proyector mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint) empaquetado como programas `.loom` y `weights.loom`; tokenizer en `tokenizer.json` |
| Salida maxima | 65.536 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

El checkpoint base es un transformer MoE con atencion estandar y un cabezal de prediccion multi-token (MTP) que habilita decodificacion especulativa de profundidad 2, activada por defecto. El paquete anade un proyector multimodal BF16 (`mmproj-BF16.gguf`) para aceptar entradas de imagen junto con texto, siguiendo el esquema `image-text-to-text`. El runtime `loom-serve` genera programas `.loom` especificos para el dispositivo a partir de `llm_config.json`, de modo que el grafo de computo se compila para gfx1151 en lugar de interpretarse genericamente.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni las etapas de alineacion (RLHF, DPO) del modelo base Qwen4-35B-A3B en la informacion proporcionada. Tampoco se detalla la innovacion de atencion mas alla del MTP y la decodificacion especulativa. La model card indica que el checkpoint es "unmodified" respecto al GGUF de Unsloth, por lo que el entrenamiento corresponde al modelo original y no a este empaquetado.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento siempre activo (etiquetas think).
- Control de esfuerzo de razonamiento mediante `reasoning_effort` con valores `low`, `high` y `xhigh` (por defecto `high`).
- Entrada de imagenes via partes `image_url` en formato OpenAI, con proyector BF16.
- Tool calling y function calling en formato OpenAI (`tools` y `tool_calls`).
- Bucles de agente multi-turno con reutilizacion de historial y renderizado exacto de prompts (segun los gates `agent` y `agent_think_off`).
- Decodificacion especulativa MTP con profundidad 2, activada por defecto, con la garantia declarada de que la salida coincide exactamente con la de especulacion desactivada.
- Ventana de contexto muy larga (1M tokens) apta para documentos extensos.
- Concurrencia de hasta 4 peticiones.
- API compatible con OpenAI (`/v1/chat/completions`).
- No soporta audio ni entrada/salida de voz.

## Casos de uso

- Analisis de documentacion extensa: con 1.048.576 tokens de contexto, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola peticion y responder preguntas sobre ellos sin trocear el contenido.
- Asistentes de atencion al cliente multi-turno: la ventana de contexto y la concurrencia de 4 peticiones permiten mantener conversaciones largas con historial completo y varias sesiones simultaneas en un solo nodo Strix Halo.
- Agentes con herramientas en produccion: el soporte de `tools`/`tool_calls` en formato OpenAI y los gates de agente permiten integrarlo en orquestadores que encadenan busquedas, calculos o llamadas a APIs internas.
- Procesamiento de imagenes y texto combinados: el proyector multimodal permite extraer datos de capturas, diagramas o documentos escaneados junto con instrucciones textuales, util para digitalizacion de formularios o soporte tecnico visual.
- Razonamiento con coste controlado: el parametro `reasoning_effort` permite bajar a `low` en tareas simples (clasificacion, extraccion) y subir a `xhigh` en problemas complejos, ajustando el consumo de tokens de pensamiento.
- Despliegue local en estacion de trabajo AMD: al ejecutarse sobre una APU Strix Halo con memoria unificada, sirve para prototipado y demos sin GPU dedicada, usando `lemonade pull` o `loom-serve` directamente.
- Generacion de codigo asistida: el modelo puede integrarse en editores o pipelines mediante la API OpenAI, con contexto suficiente para incluir varios ficheros del repositorio en la peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento y los gates de correccion (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" para Strix Halo. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni latencia/throughput.

## Requisitos de hardware

- Hardware objetivo declarado: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; no se especifica la VRAM asignada al modelo.
- El checkpoint base es Q8_0 y el paquete se etiqueta UD-Q6_K_XL; el peso en disco no se detalla en la informacion disponible.
- No se indican GPU dedicadas recomendadas (A100, H100, RTX 4090) ni si el paquete funciona fuera de gfx1151; el runtime `loom-serve` se invoca con `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull loom-fun-staging/Qwen4-35B-A3B-UD-Q6_K_XL-loom`).
- Parametros de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa de completaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; la model card no incluye mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q6_K_XL-loom (este) | 35B totales, ~3B activos | 1.048.576 | MIT | GGUF empaquetado en Loom; `loom-serve` / Lemonade; objetivo Strix Halo |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales, ~3B activos | no disponible en la informacion | no disponible en la informacion | GGUF; llama.cpp y derivados |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva el paquete, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de alternativas equivalentes.

## Limitaciones y advertencias

- Los gates de correccion y las mediciones de rendimiento figuran como no re-medidos para Strix Halo; no hay evidencia publicada en la model card sobre fidelidad frente a llama.cpp en este hardware.
- El paquete esta generado para gfx1151 (Strix Halo); su portabilidad a otras GPUs AMD o a NVIDIA no esta documentada.
- El modo de razonamiento esta siempre activo, lo que incrementa el consumo de tokens de salida frente a modelos sin pensamiento; hay que gestionarlo con `reasoning_effort`.
- El modo de muestreo aparece como "not determined" en la tabla de caracteristicas; el comportamiento de temperatura, top_k, semilla y penalizaciones no esta verificado en este paquete.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue fuera de los idiomas del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de sesgo ni de robustez en la informacion disponible.
- La licencia MIT se declara a nivel de paquete, pero conviene verificar las condiciones del checkpoint base de Unsloth antes de uso comercial.
- El identificador del paquete incluye el sufijo UD-Q6_K_XL mientras el checkpoint citado es Q8_0; la relacion exacta entre ambas etiquetas de cuantizacion no se aclara en la model card.
- El proyecto se publica bajo una organizacion "staging" con 0 descargas y 0 likes, lo que sugiere un artefacto experimental sin validacion de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/Qwen4-35B-A3B-UD-Q6_K_XL-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom/HRX: https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
