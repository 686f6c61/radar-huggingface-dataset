# loom-fun/SenseNova-U1.6-MoT-R9700-loom

## Resumen

SenseNova-U1.6-MoT-R9700-loom es un paquete de despliegue en formato Loom que empaqueta el checkpoint de safetensors sin modificar de sensenova/SenseNova-U1.6-8B-MoT, un modelo de 8.000 millones de parametros con arquitectura Mixture of Transformers (MoT) orientado a generacion y edicion de imagenes y a respuesta de preguntas visuales. Lo publica el usuario loom-fun dentro del ecosistema Loom, un stack de inferencia para GPUs AMD (ROCm) que compila programas `.loom` y una tarjeta `model.json` para servir el modelo con `loom-serve`. El modelo base lo desarrolla SenseNova (SenseTime).

El interes practico del artefacto es la portabilidad: permite ejecutar el modelo en hardware AMD de consumo y profesional, concretamente en el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada y en la AMD Radeon AI PRO R9700 (gfx1201) de 32 GB de VRAM. El repositorio ocupa 6,4 GB y ofrece presets de generacion de imagen a 256x256 y 1024x1024, ademas de un preset de edicion de imagen a 1 megapixel con imagen de referencia.

La relevancia actual es que cubre el hueco de inferencia multimodal de difusion sobre ROCm fuera de CUDA, con mediciones publicadas frente a llama.cpp ROCm (aunque la model card deja las cifras de rendimiento sin rellenar en la tabla). La licencia es MIT, lo que facilita el uso comercial tanto del empaquetado como del checkpoint subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Transformers (MoT), segun el nombre del modelo base; detalles internos no disponibles |
| Parametros totales | 8B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; los presets Loom fijan pool de memoria, no cuantizacion declarada) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (8 shards, `model-00001-of-00008.safetensors`), empaquetado como programas `.loom` mas `model.json` |
| Tamano del repositorio | 6,4 GB |
| Libreria de inferencia | hrx-loom (version 0.3.0 para gfx1151, 0.2.0 para gfx1201) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151), AMD Radeon AI PRO R9700 32 GB (gfx1201) |
| Pipeline | image-to-image (con variantes text-to-image y edicion) |

## Arquitectura y entrenamiento

El modelo base es SenseNova-U1.6-8B-MoT, un modelo multimodal de 8.000 millones de parametros cuya denominacion "MoT" indica una arquitectura Mixture of Transformers, un esquema de mezcla de expertos aplicado a bloques transformer. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El artefacto publicado no reentrena ni modifica pesos: es un empaquetado de despliegue generado con el flujo loom-skills que traduce el checkpoint original a programas `.loom` y una tarjeta `model.json`. Los presets fijan hiperparametros de muestreo concretos: guidance en 1, schedule shift en 3 y 50 pasos Euler, tanto para generacion como para edicion. La gestion de memoria se controla con `--pool_backing` (fixed o elastic) y con presupuestos explicitos, como 64 GiB en Strix Halo o 32 GB en la R9700.

## Capacidades

- Generacion de imagenes a partir de texto: presets de 256x256 y 1024x1024 con prompt textual.
- Edicion de imagen image-to-image: preset `edit-1mp` que acepta una imagen de referencia de 1024x1024 y una instruccion de edicion.
- Respuesta de preguntas visuales (visual question answering), segun las etiquetas del repositorio.
- Servicio por API HTTP compatible con el endpoint `/v1/images/generations`, con salida en `b64_json`.
- Control de semilla (`seed`) para reproducibilidad de generaciones.
- Soporte multilingue limitado a ingles y chino en prompts.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de ilustraciones para prototipado de producto: con el preset `image-1mp` se obtienen imagenes de 1024x1024 en un solo paso de peticion, adecuadas para maquetas y pruebas de concepto en equipos que trabajan sobre estaciones AMD.
- Edicion iterativa de imagenes de referencia: el preset `edit-1mp` permite enviar una imagen de 1024x1024 junto con una instruccion de cambio, util para variaciones de estilo o sustitucion de elementos en catalogos.
- Despliegue en estaciones de trabajo sin CUDA: al ejecutarse sobre Radeon AI PRO R9700 con ROCm, encaja en entornos corporativos que estandarizan hardware AMD y necesitan inferencia local de imagen.
- Inferencia en equipos compactos con memoria unificada: el preset de 64 GiB para Ryzen AI Max+ 395 permite servir generacion de imagen en un mini-PC sin GPU dedicada, con un unico pool de memoria.
- Automatizacion de pipelines de contenido: la API HTTP con `b64_json` y semilla fija facilita integrar la generacion en flujos batch reproducibles y en pruebas de regresion visual.
- Asistencia visual en aplicaciones en chino o ingles: las capacidades de VQA del modelo base permiten construir interfaces de descripcion de imagenes o respuesta a preguntas sobre capturas, siempre que el idioma del usuario sea uno de los dos soportados.
- Evaluacion comparativa de motores de inferencia: el paquete incluye un informe de cualificacion (REPORT.md) y una comparativa metodologica frente a llama.cpp ROCm, util para equipos que deciden entre ambos stacks.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa frente a llama.cpp ROCm (mismo GGUF, mismo runner y mismos prompts, con espera activa en Loom), pero todas las celdas de resultados estan sin rellenar (guiones y "not recorded"). No se han publicado cifras numericas de rendimiento en la informacion disponible.

