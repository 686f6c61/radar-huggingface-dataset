# king1atilade/rc-ur12e-pi05-v1sft

## Resumen

rc-ur12e-pi05-v1sft es un repositorio de pesos empaquetados para la participacion en el reto "Reality Check" con el checkpoint denominado UR12e pi-0.5. Lo publica el usuario king1atilade y su funcion es servir como snapshot publico y sin restricciones de acceso (ungated) que el runner de evaluacion pueda montar en la ruta `/weights`. No se trata de un modelo entrenado por el autor de este repositorio, sino de un bundle que copia sin modificar el checkpoint v1_sft del repositorio azarath-faisal/reality-check-ur12e-pi05, atribuido a Faisal (azarath-faisal).

El contenido principal es un checkpoint de tipo pi-0.5 (familia de modelos de politica para robotica, habitualmente vision-language-action), acompanado del tokenizador de PaliGemma extraido de google/paligemma-3b-pt-224 y de los ficheros de atribucion y aviso de licencia Gemma. El repositorio ocupa 6,8 GB y no incluye una model card tecnica propia: la informacion disponible se limita a la estructura de ficheros y a las condiciones de licencia.

La relevancia de este repositorio es acotada: sirve como artefacto reproducible para una evaluacion concreta, no como modelo de proposito general. No se dispone de datos sobre arquitectura, numero de parametros, contexto ni rendimiento, por lo que cualquier evaluacion tecnica debe remitirse al repositorio de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de politica pi-0.5; familia no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | PyTorch (`ema_latest.pt`), con `config.yaml`, `norm_stats.json` y `train_summary.json` |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la informacion disponible. El nombre del checkpoint (pi-0.5) sugiere la familia de modelos de politica pi, orientada a control robotico y frecuentemente construida sobre un backbone vision-language; el uso del tokenizador de PaliGemma-3B refuerza la hipotesis de un componente vision-language, pero no se confirma en la documentacion proporcionada.

Tampoco hay datos sobre el volumen de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como SFT (el sufijo v1_sft apunta a supervised fine-tuning, sin detalle adicional), RLHF o DPO. El fichero `train_summary.json` podria contener parte de esa informacion, pero su contenido no se incluye en la model card.

## Capacidades

- No se documentan capacidades explicitas en la informacion disponible.
- Por el nombre y el empaquetado (checkpoint de politica con estadisticas de normalizacion `norm_stats.json`), se infiere un uso orientado a control o prediccion de acciones en entornos simulados o roboticos, sin confirmacion oficial.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproduccion de la evaluacion "Reality Check": montar el snapshot en `/weights` para que el runner de evaluacion cargue el checkpoint v1_sft y ejecute las pruebas del reto de forma reproducible.
- Auditoria de artefactos de competicion: verificar que los pesos publicados coinciden con el checkpoint original de azarath-faisal y que la atribucion es correcta.
- Archivado a largo plazo: conservar una copia publica y sin restricciones de acceso del checkpoint, reduciendo el riesgo de que el repositorio de origen desaparezca o cambie.
- Reutilizacion como punto de partida para experimentos de robotica: cargar `ema_latest.pt` junto con `config.yaml` y `norm_stats.json` en un pipeline de politica, siempre que se cumplan los terminos Gemma.
- Comparacion de checkpoints en investigacion: usar el snapshot como referencia fija frente a otros checkpoints de la misma familia pi-0.5.
- Integracion en pipelines de evaluacion automatizada: el formato PyTorch y la presencia de estadisticas de normalizacion facilitan su carga en scripts de inferencia por lotes, aunque no se documenta el procedimiento exacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (6,8 GB) incluye pesos, tokenizador y ficheros auxiliares, pero no permite derivar la VRAM necesaria con precision.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; no disponible.
- Opciones de despliegue: no se documentan (no hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI; el formato `.pt` apunta a carga directa con PyTorch).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-ur12e-pi05-v1sft | no disponible | no disponible | no disponible | Gemma | Publico, sin gate |
| azarath-faisal/reality-check-ur12e-pi05 (origen) | no disponible | no disponible | no disponible | no disponible | Publico |
| google/paligemma-3b-pt-224 (solo tokenizador reutilizado) | 3B (PaliGemma) | no disponible | no disponible | Gemma | Publico |

No se dispone de datos suficientes para una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre arquitectura, datos de entrenamiento, sesgos o evaluacion.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Gemma: el uso esta sujeto a los Gemma Terms of Use y a la Prohibited Use Policy de Google, con restricciones para determinados usos comerciales y de redistribucion; es necesario revisar `GEMMA_TERMS_NOTICE.txt` antes de cualquier despliegue.
- El repositorio no entrena ni modifica el modelo: es un bundle de terceros, por lo que la responsabilidad tecnica recae en el autor original del checkpoint.
- El checkpoint esta pensado para un runner de evaluacion concreto; no se garantiza su funcionamiento fuera de ese contexto.
- Fecha de creacion indicada como 2026-11-28, posterior a la fecha habitual de publicacion; conviene verificar la integridad y procedencia de los ficheros antes de usarlos en produccion.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/king1atilade/rc-ur12e-pi05-v1sft
- Repositorio de origen del checkpoint: https://huggingface.co/azarath-faisal/reality-check-ur12e-pi05
- Tokenizador PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
