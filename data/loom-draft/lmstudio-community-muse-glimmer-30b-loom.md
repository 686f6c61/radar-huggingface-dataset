# loom-draft/lmstudio-community-Muse-Glimmer-30B-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Muse-Glimmer-30B-KQuant-17GB-Q4_K_M.gguf` de `lmstudio-community/Muse-Glimmer-30B-GGUF`. El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `c78994a957`), sin intervención de un LLM en el proceso, contra ROCm/hrx-system `4804a0259e`. Su objetivo es servir el modelo original sin modificarlo en el runtime Loom sobre GPUs AMD, en concreto el SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente, Muse-Glimmer-30B, es un modelo de ~30.000 millones de parámetros en cuantización Q4_K_M (fichero de ~17 GB) con una ventana de contexto configurada de 40.960 tokens por petición y un máximo de 4.096 tokens de salida. La relevancia de este repositorio es de infraestructura, no de modelado: demuestra la compilación de kernels y programas Loom para un GGUF concreto y publica un conjunto de puertas de corrección (kernel_tests, golden, compare, kl, vision, consistency, agent, sampling, logits, decision) que, en el momento de la publicación, aparecen todas como "not yet re-measured" para Strix Halo.

Es un paquete en estado de borrador: la propia model card advierte de que los programas proceden de un runtime draft y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos; hace falta compilar `loom-serve` desde el mismo commit de loom-port. El tamaño del repositorio en Hugging Face figura como 0,0 GB y no hay descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint base Muse-Glimmer-30B; no se describe en la model card) |
| Parametros totales | ~30B (deducido del nombre del checkpoint; no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint KQuant de ~17 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `weights.loom` para el runtime Loom) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, composición del dataset, número de tokens, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo que sí documenta es la cadena de herramientas del paquete: los programas `.loom` y `weights.loom` se generan con `loom-port` a partir del GGUF `Muse-Glimmer-30B-KQuant-17GB-Q4_K_M.gguf` (revisión `c34cb73` del repo `lmstudio-community/Muse-Glimmer-30B-GGUF`), compilados contra ROCm/hrx-system `4804a0259e` con backports de runtime de loom-port.

