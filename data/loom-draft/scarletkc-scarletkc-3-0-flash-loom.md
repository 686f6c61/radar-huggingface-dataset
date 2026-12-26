# loom-draft/ScarletKc-ScarletKc-3.0-Flash-loom

## Resumen

ScarletKc-ScarletKc-3.0-Flash-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF no modificado `ScarletKc/ScarletKc-3.0-Flash-GGUF`, en su variante `ScarletKc-3.0-Flash-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` a partir del commit `85a695125d`, compilada contra ROCm/hrx-system `cffb8e5e85`, sin bucle de LLM en la generacion.

Su relevancia es acotada pero concreta: ofrece una via de ejecucion del modelo base sobre GPUs AMD mediante el stack Loom, con un endpoint compatible con OpenAI (`/v1/chat/completions`), una ventana de 40.960 tokens por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida fijado por el preset. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad generado automaticamente a partir del GGUF original.

La ficha debe leerse con cautela: el propio autor advierte de que se trata de un runtime en estado de borrador, que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y que la mayoria de las puertas de correccion y las mediciones de rendimiento en Strix Halo estan pendientes de re-medicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del checkpoint GGUF `ScarletKc/ScarletKc-3.0-Flash-GGUF`; no se detalla en la informacion disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json` y `model.json.lock` |

Otras especificaciones operativas declaradas: concurrencia de 1 peticion, `max_tokens` de 4.096 en el preset, API estilo OpenAI, decodificacion especulativa no aplicable, entrada de audio no aplicable y entrada de imagen no soportada por Loom (aunque el modelo upstream si la tiene).

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del checkpoint base: no se indican tipo de transformer, numero de capas, dimensiones, atencion, ni si emplea mezcla de expertos. Tampoco hay datos sobre el entrenamiento del modelo original: numero de tokens, composicion del dataset, fases de RLHF o DPO, o tecnicas de alineacion.

Lo que si se documenta es la tuberia de generacion del paquete Loom. `loom-port` (commit `85a695125d`) compila el GGUF `ScarletKc-3.0-Flash-Q4_K_M.gguf` (revision `f4cda12` del repositorio `ScarletKc/ScarletKc-3.0-Flash-GGUF`) a programas `.loom` especificos para AMD Strix Halo (`gfx1151`), con kernels generados y verificables. La generacion se hizo con `loom-port` en solitario, sin LLM en el bucle, y el paquete incluye un `model.json.lock` con los ficheros fuente fijados por sha256 que `loom-fetch` comprueba en la descarga. El campo `loom-skills` y la version de `hrx-loom` figuran como desconocidos en la tarjeta; el generador de tarjeta es `7742274` y el esquema de tarjeta es `loom-card/3`.

## Capacidades

- Generacion de texto conversacional mediante endpoint HTTP compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con 4.096 tokens maximos de salida por preset.
- Concurrencia de 1 peticion simultanea; el gate `consistency` (salida identica en peticiones concurrentes frente a aisladas) esta pendiente de re-medicion.
- Tool calling / function calling: estado "no determinado" en la tarjeta; el gate `agent` (bucle multi-turno de tool calling) existe pero no tiene ejecucion registrada.
- Razonamiento / thinking mode y esfuerzo de razonamiento: estado "no determinado"; existe el gate `agent_think_off` para el bucle de tool calling con thinking desactivado.
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "no determinado"; el gate `sampling` esta pendiente de re-medicion.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si dispone de ella; el gate `vision` compara la entrada de imagen frente a llama.cpp con el mismo proyector.
- Entrada y salida de audio: no aplicable.
- Capacidades multilingues: no disponibles como dato explicito, pero el modelo base tiene entrada de imagen, lo que sugiere un modelo multimodales; el listado de idiomas no se documenta.

## Casos de uso

- Servicio de chat local sobre GPU AMD Strix Halo: el paquete se sirve con `loom-serve --device=amdgpu://` y expone un endpoint OpenAI; permite integrar el modelo en aplicaciones existentes que ya hablan el esquema `/v1/chat/completions` sin adaptadores propios.
- Asistente de documentos largos en local: los 40.960 tokens de contexto permiten procesar articulos tecnicos, contratos o informes de decenas de paginas en una sola peticion, con la ventaja de no depender de nube.
- Prototipado de agentes con tool calling: el paquete incluye gate `agent` para validar el bucle multi-turno de herramientas y la reutilizacion de historial; aunque el estado sea "no determinado", sirve como banco de pruebas para decidir si el upstream soporta el flujo antes de invertir en infraestructura.
- Evaluacion comparativa de runtimes AMD frente a llama.cpp: los gates `golden`, `compare`, `kl`, `sampling` y `decision` estan disenados para medir tokens codiciosos, log-probs top-5, divergencias y distribucion de primer token frente a la referencia de llama.cpp; util en proyectos que quieran cuantificar la fidelidad numerica de Loom.
- Despliegue en equipos con GPU integrada AMD: al usar cuantizacion Q4_K_M y memoria en pool fijo (`--pool_backing=fixed`), el paquete apunta a entornos donde no hay GPU NVIDIA y donde un modelo de tamano medio en 4 bits puede caber en VRAM compartida.
- Reproduccion de resultados de investigacion: `REPORT.md`, `info.json` y `model.json.lock` documentan comandos, versiones y valores exactos de cada medicion, lo que permite auditar o reproducir una comparativa de inferencia en una maquina equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que, para AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), los resultados de este paquete "no se han re-medido todavia", y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada. Una puerta sin ejecucion registrada no constituye evidencia.

