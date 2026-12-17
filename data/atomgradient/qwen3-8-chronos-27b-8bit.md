# AtomGradient/Qwen3.8-Chronos-27B-8bit

## Resumen

Qwen3.8-Chronos-27B-8bit es un paquete de pesos en safetensors de 8 bits derivado de `mlx-community/Qwen3.8-27B-8bit`, publicado por el usuario AtomGradient para su uso con el runtime **Chronos v0.6.16** sobre Apple Metal y CPU SIMD. El paquete elimina de forma sin perdida los tensores `vision_tower.*` y las configuraciones de procesador multimodal, conservando los pesos del modelo de lenguaje en 8 bits de forma bit-exacta. Incluye ademas un "puente de rol-manifold continuo" firmado, identificado como `0x1c9 (VSP1)` / `chronos_coupling.v9rk`, orientado al aprendizaje continuo (*continual learning*) en dispositivo.

El modelo base pertenece a la familia Qwen 3.8 con 27B de parametros, y este paquete lo adapta a un flujo de memoria persistente gestionado por la libreria `chronos-learn` y el motor de inferencia `chronos-infer`. La propuesta es relevante para desarrolladores que quieran ejecutar un LLM de ~27B en hardware Apple con cuantizacion de 8 bits y un mecanismo de memoria de largo plazo, aunque el repositorio no publica detalles sobre arquitectura interna, datos de entrenamiento ni evaluaciones.

La informacion disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no declara pipeline ni idiomas, y la model card se centra en instrucciones de ejecucion y atribucion de licencia Apache-2.0. Todo dato no presente en la informacion proporcionada se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag indica `qwen3_5`; el nombre sugiere familia Qwen 3.8) |
| Parametros totales | 27B segun el nombre del modelo (no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (pesos en 8-bit safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (8-bit), con puente `chronos_coupling.v9rk` |
| Tamano del repo | 28.6 GB |
| Runtime objetivo | Chronos v0.6.16 (Apple Metal y CPU SIMD) |
| Dependencias | `chronos-learn`, `chronos-infer` |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base. El tag `qwen3_5` y el nombre `Qwen3.8-27B` apuntan a un transformer de la familia Qwen, pero no se especifica si es denso o MoE, ni el numero de capas, dimensiones o mecanismo de atencion. El paquete es una adaptacion de `mlx-community/Qwen3.8-27B-8bit`, por lo que los pesos provienen de una cuantizacion a 8 bits del modelo original.

La innovacion declarada por el autor es la eliminacion sin perdida de los tensores `vision_tower.*` y de las configuraciones de procesador multimodal, manteniendo los pesos del modelo de lenguaje en 8 bits de forma bit-exacta. Ademas, se incluye un "puente de rol-manifold continuo" firmado (`0x1c9 (VSP1)`, `chronos_coupling.v9rk`) que habilita el aprendizaje continuo en Chronos v0.6.16. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo puro texto (los tensores de vision fueron eliminados).
- Memoria persistente y aprendizaje continuo mediante `ChronosBrain` (`remember` / `ask`) con un directorio de estado (`state_dir`).
- Ejecucion en dispositivo sobre Apple Metal y CPU SIMD a traves de Chronos v0.6.16.
- Inferencia con pesos cuantizados a 8 bits en formato safetensors.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la vision fue explicitamente eliminada del paquete.

## Casos de uso

- **Asistente con memoria de proyecto en local**: usando `ChronosBrain.open(..., state_dir=...)`, el modelo puede recordar hechos entre sesiones (por ejemplo, "Project Helios launch port was moved to 8443") y responder consultas posteriores, lo que resulta adecuado para entornos de desarrollo en Apple Silicon donde se quiere persistencia sin servicios externos.
- **Prototipado de agentes con estado en macOS**: el paquete esta pensado para Metal y CPU SIMD, por lo que sirve para validar flujos de memoria continua en portatiles Apple antes de migrar a infraestructura mayor.
- **Inferencia de texto puro en 8 bits**: al haber eliminado los tensores de vision, el paquete reduce el peso del repositorio (28.6 GB) y se orienta a tareas exclusivamente textuales, como resumen, redaccion tecnica o generacion de codigo, siempre que el runtime Chronos este disponible.
- **Investigacion sobre aprendizaje continuo**: el puente `chronos_coupling.v9rk` permite experimentar con actualizacion de memoria y rol-manifold sin reentrenar el modelo completo, un escenario util para laboratorios que estudian continual learning en LLM.
- **Despliegue en entornos con requisitos de licencia permisiva**: al estar bajo Apache-2.0 con atribucion en `NOTICE.md` y `LICENSE-weights.txt`, puede integrarse en productos internos o comerciales respetando dichas atribuciones.
- **Evaluacion comparativa de cuantizacion 8-bit**: sirve como referencia para medir el impacto de la cuantizacion 8-bit en Qwen 3.8 27B frente a otras variantes (por ejemplo, la version MLX original).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: el repositorio ocupa 28.6 GB en disco; se requiere al menos esa cantidad de memoria disponible para cargar los pesos en 8 bits, mas overhead del runtime. No se proporciona una cifra oficial de VRAM.
- **GPU recomendadas**: el runtime objetivo es Apple Metal y CPU SIMD, por lo que el hardware natural son equipos Apple Silicon (serie M). No se mencionan GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- **Compatibilidad con GPU de consumo**: no confirmada; el paquete esta orientado a Apple Metal, no a CUDA.
- **Opciones de despliegue**: `chronos-infer` (clase `ChronosBrain`) y `chronos-learn`, instalables via `pip`; descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Chronos-27B-8bit | 27B (segun nombre) | no disponible | Apache-2.0 | safetensors 8-bit | Adaptado a Chronos v0.6.16, texto puro |
| mlx-community/Qwen3.8-27B-8bit | 27B (segun nombre) | no disponible | no disponible en esta ficha | safetensors 8-bit (MLX) | Modelo origen; sin capa de aprendizaje continuo |
| Otras variantes Qwen 3.8 27B | 27B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Informacion muy escasa**: la model card no documenta arquitectura, contexto, idiomas ni evaluaciones; cualquier decision de produccion requiere validacion propia.
- **Sin datos de benchmarks**: no hay evidencia publicada de calidad, razonamiento o codigo.
- **Solo texto**: los tensores de vision y las configuraciones multimodales fueron eliminados, por lo que no hay capacidades visuales.
- **Dependencia de un runtime propietario del autor**: requiere `chronos-learn` y `chronos-infer`, con un puente firmado (`chronos_coupling.v9rk`) cuyo funcionamiento interno no se detalla; esto introduce riesgo de acoplamiento y de soporte.
- **Sesgos y alucinacion**: no disponibles; al ser un modelo derivado de Qwen, hereda los sesgos del modelo base, pero no se documentan.
- **Licencia**: Apache-2.0, permisiva para uso comercial, pero exige conservar `NOTICE.md` y `LICENSE-weights.txt` con la atribucion correspondiente.
- **Repositorio sin traccion**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad ni mantenimiento.
- **Parametros sin verificar**: el propio repositorio advierte que el recuento de parametros no esta verificado; el tamano de 27B proviene solo del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.8-Chronos-27B-8bit
- Modelo origen: https://huggingface.co/mlx-community/Qwen3.8-27B-8bit
- Atribucion de licencia: `NOTICE.md` y `LICENSE-weights.txt` dentro del repositorio
