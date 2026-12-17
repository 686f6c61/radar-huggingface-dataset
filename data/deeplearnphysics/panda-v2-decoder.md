# DeepLearnPhysics/Panda-V2-Decoder

## Resumen

Panda-V2-Decoder es el decodificador de consultas (query decoder) del detector Panda V2 (`panda-detector-v2m1`), un modelo de segmentacion panoptica sobre nubes de puntos para detectores de fisica de particulas. Lo desarrolla el grupo DeepLearnPhysics y se distribuye como un checkpoint parcial (`decoder_core.pth`) que contiene unicamente los bloques del decodificador y la normalizacion final (92 tensores), con el objetivo de inicializar el decodificador en las recetas de fine-tuning de la libreria `pimm`.

El modelo esta preentrenado sobre escenas sinteticas y esta disenado para transferirse a detectores muy distintos entre si: LArTPC, sPHENIX y detectores Cherenkov de agua. Su relevancia radica en que forma parte de un esfuerzo de representacion a nivel de sensor ("Panda Diplomacy", arXiv:2609.00611) que busca un backbone y un decodificador comunes para fisica de altas energias y fisica nuclear, evitando entrenar desde cero para cada experimento.

No es un modelo de lenguaje: es un componente de vision 3D para segmentacion panoptica de nubes de puntos. El repositorio ocupa 0,1 GB y no incluye la banca de consultas ni las cabezas de clasificacion y regresion, que se inicializan de nuevo en cada receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de consultas (query decoder) tipo transformer sobre nubes de puntos, para segmentacion panoptica |
| Parametros totales | no disponible (el checkpoint contiene 92 tensores; no se indica el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre nubes de puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision 3D, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`decoder_core.pth`) |

## Arquitectura y entrenamiento

El componente es el decodificador de consultas del detector Panda V2. Segun la model card, `decoder_core.pth` contiene los bloques del decodificador y la normalizacion final, con 92 tensores. El nucleo se preentreno con una banca aprendida de 64 consultas (queries), pero su atencion no incluia terminos posicionales ni para las consultas ni para los puntos. Por eso la receta recomienda activar `zero_init_positions=True` en el detector, de modo que la tabla posicional de consultas (`query_embed`) y la salida del MLP posicional de puntos arranquen en cero, tal como se describe en el articulo.

El checkpoint es deliberadamente parcial: no incluye la banca de consultas (`query_feat`), la proyeccion de puntos ni las cabezas de clasificacion y regresion, que conservan su inicializacion fresca. La carga se realiza con `strict=False` mediante el hook `CheckpointLoader` de `pimm`, mapeando el prefijo `decoder.` a `model.decoder.`. El preentrenamiento se hizo sobre escenas sinteticas; no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Segmentacion panoptica de nubes de puntos: produce instancias y clases sobre eventos de detectores de particulas.
- Decodificacion por consultas: emplea una banca de 64 consultas aprendidas para extraer objetos de la nube de puntos.
- Transferencia entre dominios de detector: disenado para LArTPC, sPHENIX y Cherenkov de agua con el mismo decodificador.
- Inicializacion para fine-tuning: pensado como punto de partida en las recetas `configs/panda/v2/finetune` de `pimm`.
- Compatibilidad con el ecosistema `pimm` mediante `CheckpointLoader` y la configuracion `panda-detector-v2m1`.
- No dispone de generacion de texto, razonamiento linguistico, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Segmentacion de eventos en LArTPC: cargar el decodificador con `zero_init_positions=True` y fine-tunear sobre eventos del detector para separar trazas y depositos de energia en instancias.
- Reconstruccion en sPHENIX: reutilizar el decodificador preentrenado en escenas sinteticas como inicializacion y adaptarlo a la geometria y resolucion del detector.
- Detectores Cherenkov de agua: emplear el mismo decodificador como base para segmentacion panoptica en un dominio con caracteristicas de nube de puntos muy distintas.
- Investigacion en representacion a nivel de sensor: usar el checkpoint como pieza del marco "Panda Diplomacy" para estudiar transferencia entre experimentos de altas energias y fisica nuclear.
- Desarrollo de recetas de fine-tuning: integrar el checkpoint en `configs/panda/v2/finetune` con el hook `CheckpointLoader` y `strict=False` para reproducir los resultados del articulo.
- Prototipado rapido de pipelines de vision 3D: al ocupar 0,1 GB y contener solo el decodificador, permite iterar sobre cabezas de clasificacion y regresion sin recargar todo el detector.
- Evaluacion comparativa de decodificadores: servir de referencia para medir el efecto de inicializar el decodificador desde escenas sinteticas frente a entrenamiento desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB, pero no se indica el consumo en inferencia ni el tamano completo del detector `panda-detector-v2m1`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: integracion mediante la libreria `pimm` (PyTorch) y el hook `CheckpointLoader`; no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El checkpoint es un componente parcial (solo decodificador) de un detector especifico, por lo que una comparativa directa con otros modelos de segmentacion panoptica de nubes de puntos requeriria datos que no aparecen en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Panda-V2-Decoder | no disponible | no disponible | no disponible | no disponible | Hugging Face (DeepLearnPhysics) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint es parcial: no incluye la banca de consultas (`query_feat`), la proyeccion de puntos ni las cabezas de clasificacion y regresion; hay que cargarlo con `strict=False`.
- Requiere activar `zero_init_positions=True` para reproducir el comportamiento descrito en el articulo; sin ello, la inicializacion posicional no coincide.
- Preentrenado sobre escenas sinteticas: el rendimiento en datos reales depende del fine-tuning por detector.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No es un modelo de lenguaje: no soporta texto, codigo, tool calling ni agentes.
- No se publican benchmarks ni metricas de rendimiento en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/DeepLearnPhysics/Panda-V2-Decoder
- Repositorio `pimm`: https://github.com/DeepLearnPhysics/particle-imaging-models
- Articulo (arXiv:2609.00611): https://arxiv.org/abs/2609.00611
- Recetas de fine-tuning: `configs/panda/v2/finetune` dentro del repositorio `pimm`
