# MinShirley/Compact-and-Unified-Feed-Forward-4D-Gaussian-Splatting

## Resumen
Compact and Unified Feed-Forward 4D Gaussian Splatting es un modelo de reconstruccion y sintesis de vistas novedosas para video volumetrico (4D) desarrollado por autores academicos (Minseo Lee y colaboradores, preprint arXiv:2612.40687 de 2026). A partir de videos multivista sincronizados y sin poses de camara explicitas, el modelo reconstruye de forma feed-forward una unica representacion 4D de Gaussian splats compacta y unificada, evitando la optimizacion por escena que exigen los enfoques clasicos de 4D Gaussian Splatting.

El modelo se distribuye como un checkpoint de solo pesos (3,3 GB) procedente del paso 1.500 de la etapa 2 del entrenamiento, evaluado en los conjuntos N3DV y ExoRecon a resolucion 448x448. En N3DV obtiene PSNR 22,29, SSIM 0,693 y LPIPS 0,180; en ExoRecon alcanza PSNR 26,31, SSIM 0,846 y LPIPS 0,107.

Es relevante porque elimina dos cuellos de botella tipicos del campo: la necesidad de poses de camara conocidas y el coste de optimizacion por escena, lo que abre la puerta a reconstruccion 4D directa y rapida en entornos de investigacion y produccion. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red feed-forward de reconstruccion de Gaussian splatting 4D (interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision 4D, no lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (salida visual, sin idioma) |
| Licencia | no disponible |
| Formato de pesos | checkpoint .ckpt (3,3 GB), SHA-256 8b4e03a2c29567096e6921520a95c196074c6afe98efc1546f56344b2f4b984a |

## Arquitectura y entrenamiento
El metodo reconstruye una representacion 4D de Gaussian splats compacta y unificada a partir de videos multivista sincronizados sin poses de camara, en un solo paso feed-forward. El nombre del checkpoint (`20261117_044818_ddp4_seed2_from10k_nosh_5k_step1500.ckpt`) indica entrenamiento con paralelismo DDP en 4 dispositivos, semilla 2, entrenamiento continuado desde un modelo de 10k pasos ("from10k") y evaluacion en el paso 1.500 de la etapa 2; el sufijo `nosh` se asocia habitualmente a entrenamiento sin spherical harmonics, pero no se detalla en la informacion disponible.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO (no aplicable a un modelo generativo visual) ni innovaciones tecnicas mas alla del propio paradigma feed-forward y unificado con eliminacion explicita de poses. La evaluacion se limita a 448x448 en 6 escenas de N3DV y 5 de ExoRecon.

## Capacidades
- Reconstruccion 4D de escenas dinamicas a partir de videos multivista sincronizados.
- Eliminacion explicita de poses de camara: no requiere calibracion previa.
- Sintesis de vistas novedosas en tiempo y espacio (novel time & view en N3DV; novel time en ExoRecon).
- Reconstruccion feed-forward en un unico pase, sin optimizacion por escena.
- Salida de representacion compacta y unificada en forma de 4D Gaussian splats.
- Generacion de nubes de puntos para visualizadores interactivos (incluidas en `project_page/`).
- no disponible: soporte de tool calling, function calling, agentes, capacidades multilingues, thinking mode, audio o texto.

## Casos de uso
- Reconstruccion volumetrica de video en investigacion: usar el checkpoint con `example/run.py n3dv --scene cut_roasted_beef` para obtener una representacion 4D de una escena dinamica sin calibrar camaras, aprovechando la reconstruccion feed-forward.
- Sintesis de vistas novedosas para VR/AR: interpolar camaras intermedias y nuevos instantes temporales a partir de los splats 4D resultantes, util para generar contenido estereoscopico o libre de punto de vista.
- Captura de movimiento sin marcadores: a partir de videos multivista sincronizados, reconstruir la dinamica de la escena como splats 4D para analisis o edicion posterior.
- Edicion y retoque de video volumetrico: la representacion compacta y unificada facilita manipulaciones sobre el espacio-tiempo (por ejemplo, recorte temporal o por region) sobre una unica estructura.
- Prototipado de pipelines de vision 4D: integrar el modelo como etapa de reconstruccion dentro de pipelines de investigacion o produccion que requieran escenas dinamicas a 448x448.
- Validacion comparativa de metodos 4DGS: utilizar las metricas N3DV y ExoRecon como base reproducible para comparar nuevos metodos frente a este checkpoint, empleando los datos y scripts del repo de codigo.
- Demo interactiva de nubes de puntos: cargar los ficheros de `project_page/` en un visor para explorar las reconstrucciones publicadas sin ejecutar el modelo.

## Benchmarks y rendimiento
Resultados publicados en la model card (medias sobre las escenas evaluadas a 448x448; no se han publicado comparativas con otros modelos en la informacion disponible):

| Dataset | Evaluacion | Escenas | PSNR | SSIM | LPIPS |
|---|---|---|---|---|---|
| N3DV | Tiempo y vista novedosos (camara no vista) | 6 | 22,29 | 0,693 | 0,180 |
| ExoRecon | Tiempo novedoso (camara de entrada) | 5 | 26,31 | 0,846 | 0,107 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware
- VRAM estimada: no disponible explicitamente; el checkpoint pesa 3,3 GB en precision de entrenamiento (float32/bf16/float16 no especificado), lo que sugiere un requisito de memoria de al menos el doble o triple del tamano del checkpoint para inferencia con activaciones.
- GPU recomendadas: no disponible; el entrenamiento uso DDP en 4 dispositivos, pero no se especifica el modelo.
- Compatibilidad con GPU de consumo: no disponible; el tamano del checkpoint (3,3 GB) es compatible nominalmente con GPUs de 12-24 GB (RTX 3080/4080/4090) si la inferencia cabe en el presupuesto de memoria, pero no hay dato confirmado.
- Opciones de despliegue: el codigo de referencia del repositorio github.com/MinShirley/Compact-and-Unified-Feed-Forward-4D-Gaussian-Splatting; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision 4D).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han publicado comparativas con otros modelos en la informacion disponible; los metodos clasicos de 4D Gaussian Splatting basados en optimizacion por escena son los competidores naturales, pero no hay datos numericos de ellos en la informacion proporcionada.

