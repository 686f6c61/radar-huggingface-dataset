# CK0607/sob-checkpoints-rl-adapters

## Resumen

`CK0607/sob-checkpoints-rl-adapters` es un repositorio de adaptadores PEFT (LoRA/QLoRA) experimentales entrenados sobre la familia Qwen3.5, publicado por el usuario CK0607. No es un modelo base completo, sino una coleccion de checkpoints de adaptadores organizados en carpetas, cada una con su configuracion PEFT correspondiente y sus pesos en `adapter_model.safetensors`. El repositorio ocupa 7,0 GB y contiene decenas de adaptadores de distintos pasos de entrenamiento (step_0, step_1, step_2, step_15, step_16, step_23, step_24, etc.) generados en fases de entrenamiento por refuerzo (RL) etiquetadas como "phaseB".

El objetivo declarado es la investigacion sobre ajuste fino con RL de modelos Qwen3.5, con variantes identificadas por configuraciones como `S4-R10-q4b-r10`, `S4-R12-q9b`, `S4-R9-q4b-r9d` o `S4-R21-9b-verified-think-whole-doc-60`. Los adaptadores deben cargarse sobre las exportaciones base alojadas en repositorios `CK0607/sob-checkpoints-rXX` (rutas locales bajo `/artifacts/models/`), por lo que no son utilizables de forma autonoma. El autor advierte explicitamente de que son checkpoints de investigacion y que no se ha evaluado su rendimiento ni su idoneidad para produccion.

Su relevancia es limitada fuera del contexto de investigacion del autor: no hay model card tecnica detallada, ni licencia declarada, ni benchmarks, ni pipeline asociado. Resulta util unicamente como material reproducible de experimentos de RL sobre Qwen3.5 (posiblemente con etiquetas think, dado el nombre `verified-think-whole-doc-60`), pero no como modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT (LoRA/QLoRA) sobre Qwen3.5; arquitectura del base no disponible en el repositorio |
| Parametros totales | No disponible (solo pesos de adaptador; el base reside en `CK0607/sob-checkpoints-rXX`) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; las etiquetas internas (`q4b`, `q9b`) sugieren variantes cuantizadas del base, sin detalle |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (`adapter_model.safetensors`) con configuracion PEFT por carpeta; `SHA256SUMS` incluido |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo base, sino adaptadores PEFT que se aplican sobre exportaciones de Qwen3.5 alojadas en repositorios hermanos (`CK0607/sob-checkpoints-rXX`). Cada carpeta agrupa un `adapter_model.safetensors` con su configuracion PEFT, y los nombres de carpeta codifican el experimento: por ejemplo, `S4-R10-q4b-r10-phaseB-mixed-b-g4-625c0b23` o `S4-R21-9b-verified-think-whole-doc-60-aa3dff47`. Los sufijos `q4b` y `q9b` apuntan a configuraciones de cuantizacion del base (probablemente 4 bits y 9 bits), mientras que `g4` y `g8` podrian indicar el tamano de grupo de cuantizacion.

El entrenamiento se organiza en "phaseB" con subvariantes `mixed-b`, `qual`, `qual-v2`, `qual-v3`, `mixed-b-v4`, y checkpoints por paso (`step_0` a `step_24`). El sufijo `verified-think-whole-doc-60` sugiere un ajuste orientado a razonamiento con etiquetas think sobre documentos completos, aunque no se aporta detalle del dataset, numero de tokens, algoritmo de RL (PPO, GRPO, DPO u otro) ni hiperparametros. Tampoco se documenta si hubo destilacion, decodificacion especulativa u otras innovaciones tecnicas. No hay informacion sobre composicion del dataset ni sobre procesos de alineacion.

## Capacidades

- No se documentan capacidades especificas mas alla de las heredadas del modelo base Qwen3.5 sobre el que se aplican los adaptadores.
- El nombre `verified-think-whole-doc-60` sugiere soporte para razonamiento con etiquetas think y procesamiento de documentos completos, sin confirmacion tecnica en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el autor no las declara.

## Casos de uso