El repositorio incluye `tokenizer.json`, `llm_config.json` (la configuración desde la que se generaron los programas), `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `info.json` con las mediciones y evidencias de las puertas, y `REPORT.md` con el detalle de cómo se midió cada valor. La versión de esquema de tarjeta es `loom-card/3` y el generador de tarjeta es `7742274`; las versiones de loom-skills y hrx-loom figuran como desconocidas.

## Capacidades

- Generación de texto conversacional mediante una API compatible con OpenAI: `POST /v1/chat/completions`.
- Contexto de 40.960 tokens por petición, con un límite de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia limitada a 1 petición simultánea.
- Tool calling: estado "not determined" en la tabla de características del paquete.
- Razonamiento / thinking: marcado como "not applicable" en el paquete Loom (no se expone modo de razonamiento).
- Esfuerzo de razonamiento (reasoning effort): "not applicable".
- Decodificación especulativa: "not applicable" en este paquete.
- Entrada de imagen: no soportada por Loom, aunque la model card indica que el modelo original sí la tiene.
- Entrada/salida de audio: "not determined".
- Muestreo (sampling): "not determined".
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` o Lemonade en un Ryzen AI Max+ 395 (gfx1151), ofreciendo un endpoint compatible con OpenAI en `127.0.0.1:8080` para integrarlo en aplicaciones locales sin depender de la nube.
- Evaluación de la pila Loom frente a llama.cpp: las puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`) permiten comparar token a token y distribuciones de probabilidad del runtime Loom contra la referencia de llama.cpp sobre el mismo GGUF, lo que sirve para validar kernels generados antes de adoptar el runtime.
- Prototipado de asistentes con documentos largos: la ventana de 40.960 tokens permite pasar informes, contratos o documentación técnica completos en una sola petición, siempre que se respete el límite de 4.096 tokens de respuesta.
- Integración en pipelines de CI para verificación de runtimes: los scripts de `gates.sh` y el `REPORT.md` permiten reproducir las mediciones y detectar regresiones en la generación de kernels o en la fidelidad numérica respecto a la referencia.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sobre hardware AMD y con licencia MIT, encaja en escenarios donde los datos no pueden salir de la máquina, como análisis de documentación interna o borradores de texto.
- Banco de pruebas para el ecosistema Loom: el paquete actúa como caso de estudio para desarrolladores que quieran portar otros GGUF a Loom, ya que documenta las versiones exactas de las herramientas, los comandos de compilación y la estructura de ficheros esperada.
- Experimentación con cuantización Q4_K_M en 17 GB: útil para medir el compromiso entre calidad y memoria en un modelo de ~30B antes de decidir una cuantización definitiva para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de corrección figuran como "not yet re-measured". Tampoco hay datos de throughput ni latencia.

## Requisitos de hardware

- El checkpoint en cuantización Q4_K_M ocupa ~17 GB, por lo que la inferencia requiere al menos ese espacio de memoria más la sobrecarga del runtime y del contexto (40.960 tokens de ventana).
- Hardware objetivo declarado: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete está generado para el backend ROCm/hrx-system.
- GPU dedicadas: no disponible; la model card no menciona compatibilidad con GPUs AMD discretas ni con NVIDIA.
- GPU de consumo: no disponible; no se documenta soporte para RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: `loom-serve` (instalando `hrx-loom[hf]==0.3.0` con pipx o compilando desde el commit de loom-port indicado) y Lemonade mediante `lemonade pull loom-draft/lmstudio-community-Muse-Glimmer-30B-loom`, con la salvedad de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas.
- Parámetros de ejecución recomendados en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel de formato y despliegue, la alternativa directa es el propio checkpoint GGUF `lmstudio-community/Muse-Glimmer-30B-GGUF` ejecutado con llama.cpp, que sirve de referencia de corrección en las puertas del paquete.

| Aspecto | Paquete Loom (este repo) | Checkpoint GGUF base | Runtime llama.cpp |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF Q4_K_M (~17 GB) | GGUF |
| Licencia | MIT | MIT (según el paquete) | MIT |
| Backend | AMD ROCm (gfx1151) | Multiplataforma | CPU/GPU multiplataforma |
| Estado | Borrador (draft runtime) | Publicado | Estable |
| Contexto | 40.960 tokens | no disponible | no disponible |
| Rendimiento medido | No re-medido | no disponible | Referencia de corrección |

## Limitaciones y advertencias

- Paquete en estado de borrador: los programas provienen de loom-port `c78994a957` con backports de runtime; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavía y es necesario compilar `loom-serve` desde ese commit.
- Todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo: no hay evidencia publicada de corrección numérica en la configuración objetivo.
- Concurrencia de 1 petición simultánea, lo que limita el uso en producción con múltiples usuarios.
- Sin soporte de entrada de imagen en Loom, aunque el modelo original sí la tiene.
- Tool calling, audio y muestreo figuran como "not determined": no hay garantía de funcionamiento.
- El repositorio figura con 0,0 GB de tamaño, 0 descargas y 0 likes, y el autor es `loom-draft`; conviene verificar la integridad de los ficheros con `loom-fetch` (hashes sha256 en `model.json.lock`) antes de usarlo.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación ni datos de entrenamiento del modelo subyacente.
- La licencia MIT se declara en la tarjeta, pero no se detallan restricciones adicionales del modelo base; conviene revisar la licencia del checkpoint `lmstudio-community/Muse-Glimmer-30B-GGUF` antes de uso comercial.
- Requiere hardware AMD con soporte ROCm; no se documenta funcionamiento en NVIDIA ni en CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Muse-Glimmer-30B-loom
- Checkpoint base GGUF: https://huggingface.co/lmstudio-community/Muse-Glimmer-30B-GGUF
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de búsqueda web devueltos corresponden a Loom (la plataforma de grabación de vídeo) y a la marca de ropa Loom, y no guardan relación con este paquete; no se han incluido como enlaces relevantes.
