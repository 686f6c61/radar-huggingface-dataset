# drobson03/mappu-gen3

## Resumen

Mappu Gen-3 (`drobson03/mappu-gen3`) es un modelo autorregresivo de generacion de beatmaps para osu!standard a partir de audio completo, desarrollado por el usuario drobson03 dentro del proyecto [drobson03/mappu](https://github.com/drobson03/mappu). Con aproximadamente 125 millones de parametros, traduce una pista de audio junto con una referencia de beat-grid y etiquetas de estilo al lenguaje de objetos nativo de osu!: golpes, sliders, curvas Bezier, repeticiones y cambios de combo. El problema que resuelve es el "mapping" asistido: generar un beatmap jugable y coherente con la estructura ritmica de la cancion sin tener que disenarlo manualmente en el editor.

El modelo es relevante para la comunidad de osu! y para desarrolladores interesados en generacion secuencial condicionada por audio, porque combina un encoder de audio a dos escalas (espectrogramas HPSS estereo con ventana deslizante fina y un transformer de rejilla de pulsos a nivel de cancion) con un decodificador causal externo y un subdecodificador de micro-tokens. Llama la atencion por su licencia MIT sin restricciones de acceso (sin autenticacion obligatoria en Hugging Face) y por un proceso de ajuste fino en dos etapas evaluado con `rosu-pp`, la implementacion exacta de `osu!lazer` para el calculo de star rating, aim y speed. El repositorio ocupa unos 0.5 GB y los pesos se distribuyen en un unico `model.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: encoder de audio HPSS a dos escalas (Conformer de ventana deslizante + transformer de rejilla de pulsos) + decoder autorregresivo + subdecoder de micro-tokens |
| Parametros totales | ~125 M (124.974.136) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.safetensors`; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo audio-to-beatmap, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone tiene unos 125 M de parametros y se organiza en tres bloques. Primero, un encoder de audio a dos escalas que parte de espectrogramas HPSS estereo: una rama fina con Conformer de ventana deslizante sobre fragmentos cortos y una rama gruesa con un transformer sobre la rejilla de pulsos completa de la cancion. Segundo, un decoder causal externo que predice eventos temporales de nivel macro. Tercero, un subdecoder de micro-tokens que genera los detalles finos: delta de ritmo, tipo de objeto y nuevo combo, espaciado polar y angulo de giro, span de slider, velocidad de desplazamiento, repeticiones y controles de curva Bezier cubica.

El preentrenamiento usa 204 shards de beatmaps osu!standard del conjunto `project-riz/osu-beatmaps`. La condicionamiento incorpora el star rating, aim y speed calculados con `rosu-pp` (la implementacion de `osu!lazer`), 79 etiquetas comunitarias de osu!std y el ID del mapper. El ajuste fino consta de dos etapas denominadas "Blood", sobre mapas Ranked/Qualified/Loved de ambito local puntuados con `rosu-pp`; los pesos finales exportados son los de EMA (media movil exponencial) en `model.safetensors`.

## Capacidades

- Generacion de beatmaps completos de osu!standard desde cualquier pista de audio en un solo pase autorregresivo.
- Prediccion jerarquica: eventos macro (ritmo) y micro-tokens (tipo de objeto, combo, angulo, sliders con curva Bezier).
- Condicionamiento por etiquetas de estilo: soporta `--default-style-tags` y otras combinaciones configuradas via CLI.
- Condicionamiento opcional por modulos auxiliares externos: `--aux none` (por defecto), `--aux stems` (requiere BS-RoFormer) y `--aux full` (requiere `MuScriptor/muscriptor-small`, con acceso restringido en HF).
- Control de la dificultad objetivo mediante el parametro `--sr 5.5` y la referencia de beat-grid (`--ref-osu`).
- Ajuste de creatividad/presicion mediante `--cfg 1.5` (classifier-free guidance).
- Inferencia local sin autenticacion en Hugging Face ni dependencias de pickle.
- Salida en `output.osz`, compatible con el cliente de osu!.

## Casos de uso

- **Mapping asistido para creadores**: un mapper sube una cancion nueva y una referencia de beat-grid; el modelo produce un `.osz` inicial con 5.5 estrellas que el creador refina en el editor de osu!. Adecuado porque el modelo ya incorpora el star rating de `rosu-pp` como senal de condicionamento.
- **Generacion rapida de borradores para beatmap ranking**: en proyectos donde el ritmo de publicacion es corto, Mappu Gen-3 permite generar los patrones de objetos y sliders en segundos, dejando al humano las decisiones de estilo y timing.
- **Investigacion en generacion condicionada por audio**: por su arquitectura separada en encoder/decoder/subdecoder y la ablacion de modalidades publicada, sirve como linea base reproducible en tareas de audio-to-sequence.
- **Automatizacion de variantes de dificultad**: condicionando con distintos valores de `--sr` y `--cfg` se generan versiones mas faciles o mas exigentes de la misma cancion manteniendo coherencia ritmica.
- **Pipelines de streaming/cache offline**: al ejecutarse con `--aux none` (inferencia por defecto, rapida y sin autenticacion), se puede integrar en scripts o servicios que generen beatmaps en lote.
- **Prototipado de juego y simuladores de osu!**: para entornos que requieren datos de beatmap sinteticos (por ejemplo, entrenamiento de agentes jugadores), Mappu Gen-3 puede generar datasets etiquetados con `rosu-pp`.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la validacion held-out sobre 185 mapas RQL no vistos, reportados como perdidas (menor es mejor):

| Modo de inferencia | val_loss | val_delta | val_type | val_dist | val_angle | val_curve | Auth externo |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Spec-only (`--aux none`, por defecto) | 7.3738 | 0.0697 | 0.3323 | 2.3293 | 2.5385 | 1.7097 | Ninguno (rapido, sin gate) |
| Stems-only (`--aux stems`) | 7.3748 | 0.0698 | 0.3326 | 2.3295 | 2.5386 | 1.7096 | Ninguno (BS-RoFormer) |
| Full (`--aux full`) | 7.3772 | 0.0701 | 0.3331 | 2.3299 | 2.5390 | 1.7099 | `MuScriptor/muscriptor-small` (gated) |

No se han publicado resultados de benchmarks externos tipo MMLU, HumanEval o GSM8K; el modelo no es de texto. Tampoco se publican metricas jugables (por ejemplo, distribucion de star rating generado frente a objetivo).

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la model card. Con ~125 M de parametros y pesos en safetensors de ~0.5 GB, la inferencia en precision nativa deberia caber holgadamente en una GPU de consumo con 8 GB; esta cifra es una estimacion, no un dato verificado por el autor.
- **GPU recomendadas**: no especificadas por el autor. Por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 12 GB, RTX 4090) o incluso una elemento grafica integrada deberia poder ejecutar la inferencia en precision nativa; no hay datos publicados para A100/H100/T4.
- **Cabe en consumer GPU**: si, previsiblemente en practicamente cualquier GPU con >=4 GB de VRAM; no hay confirmacion oficial.
- **Opciones de despliegue**: el autor documenta un pipeline CLI (`python -m mappu.gen3.pipeline`) con descarga automatica del modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no hay versiones GGUF publicadas.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion de modelos comparables en la busqueda web. Los generadores de beatmaps para osu! publicos existentes (por ejemplo, proyectos comunitarios de audio-to-beatmap) no han sido documentados en esta ficha; por tanto, la comparativa directa queda como **no disponible**.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mappu Gen-3 (drobson03) | ~125 M | no disponible | val_loss 7.3738 en 185 mapas RQL | MIT | Hugging Face, sin gate |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Tarea muy especifica**: el modelo solo genera beatmaps osu!standard; no sirve para osu!mania, taiko, catch ni otros juegos de ritmo.
- **Riesgo de alucinacion estructural**: al ser autorregresivo, puede producir patrones poco jugables o inconsistentes con el ritmo real de la cancion; se recomienda validacion con `rosu-pp` y revision humana.
- **Dependencia de la referencia de beat-grid**: el propio pipeline exige `--ref-osu` y `--no-refine-timing` para un resultado determinista; sin una referencia de timing, la calidad puede degradarse (no se documenta el efecto exacto).
- **Modulos auxiliares**: los modos `--aux stems` y `--aux full` requieren modelos externos (BS-RoFormer y `MuScriptor/muscriptor-small`, este ultimo con acceso restringido en HF). El modo por defecto es `--aux none`.
- **Idiomas y sesgos**: no se documentan sesgos; las etiquetas de estilo provienen de 79 tags comunitarios de osu!std, por lo que el estilo generado reflejara la distribucion de los mapas del dataset.
- **Licencia MIT**: permite uso comercial, pero el autor pide explicitar el uso de IA en los beatmaps generados.
- **Sin datos de benchmarks externos**: la unica evaluacion publicada es de perdidas en validacion interna; no hay evidencia cuantitativa de calidad jugable frente a beatmaps humanos.
- **Repositorio muy reciente y con 0 descargas**: publicado el 26-12-2026, sin feedback de la comunidad; usar con cautela en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drobson03/mappu-gen3
- Repositorio del proyecto: https://github.com/drobson03/mappu
- Dataset de beatmaps de preentrenamiento: https://huggingface.co/datasets/project-riz/osu-beatmaps
- Modelo auxiliar (gated, modo `--aux full`): https://huggingface.co/MuScriptor/muscriptor-small
- `rosu-pp` (evaluador de star rating y aim/speed): no disponible en la informacion proporcionada
- BS-RoFormer (modo `--aux stems`): no disponible en la informacion proporcionada
