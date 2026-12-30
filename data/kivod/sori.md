# kivod/SORI

## Resumen

SORI es un conjunto de checkpoints publicado por el autor kivod junto al articulo homonimo, orientado a robotica con percepcion sonora. El repositorio reune dos modelos de localizacion y deteccion de eventos sonoros (SELD) que convierten una senal de microfono de primer orden Ambisonics (FOA) en "slots" de sonido (clase y direccion), y todas las politicas vision-language-action (VLA) evaluadas en el articulo, incluida la propuesta SORI v2 y diversas formas alternativas de inyectar audio en la politica, sobre tres backbones (pi0.5, SmolVLA y GR00T N1.7).

El problema que aborda es la incorporacion de audio espacial en politicas roboticas VLA: en lugar de pasar la senal de audio en bruto, SORI extrae representaciones estructuradas de eventos sonoros con direccion y las integra en la politica. El articulo compara esta aproximacion con marcas de texto, caracteristicas SELD, tokens de BEATs y la ausencia total de audio, lo que permite aislar el efecto de cada representacion.

Los checkpoints se distribuyen en pytorch/safetensors con licencia MIT y ocupan 458,3 GB en total. El repositorio incluye pesos de simulador (conjunto Place-Sounding, 8 tareas x 200 episodios) y de robot real (6 tareas x 200 episodios), con tres semillas por configuracion en el simulador. No se declaran idiomas soportados ni tamano de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelos SELD de red neuronal sobre senal FOA y politicas VLA sobre backbones pi0.5 (LoRA, encoder de vision congelado), SmolVLA y GR00T N1.7 |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en precision de entrenamiento, safetensors y .pt) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pi0.5 y SmolVLA) y PyTorch .pt (SELD y GR00T N1.7) |

## Arquitectura y entrenamiento

El repositorio distingue dos capas. Por un lado, dos modelos SELD que transforman una senal de microfono FOA en slots de sonido con clase y direccion: uno entrenado para simulacion (AVLABench) y otro para robot real. Ambos parten del mismo modelo SELD FOA de 8 clases y se ajustan sin usar los episodios de los conjuntos de entrenamiento de las politicas. El mejor checkpoint del modelo de simulador se obtiene en el paso 4000 (0,60336 de puntuacion de validacion) y el de robot real en el paso 4500 (0,64621).

Por otro lado, las politicas VLA se entrenan sobre dos conjuntos: Place-Sounding para simulador (8 tareas x 200 episodios, con slots generados por el SELD de simulador) y un conjunto de robot real (6 tareas x 200 episodios, con slots del SELD de robot real). Todas las politicas pi0.5 emplean LoRA con el encoder de vision congelado y se guardan en el ultimo paso (20 000) de su ejecucion. La rama pi0.5 cubre SORI v2 (learn-scale), textmarkdot (colores de slot), text cue (textazel), S2A2-style, MuseVLA-style, caracteristica SELD, BEATs (4 tokens), sin audio y ablaciones de SORI v2 (sin mapa "what" y otras). La rama SmolVLA replica el simulador con tres semillas y la rama GR00T N1.7 guarda pesos en `step_20000`. Cada checkpoint incluye `source.json` o `run_config.json` con la configuracion de entrenamiento, la ejecucion y el conjunto usado, ademas de `norm_stats.json` por conjunto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas a partir de vision, lenguaje y, opcionalmente, audio espacial segun la variante.
- Localizacion y deteccion de eventos sonoros (SELD) sobre senal FOA: clase y direccion de cada evento.
- Integracion multimodal de audio en politicas VLA, con representaciones alternativas (slots SORI v2, marcas de texto, caracteristica SELD, tokens de BEATs, sin audio).
- Ejecucion en simulacion (AVLABench) y en robot real segun la rama utilizada.
- Ajuste fino mediante LoRA sobre pi0.5 con encoder de vision congelado.
- No se documentan capacidades de chat general, razonamiento textual, generacion de codigo, tool calling ni soporte de agentes multi-paso.

## Casos de uso