| Benchmark | Estado | Valor |
|---|---|---|
| MMLU | No disponible | No disponible |
| HumanEval | No disponible | No disponible |
| GSM8K | No disponible | No disponible |
| Gates de correccion Loom vs llama.cpp | Pendiente de re-medicion | Sin evidencia registrada |

## Requisitos de hardware

- VRAM estimada: no disponible; la tarjeta no publica cifras de memoria del preset, solo el tipo de cuantizacion Q4_K_M y el uso de `--pool_backing=fixed` para reservar el pool por adelantado.
- GPU objetivo documentada: AMD Strix Halo (gfx1151), en concreto Ryzen AI Max+ 395; la linea de comandos usa `--device=amdgpu://?completion_spin_ns=4294967295`.
- GPU NVIDIA: no se menciona soporte en la informacion disponible.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull`). Ojo: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo aun; hay que compilar `loom-serve` desde el commit `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Descarga de artefactos: `loom-fetch huggingface:loom-draft/ScarletKc-ScarletKc-3.0-Flash-loom:chat --output=ScarletKc-3.0-Flash`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp en Strix Halo no se han re-medido.
- Opciones de despliegue alternativas (vLLM, TGI, Ollama, llama.cpp): no documentadas para este paquete; el GGUF upstream puede ser usado por herramientas que acepten GGUF, pero el port Loom es especifico de AMD.

## Comparativa con modelos similares

| Aspecto | ScarletKc-ScarletKc-3.0-Flash-loom | ScarletKc/ScarletKc-3.0-Flash-GGUF (origen) | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Naturaleza | Paquete Loom (programas `.loom` + tarjeta) | Checkpoint GGUF Q4_K_M | Runtime generico sobre el mismo GGUF |
| Contexto declarado | 40.960 tokens por peticion | No disponible | No disponible en la informacion |
| Concurrencia | 1 peticion | No disponible | No disponible |
| GPU objetivo | AMD gfx1151 (Strix Halo) | No especifica | No especifica |
| Correccion frente a referencia | Gates pendientes de re-medicion | Es la referencia | Es la referencia |
| Soporte de imagen | No soportado por Loom (upstream si) | Segun el autor, con proyector | Si (gate `vision` con el mismo proyector) |
| Licencia | MIT | MIT (hereda del repositorio base) | MIT |
| Madurez | Runtime en borrador | Modelo base | Runtime estable |

No hay datos de rendimiento ni de parametros que permitan comparar con otras familias de modelos del mismo tamano; no disponible.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no sirven las `.loom` generadas con `loom-port` `85a695125d`; hay que compilar `loom-serve` desde ese commit con flags especificos.
- Ninguna de las puertas de correccion tiene evidencia registrada: no hay mediciones de `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits` ni `decision` en Strix Halo.
- Rendimiento no medido: no se han re-medido los resultados frente a llama.cpp en gfx1151.
- Tool calling, razonamiento y muestreo figuran como "no determinado"; no se debe asumir que funcionen en produccion.
- Sin soporte de imagen en Loom, aunque el modelo upstream (que aparentemente es multimodal por la referencia al proyector) si lo tenga.
- Concurrencia limitada a 1 peticion y maximo de 4.096 tokens de salida por peticion, insuficientes para pipelines de alto throughput.
- Riesgo de alucinacion: no evaluado; no hay datos de evaluacion de calidad, por lo que se recomienda validar las salidas antes de usarlas en produccion.
- Idiomas soportados no documentados; se debe verificar que el idioma de destino este bien cubierto antes de desplegar.
- Licencia MIT permite uso comercial y modificacion, pero al ser un port derivado del modelo base, se recomienda revisar los terminos del repositorio `ScarletKc/ScarletKc-3.0-Flash-GGUF` y, si aplica, del modelo original, que no se documentan aqui.
- Las advertencias de dependencia de revision: dependencia de un commit concreto (`cffb8e5e85`), de una version de `loom-port` y de un modelo base en revision `f4cda12`; conviene fijar los hashes (lo hace `model.json.lock`) para reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ScarletKc-ScarletKc-3.0-Flash-loom
- Modelo base en Hugging Face: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF
- Cliente `hrx-loom` 0.3.0: https://pypi.org/project/hrx-loom/ (instalacion con `pipx install "hrx-loom[hf]==0.3.0"`)
- Lemonade (servidor de modelos): https://lemonade-server.ai/docs/guide/install/
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit usado de `loom-port`: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Los resultados de busqueda web devuelven unicamente el producto Loom de grabacion de video (`loom.com`, `loom.fr`) y la integracion de Loom en Atlassian; no estan relacionados con este paquete y no aportan informacion tecnica adicional sobre el modelo.
