# loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje en sentido estricto, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, en su variante cuantizada `RVN-Q4_K_M.gguf`. El autor del paquete es `loom-draft`, y la generación se realizó con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervención de un LLM en el bucle de conversión. El objetivo es permitir la ejecución del checkpoint original sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`, en particular en el sistema Strix Halo (gfx1151).

El modelo subyacente, por nomenclatura, corresponde a la familia Qwen3 con 27.000 millones de parámetros, en una variante derivada ("Heretic-Abliterated-Uncensored") que sugiere la eliminación de mecanismos de rechazo o alineación de seguridad. Sin embargo, la información disponible no documenta la arquitectura concreta, los datos de entrenamiento ni los resultados de evaluación del checkpoint base. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), un contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

La relevancia de este repositorio es fundamentalmente de infraestructura: demuestra la portabilidad de checkpoints GGUF a un runtime alternativo orientado a hardware AMD, con un conjunto de puertas de verificación (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que, en el momento de la publicación, no habían sido re-medidas en Strix Halo. El repositorio tiene 0 descargas y 0 likes, y un tamaño declarado de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3, segun nomenclatura del checkpoint base) |
| Parametros totales | 27B (segun nomenclatura del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); empaquetado en programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | `hrx-loom` / `loom-serve` (draft, commit `40c6eb6cf9`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la soporta) |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Decodificacion especulativa | no aplicable |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del checkpoint base. Por la nomenclatura (`Qwen3.8-27B`), se infiere que pertenece a la familia Qwen3 de 27.000 millones de parametros, pero no se confirma si emplea atencion estandar, atencion lineal, mezcla de expertos u otra variante. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias.

Lo que si se documenta es el proceso de empaquetado: `loom-port` (commit `40c6eb6cf9`) genero los programas `.loom` a partir del GGUF `RVN-Q4_K_M.gguf`, compilando contra `ROCm/hrx-system` (commit `4804a0259e`) con backports del propio runtime. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medicion. Se trata, por tanto, de un artefacto de compilacion y despliegue, no de un entrenamiento nuevo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el esfuerzo de razonamiento tampoco esta determinado.
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion concurrente.
- Decodificacion especulativa: no aplicable en este paquete.
- Multilingue: no disponible.

## Casos de uso

- Despliegue de un LLM de 27B en hardware AMD Strix Halo: el paquete permite ejecutar el checkpoint Q4_K_M mediante `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`, evitando la dependencia de llama.cpp en entornos ROCm. Es adecuado para equipos con Ryzen AI Max+ 395 que necesiten inferencia local de un modelo de 27B cuantizado a 4 bits.
- Evaluacion de portabilidad de runtime: investigadores que comparen `loom-serve` frente a llama.cpp pueden usar este paquete como banco de pruebas, ejecutando las puertas `golden`, `compare` y `kl` descritas en la tarjeta para medir divergencias token a token y proximidad de probabilidades.
- Integracion en Lemonade: el paquete se puede obtener con `lemonade pull loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom`, lo que facilita su uso en flujos de trabajo que ya emplean el servidor Lemonade como capa de gestion de modelos.
- Asistente conversacional local con contexto largo: con 40.960 tokens de ventana, el modelo puede mantener conversaciones multi-turno sobre documentos extensos, aunque limitado a una sola peticion concurrente y 4.096 tokens de salida.
- Generacion de texto sin filtros de seguridad: la variante "Uncensored" del checkpoint base esta pensada para escenarios donde se requiere evitar rechazos del modelo; debe usarse con cautela y con supervision humana en produccion.
- Pruebas de inferencia en CI: el runtime expone un endpoint HTTP local (`127.0.0.1:8080`) que permite automatizar pruebas de regresion de prompts y comparar salidas frente a referencias de llama.cpp.
- Prototipado de agentes multi-turno: la puerta `agent` de la tarjeta contempla bucles de tool calling multi-turno con reutilizacion de historial, aunque su estado es "no re-medido" en Strix Halo.
- Investigacion sobre alineacion y seguridad: al tratarse de una variante "abliterated", puede emplearse para estudiar el comportamiento de modelos sin mecanismos de rechazo, siempre que la licencia MIT y las politicas del entorno lo permitan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecucion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 27.000 millones de parametros en cuantizacion Q4_K_M, la estimacion habitual ronda los 15-17 GB de pesos, mas overhead de contexto y KV cache; el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unico hardware mencionado en la tarjeta. No se documentan otras GPU.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU consumer; el runtime esta orientado a ROCm/AMD.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull ...`), y compilacion manual de `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles. La tarjeta menciona que las mediciones de rendimiento usan `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed`, pero no publica cifras.
- Nota de compatibilidad: la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom | 27B (segun nomenclatura) | 40.960 tokens | MIT | `.loom` + GGUF base | Hugging Face, 0 descargas |
| Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | 27B (segun nomenclatura) | no disponible | MIT (heredada) | GGUF (Q4_K_M) | Hugging Face (checkpoint base) |
| Qwen3 27B (familia upstream) | 27B | no disponible en esta busqueda | no disponible en esta busqueda | safetensors / GGUF | Hugging Face (familia Qwen) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y formato; los benchmarks y el rendimiento relativo quedan como "no disponible".

## Limitaciones y advertencias

- El paquete es un "draft runtime": los programas provienen de un commit concreto de `loom-port` (`40c6eb6cf9`) y no son servibles con `hrx-loom` 0.3.0 ni con Lemonade en su version publicada; es necesario compilar `loom-serve` manualmente.
- Todas las puertas de correccion estan sin re-medir en Strix Halo; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo tienen estado "no determinado"; no se recomienda su uso en produccion para flujos que dependan de estas capacidades sin validacion previa.
- La variante "Uncensored" / "Abliterated" del checkpoint base implica la eliminacion de mecanismos de rechazo; existe riesgo elevado de generar contenido inapropiado, sesgado o danino, y de alucinacion sin filtros de seguridad.
- La licencia MIT se declara en la tarjeta, pero conviene verificar que se hereda correctamente del modelo base y que no existen restricciones adicionales de la familia Qwen para uso comercial.
- Concurrencia limitada a 1 peticion concurrente, lo que restringe el uso en servicios multiusuario.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la soporta; no se puede usar en tareas de vision a traves de este paquete.
- No se documentan idiomas soportados ni sesgos conocidos; el comportamiento multilingue no esta verificado.
- El repositorio tiene 0 descargas y 0 likes, y un tamano declarado de 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que el paquete es experimental.
- La informacion de la model card proviene de datos extraidos automaticamente; las afirmaciones sobre el checkpoint base no han sido verificadas de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base en Hugging Face: https://huggingface.co/Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit `40c6eb6cf9`): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video de Atlassian) y Loom (marca de ropa francesa), sin relacion con el runtime Loom para AMD descrito en esta ficha.
