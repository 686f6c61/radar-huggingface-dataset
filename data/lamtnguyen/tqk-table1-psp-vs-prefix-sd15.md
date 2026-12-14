# LamTNguyen/TQK-table1-psp-vs-prefix-sd15

## Resumen

TQK-table1-psp-vs-prefix-sd15 no es un modelo generativo en sentido estricto, sino un repositorio de artefactos reproducibles para una evaluacion comparativa entre dos metodos de seleccion y reordenacion de muestras en Stable Diffusion 1.5. Lo publica el usuario LamTNguyen en Hugging Face y contiene el codigo, las metricas por imagen y por prompt, y las 3318 imagenes finales generadas durante el experimento. El objetivo es comparar el metodo publicado PSP (screen-and-commit, configuracion `8->4@16->2@32`) con una extension experimental denominada TQK Prefix-8 (`8 x 16-step scout -> top-2 -> 2 x 64-step rerun`), ambos con 256 evaluaciones logicas del modelo por prompt.

El experimento se ejecuta sobre el backbone runwayml/stable-diffusion-v1-5 en fp16, con sampler DDIM, T=64, eta=0, CFG 7.5 y resolucion 512x512. La evaluacion cubre los 553 prompts oficiales de GenEval con 3 repeticiones y protocolo de semillas oficial, y mide con ImageReward, HPS v2.1 y GenEval (Mask2Former + OpenCLIP). Todo el trabajo se realizo en una unica RTX 4090 de 24 GB.

Su relevancia es metodologica: aporta un paquete verificable para auditar como dos estrategias de seleccion de muestras afectan a metricas de calidad y alineacion en difusion texto-a-imagen, con intervalos de confianza bootstrap y recuentos win/tie/loss por prompt. No debe confundirse con un checkpoint utilizable para inferencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: artefactos de evaluacion sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | No disponible (depende del backbone SD1.5 referenciado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion texto-a-imagen; prompts de GenEval) |
| Tipos de cuantizacion | fp16 en el backbone; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (prompts de GenEval en ingles) |
| Licencia | No disponible |
| Formato de pesos | No hay pesos publicados; el repo contiene codigo Python, CSV/JSON de metricas, PNG y trazas en tar |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Documenta un protocolo de evaluacion sobre Stable Diffusion 1.5 con DDIM, 64 pasos, eta=0 y CFG 7.5 a 512x512. Se comparan dos esquemas de asignacion de presupuesto de computo: PSP reparte 8 candidatos iniciales, criba a 4 con 16 pasos y selecciona 2 para refinado a 32 pasos; Prefix-8 ejecuta 8 scouts de 16 pasos, elige los 2 mejores y relanza 2 reruns de 64 pasos. Ambos esquemas consumen 256 evaluaciones logicas del modelo por prompt, lo que permite una comparacion iso-computo.

La evaluacion usa los 553 prompts oficiales de GenEval con 3 repeticiones y semillas base 42/43/44, con semilla candidata = base + candidate_id y latentes emparejados. Las metricas son ImageReward, HPS v2.1 y GenEval oficial con Mask2Former y OpenCLIP. La agregacion emplea bootstrap sobre los 553 prompts con intervalos de confianza al 95% y recuentos win/tie/loss. El hardware de referencia es una RTX 4090 de 24 GB.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 mediante el backbone SD1.5 referenciado.
- Seleccion y reordenacion de candidatos bajo presupuesto de computo fijo (256 evaluaciones logicas).
- Evaluacion cuantitativa con ImageReward, HPS v2.1 y GenEval (Mask2Former + OpenCLIP).
- Analisis pareado por prompt con intervalos bootstrap y recuentos win/tie/loss.
- Reproduccion completa mediante scripts de evaluacion y agregacion incluidos en `code/`.
- Trazas completas de PSP y Prefix por repeticion y prompt en `results/metadata.tar.gz`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es multilingue ni dispone de modo thinking, vision o audio como modelo propio.

## Casos de uso

- Auditoria de metodos de seleccion de muestras: permite reconstruir la comparacion PSP frente a Prefix-8 con los mismos prompts, semillas y presupuesto, verificando los deltas reportados en ImageReward, HPS y GenEval.
- Investigacion en eficiencia de difusion: sirve como base para estudiar como el reparto de pasos (scouts cortos frente a refinado largo) afecta a la calidad final bajo coste fijo.
- Replicacion de resultados academicos: los scripts `evaluate_hps_table1.py`, `run_geneval_table1.sh` y `aggregate_table1.py` permiten reejecutar la evaluacion sobre las imagenes incluidas.
- Analisis estadistico de metricas de imagen: los CSV/JSON por prompt y los resumenes pareados permiten aplicar pruebas estadisticas alternativas o recalcular intervalos.
- Desarrollo de pipelines de evaluacion: el layout `results/` con manifiestos, configuraciones y trazas sirve de plantilla para montar evaluaciones de otros backbones o metodos.
- Docencia y formacion: las 3318 imagenes finales y las trazas asociadas permiten ilustrar el efecto de distintas estrategias de seleccion sobre prompts de GenEval.
- Comparacion de evaluadores: al incluir tres metricas heterogeneas (ImageReward, HPS, GenEval) se puede estudiar su concordancia y sensibilidad a cambios pequenos.