| Modelo | Dominio | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Compact and Unified Feed-Forward 4DGS | Video multivista 4D | Feed-forward, sin poses | no aplica (vision 4D) | no disponible | no disponible (0 descargas) |
| no disponible | - | - | - | - | - |

## Limitaciones y advertencias
- Licencia no declarada: no hay autorizacion explicita para uso comercial; conviene contactar con los autores antes de integrarlo en productos.
- Checkpoint de solo pesos: requiere descargar ademas otras pesas preentrenadas y preparar los datos con el codigo del repositorio; no es autocontenido.
- Resolucion de evaluacion limitada a 448x448; el rendimiento a mayores resoluciones no esta documentado.
- Evaluacion restringida a 6 escenas de N3DV y 5 de ExoRecon: la generalizacion a otras condiciones (iluminacion, numero de camaras, densidad de vistas) no esta demostrada.
- Riesgo de artefactos y alucinacion visual en regiones poco observadas o con movimiento rapido, propio de los metodos de splatting.
- No se documenta sesgo de datos ni composicion del dataset de entrenamiento.
- Repositorio con 0 descargas y 0 likes: sin comunidad ni soporte, estado temprano; el enlace al paper (arXiv:2612.40687) debe verificarse.
- Nombre del checkpoint (`from10k`, `nosh`, `step1500`) sugiere un modelo intermedio y no final; pueden existir versiones mas entrenadas no publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/MinShirley/Compact-and-Unified-Feed-Forward-4D-Gaussian-Splatting
- Project page: https://minshirley.github.io/Compact-and-Unified-Feed-Forward-4D-Gaussian-Splatting/
- Paper (arXiv): https://arxiv.org/abs/2612.40687
- Codigo: https://github.com/MinShirley/Compact-and-Unified-Feed-Forward-4D-Gaussian-Splatting
