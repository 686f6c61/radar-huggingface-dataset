# loom-draft/unsloth-gemma-4-E4B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-E4B-it-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `gemma-4-E4B-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-4-E4B-it-GGUF`, que a su vez deriva del modelo Gemma 4 E4B instruct de Google. El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) contra el runtime `ROCm/hrx-system`.

El objetivo no es un modelo nuevo, sino un artefacto de despliegue: empaquetar el GGUF original para ejecutarlo en el runtime Loom sobre GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Es relevante porque demuestra el flujo de portado de modelos GGUF a un runtime alternativo a llama.cpp sobre hardware AMD con memoria unificada, y porque expone el estado de madurez de ese ecosistema.

El modelo subyacente es un Gemma 4 E4B instruct de tipo multimodal (pipeline `image-text-to-text`), cuantizado en UD-Q4_K_XL, con una ventana de contexto de 40.960 tokens por peticion segun la configuracion del paquete. El repositorio ocupa 0,0 GB y acumula 121 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; el paquete no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, formato Unsloth Dynamic) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`gemma-4-E4B-it-UD-Q4_K_XL.gguf`) empaquetado en artefactos Loom (`weights.loom`, `program/*.loom`) |
| Modelo base | `unsloth/gemma-4-E4B-it-GGUF` (commit `bfc15c3`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API expuesta | `/v1/chat/completions` estilo OpenAI |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento del modelo base Gemma 4 E4B en la documentacion proporcionada. El paquete Loom no altera los pesos: el README indica explicitamente que se parte del checkpoint GGUF "sin modificar" `gemma-4-E4B-it-UD-Q4_K_XL.gguf` de Unsloth.

Lo que si describe el paquete es la capa de ejecucion: `loom-port` genera programas `.loom` (kernels y grafo de ejecucion) a partir de `llm_config.json` y del tokenizador, y `loom-serve` los sirve sobre `amdgpu://`. La generacion se hizo con la revision `85a695125d` de `loom-port`, compilada contra `ROCm/hrx-system` en `cffb8e5e85` con backports de runtime. El paquete incluye `info.json` con mediciones y evidencias de gates, y `REPORT.md` con el metodo de medida.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno.
- El modelo base Gemma 4 E4B es multimodal (imagen y audio segun el pipeline `image-text-to-text`), pero el runtime Loom no soporta entrada de imagen ni de audio: ambas capacidades quedan desactivadas en este paquete.
- Tool calling / function calling: estado "no determinado" en la tabla de features del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el campo `reasoning effort` figura como no aplicable.
- Decodificacion especulativa: no aplicable en esta configuracion.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI en `127.0.0.1:8080`, de modo que un cliente existente puede apuntar a `loom-serve` sin cambiar el codigo de integracion.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto se pueden enviar contratos, informes o ficheros de codigo extensos en una sola peticion, util en entornos con requisitos de privacidad donde no se quiere salir a la nube.
- Evaluacion del runtime Loom frente a llama.cpp: el paquete incluye gates de correctitud (`golden`, `compare`, `kl`, `sampling`, `logits`) pensados para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de asistentes conversacionales en una APU: al ejecutarse sobre memoria unificada de Ryzen AI Max+ 395, permite levantar un asistente en un equipo compacto sin GPU dedicada.
- Integracion en pipelines de generacion de texto por lotes: la API HTTP permite encadenar peticiones desde scripts o workers, aunque la concurrencia esta limitada a una peticion simultanea.
- Banco de pruebas para portado de modelos GGUF: `loom-port` y `loom-fetch` documentan el flujo completo (descarga con verificacion sha256, generacion de programas, servido), reutilizable para otros checkpoints GGUF.
- Uso como base para fine-tuning o cuantizaciones alternativas: al estar bajo licencia MIT y apoyarse en un GGUF publico de Unsloth, sirve de referencia para comparar variantes cuantizadas del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo "no se han vuelto a medir" y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion; el checkpoint es un GGUF UD-Q4_K_XL de un modelo E4B, por lo que el peso en memoria es reducido, pero no se publica cifra concreta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada y dispositivo `amdgpu://`.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra el backend ROCm/hrx-system de AMD.
- Opciones de despliegue:
  - `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
  - Lemonade (`lemonade pull loom-draft/unsloth-gemma-4-E4B-it-loom`), aunque el README advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Latencia y throughput: no disponibles; el README remite a `REPORT.md` e `info.json`, pero no incluye cifras en la tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-E4B-it-loom` | no disponible (base Gemma 4 E4B) | 40.960 tokens | Loom (`.loom` + `weights.loom`) | MIT | Runtime Loom sobre AMD; sin gates re-medidos |
| `unsloth/gemma-4-E4B-it-GGUF` | no disponible | no disponible | GGUF (UD-Q4_K_XL) | no disponible | Checkpoint de origen, sin modificar; ejecutable con llama.cpp |
| `google/gemma-4-E4B-it` | no disponible | no disponible | safetensors (presumible) | no disponible | Modelo base original de Google; incluye vision y audio |

La comparativa se limita a los tres artefactos citados en la documentacion del paquete; no se dispone de datos de rendimiento que permitan ordenarlos por calidad.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de `ROCm/hrx-system` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud: todos los gates figuran como "not yet re-measured", por lo que no hay validacion publicada frente a llama.cpp en esta configuracion.
- Capacidades del modelo base perdidas: la entrada de imagen y de audio no esta soportada por Loom, aunque el modelo subyacente si las tenga.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir que funcionen en produccion sin probarlos.
- Concurrencia limitada a una peticion simultanea, lo que restringe el uso como servicio multiusuario.
- Salida maxima de 4.096 tokens por peticion, menor que la ventana de contexto de 40.960 tokens.
- Licencia MIT declarada en la tarjeta del paquete; no se detallan las condiciones de la licencia del modelo base Gemma 4, que conviene verificar antes de uso comercial.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-E4B-it-loom
- Checkpoint base: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Herramienta de portado: https://github.com/loom-fun/loom-port
- Revision de loom-port usada: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