## Benchmarks y rendimiento

Resultados pareados reportados en la model card, con bootstrap sobre 553 prompts:

| Metrica | Prefix-8 | PSP | Delta | IC 95% | W/T/L |
|---|---:|---:|---:|---|---|
| ImageReward | 0.885867 | 0.857099 | +0.028768 | [+0.005398, +0.052932] | 311/0/242 |
| HPS | 0.279760 | 0.280891 | -0.001131 | [-0.002114, -0.000173] | 279/0/274 |
| GenEval | 0.544907 | 0.551537 | -0.006630 | [-0.021097, +0.007233] | 21/510/22 |

Lectura: Prefix-8 mejora ImageReward de forma significativa, PSP mejora HPS de forma significativa pero con magnitud muy pequena, y la diferencia en GenEval no es concluyente al incluir el cero en el intervalo. Los recuentos W/T/L muestran que la mayoria de prompts empatan en GenEval (510 de 553).

## Requisitos de hardware

- VRAM estimada: 24 GB es suficiente para el protocolo completo segun el autor (1 x RTX 4090 24 GB); no se detalla el pico exacto por fase.
- GPU recomendadas: RTX 4090 24 GB (configuracion usada); no se documentan pruebas en A100, H100 u otras.
- Cabe en GPU de consumo: si, al menos en RTX 4090; no se confirma en GPUs de 16 GB o menos.
- Despliegue: no aplica como modelo servible; la reproduccion se hace con scripts Python y bash incluidos en `code/`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repo ocupa 21.1 GB, incluyendo `results/images.tar` (3318 PNG) y `results/metadata.tar.gz`.

## Comparativa con modelos similares

| Elemento | TQK-table1-psp-vs-prefix-sd15 | PSP (Guimaraes & Perona, ECCV 2026) | TQK Prefix-8 |
|---|---|---|---|
| Tipo | Artefactos de evaluacion | Metodo publicado | Extension experimental |
| Backbone | SD1.5 | SD1.5 (en este estudio) | SD1.5 (en este estudio) |
| Presupuesto | 256 evaluaciones logicas | 256 evaluaciones logicas | 256 evaluaciones logicas |
| ImageReward | Comparado | 0.857099 | 0.885867 |
| HPS | Comparado | 0.280891 | 0.279760 |
| GenEval | Comparado | 0.551537 | 0.544907 |
| Licencia | No disponible | No disponible en la informacion | No disponible |

No se dispone de comparacion con otros metodos de seleccion o checkpoints alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia directa: es un paquete de artefactos y evaluacion.
- Licencia no especificada; antes de reutilizar codigo o imagenes conviene contactar con el autor.
- Resultados limitados a SD1.5, DDIM, 512x512 y los 553 prompts de GenEval; la generalizacion a otros backbones o resoluciones no esta demostrada.
- Diferencias en HPS y GenEval son muy pequenas y, en GenEval, no concluyentes; no deben presentarse como mejoras robustas.
- El protocolo de semillas y el emparejamiento de latentes condicionan los resultados; cambios en la semilla base pueden alterar los deltas.
- Posible riesgo de sobreajuste al conjunto de prompts de GenEval al optimizar metodos de seleccion sobre el.
- No hay informacion sobre sesgos demograficos o culturales de las imagenes generadas.
- El tamano del repo (21.1 GB) y la inclusion de imagenes y trazas puede complicar su uso en entornos con almacenamiento limitado.
- Prefix-8 se describe como extension experimental de TQK; su validacion externa es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LamTNguyen/TQK-table1-psp-vs-prefix-sd15
- Backbone referenciado: https://huggingface.co/runwayml/stable-diffusion-v1-5
- Paper de PSP citado (Guimaraes & Perona, ECCV 2026): no disponible enlace directo en la informacion proporcionada
- GenEval: no disponible enlace directo en la informacion proporcionada
- ImageReward: no disponible enlace directo en la informacion proporcionada
- HPS v2.1: no disponible enlace directo en la informacion proporcionada
