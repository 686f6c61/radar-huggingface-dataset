# NearAndDear98/avtg-pretext-sft

## Resumen

`avtg-pretext-sft` es un conjunto de checkpoints de ajuste supervisado (SFT) publicados por el usuario NearAndDear98 como adaptadores LoRA sobre el modelo base TLive-Omni-9B, en el marco del proyecto `av-time-grounding`. No es un modelo completo e independiente: cada carpeta del repositorio contiene un adaptador PEFT (rango 16, alpha 32) aplicado a las capas lineales del modelo de lenguaje, junto con los aligners de audio y vision completos en `aligners.pt`. Los encoders del modelo base no se modifican.

El ajuste se ha realizado sobre preguntas sin etiquetas del tipo "localiza una repeticion" (tarea D): se proporciona un video principal, una pausa breve y la repeticion de un fragmento, y el modelo debe identificar en que cuarto del video principal aparece y citar el tiempo del fragmento repetido. El repositorio incluye tres variantes: `d1/` (1.000 ejemplos, fragmento de 8 s), `d2_fix/` (3.600 ejemplos, 8 s) y `d2_var/` (3.600 ejemplos, entre 4 y 20 s).

Su relevancia es acotada: se trata de checkpoints de warm-start para ejecuciones de aprendizaje por refuerzo del proyecto `av-time-grounding`, no de un modelo listo para uso general. El tamano del repositorio es de 0,8 GB y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre TLive-Omni-9B; modelo base multimodal con encoders de audio y vision y modelo de lenguaje |
| Parametros totales | no disponible (el adaptador LoRA es de rango 16 y alpha 32; el modelo base es de 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`), `adapter_config.json` y `aligners.pt` (PyTorch) |

## Arquitectura y entrenamiento

El checkpoint esta compuesto por dos piezas que deben cargarse conjuntamente: un adaptador LoRA en formato PEFT (rango 16, alpha 32) aplicado a todas las capas lineales del modelo de lenguaje de TLive-Omni-9B, y los aligners de audio y vision guardados integros en `aligners.pt` mediante `torch.save`. Los encoders del modelo base permanecen sin cambios. La carga se realiza con `peft.PeftModel.from_pretrained(base, folder).merge_and_unload()` seguido de la copia de los tensores de `aligners.pt` sobre los parametros del modelo; el modelo base debe cargarse con `trust_remote_code=True`.

El entrenamiento es un SFT sobre preguntas de localizacion temporal sin etiquetas (tarea D). Existen tres configuraciones: `d1/` con 1.000 ejemplos y fragmentos de 8 s (run `join_D`, checkpoint `ex1000`), `d2_fix/` con 3.600 ejemplos y fragmentos de 8 s (run `d2_fix`, checkpoint `ex3600`), y `d2_var/` con 3.600 ejemplos y fragmentos de longitud variable entre 4 y 20 s (run `d2_var`, checkpoint `ex3600`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el proposito declarado es servir de warm-start para ejecuciones de RL del proyecto `av-time-grounding`.

## Capacidades

- Localizacion temporal en video: identificar el cuarto del video principal en el que se produce una repeticion y citar el tiempo del fragmento repetido.
- Razonamiento multimodal audio-video, heredado del modelo base TLive-Omni-9B y de sus aligners.
- Generacion de texto asociada a la tarea de grounding temporal.
- No se documentan capacidades de tool calling, function calling, agentes, modo de razonamiento extendido ni soporte multilingue especifico.
- No se documentan capacidades de codigo, matematicas ni otras tareas fuera del ambito de video y audio.

## Casos de uso

- Investigacion en grounding temporal de video: usar los checkpoints como punto de partida (warm-start) para ejecuciones de RL en el proyecto `av-time-grounding`, tal y como declara el autor.
- Deteccion de repeticiones en retransmisiones: el modelo puede localizar en que cuarto de un video principal aparece un fragmento repetido y citar su marca temporal, util en analisis de emisiones deportivas o informativas.
- Segmentacion automatica de contenido repetido en archivos audiovisuales: con las variantes `d2_fix/` y `d2_var/` se cubren fragmentos de 8 s fijos y de 4 a 20 s, respectivamente, para distintos tipos de repeticion.
- Generacion de anotaciones temporales para entrenamiento posterior: las respuestas del modelo sobre preguntas sin etiquetas pueden servir como pseudo-etiquetas en pipelines de anotacion.
- Evaluacion comparativa de adaptadores: las tres variantes permiten medir el efecto del numero de ejemplos (1.000 frente a 3.600) y de la longitud variable del fragmento en la precision de localizacion.
- Reproduccion de experimentos academicos: el repositorio enlaza a `ideas/pretext_results.md` con todos los resultados, lo que facilita replicar las ejecuciones descritas.
- No es adecuado para despliegues de produccion generalistas: el alcance esta limitado a la tarea D y depende del modelo base TLive-Omni-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a `ideas/pretext_results.md` en el repositorio `av-time-grounding` para consultar los resultados completos, pero esos datos no aparecen en la model card proporcionada.

## Requisitos de hardware

- El repositorio ocupa 0,8 GB, pero la inferencia requiere cargar el modelo base TLive-Omni-9B (9B parametros) con `trust_remote_code=True`, ademas de los encoders de audio y vision.
- VRAM estimada: no disponible en la informacion proporcionada; como referencia general, un modelo de 9B en precision completa (fp16/bf16) ronda los 18-20 GB de pesos, mas el coste de los encoders multimodales y de la cache de contexto.
- GPU recomendadas: no disponibles; por tamano del modelo base, encajan GPU de datacenter como A100 o H100, y potencialmente GPU de consumo de gama alta con cuantizacion, aunque no se documenta soporte de cuantizacion.
- Opciones de despliegue: carga mediante la libreria `peft` y `torch`, con `merge_and_unload()` del adaptador y copia manual de `aligners.pt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones detalladas de modelos comparables de la misma categoria (grounding temporal audio-video sobre modelos de 9B).

## Limitaciones y advertencias

- No es un modelo autonomo: el adaptador LoRA por si solo no constituye el checkpoint; es obligatorio cargar tambien `aligners.pt` y el modelo base TLive-Omni-9B.
- La ruta del modelo base en `adapter_config.json` apunta al entorno de entrenamiento; es necesario sustituirla por una copia propia de TLive-Omni-9B.
- Licencia no disponible: no puede asumirse uso comercial sin verificar la licencia del modelo base y del repositorio.
- Alcance muy restringido a la tarea D (localizacion de repeticiones en video); no hay evidencia de comportamiento fuera de ese dominio.
- Riesgo de alucinacion en marcas temporales y en la identificacion del cuarto del video no cuantificado en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue concreto.
- Sesgos conocidos: no disponibles.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay validacion externa publicada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/NearAndDear98/avtg-pretext-sft
- Repositorio del proyecto: https://github.com/fpaissan/av-time-grounding
- Resultados (referenciados en la model card): `ideas/pretext_results.md` dentro del repositorio anterior
- Modelo base: TLive-Omni-9B (no se proporciona enlace directo en la informacion disponible)
