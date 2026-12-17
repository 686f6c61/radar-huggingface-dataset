# loom-draft/aimeri-Qwen4-35B-A3B-heretic-uncensored-loom

## Resumen

`loom-draft/aimeri-Qwen4-35B-A3B-heretic-uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `aimeri/Qwen4-35B-A3B-heretic-uncensored-GGUF`, en su variante `Q4_K_M`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero: es un artefacto de portabilidad que traduce un GGUF ya existente a un formato ejecutable por el runtime Loom sobre GPUs AMD (ROCm/hrx-system), con foco declarado en el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente, por nomenclatura, corresponde a la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos (arquitectura MoE), en una variante "heretic-uncensored" que implica un ajuste fino orientado a eliminar rechazos de seguridad. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de 1 peticion.

Su relevancia es acotada pero especifica: permite ejecutar un MoE de 35B en hardware AMD integrado sin depender de llama.cpp, aunque el propio autor advierte de que se trata de un runtime en borrador (draft) que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir, y de que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura A3B del modelo base; no detallada en la informacion disponible) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Decodificacion especulativa | No aplicable |
| Tool calling | No determinado |
| Razonamiento / thinking | No determinado |
| Esfuerzo de razonamiento | No determinado |
| Muestreo | No determinado |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de lo que sugiere su nombre: un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. El sufijo "heretic-uncensored" indica un ajuste fino destinado a reducir los rechazos del modelo, pero no se aportan detalles del procedimiento.

Lo que si esta documentado es la capa de portabilidad: el paquete se genera con `loom-port` (commit `c78994a957`), compilado contra ROCm/hrx-system `4804a0259e` con backports de runtime propios. Los programas `.loom` se generan de forma automatica a partir del GGUF sin intervencion de un LLM en el bucle. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y un `REPORT.md` con el metodo de medicion. El esquema de tarjeta es `loom-card/3` y el generador de tarjeta es `7742274`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Esfuerzo de razonamiento configurable: estado "no determinado".
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Decodificacion especulativa: no aplicable en este paquete.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Strix Halo: el paquete esta orientado explicitamente al APU AMD Ryzen AI Max+ 395 (gfx1151), de modo que un equipo con ese chip puede servir un MoE de 35B en cuantizacion Q4_K_M sin GPU dedicada, usando `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`.
- Procesamiento de documentos largos: los 40.960 tokens de contexto permiten resumir, extraer datos o responder preguntas sobre contratos, informes o codigo de varios miles de lineas en una sola peticion.
- Generacion de codigo en local con fines de prototipado: el modelo base es de proposito general y la variante "uncensored" reduce rechazos en tareas de analisis de codigo o seguridad; conviene validar primero la puerta `golden` frente a llama.cpp antes de usarlo en pipelines.
- Evaluacion de runtimes alternativos: el paquete sirve como banco de pruebas para comparar Loom frente a llama.cpp sobre el mismo GGUF, con puertas de correccion definidas (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`).
- Integracion via API OpenAI: el endpoint `/v1/chat/completions` permite conectar el modelo a clientes y frameworks que ya hablan el protocolo de OpenAI, sin adaptadores adicionales.
- Experimentacion con modelos sin filtros de seguridad: la variante "heretic-uncensored" esta pensada para investigacion sobre comportamiento de modelos y evaluacion de sesgos, no para despliegue orientado al publico sin supervision.
- Servicio de un solo usuario en estacion de trabajo: con concurrencia de 1 peticion y `completion_spin_ns=4294967295` para espera activa de completions en GPU, encaja en escenarios de uso individual mas que en servidores multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia orientativa, un MoE de 35B en Q4_K_M suele requerir del orden de 20-22 GB de pesos, pero el paquete no publica cifra medida.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un APU con memoria unificada.
- GPU recomendadas: no se listan A100, H100 ni RTX 4090 en la documentacion; el runtime es ROCm/hrx-system y el dispositivo se selecciona con `--device=amdgpu://`.
- Cabe en GPU de consumo: no confirmado; el foco es un APU con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue:
  - `loom-serve` con `hrx-loom[hf]==0.3.0` (aunque la tarjeta advierte de que esa version publicada no puede servir estos programas y hay que compilar `loom-serve` desde el commit de `loom-port` `c78994a957`).
  - Lemonade (`lemonade pull loom-draft/aimeri-Qwen4-35B-A3B-heretic-uncensored-loom`), con la misma advertencia de version.
  - `loom-fetch` para descargar el paquete desde Hugging Face.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` (espera activa de completions en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de la misma categoria (MoE de ~35B con ~3B activos, cuantizacion Q4_K_M, contexto de ~40k).

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento publicado |
|---|---|---|---|---|---|
| aimeri-Qwen4-35B-A3B-heretic-uncensored-loom | 35B totales / 3B activos | 40.960 tokens | MIT | Loom (`.loom`) sobre ROCm | No disponible |
| aimeri/Qwen4-35B-A3B-heretic-uncensored-GGUF (modelo base) | 35B totales / 3B activos | no disponible | MIT (segun este paquete) | GGUF | No disponible |
| Alternativas MoE de ~30-35B con ~3B activos | no disponible | no disponible | no disponible | GGUF / safetensors | No disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables; cualquier comparacion numerica seria especulativa.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit con Bazel.
- Sin evidencia de correccion: todas las puertas de correccion aparecen como "not yet re-measured"; no hay prueba registrada de que la salida coincida con la de llama.cpp en tokens greedy, log-probs, tool calls ni consistencia concurrente.
- Tool calling, razonamiento y muestreo sin determinar: la tarjeta marca estos campos como "?" o "not determined", lo que impide asumir su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion: no apto para servidores multiusuario sin capa de encolado.
- Sin vision: aunque el modelo upstream soporta imagen, Loom no la soporta en este paquete.
- Modelo "uncensored": la variante heretic reduce los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o inexacto sin filtros. Requiere supervision humana y politicas de uso claras.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al tratarse de un ajuste fino sobre un modelo base sin datos de alineamiento documentados, el riesgo es desconocido.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base y el ajuste "heretic" pueden tener condiciones adicionales no reflejadas en esta tarjeta; conviene verificar la licencia del repositorio `aimeri/Qwen4-35B-A3B-heretic-uncensored-GGUF`.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en comunidad ni de validacion independiente.
- Fecha de creacion 2026-12-17: el artefacto es muy reciente y no ha sido contrastado por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/aimeri-Qwen4-35B-A3B-heretic-uncensored-loom
- Modelo base (GGUF): https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
