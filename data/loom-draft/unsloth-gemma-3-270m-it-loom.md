# loom-draft/unsloth-gemma-3-270m-it-loom

## Resumen

`loom-draft/unsloth-gemma-3-270m-it-loom` es un paquete de despliegue para el runtime AMD Loom, generado a partir del checkpoint GGUF sin modificar `unsloth/gemma-3-270m-it-GGUF` (cuantizacion UD-Q4_K_XL). No es un modelo nuevo: es una reempaquetadura del modelo Gemma 3 270M instruction-tuned de Google en el formato `.loom` (programas y `model.json`), producida con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El objetivo es servir el modelo sobre GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante una API compatible con OpenAI (`/v1/chat/completions`). El interes practico esta en validar la cadena de herramientas Loom sobre un modelo pequeno y rapido de 270 millones de parametros, no en las capacidades del modelo en si.

El paquete se publica como runtime en borrador: segun la model card, las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, segun el modelo base; detalles no disponibles en la ficha) |
| Parametros totales | 270 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de paquete Loom (`weights.loom`, `program/*.loom`, `tokenizer.json`, `llm_config.json`, `model.json`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Version de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 270M instruction-tuned de Google, del que esta ficha no aporta detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO): toda esa informacion corresponde a la documentacion oficial de Gemma 3 y no aparece en la informacion proporcionada. La cuantizacion aplicada es UD-Q4_K_XL, una variante de cuantizacion dinamica de Unsloth.

La contribucion de este repositorio es el artefacto de despliegue: `loom-port` (commit `bbb57cca9b`) genera programas `.loom` y kernels a partir del GGUF, compilados contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El paquete incluye `model.json` con hashes sha256 de los ficheros fuente, `info.json` con medidas y evidencia de puertas, y `REPORT.md` con el procedimiento de medicion. No se ha modificado el checkpoint original.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI.
- Contexto de hasta 32.768 tokens por peticion.
- Salida maxima de 4.096 tokens.
- Tool calling: no aplicable segun la model card.
- Razonamiento / modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo: estado no determinado en la model card.
- Multilingue: no disponible.

## Casos de uso

- Validacion del runtime Loom en AMD Strix Halo: servir el modelo con `loom-serve --device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed` y comprobar la paridad con llama.cpp mediante las puertas `golden`, `compare` y `kl`. Es el uso principal declarado del paquete.
- Pruebas de integracion con Lemonade: el flujo `lemonade pull loom-draft/unsloth-gemma-3-270m-it-loom` permite verificar el soporte de paquetes Loom en el cliente, aunque la model card advierte de que la version publicada aun no puede servirlos.
- Clasificacion y etiquetado de texto corto: con 270M parametros y una ventana de 32k, el modelo es adecuado para tareas de baja latencia como categorizacion de tickets o extraccion de campos en lotes, siempre que la precision exigida no sea alta.
- Generacion de texto auxiliar en local: redaccion de respuestas breves o resumenes en entornos con GPU AMD donde no se quiere depender de servicios en la nube.
- Banco de pruebas de cuantizacion: comparar la salida greedy y las probabilidades top-5 del GGUF UD-Q4_K_XL frente a la referencia de llama.cpp en documentos de 1k a 32k tokens.
- Pruebas de regresion de kernels: ejecutar `kernel_tests` y `consistency` para validar kernels generados frente a implementaciones de referencia antes de portar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; por el tamano del modelo (270M en Q4_K_XL) cabe holgadamente en cualquier GPU con unos pocos GB, pero no se da cifra oficial.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para el backend AMD Loom.
- Despliegue: `loom-serve` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`), o compilacion desde el commit `bbb57cca9b` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. Lemonade como cliente, con la salvedad de que la version publicada aun no sirve estos programas.
- Descarga de artefactos: `loom-fetch huggingface:loom-draft/unsloth-gemma-3-270m-it-loom:chat --output=gemma-3-270m-it`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-270m-it-loom` | 270M | 32.768 | MIT | Loom (`.loom`) sobre AMD | Borrador, sin mediciones |
| `unsloth/gemma-3-270m-it-GGUF` | 270M | 32.768 | MIT (heredada) | GGUF, llama.cpp | Modelo base |
| Gemma 3 270M IT (Google) | 270M | 32.768 | Gemma Terms of Use | safetensors / varios | Publicado por Google |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: ninguna puerta de calidad (`golden`, `compare`, `kl`, `consistency`, etc.) tiene medicion registrada en Strix Halo; no hay garantia verificada de paridad con llama.cpp.
- Concurrencia limitada a 1 peticion simultanea.
- Sin tool calling, sin modo thinking, sin vision ni audio; el muestreo no esta determinado.
- Modelo de 270M parametros: riesgo alto de alucinacion y baja fiabilidad en tareas de razonamiento complejo o conocimiento factual.
- Idiomas soportados no declarados en la ficha; no asumir cobertura multilingue sin verificar el modelo base.
- La licencia MIT del paquete no sustituye necesariamente a los terminos del modelo base Gemma 3; conviene revisar las condiciones de uso de Google antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes; sin senales de mantenimiento ni comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-270m-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-3-270m-it-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
