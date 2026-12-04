# gaijingchu/precision-pforces-flame-bases

## Resumen

`precision-pforces-flame-bases` es una coleccion de pesos finales de una serie de ejecuciones de preentrenamiento de estilo OLMo, con modelos de entre 30M y 300M parametros, entrenados en GPUs H100 (nombre en clave "flame"). El autor, `gaijingchu`, publica estos pesos como copia de seguridad de almacenamiento, no como un modelo listo para inferencia en produccion. El objetivo del estudio es analizar como interactua la precision numerica con el optimizador (AdamW, Muon, AdamH, MuonH y variantes) y con el olvido durante el ajuste fino.

El repositorio no contiene un modelo unico, sino un arbol de directorios con una carpeta por ejecucion: `final-unsharded/` con pesos y configuracion, `launch.yaml` con los hiperparametros de lanzamiento, `train.log` con el registro de entrenamiento y `results/<run>/*.json` con mediciones de perdida, nitidez (sharpness) y evaluacion en fp32. El tamano total del repositorio es de 177,6 GB, lo que refleja la acumulacion de multiples ejecuciones y variantes de precision.

La relevancia de esta publicacion es experimental: sirve como material reproducible para estudiar la estabilidad numerica de distintos optimizadores bajo bf16 puro o pesos maestros en fp32, incluyendo ventanas de ruido al final del entrenamiento. No es un modelo conversacional ni tiene una model card orientada a uso practico, por lo que la mayoria de especificaciones de inferencia no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de estilo OLMo (no se detalla la configuracion exacta) |
| Parametros totales | Entre 30M y 300M segun la ejecucion |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | safetensors u otro formato sin especificar en `final-unsharded/`; no se indica GGUF |

## Arquitectura y entrenamiento

La informacion describe ejecuciones de preentrenamiento de estilo OLMo con modelos de 30M a 300M parametros. Se emplean varios optimizadores: AdamW, Muon, AdamH, MuonH y variantes. Algunas ejecuciones usan bf16 puro y otras mantienen pesos maestros en fp32. Ademas, algunas incorporan una ventana de ruido en la fase final del entrenamiento, presumiblemente para estudiar el olvido y la generalizacion durante el ajuste fino posterior.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la arquitectura interna (numero de capas, dimensiones, atencion) mas alla de la referencia a OLMo. Cada ejecucion incluye `launch.yaml` y `train.log`, que contenarian esos detalles, pero no se reproducen en la model card.

## Capacidades

- Generacion de texto basica como modelo de lenguaje preentrenado de pequeno tamano (30M-300M parametros).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta modo thinking, vision ni audio.
- El proposito principal es experimental: servir de base para estudios de precision numerica y optimizadores.

## Casos de uso

- Estudio de estabilidad numerica de optimizadores: comparar AdamW, Muon, AdamH y MuonH bajo bf16 puro frente a fp32 usando los pesos y los JSON de resultados incluidos en el repositorio.
- Investigacion sobre olvido catastrofico: emplear las ejecuciones con ventana de ruido final para analizar como afecta al ajuste fino posterior.
- Reproducibilidad de experimentos: los ficheros `launch.yaml` y `train.log` permiten replicar las condiciones de entrenamiento en un cluster con H100.
- Base para ajuste fino de modelos pequenos: los checkpoints de 30M-300M pueden servir como punto de partida en tareas de clasificacion o generacion de dominio especifico, siempre que se valide la licencia.
- Docencia y formacion: modelos de pequeno tamano utiles para ilustrar el efecto de la precision en el entrenamiento sin requerir grandes recursos.
- Analisis de nitidez (sharpness): los JSON de resultados permiten estudiar la relacion entre nitidez del minimo y generalizacion en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye mediciones de perdida, nitidez y evaluacion en fp32 en `results/<run>/*.json`, pero no se reproducen cifras en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Para modelos de 30M-300M parametros, en bf16 se requeririan aproximadamente 0,06-0,6 GB solo para pesos, pero no se confirma el formato ni la configuracion.
- GPU recomendadas: las ejecuciones se entrenaron en H100; para inferencia de modelos de este tamano bastaria una GPU consumer, aunque no se especifica.
- Cabe en GPU consumer: probablemente si, dado el tamano, pero no confirmado.
- Opciones de despliegue: no documentadas (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| precision-pforces-flame-bases | 30M-300M | no disponible | other | Hugging Face (repo de 177,6 GB) |
| OLMo (AllenAI) | 1B / 7B | 2048-4096 | Apache 2.0 | Hugging Face |
| Pythia (EleutherAI) | 70M-12B | 2048 | Apache 2.0 | Hugging Face |

La comparativa es orientativa: este repositorio no es un modelo unico ni una release con model card de uso, por lo que la comparacion directa con OLMo o Pythia se limita al linaje arquitectonico y al rango de parametros.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es una copia de seguridad de pesos experimentales sin model card orientada a inferencia.
- Licencia "other" sin terminos detallados: no se aclara el uso comercial; es necesario contactar con el autor.
- Idiomas y contexto no documentados: no se puede garantizar comportamiento multilingue ni ventanas largas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Multiples ejecuciones en un solo repositorio: es necesario identificar la carpeta concreta (`final-unsharded/`) y la configuracion asociada antes de usar un checkpoint.
- El repositorio ocupa 177,6 GB, lo que dificulta su descarga y almacenamiento.
- Sin garantias de mantenimiento: el autor lo subio como backup el 2026-11-28/29.

## Enlaces

- Hugging Face: https://huggingface.co/gaijingchu/precision-pforces-flame-bases
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
