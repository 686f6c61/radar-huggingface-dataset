# loom-draft/openbmb-MiniCPM-V-4.7-1B-loom

## Resumen

`loom-draft/openbmb-MiniCPM-V-4.7-1B-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF cuantizado en Q4_K_M del modelo multimodal MiniCPM-V-4.7-1B, desarrollado originalmente por OpenBMB. No es un modelo nuevo ni un fine-tuning: es una conversion del GGUF original a programas `.loom` y una tarjeta `model.json`, generada de forma automatica con la herramienta `loom-port` (sin intervencion de un LLM en el proceso).

El paquete esta pensado para ejecutar el modelo sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), ofreciendo una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia radica en que habilita la inferencia local de un modelo de vision-lenguaje de 1B en hardware AMD integrado, aunque con limitaciones importantes: es un runtime en estado de borrador, no soporta entrada de imagen en Loom (aunque el modelo original si lo hace) y las mediciones de rendimiento y correctitud aun no se han vuelto a medir.

El modelo base, MiniCPM-V-4.7-1B, es un modelo compacto multimodal de aproximadamente 1.000 millones de parametros con una ventana de contexto de 40.960 tokens por peticion segun la configuracion del paquete. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-V-4.7-1B; arquitectura concreta no detallada en la informacion) |
| Parametros totales | ~1B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) y programas `.loom` + `weights.loom` (paquete Loom) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MiniCPM-V-4.7-1B ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de empaquetado: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF `MiniCPM-V-4_7-1B-Q4_K_M.gguf` del repositorio `openbmb/MiniCPM-V-4.7-1B-gguf` (revision `e81247f`), compilados contra ROCm/hrx-system (commit `4804a0259e`) con backports del runtime.

El paquete incluye `model.json` y `model.json.lock` (tarjeta y ficheros fuente fijados con verificacion sha256 por `loom-fetch`), los programas generados en `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medicion. La tarjeta indica que el runtime es un borrador: la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con 1 peticion concurrente y un maximo de 4.096 tokens de salida (preset `max_tokens`).
- Tool calling: estado indeterminado ("not determined").
- Razonamiento / thinking: estado indeterminado; "reasoning effort" no aplica.
- Decodificacion especulativa: no aplica en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream (MiniCPM-V) si la tiene.
- Entrada/salida de audio: no aplica.
- Muestreo (sampling): estado indeterminado.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistente de chat local en hardware AMD: el paquete expone un endpoint OpenAI-compatible con 40.960 tokens de contexto, adecuado para prototipos de conversacion multi-turno en un Ryzen AI Max+ 395 sin depender de la nube.
- Evaluacion de la pila Loom/ROCm: util para desarrolladores que quieran probar el runtime `loom-serve` y la generacion de paquetes con `loom-port` sobre GPUs AMD gfx1151 antes de que las versiones estables de hrx-loom lo soporten.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/openbmb-MiniCPM-V-4.7-1B-loom` permite desplegar el modelo desde el gestor de Lemonade una vez que el runtime compatible este disponible.
- Procesamiento de documentos largos de texto: con 40.960 tokens de contexto y hasta 4.096 tokens de salida, puede emplearse en resumenes o extraccion de informacion sobre textos extensos (sin vision, ya que Loom no soporta imagen en este paquete).
- Banco de pruebas de correctitud: las gates de `loom-benchmark` (`golden`, `kl`, `consistency`, `sampling`, `logits`, etc.) permiten comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como caso de validacion del runtime.
- Inferencia de bajo consumo en equipos de sobremesa: al ser un modelo de ~1B en Q4_K_M, el paquete es candidato para ejecucion local en un equipo con GPU integrada AMD, con fines de prototipado y pruebas de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir", y todas las gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion; al tratarse de un modelo de ~1B en Q4_K_M, el peso del checkpoint es reducido, pero no se proporciona cifra concreta.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con dispositivo `amdgpu://` y `--pool_backing=fixed`.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado al runtime Loom sobre ROCm y no se mencionan otras GPU.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit de `loom-port` con Bazel) y Lemonade (`lemonade pull`). No se indica soporte de vLLM, llama.cpp u Ollama para este paquete.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a medir.
- Ajuste de rendimiento documentado: `completion_spin_ns=4294967295` activa espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo); es el ajuste usado en las mediciones de la tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| openbmb/MiniCPM-V-4.7-1B-gguf (base) | ~1B | no disponible | GGUF (llama.cpp) | MIT (segun este paquete) | Modelo original con soporte de imagen; referencia de correctitud |
| loom-draft/openbmb-MiniCPM-V-4.7-1B-loom | ~1B | 40.960 tokens | Loom (`.loom`) | MIT | Runtime en borrador; sin vision en Loom |
| Alternativas de ~1B multimodal | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables |

No se dispone de informacion sobre otros modelos comparables en la busqueda realizada; la unica comparacion documentada es frente al propio checkpoint GGUF ejecutado en llama.cpp, cuyas mediciones aun no se han registrado.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de `loom-port` `40c6eb6cf9` y hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; hay que compilar `loom-serve` desde ese commit.
- Sin soporte de imagen en Loom: aunque el modelo upstream es multimodal, la entrada de imagen no esta soportada en este paquete.
- Correctitud no verificada: ninguna gate de correctitud tiene evidencia registrada ("not yet re-measured"); no hay garantia medida de equivalencia con llama.cpp.
- Rendimiento no medido: no hay datos de latencia ni throughput en Strix Halo.
- Tool calling, razonamiento y sampling en estado indeterminado ("not determined").
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada; al ser un modelo de ~1B, cabe esperar limitaciones propias de su escala, pero no hay datos especificos.
- Licencia MIT declarada en la tarjeta del paquete; conviene verificar la licencia del checkpoint upstream antes de uso comercial.
- El contenido de la busqueda web no aporta informacion tecnica relevante (los resultados corresponden a productos no relacionados con el runtime Loom de AMD).

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/loom-draft/openbmb-MiniCPM-V-4.7-1B-loom
- Modelo base GGUF: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-gguf
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
