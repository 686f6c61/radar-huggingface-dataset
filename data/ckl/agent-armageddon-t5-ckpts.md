# CKL/agent-armageddon-t5-ckpts

## Resumen

`CKL/agent-armageddon-t5-ckpts` es una publicacion de checkpoints de investigacion (solo pesos) derivados de `mistralai/Ministral-3-3B-Base-2512`, un modelo base de 3 mil millones de parametros. El autor, CKL, lo presenta como la etapa `T5_selfplay_p2` de una linea de experimentos denominada "Halo-competition lineage", centrada en el entrenamiento de agentes mediante aprendizaje por refuerzo en un entorno de juego de artilleria por turnos llamado Crater.

El modelo no es un asistente de proposito general: es un artefacto de investigacion que documenta un pipeline concreto de ajuste supervisado (SFT) seguido de self-play con GRPO (Group Relative Policy Optimization) sobre recompensas de payoff del entorno. El preentrenamiento subyacente es el de Ministral 3 3B Base, por lo que hereda su arquitectura transformer y su licencia Apache 2.0.

Su relevancia es acotada pero clara para quien investiga RL aplicado a agentes: publica checkpoints intermedios por paso de optimizador junto con un `MANIFEST.json` con hashes sha256, lo que permite reproducir y auditar la progresion del entrenamiento. No esta pensado para uso general ni para produccion, y el propio autor lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Ministral 3 3B Base); no se detalla en la model card |
| Parametros totales | 3B (modelo base Ministral 3 3B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `mistralai/Ministral-3-3B-Base-2512` (revision `6f9c4b12a95b139af68670a6713616b757923735`), un transformer de 3B parametros. La model card no aporta detalles adicionales sobre la arquitectura interna ni sobre la composicion del corpus de preentrenamiento.

El pipeline de ajuste descrito es el siguiente: el estudiante parte del modelo base y se entrena en Crater, un juego de artilleria por turnos, con un prompt de completion plano. La etapa padre es `T2p_b` paso 25, un SFT sobre las 150 filas mas cortas del profesor "lock-v3" (repo `crater-t2p-ckpts`). Sobre esa base se aplica self-play con GRPO (entorno `crater_p2`, prompt lock v3, solo bazooka, tope de 15 rondas) durante 50 updates, donde cada update equivale a 2 pasos de optimizador. Existe ademas una etapa de control entrenada contra una recompensa aleatoria. Los checkpoints se guardan por paso de optimizador (`ckpt/step-NNNN/`) y se documentan en `MANIFEST.json` con tamano y sha256 de cada fichero. No se publican estados del optimizador, logs, datos ni items de evaluacion.

## Capacidades

- Generacion de texto y completion plano, heredadas del modelo base Ministral 3 3B.
- Comportamiento de agente en un entorno de juego por turnos concreto (Crater), aprendido mediante self-play con GRPO.
- Politica de decision orientada a recompensas de payoff en el entorno de entrenamiento.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso general.
- No se documentan capacidades multilingues especificas.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion en aprendizaje por refuerzo: utilizar los checkpoints intermedios para estudiar la evolucion de la politica a lo largo de los 50 updates de GRPO, comparando pasos de optimizador.
- Reproduccion de experimentos: el `MANIFEST.json` con sha256 permite verificar la integridad de los pesos y auditar la cadena de dependencias (modelo base, etapa padre, etapa actual).
- Analisis de self-play: comparar la etapa `T5_selfplay_p2` con la etapa de control entrenada contra recompensa aleatoria para medir el efecto del payoff real frente al ruido.
- Estudio de SFT sobre datos de profesor: examinar como el ajuste sobre las 150 filas mas cortas de `lock-v3` condiciona el comportamiento posterior en self-play.
- Base para experimentos de RL en entornos de juego: reutilizar el checkpoint como punto de partida para nuevas rondas de GRPO en variantes de Crater u otros entornos similares.
- Docencia y divulgacion: ilustrar un pipeline completo de SFT mas GRPO con checkpoints publicos y trazabilidad por hash, en un tamano de 3B manejable en hardware de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 3B en safetensors se situa habitualmente en el rango de 6-8 GB en fp16 y menos con cuantizacion, aunque el autor no publica cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamano (3B) seria plausible en GPUs de consumo con VRAM suficiente, pero no hay dato publicado.
- Opciones de despliegue: no documentadas (vLLM, llama.cpp, Ollama, TGI); al ser pesos safetensors de un modelo base Mistral, serian tecnicamente aplicables, pero sin validacion del autor.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 38,5 GB, lo que sugiere multiples checkpoints acumulados y condiciona el espacio en disco necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| CKL/agent-armageddon-t5-ckpts | 3B | no disponible | Apache 2.0 | Checkpoints de investigacion RL (Crater) | Hugging Face, 0 descargas |
| mistralai/Ministral-3-3B-Base-2512 | 3B | no disponible | Apache 2.0 (segun base) | Modelo base de proposito general | Hugging Face |
| CKL/crater-t2p-ckpts (etapa padre) | 3B | no disponible | Apache 2.0 | SFT sobre datos de profesor | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos de 3B de proposito general) no es directa: este checkpoint esta especializado en un entorno de juego y no se ha evaluado en tareas generales. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- El autor indica explicitamente que son checkpoints de investigacion, no ajustados para uso general.
- No se publican datos, logs, items de evaluacion ni estado del optimizador, lo que limita la reproducibilidad completa.
- No hay informacion sobre sesgos; al derivar de un modelo base, puede heredar los del preentrenamiento, pero no se documenta.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El comportamiento esta fuertemente condicionado al entorno Crater y al prompt lock v3; fuera de ese contexto el rendimiento es incierto.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- Licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el autor no valida el modelo para produccion.
- El repositorio ocupa 38,5 GB y contiene multiples checkpoints; conviene seleccionar el paso concreto necesario.
- La fecha de creacion indicada (2026-12-13) es futura respecto a la informacion habitual de publicaciones; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/agent-armageddon-t5-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repo de la etapa padre (SFT): https://huggingface.co/CKL/crater-t2p-ckpts
- No se han encontrado en la busqueda web papers, blogs, repos adicionales ni demos asociados a este modelo.