- Localizacion de eventos sonoros en robotica: los modelos SELD del repositorio convierten una senal FOA en slots de clase y direccion, utiles para tareas de navegacion o manipulacion que dependen de donde suena algo.
- Politica de manipulacion en simulacion: usar los checkpoints pi0.5 sobre Place-Sounding para reproducir los experimentos del articulo en AVLABench con 8 tareas y 200 episodios cada una.
- Despliegue en robot real: emplear los checkpoints de la rama `real_robot` para las 6 tareas del conjunto real, con slots generados por el SELD especifico de robot real.
- Investigacion comparativa de fusion auditiva: los checkpoints S2A2-style, MuseVLA-style, textmarkdot, text_cue, seld_feature, beats_4tokens y no_audio permiten repetir la comparativa de formas de dar audio a una politica VLA.
- Estudios de reproducibilidad y varianza: las tres semillas (42, 1 y 2) por configuracion en simulador facilitan analisis de sensibilidad al azar de entrenamiento.
- Base para fine-tuning propio: los pesos LoRA de pi0.5 y los checkpoints SmolVLA/GR00T N1.7 pueden servir de punto de partida para adaptar politicas a nuevas tareas con audio.

## Benchmarks y rendimiento

| Modelo SELD | Mejor paso | Puntuacion de validacion |
|---|---|---|
| `otf_fsd8_ft_vlabench_exvla` (simulador) | 4000 | 0,60336 |
| `otf_fsd8_ft_robot_exvla` (robot real) | 4500 | 0,64621 |

No se han publicado resultados de benchmarks de las politicas VLA (tasa de exito por tarea, etc.) en la informacion disponible; la model card solo enlaza las tablas del articulo sin incluirlas.

## Requisitos de hardware

- El repositorio completo ocupa 458,3 GB, por lo que no cabe en un disco domestico medio; conviene descargar solo las ramas necesarias.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del backbone (pi0.5, SmolVLA o GR00T N1.7) y de si se usa LoRA.
- GPU recomendadas: no disponibles; por el tipo de politicas VLA y el tamano de los backbones, se espera uso en GPU de datacenter, pero no hay datos concretos en la model card.
- Opciones de despliegue: no se documentan (no hay menciones a vLLM, llama.cpp, Ollama ni TGI; el pipeline de Hugging Face es `robotics`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | SORI (kivod) | Alternativas de la comparativa del articulo |
|---|---|---|
| Enfoque | Audio espacial FOA como slots SELD para politicas VLA | S2A2-style, MuseVLA-style, text cue, SELD feature, BEATs, sin audio |
| Backbones | pi0.5 (LoRA), SmolVLA, GR00T N1.7 | Los mismos backbones comparten la comparativa interna |
| Licencia | MIT | No disponible |
| Disponibilidad | Checkpoints publicos en Hugging Face | No disponible |

No se dispone de datos externos de modelos comparables fuera de la propia comparativa interna del articulo; no se han publicado numeros comparativos en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no declara idiomas soportados ni contexto; es un conjunto de checkpoints experimentales de robotica, no un modelo de lenguaje generalista.
- Los pesos estan en precision de entrenamiento (safetensors y .pt); no se ofrecen versiones cuantizadas como GGUF.
- Las politicas pi0.5 usan LoRA con encoder de vision congelado, lo que limita la adaptabilidad de la parte visual.
- Los SELD se entrenaron sin los episodios de los conjuntos de entrenamiento de las politicas; su rendimiento fuera de esos dominios no esta documentado.
- No hay datos publicados de exito por tarea de las politicas VLA en la model card; no conviene asumir rendimiento superior a las alternativas sin consultar el articulo.
- La licencia MIT permite uso comercial, pero no se especifican las licencias subyacentes de los backbones (pi0.5, SmolVLA, GR00T N1.7), que deben revisarse por separado.
- El tamano de 458,3 GB y el estado del repositorio (0 descargas, 0 likes, creado en diciembre de 2026) sugieren un artefacto de investigacion reciente, sin validacion externa conocida.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto abierto, pero las politicas pueden producir acciones erroneas fuera de la distribucion de entrenamiento.

## Enlaces

- Repositorio de modelos: https://huggingface.co/kivod/SORI
- Repositorio de datos citado en la model card: https://huggingface.co/datasets/kivod/SORI
- Articulo de SORI: no disponible como enlace en la informacion proporcionada
- Otros enlaces (paper, blog, demo): no disponibles