- Reproduccion de experimentos de RL sobre Qwen3.5: los adaptadores permiten reconstruir exactamente los checkpoints intermedios (`step_1`, `step_2`, `step_15`, `step_23`, etc.) para analizar curvas de entrenamiento o comparar variantes `mixed-b` frente a `qual`.
- Investigacion academica sobre ajuste fino con PEFT y RL: util como material de partida para estudiar como evolucionan los adaptadores a lo largo de los pasos de entrenamiento en un mismo experimento.
- Comparacion de configuraciones de cuantizacion (`q4b` frente a `q9b`): los nombres permiten agrupar adaptadores por regimen de cuantizacion del base y evaluar diferencias de comportamiento.
- Analisis de tecnicas de razonamiento con etiquetas think: el checkpoint `S4-R21-9b-verified-think-whole-doc-60-aa3dff47` puede emplearse para inspeccionar como se comporta un adaptador entrenado especificamente para razonamiento verificado sobre documentos largos.
- Auditoria de reproducibilidad: el archivo `SHA256SUMS` permite verificar integridad de cada adaptador en pipelines de validacion de artefactos de investigacion.
- Estudio de deriva entre pasos de RL: la presencia de checkpoints consecutivos (`step_15` y `step_16`, `step_23` y `step_24`) facilita analisis de estabilidad del entrenamiento.
- Base para experimentos propios de RL: los adaptadores pueden servir como punto de partida (initial_adapter) en nuevas rondas de ajuste sobre Qwen3.5, siempre que se disponga del base correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que "Performance and suitability for production use have not been evaluated here".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El repositorio pesa 7,0 GB en adaptadores, pero la VRAM real depende del modelo base Qwen3.5 sobre el que se carguen (no especificado en el repo).
- GPU recomendadas: no disponibles; dependen del base Qwen3.5 y de la cuantizacion (`q4b` o `q9b`) indicada en el nombre de cada adaptador.
- Compatibilidad con GPU de consumo: no confirmada; los sufijos `q4b` sugieren que algunas variantes estan pensadas para cargarse sobre bases cuantizados a 4 bits, lo que podria permitir despliegue en GPUs de consumo, pero no hay datos verificados.
- Opciones de despliegue: los adaptadores PEFT son compatibles en principio con `transformers` + `peft`, y por extension con servidores que soporten LoRA (vLLM, TGI), pero no se documenta compatibilidad probada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CK0607/sob-checkpoints-rl-adapters | Adaptadores PEFT sobre Qwen3.5 | No disponible (adaptadores; base en `sob-checkpoints-rXX`) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen3.5 (base) | LLM denso/MoE de Alibaba | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face / ModelScope |
| Adaptadores LoRA publicos sobre Qwen | PEFT | Variable | Heredado del base | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa fiable; las alternativas mas directas serian los propios repositorios base `CK0607/sob-checkpoints-rXX` del mismo autor, de los que este repo depende.

## Limitaciones y advertencias

- Checkpoints experimentales de investigacion: el autor declara explicitamente que no se ha evaluado su rendimiento ni su idoneidad para produccion.
- No son modelos autonomos: requieren cargar el modelo base Qwen3.5 desde los repositorios `CK0607/sob-checkpoints-rXX` o desde rutas locales equivalentes; sin el base, los adaptadores no son utilizables.
- Ausencia de licencia declarada: no se especifican terminos de uso comercial ni restricciones; debe contactarse con el autor antes de cualquier uso que no sea estrictamente de investigacion.
- Sin model card tecnica: no hay informacion sobre dataset, hiperparametros, algoritmo de RL, idiomas ni sesgos conocidos.
- Riesgo de alucinacion: no evaluado; al ser adaptadores entrenados con RL sin validacion publicada, el riesgo es desconocido.
- Idiomas y contexto: no documentados; no debe asumirse soporte multilingue ni ventanas largas mas alla de lo que ofrezca el base Qwen3.5.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Nomenclatura interna (`S4-R10-q4b-r10-phaseB-mixed-b-g4-...`) no documentada: dificulta interpretar que significa cada variante sin acceso al codigo de entrenamiento del autor.
- Fecha de creacion futura en los metadatos (2026-12-15): posible inconsistencia en el registro del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CK0607/sob-checkpoints-rl-adapters
- Repositorios base referenciados (por patron de nombre): https://huggingface.co/CK0607/sob-checkpoints-rXX (sustituir `rXX` por el numero de exportacion correspondiente)
