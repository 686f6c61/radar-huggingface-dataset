# JeonghyeokDo/GeoCR

## Resumen

GeoCR es un modelo generativo de eliminacion de nubes (cloud removal) para imagenes de teledeteccion, desarrollado por Jeonghyeok Do y Munchurl Kim (KAIST-VICLab) y presentado en ICLR 2027. Su propuesta central es unificar en una sola red la eliminacion de nubes tanto en RGB como en multiespectral, a partir de observaciones nubosas unicas o multi-temporales, con guiado opcional de SAR (radar de apertura sintetica). Parte del autoencoder RGB congelado de FLUX.2 klein 4B Base y anade stems compactos para bandas no RGB (diez bandas TOA, diez bandas BOA, NIR y SAR), mas un transformer de flujo que modela conjuntamente los latentes RGB y no RGB.

El checkpoint principal (Stage 2 flow transformer) tiene 3.853B parametros y se distribuye con adaptadores LoRA de rango 16 (23,1M parametros) por conjunto de datos de evaluacion. La inferencia integra el flujo aprendido desde ruido gaussiano con cuatro pasos Euler en una rejilla temporal uniforme y sin classifier-free guidance. El modelo se entrena sobre 883.331 objetivos libres de nubes procedentes de diez datasets de cloud removal.

