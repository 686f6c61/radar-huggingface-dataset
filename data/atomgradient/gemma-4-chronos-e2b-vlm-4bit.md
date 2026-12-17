# AtomGradient/Gemma-4-Chronos-E2B-VLM-4bit

## Resumen

Gemma-4-Chronos-E2B-VLM-4bit es un paquete de pesos en formato safetensors que adapta el modelo vision-language `google/gemma-4-E2B-it` de Google para su uso con el framework Chronos (v0.6.16), un sistema de aprendizaje continuo orientado a dispositivos ("on-device"). Lo publica el usuario AtomGradient en Hugging Face y deriva de una cuantizacion 4-bit en MLX (`mlx-community/gemma-4-e2b-it-4bit`).

El modelo conserva los pesos completos del codificador visual (`vision_tower.*` y `embed_vision.*`) e incorpora dos puentes de "role-manifold" firmados: uno de texto (`chronos_coupling.v9rk`, con `flags=0x1c9 / VSP1`) y otro visual (`chronos_coupling_vision.v9rk`, con `flags=25`), que permiten a Chronos acoplar la memoria persistente del usuario con las representaciones del modelo.

Su relevancia radica en que propone un flujo de memoria persistente y aprendizaje continuo sobre un VLM cuantizado a 4 bits, pensado para ejecucion local, con licencia Apache-2.0 y un tamano de repositorio de 3,0 GB. No obstante, la informacion disponible es muy limitada: no hay pipeline declarado, ni idiomas, ni resultados de benchmarks, y el recuento de parametros no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model (VLM) basado en Gemma 4 E2B; pesos en safetensors |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (cuantizacion MLX de origen) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,0 GB) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de `google/gemma-4-E2B-it`, un VLM de la familia Gemma 4 en su variante E2B (orientada a dispositivos). La adaptacion parte de la version cuantizada a 4 bits en MLX publicada por `mlx-community` y conserva integramente los modulos de vision (`vision_tower.*` y `embed_vision.*`), de modo que mantiene capacidad de procesamiento de imagenes ademas de texto.

Sobre esa base, el autor anade dos "puentes" de acoplamiento firmados para Chronos v0.6.16: `chronos_coupling.v9rk` (texto, con `flags=0x1c9` y etiqueta VSP1) y `chronos_coupling_vision.v9rk` (vision, con `flags=25`). Estos puentes conectan el modelo con el sistema de memoria y aprendizaje continuo de Chronos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en la adaptacion. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y comprension de imagenes (VLM), heredadas de Gemma 4 E2B.
- Memoria persistente y aprendizaje continuo mediante el framework Chronos (`remember` / `ask`).
- Acoplamiento de roles tanto en el dominio textual como en el visual (dos puentes firmados independientes).
- Ejecucion local "on-device" gracias a la cuantizacion 4-bit.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistente personal con memoria persistente: el modelo puede almacenar hechos del usuario (`brain.remember(...)`) y recuperarlos en consultas posteriores (`brain.ask(...)`), gracias al puente de texto de Chronos.
- Analisis de imagenes con contexto acumulado: al conservar `vision_tower.*` y `embed_vision.*`, puede describir o responder preguntas sobre imagenes y vincularlas a conocimiento previo almacenado.
- Prototipado de agentes locales en portatiles: la cuantizacion 4-bit y el tamano de 3,0 GB permiten ejecutar el modelo en equipos de consumo sin depender de la nube.
- Documentacion tecnica asistida: el flujo `remember`/`ask` es adecuado para indexar notas de proyecto (por ejemplo, puertos, configuraciones) y consultarlas despues.
- Investigacion en aprendizaje continuo: sirve como banco de pruebas para estudiar como un VLM cuantizado se adapta a nueva informacion sin reentrenamiento completo.
- Demostraciones de VLM on-device: util para validar pipelines de vision-lenguaje en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 3,0 GB, lo que da una referencia del orden de magnitud del almacenamiento de pesos en 4 bits, pero el recuento de parametros no esta verificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el origen MLX sugiere ejecucion en Apple Silicon, aunque no se documenta.
- Opciones de despliegue: el autor indica `chronos-learn` y `chronos-infer` (`ChronosBrain.open(...)`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-Chronos-E2B-VLM-4bit | no disponible | no disponible | Apache-2.0 | Hugging Face (AtomGradient) |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible en la informacion | Hugging Face (Google) |
| mlx-community/gemma-4-e2b-it-4bit | no disponible | no disponible | no disponible en la informacion | Hugging Face (mlx-community) |

Los dos modelos de referencia son el origen directo de esta adaptacion; las diferencias principales son la integracion con Chronos (puentes de texto y vision) y el enfoque de aprendizaje continuo on-device.

## Limitaciones y advertencias

- Informacion muy escasa: no hay pipeline, idiomas, contexto ni benchmarks publicados, lo que dificulta evaluar el rendimiento real.
- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Dependencia del ecosistema Chronos: el uso practico requiere `chronos-learn` y `chronos-infer`, y los puentes `.v9rk` estan firmados y ligados a la version v0.6.16.
- La cuantizacion 4-bit puede degradar la precision respecto al modelo original en tareas de razonamiento o vision fina.
- Riesgo de alucinacion inherente a los VLM; no se documentan medidas de mitigacion.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones indicadas en `NOTICE.md` y `LICENSE-weights.txt`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E2B-VLM-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Cuantizacion MLX de origen: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
- Atribucion y licencia de pesos: NOTICE.md y LICENSE-weights.txt (en el repositorio del modelo)
