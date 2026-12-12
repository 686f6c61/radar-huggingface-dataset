# arbora-anon/arbora-qwen3-8b-path-scorer

## Resumen

Arbora Qwen3-8B path scorer es un componente auxiliar de decodificacion especulativa, no un modelo de lenguaje completo. Se trata de un conjunto de tres tensores (`candidate_selector.*`) que implementan el selector de rutas del drafter DFlash2 asociado a Qwen3-8B, entrenado con la perdida de arbol (tree loss) del path selector del drafter en el paso 4.000. Lo publica el autor anonimo `arbora-anon` como parte de la liberacion de codigo del paper "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters", actualmente bajo revision anonima.

El modelo base es `z-lab/Qwen3-8B-DFlash-b16`, un drafter de difusion por bloques construido sobre Qwen3-8B. El path scorer se inserta dentro de ese drafter mediante el script `arbora/path_scorer/build_scorer_export.py` y corresponde a la fila "Arbora w/o experts" (sin mezcla de especuladores). Su relevancia es practica para quienes investigan decodificacion especulativa con drafters de difusion: permite reconstruir el pipeline de seleccion de candidatos del paper sin reentrenar desde cero.

El repositorio pesa solo 0,2 GB porque contiene unicamente los tensores del selector, no los pesos del modelo de 8.000 millones de parametros. La licencia es Apache 2.0 y el entrenamiento se realizo sobre respuestas generadas por el propio modelo objetivo, segun describe la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de rutas (path scorer) sobre drafter de difusion por bloques DFlash2; modelo base Qwen3-8B-DFlash-b16 |
| Parametros totales | no disponible (el repositorio contiene solo tres tensores `candidate_selector.*`; el base es de 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`qwen3-8b-path-scorer.safetensors`) |

## Arquitectura y entrenamiento

El componente es un path scorer que opera dentro de un drafter de decodificacion especulativa basado en difusion por bloques (DFlash2, sobre Qwen3-8B). El drafter propone varios candidatos de continuacion por bloque y el path scorer puntua y selecciona rutas de tokens; el paper lo describe como un "mixture of speculators" con seleccion de candidatos consciente del contexto. Los tensores exportados corresponden a la variante sin expertos, es decir, la configuracion base del selector.

El entrenamiento emplea la perdida de arbol (tree loss) del path selector del drafter y se realizo sobre respuestas generadas por el propio modelo objetivo. El checkpoint publicado corresponde al paso 4.000. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; el codigo de liberacion incluye los scripts que construyen los datos de entrenamiento a partir de un fichero de prompts.

## Capacidades

- Seleccion de rutas de candidatos dentro de un drafter de difusion por bloques para decodificacion especulativa.
- Puntuacion de multiples continuaciones candidatas por bloque (candidate-aware).
- Integracion en el pipeline Arbora mediante el script de exportacion `build_scorer_export.py`.
- No realiza generacion de texto de forma autonoma: es un componente auxiliar del drafter.
- Soporte de tool calling, agentes, vision o audio: no disponible (fuera del alcance del componente).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en decodificacion especulativa: reconstruir el pipeline del paper Arbora con el drafter DFlash2 y evaluar el efecto del path scorer en la tasa de aceptacion de tokens.
- Reproducibilidad de resultados: cargar el checkpoint del paso 4.000 para replicar la fila "Arbora w/o experts" de la comparativa del paper.
- Aceleracion de inferencia de Qwen3-8B: integrar el selector en un drafter para reducir la latencia de generacion en despliegues con el modelo base.
- Experimentos de ablacion: comparar la variante sin expertos con la mezcla de especuladores completa para medir la contribucion del selector.
- Construccion de datasets de destilacion: usar las rutas seleccionadas como senal para entrenar nuevos drafters sobre respuestas del modelo objetivo.
- Desarrollo de herramientas de seleccion de candidatos: reutilizar los tensores `candidate_selector.*` como punto de partida para adaptar el selector a otros modelos base de la familia Qwen3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,2 GB y contiene solo los tensores del selector; la VRAM necesaria la determina el modelo base Qwen3-8B-DFlash-b16 y el drafter completo.
- Para el modelo base de 8B en BF16 se estiman alrededor de 16 GB de pesos, mas cache KV y overhead del drafter; en cuantizacion de 4 bits, aproximadamente 5-6 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas para el pipeline completo: A100 o H100 para evaluacion a gran escala; RTX 4090 (24 GB) puede alojar el base en BF16 con contexto moderado.
- Cabe en GPU de consumo si se cuantiza el modelo base; el selector en si es de tamano despreciable.
- Opciones de despliegue: el pipeline Arbora segun el codigo del paper; para el base, vLLM, TGI o llama.cpp segun el formato disponible del drafter (no documentado en esta ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbora-qwen3-8b-path-scorer | no disponible (tensores del selector) | no disponible | Selector de rutas para drafter DFlash2 | Apache 2.0 | Hugging Face |
| z-lab/Qwen3-8B-DFlash-b16 (base) | 8B | no disponible | Drafter de difusion por bloques | no disponible | Hugging Face |
| Drafters especulativos tipo EAGLE/Medusa | variable | no disponible | Prediccion de tokens especulativos | variable | Hugging Face / repos |

No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: sin el drafter y el modelo base no produce texto.
- Requiere el script de exportacion del repositorio Arbora para integrarse; no es plug-and-play con frameworks estandar.
- Entrenado sobre respuestas del propio modelo objetivo, lo que puede limitar la generalizacion a otros dominios o modelos.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica del componente.
- El paper esta bajo revision anonima; los resultados pueden cambiar en la version final.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los avisos de terceros en `NOTICE`.
- El checkpoint corresponde al paso 4.000; no se documenta si es el mejor checkpoint ni su curva de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3-8b-path-scorer
- Modelo base: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
- Codigo del paper (revision anonima): https://anonymous.4open.science/r/arbora-7ABE
