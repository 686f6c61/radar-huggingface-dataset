# gatheluck/siglip2-giant-nyuv2-linear-probe

## Resumen

SigLIP 2 Giant linear probes for NYUv2 depth es un conjunto de tres sondas lineales (probes) entrenadas sobre el codificador visual congelado de google/siglip2-giant-opt-patch16-384 para estimar profundidad monocular a partir de una unica imagen RGB. Lo desarrolla el equipo Vision Model Baselines (cuenta gatheluck) como parte del experimento NYUv2 recogido en la Figura 3 del trabajo *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo generativo ni un modelo de lenguaje: es un artefacto de evaluacion que mide la calidad de las representaciones del backbone SigLIP 2 en una tarea densa de regresion.

Tecnicamente, cada sonda es una proyeccion de un canal entrenada sobre la rejilla espacial de caracteristicas de 1.536 canales que produce el vision tower congelado de SigLIP 2 Giant. El modelo base es un ViT de tipo SigLIP 2 en variante giant con parche de 16x16 y resolucion nativa de 384, aunque el pipeline de la sonda redimensiona la imagen RGB a 224x224 y lee las caracteristicas espaciales nativas de 14x14. El resultado es un mapa de profundidad por imagen.

Su relevancia es metodologica: proporciona una linea base reproducible y con semillas fijas (0, 1 y 2) para comparar la calidad de features visuales en depth estimation, con RMSE reportado de 0,774 ± 0,003 m sobre 654 imagenes de test de NYUv2 tras alineacion de escala por mediana. Es util para investigadores que quieran validar reproducibilidad de baselines o reutilizar el codificador SigLIP 2 Giant como extractor de features densas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (proyeccion de un canal) sobre vision transformer SigLIP 2 Giant congelado |
| Parametros totales | No disponible (la sonda es una proyeccion de 1.536 canales a 1; el backbone no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 224x224 tras resize, rejilla espacial 14x14) |
| Tipos de cuantizacion | Pesos exportados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT para los parametros entrenados por el equipo; el modelo base SigLIP 2 de Google se obtiene por separado |
| Formato de pesos | Safetensors (un fichero por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

La sonda es una proyeccion lineal de un canal aplicada sobre la rejilla de caracteristicas espaciales de 1.536 canales del codificador visual de SigLIP 2 Giant, que permanece completamente congelado. El codificador base es un transformer de vision con parche 16x16 y resolucion nativa 384; el pipeline de la tarea redimensiona la entrada RGB a 224x224 y consume las features espaciales nativas de 14x14. La salida es un mapa de profundidad de un canal.

El entrenamiento se realizo en la ejecucion de control lineal B5X, usando arrays RGB en orientacion vertical y mapas de profundidad alineados. Se entrenaron tres semillas independientes y los tensores entrenables se redondearon de la precision de entrenamiento a BF16 antes de la exportacion. La evaluacion emplea alineacion de escala por mediana a nivel de imagen, sobre 654 imagenes de test de NYUv2. No se documenta el numero de tokens, la composicion completa del dataset ni el uso de RLHF/DPO, que no aplican a este tipo de sonda.

## Capacidades

- Estimacion de profundidad monocular a partir de una unica imagen RGB, con salida de un canal.
- Extraccion de features densas mediante el backbone SigLIP 2 Giant congelado (rejilla 14x14).
- Evaluacion reproducible de baselines: tres semillas con RMSE reportado y hashes por semilla en task_config.json.
- Verificacion de integridad: los tensores exportados coinciden con el origen tras recarga independiente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Investigacion en representaciones visuales: medir la calidad de las features de SigLIP 2 Giant en una tarea densa de regresion de profundidad, comparando con otros backbones bajo el mismo protocolo.
- Reproducibilidad de baselines: reejecutar la evaluacion con las tres semillas y comprobar el RMSE reportado de 0,774 ± 0,003 m sobre las 654 imagenes de test.
- Control en estudios de probing: usar la sonda lineal como referencia de "control lineal" frente a cabezales mas complejos o fine-tuning completo.
- Prototipado de profundidad en interiores: generar mapas de profundidad aproximados en escenas tipo NYUv2 para tareas de navegacion o reconstruccion a pequena escala.
- Validacion de pipelines de vision: comprobar la integridad de un despliegue del codificador SigLIP 2 comparando las salidas crudas con las del checkpoint nativo.
- Benchmarking interno: incorporar esta sonda como punto de comparacion fijo al evaluar nuevos extractores de features en depth estimation.

## Benchmarks y rendimiento

| Semilla | RMSE (m; menor es mejor) | Fichero |
| ---: | ---: | --- |
| 0 | 0,7700 | seed-0.safetensors |
| 1 | 0,7751 | seed-1.safetensors |
| 2 | 0,7760 | seed-2.safetensors |
| Media de tres semillas | 0,774 ± 0,003 | - |

Evaluacion con alineacion de escala por mediana a nivel de imagen sobre 654 imagenes de test de NYUv2. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la sonda en si ocupa muy poco (una proyeccion de 1.536 canales en BF16), pero requiere cargar el codificador SigLIP 2 Giant completo, cuyo peso no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles; dependen del backbone SigLIP 2 Giant, no de la sonda.
- Cabe en GPU de consumo: no disponible; el coste dominante es el vision tower giant, no la sonda.
- Opciones de despliegue: carga manual con PyTorch y safetensors segun el codigo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/siglip2-giant-nyuv2-linear-probe | Sonda lineal sobre SigLIP 2 Giant | No disponible (backbone no incluido) | 224x224, rejilla 14x14 | RMSE 0,774 ± 0,003 m en NYUv2 | MIT (sonda); base aparte | Hugging Face |
| Otros modelos de depth estimation | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables de parametros, contexto o rendimiento; la comparativa queda limitada a la propia sonda.

## Limitaciones y advertencias

- No es un modelo generativo ni linguistico: no admite prompts de texto, tool calling ni razonamiento.
- La sonda depende del checkpoint oficial de SigLIP 2 Giant fijado en un commit concreto; usar otra version del base puede invalidar los resultados.
- El redondeo de los tensores a BF16 introduce una perdida de precision respecto a la precision de entrenamiento.
- La evaluacion se limita a 654 imagenes de test de NYUv2 con alineacion de escala por mediana; no se recalculo el RMSE completo de las 654 imagenes en la comprobacion de exportacion.
- El dataset, las imagenes fuente, los mapas de profundidad y el modelo base no se incluyen en el repositorio.
- Uso comercial: la sonda es MIT, pero el modelo base SigLIP 2 de Google debe obtenerse por separado y esta sujeto a su propia licencia.
- Riesgo de sesgo y alucinacion no documentado; al ser una regresion densa, los errores se manifiestan como mapas de profundidad imprecisos, no como texto inventado.
- Se solicita citar a Silberman, Kohli, Hoiem y Fergus (ECCV 2012) segun la pagina oficial del dataset NYU.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-nyuv2-linear-probe
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto y leaderboard: https://gatheluck.github.io/VisionModelBaselines/
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
