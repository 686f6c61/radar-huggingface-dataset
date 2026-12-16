# arbora-anon/arbora-qwen3-8b-path-scorer-v2

## Resumen

Arbora Qwen3-8B path scorer (v2) es un componente auxiliar publicado por el usuario anónimo `arbora-anon` como parte de la liberación de código del artículo "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters", actualmente en revisión anónima. No es un modelo generativo completo, sino un conjunto de tres tensores (`candidate_selector.*`) que implementan el path scorer del drafter DFlash2 de Qwen3-8B (`arbora-qwen3-8b-dflash2-drafter`), entrenado con la función de pérdida de árbol (*tree loss*) del path selector de dicho drafter, en el paso 4.000 de entrenamiento.

Su función es puntuar rutas candidatas dentro de un esquema de decodificación especulativa por difusión de bloques, permitiendo seleccionar las trayectorias más probables antes de que el modelo objetivo las verifique. Se integra en el drafter mediante el script `build_scorer_export.py` del repositorio Arbora y corresponde a la fila "Arbora w/o experts" en la comparativa del artículo.

El repositorio ocupa 0,2 GB y contiene únicamente el fichero `qwen3-8b-path-scorer.safetensors`. Se publica bajo licencia Apache 2.0, con avisos de terceros en `NOTICE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Path scorer (selector de candidatos) acoplado a un drafter de difusion de bloques DFlash2 sobre Qwen3-8B |
| Parametros totales | No disponible (el repo contiene solo tres tensores `candidate_selector.*`; el tamaño del fichero es de 0,2 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`qwen3-8b-path-scorer.safetensors`) |

## Arquitectura y entrenamiento

El componente es un path scorer que se inserta en el drafter DFlash2 (un drafter de difusión de bloques para decodificación especulativa) asociado al modelo objetivo Qwen3-8B. El path scorer recibe las rutas candidatas generadas por el drafter y las puntúa mediante el módulo `candidate_selector`, que se materializa en tres tensores exportados en el fichero safetensors. La integración se realiza con el script `arbora/path_scorer/build_scorer_export.py`, que toma el directorio del drafter, el fichero safetensors y un directorio de salida, y produce el drafter con nombre local `qwen3-8b-drafter-path-scorer` (la fila "Arbora w/o experts" del artículo).

El entrenamiento emplea la *tree loss* del path selector del drafter, y el checkpoint publicado corresponde al paso 4.000. Los datos de entrenamiento se construyen a partir de respuestas generadas por el propio modelo objetivo, según la receta y los scripts descritos en el repositorio de código del artículo. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que el componente no es un modelo de lenguaje autónomo sino un módulo de puntuación.

## Capacidades

- Puntuación de rutas candidatas para el drafter DFlash2 de Qwen3-8B en decodificación especulativa por difusión de bloques.
- Selección de trayectorias (*path selection*) guiada por la pérdida de árbol del drafter.
- Integración con el pipeline Arbora de decodificación especulativa (variante sin expertos).
- No dispone de capacidades generativas propias: no genera texto, código ni matemáticas de forma autónoma.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües, de visión ni de audio.
- No se documenta modo de razonamiento (*thinking mode*) ni etiquetas think.

## Casos de uso

- Aceleración de la inferencia de Qwen3-8B en producción: el path scorer permite al drafter DFlash2 priorizar las rutas candidatas más prometedoras antes de la verificación por el modelo objetivo, reduciendo el número de tokens rechazados en decodificación especulativa.
- Investigación en decodificación especulativa: sirve como punto de partida reproducible para experimentar con selectores de candidatos en drafters de difusión de bloques, al estar el código y la receta de entrenamiento publicados en el repositorio Arbora.
- Reproducción de resultados del artículo: corresponde a la configuración "Arbora w/o experts", útil para comparar el efecto del path scorer frente a variantes con mezcla de especuladores.
- Evaluación de técnicas de *tree loss*: el checkpoint en el paso 4.000 permite analizar la convergencia de la pérdida de árbol en el path selector sin reentrenar desde cero.
- Integración en pipelines de serving con drafter dedicado: al exportarse con `build_scorer_export.py` sobre un directorio de drafter, puede incorporarse a un servidor de inferencia que ya use el drafter DFlash2 de Qwen3-8B.
- Estudio de compromiso latencia-calidad: al ser un componente ligero (0,2 GB) acoplado a un drafter existente, facilita medir el impacto del path scorer en el throughput sin modificar el modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el componente añade 0,2 GB de pesos al drafter DFlash2 y al modelo objetivo Qwen3-8B, por lo que el requisito real depende del drafter y del modelo objetivo.
- GPU recomendadas: no disponibles en la información proporcionada; el artículo no detalla el hardware de evaluación en la model card.
- Compatibilidad con GPU de consumo: no disponible; depende del drafter y del modelo objetivo sobre los que se aplique.
- Opciones de despliegue: integración mediante el script `arbora/path_scorer/build_scorer_export.py` del repositorio Arbora; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbora-qwen3-8b-path-scorer-v2 | Path scorer para drafter DFlash2 (Qwen3-8B) | No disponible (0,2 GB en safetensors) | No disponible | Apache-2.0 | Hugging Face (repo `arbora-anon/arbora-qwen3-8b-path-scorer-v2`) |
| arbora-qwen3-8b-dflash2-drafter | Drafter de difusión de bloques DFlash2 | No disponible | No disponible | No disponible | Referenciado en la model card como drafter base |
| z-lab/Qwen3-8B-DFlash-b16 | Modelo base del drafter | No disponible | No disponible | No disponible | Hugging Face (`z-lab/Qwen3-8B-DFlash-b16`) |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El componente no es un modelo generativo: no puede usarse de forma aislada para tareas de texto, código o razonamiento.
- Requiere el drafter DFlash2 de Qwen3-8B y el script `build_scorer_export.py` del repositorio Arbora para su uso; sin ellos, el fichero safetensors carece de utilidad práctica.
- La model card no documenta sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas del componente.
- El artículo asociado está en revisión anónima, por lo que los resultados y la metodología pueden cambiar antes de la publicación final.
- No se documentan restricciones adicionales de uso comercial más allá de la licencia Apache 2.0; deben revisarse los avisos de terceros en `NOTICE`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha validado su uso en producción.
- No se especifican requisitos de hardware ni compatibilidad con frameworks de serving, lo que dificulta su integración directa en entornos de producción sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3-8b-path-scorer-v2
- Modelo base del drafter: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
- Código e instrucciones del artículo (revisión anónima): https://anonymous.4open.science/r/arbora-7ABE
