# drobson03/mappu

## Resumen

Mappu (`drobson03/mappu`) es un modelo generativo autoregresivo de 125 millones de parametros que genera mapas completos de osu!standard a partir de audio. Lo desarrolla el usuario drobson03 y se distribuye bajo licencia MIT en Hugging Face, con el codigo de inferencia disponible en su repositorio de GitHub.

El modelo resuelve un problema de generacion secuencial estructurada: convertir una pista musical en una secuencia de objetos jugables (circulos, sliders con curvas Bezier cubicas, repeticiones y combinaciones) alineados con el ritmo. Para ello combina un encoder de audio estereo a dos escalas mediante HPSS (separacion armonico-percusiva) y rejilla de beats con un decodificador causal externo y un sub-decodificador de micro-tokens que predice delta de ritmo, tipo de objeto, espaciado polar, angulo de giro, velocidad y repeticiones del slider.

Es relevante ahora porque propone una arquitectura hibrida audio-a-secuencia especifica de dominio, con validacion sobre 185 mapas Ranked/Qualified/Loved no vistos y una ablacion de modalidades que muestra que el modo por defecto (solo espectrograma) obtiene el mejor `val_loss` (7,3738) sin depender de modelos externos ni de autenticacion en Hugging Face. El repo ocupa 0,9 GB y los pesos suman 124.974.136 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer/Conformer hibrido: encoder de audio estereo HPSS a dos escalas (Conformer de ventana deslizante fina + Transformer de beats sobre la cancion completa), decodificador causal externo y sub-decodificador de micro-tokens |
| Parametros totales | 124.974.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX) |
| Idiomas soportados | no disponible (modelo audio-a-secuencia, sin salida en lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (EMA), ONNX |

## Arquitectura y entrenamiento

La arquitectura tiene tres bloques principales. El backbone de 125M parametros incluye un encoder de audio estereo con separacion HPSS a dos escalas: un Conformer de ventana deslizante fina para la resolucion local y un Transformer de beats sobre la cancion completa para el contexto global. A continuacion, un decodificador causal externo genera la secuencia de objetos y un sub-decodificador de micro-tokens predice los atributos finos de cada objeto: delta de ritmo, tipo de objeto y nuevo combo, espaciado polar y angulo de giro, span, velocidad y repeticiones del slider, y controles de curva Bezier cubica.

El preentrenamiento uso 204 shards de beatmaps osu!standard del dataset `project-riz/osu-beatmaps`, puntuados con `rosu-pp` de osu!lazer exacto (star rating, aim, speed), junto con 79 etiquetas comunitarias de osu!std y condicionamiento por ID de mapper. Despues se aplico un fine-tuning en dos etapas con `rosu-pp` sobre mapas locales Ranked/Qualified/Loved; los pesos EMA se exportan en `model.safetensors`. No se documenta el numero total de tokens de audio ni si hubo RLHF o DPO.

La ablacion de modalidades sobre 185 mapas RQL no vistos muestra que el modo `--aux none` (solo espectrograma, por defecto) obtiene el mejor `val_loss` (7,3738), seguido de `--aux stems` (7,3748, requiere BS-RoFormer) y `--aux full` (7,3772, requiere `MuScriptor/muscriptor-small`, con acceso restringido). En todas las metricas (`val_delta`, `val_type`, `val_dist`, `val_angle`, `val_curve`) el modo por defecto es igual o mejor, lo que indica que las modalidades auxiliares no aportan ganancia en esta validacion.

## Capacidades

- Generacion autoregresiva de mapas osu!standard completos a partir de audio de una cancion entera.
- Prediccion de estructura ritmica: delta de ritmo por objeto.
- Prediccion de tipos de objeto y gestion de nuevos combos.
- Generacion de sliders con geometria: span, velocidad, repeticiones y controles de curva Bezier cubica.
- Control de colocacion espacial mediante representacion polar: espaciado y angulo de giro.
- Condicionamiento por estilo y parametros de generacion: `--sr` (star rating), `--default-style-tags` y `--cfg` (guia libre de clasificador).
- Condicionamiento por ID de mapper durante el entrenamiento.
- Inferencia sin dependencias de terceros ni autenticacion en modo por defecto (`--aux none`).
- No soporta tool calling, agentes, vision ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Generacion automatica de beatmaps para osu!standard: a partir de un MP3, el modelo produce una secuencia completa de objetos jugables con sliders y curvas, adecuada como borrador para mappers que quieren acelerar la fase inicial de mapeo.
- Control de dificultad por star rating: el parametro `--sr 5.5` permite generar mapas orientados a un nivel de dificultad concreto, util para creadores de paquetes de beatmaps calibrados.
- Condicionamiento por estilo: `--default-style-tags` y `--cfg 1.5` permiten ajustar el estilo de generacion y la adherencia al condicionamiento, util para explorar variantes de un mismo tema.
- Generacion masiva de candidatos para curacion: al ser un modelo de 125M y sin autenticacion externa, se pueden generar varios mapas por cancion y seleccionar los mejores con `rosu-pp` en un pipeline local.
- Investigacion en generacion audio-a-secuencia: la arquitectura hibrida Conformer + Transformer de beats y el sub-decodificador de micro-tokens sirven como referencia reproducible para tareas de generacion estructurada con restricciones geometricas.
- Integracion en herramientas de mappers: el repo incluye inferencia ONNX y safetensors, lo que facilita empaquetar el modelo en un plugin o CLI que genere borradores dentro de un flujo de edicion existente.
- Evaluacion comparativa de mappers asistidos: la tabla de validacion con `val_loss`, `val_delta`, `val_type`, `val_dist`, `val_angle` y `val_curve` permite medir objetivamente el impacto de distintas configuraciones de inferencia.

## Benchmarks y rendimiento

Resultados de validacion sobre 185 mapas Ranked/Qualified/Loved no vistos (info del modelo):

| Modo de inferencia | `val_loss` | `val_delta` | `val_type` | `val_dist` | `val_angle` | `val_curve` | Auth externa |
|---|---:|---:|---:|---:|---:|---:|---|
| Spec-only (`--aux none`, por defecto) | 7,3738 | 0,0697 | 0,3323 | 2,3293 | 2,5385 | 1,7097 | No (rapido y sin restricciones) |
| Stems-only (`--aux stems`) | 7,3748 | 0,0698 | 0,3326 | 2,3295 | 2,5386 | 1,7096 | No (BS-RoFormer) |
| Full (`--aux full`) | 7,3772 | 0,0701 | 0,3331 | 2,3299 | 2,5390 | 1,7099 | Si (`MuScriptor/muscriptor-small`, acceso restringido) |

No se han publicado resultados de benchmarks comparativos frente a otros modelos de generacion de beatmaps en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano (125M parametros, repo de 0,9 GB en safetensors + ONNX), se espera que quepa en GPUs de consumo, aunque no hay datos publicados de VRAM pico.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: probable por el tamano de los pesos, pero no confirmado con mediciones.
- Opciones de despliegue: inferencia via CLI del repositorio (`mappu generate song.mp3 --sr 5.5 --default-style-tags --cfg 1.5`), pesos ONNX y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han encontrado en la informacion proporcionada modelos comparables de generacion de beatmaps osu!standard con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Es un modelo especifico de dominio: solo genera beatmaps osu!standard y no responde a prompts en lenguaje natural ni tareas generales de texto.
- No hay datos publicados de sesgos, aunque el entrenamiento con etiquetas comunitarias y condicionamiento por ID de mapper puede reproducir estilos y sesgos de los mappers del dataset.
- Riesgo de alucinacion estructural: el modelo puede generar patrones no jugables o mal alineados con el ritmo; la validacion cuantitativa (`val_loss` 7,3738, `val_delta` 0,0697) no garantiza jugabilidad percibida.
- El modo `--aux full` requiere `MuScriptor/muscriptor-small`, con acceso restringido en Hugging Face, y no mejora al modo por defecto en la validacion.
- La model card pide explicitamente declarar el uso de IA en los beatmaps generados; aunque la licencia MIT permite uso comercial, conviene revisar las normas de la comunidad osu! sobre mapas asistidos por IA.
- No se documentan la longitud de contexto ni el maximo de duracion de audio soportado; el modelo esta pensado para canciones completas, pero sin cifras publicadas.
- Los metadatos del Hub indican 0 descargas y 0 likes, y el pipeline no esta definido: es un modelo reciente y sin validacion externa de la comunidad.
- No se han publicado tipos de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos fuera de PyTorch/ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/drobson03/mappu
- Repositorio GitHub: https://github.com/drobson03/mappu
- Dataset de beatmaps citado: `project-riz/osu-beatmaps`
- Modelo auxiliar opcional: `MuScriptor/muscriptor-small`