Su relevancia radica en que aborda un problema operativo real de teledeteccion (la cobertura nubosa persistente en imagenes Sentinel-2) con un unico modelo generalista en lugar de un modelo especializado por sensor o por dataset, y con licencia de pesos no comercial que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow transformer (flow matching) sobre autoencoder FLUX.2 congelado, con stems compactos para bandas multiespectrales y SAR |
| Parametros totales | 3.853B (transformer Stage 2); adaptadores LoRA de 23,1M (rank 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | Mixta: transformer, stems y LoRA bajo CC BY-NC 4.0; VAE bajo Apache-2.0; baselines segun licencia upstream |
| Formato de pesos | safetensors (tres shards para el transformer, `adapter_model.safetensors` para LoRA, `stems.safetensors`, `ae.safetensors`) |

## Arquitectura y entrenamiento

GeoCR se construye sobre el transformer de FLUX.2 klein 4B Base (Apache-2.0), inicializado a partir de el y adaptado al dominio de teledeteccion. El autoencoder RGB de FLUX.2 permanece congelado; los stems compactos de la Stage 1 extienden ese autoencoder para codificar diez bandas TOA, diez bandas BOA, NIR y SAR. Un unico flow transformer (Stage 2) modela de forma conjunta los latentes RGB y no RGB, lo que permite manejar tanto entradas RGB-only como multiespectrales y combinar observaciones de uno o varios instantes temporales con guiado SAR opcional.

El entrenamiento se realiza sobre las particiones de entrenamiento de diez datasets de cloud removal que suman 883.331 objetivos libres de nubes: AllClear, SEN12MS-CR, WHUS2-CRv, Sen2_MTC_Old, Sen2_MTC_New, T-CLOUD, RICE1, RICE2, CUHK-CR1 y CUHK-CR2. Cada adaptador LoRA se entrena sobre la particion de entrenamiento de su dataset correspondiente (nueve adaptadores: `sen12ms-cr`, `sen2-mtc-new`, `whus2-crv`, `t-cloud`, `cuhk-cr1`, `cuhk-cr2`, `sen12ms-cr-rgb`, `sen2-mtc-new-rgb`, `whus2-crv-rgb`). La inferencia usa cuatro pasos Euler en rejilla temporal uniforme, sin classifier-free guidance y con semilla de ruido fija por muestra. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se empleo RLHF/DPO (no aplica a un modelo generativo de imagen).

## Capacidades

- Eliminacion de nubes en imagenes RGB (single-temporal y multi-temporal).
- Eliminacion de nubes en imagenes multiespectrales de Sentinel-2 (bandas TOA y BOA, incluyendo NIR).
- Guiado opcional con imagenes SAR para mejorar la reconstruccion bajo nubosidad.
- Modelo generalista: un mismo checkpoint cubre RGB-only y multiespectral sin reentrenamiento (variante "w/o FT") o con adaptacion ligera via LoRA.
- Generacion image-to-image condicionada mediante flow matching con cuatro pasos Euler.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio (es un modelo puramente de imagen).

## Casos de uso

- Monitorizacion agricola continua: reconstruir series temporales de parcelas Sentinel-2 afectadas por nubes para calcular indices de vegetacion (NDVI, NDWI) sin huecos, aprovechando el soporte multiespectral y multi-temporal.
- Deteccion de cambios y deforestacion: generar imagenes libres de nubes comparables entre fechas para pipelines de change detection, usando el modo multi-temporal y el guiado SAR en zonas con nubosidad persistente.
- Respuesta a emergencias e inundaciones: obtener imagenes opticas limpias de la zona afectada combinando SAR (que penetra nubes) con la reconstruccion RGB/multiespectral para evaluar extension de danos.
- Cartografia y actualizacion de usos del suelo: producir mosaicos libres de nubes a partir de escenas Sentinel-2 individuales para clasificacion supervisada aguas abajo.
- Validacion de productos satelitales: rellenar huecos nubosos en productos Level-2A (BOA) para comparar contra series de referencia o modelos de reanalisis.
- Investigacion en teledeteccion: banco de comparacion reproducible con diez metodos baseline reentrenados por dataset y metricas FID, DISTS, KID, LPIPS, SSIM y PSNR, util para evaluar nuevos metodos de cloud removal.

## Benchmarks y rendimiento

Resultados del paper (Tablas 2, 3, 4 y 10), expresados como GeoCR (w/o FT) / GeoCR (LoRA). FID y DISTS se calculan sobre vistas RGB; PSNR usa las bandas de cada configuracion.

| Setting | `--dataset` | FID↓ | DISTS↓ | PSNR↑ |
|---|---|---|---|---|
| SEN12MS-CR, full-band | `sen12ms-cr` | 28.4 / 29.5 | 0.202 / 0.205 | 29.29 / 29.19 |
| Sen2_MTC_New, full-band | `sen2-mtc-new` | 52.9 / 52.7 | 0.182 / 0.181 | 20.77 / 20.76 |
| WHUS2-CRv, full-band | `whus2-crv` | 18.9 / 18.5 | 0.111 / 0.107 | 32.29 / 32.15 |
| T-CLOUD | `t-cloud` | 36.5 / 36.3 | 0.126 / 0.125 | 27.15 / 27.23 |
| CUHK-CR1 | `cuhk-cr1` | 80.4 / 81.5 | 0.125 / 0.125 | 23.88 / 23.83 |
| CUHK-CR2 | `cuhk-cr2` | 93.6 / 94.7 | 0.153 / 0.152 | 23.21 / 23.11 |
| SEN12MS-CR, RGB-only | `sen12ms-cr-rgb` | 43.9 / 52.1 | 0.244 / 0.263 | 22.15 / 24.59 |
| Sen2_MTC_New, RGB-only | `sen2-mtc-new-rgb` | 79.1 / 78.4 | 0.252 / 0.265 | 25.41 / 25.07 |
| WHUS2-CRv, RGB-only | `whus2-crv-rgb` | 21.6 / 20.7 | 0.137 / 0.138 | 27.16 / 25.35 |

Los resultados frente a los diez metodos de comparacion reentrenados por dataset estan en `MODEL_ZOO.md` del repositorio; en la informacion disponible no se incluyen las cifras de esos baselines.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El transformer de 3.853B parametros en safetensors de precision completa (repo de 45,7 GB, incluyendo baselines) requiere del orden de decenas de GB de VRAM; con cuantizacion no se han publicado cifras.
- GPU recomendadas: no disponible en la model card; por tamano del transformer, GPUs de datacenter (A100, H100) son las candidatas naturales.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; un modelo de ~3,9B con autoencoder adicional y stems es marginal en tarjetas de 24 GB sin cuantizacion.
- Opciones de despliegue: inferencia via el repositorio oficial (`python -m geocr.infer`), que integra cuatro pasos Euler; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este pipeline de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoCR | 3.853B (transformer) + VAE FLUX.2 | No aplica (imagen) | Ver tabla de benchmarks | CC BY-NC 4.0 (pesos) | Hugging Face + GitHub |
| FLUX.2 klein 4B Base | ~4B (base) | No aplica (imagen) | No orientado a cloud removal | Apache-2.0 | Hugging Face |
| Diez metodos baseline de cloud removal | No disponible | No aplica | Incluidos en `baselines/` del repo | Segun upstream | Incluidos en el repo |
| Alternativas especificas de cloud removal multiespectral | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de cifras comparativas frente a modelos externos de cloud removal fuera de los baselines del propio repositorio.

## Limitaciones y advertencias

- Licencia no comercial: los pesos del transformer, stems y LoRA son CC BY-NC 4.0, lo que impide uso comercial directo sin autorizacion; el VAE es Apache-2.0 y los baselines siguen sus licencias upstream.
- Riesgo de alucinacion visual: al ser un modelo generativo (flow matching), puede inventar contenido plausible bajo las nubes en lugar de reconstruir la superficie real; los valores de PSNR (20-32 dB segun dataset) indican errores no despreciables.
- Dependencia del dataset: cada adaptador LoRA esta entrenado para un dataset concreto; el rendimiento fuera de esas distribuciones (sensores, regiones o condiciones no vistas) no esta documentado.
- Requiere codigo del repositorio oficial para inferencia; no hay integracion directa con frameworks de despliegue estandar.
- Los datasets de entrenamiento no se redistribuyen; es necesario descargarlos por separado segun `DATA.md`.
- No es un producto de FLUX ni esta respaldado por Black Forest Labs.
- Sesgos geograficos y de sensor: los datasets de entrenamiento son mayoritariamente Sentinel-2; el comportamiento con otras misiones no esta evaluado en la informacion disponible.
- El modelo es de imagen: no procesa texto, idiomas ni tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/JeonghyeokDo/GeoCR
- Paper (arXiv): https://arxiv.org/abs/2609.32510
- Paper (OpenReview, ICLR 2027): https://openreview.net/forum?id=ezxqO1qsZD
- Codigo: https://github.com/KAIST-VICLab/GeoCR
- Pagina del proyecto: https://kaist-viclab.github.io/GeoCR_site/
- Model zoo y tablas completas: https://github.com/KAIST-VICLab/GeoCR/blob/main/MODEL_ZOO.md
- Datos y particiones: https://github.com/KAIST-VICLab/GeoCR/blob/main/DATA.md
- Licencia de pesos: https://github.com/KAIST-VICLab/GeoCR/blob/main/LICENSE-WEIGHTS.md
- Atribuciones: https://github.com/KAIST-VICLab/GeoCR/blob/main/NOTICE
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