| Metrica | llama.cpp | Loom | Margen | Roofline | % de roofline |
|---|---|---|---|---|---|
| decode tok/s, prompt corto | no disponible | no disponible | no disponible | no disponible | no disponible |
| decode tok/s, contexto 2k | no disponible | no disponible | no disponible | no disponible | no disponible |
| decode tok/s, contexto 32k | no disponible | no disponible | no disponible | no disponible | no disponible |
| prefill tok/s, documento 1k | no disponible | no disponible | no disponible | no disponible | no disponible |
| prefill tok/s, documento 8k | no disponible | no disponible | no disponible | no disponible | no disponible |
| prefill tok/s, documento 32k | no disponible | no disponible | no disponible | no disponible | no disponible |
| 4 streams, decode agregado | no disponible | no disponible | no disponible | no disponible | no disponible |
| decodificacion especulativa | n/a | n/a | n/a | n/a | n/a |

La metodologia declara que no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda descartada en ambos motores. Los margenes dentro de mas o menos el 3 % se consideran empate segun el ruido medido del mismo runner.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el preset para R9700 asume 32 GB y el de Strix Halo un presupuesto de servicio de 64 GiB sobre memoria unificada.
- GPU soportadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada).
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es un APU de portatil/compacto de gama alta; no se documenta soporte para GPUs de consumo discretas tipo RX 7900 o similares.
- Despliegue: `loom-serve` del paquete `hrx-loom` (version 0.3.0 en gfx1151, 0.2.0 en gfx1201), con `loom-fetch` para materializar presets. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de memoria: `--pool_backing=elastic` o `fixed`, `--parameter_mode=preload`, `--memory_bytes` para fijar el presupuesto y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU.
- Latencia y throughput: no disponibles; las tablas de rendimiento estan sin cumplimentar.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada. La unica comparacion documentada es frente a llama.cpp ROCm como motor de inferencia, no frente a otros modelos.

| Modelo | Parametros | Contexto | Licencia | Hardware | Rendimiento |
|---|---|---|---|---|---|
| SenseNova-U1.6-8B-MoT (via Loom) | 8B | no disponible | MIT | AMD gfx1151 / gfx1201 | no disponible |
| Alternativas de generacion de imagen de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no aporta cifras de rendimiento: la tabla frente a llama.cpp esta vacia, por lo que no se puede validar la ventaja declarada del stack Loom.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano para prompts ni para VQA.
- El artefacto es especifico de hardware AMD gfx1151 y gfx1201; no es portable a CUDA ni a otras GPUs sin reempaquetado.
- Dependencia de la libreria propietaria del ecosistema (`hrx-loom`) y de versiones concretas (0.3.0, 0.2.0); cambios de version pueden romper los presets.
- No hay informacion sobre sesgos, tasas de alucinacion ni filtros de seguridad del modelo base en la documentacion proporcionada.
- Riesgo de alucinacion visual y de fidelidad en edicion de imagen no cuantificado; conviene validacion humana en produccion.
- Aunque la licencia es MIT, el uso comercial del modelo base SenseNova deberia verificarse contra la licencia original del repositorio `sensenova/SenseNova-U1.6-8B-MoT`, no solo contra la del empaquetado.
- El modelo se distribuye como base_model finetune, pero el empaquetado no modifica pesos; cualquier ajuste fino adicional requeriria volver al checkpoint original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/SenseNova-U1.6-MoT-R9700-loom
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Repositorio del sistema Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Informe de medicion (REPORT.md): incluido en el repositorio, seccion "AMD Ryzen AI Max+ 395 Strix Halo (gfx1151)"
