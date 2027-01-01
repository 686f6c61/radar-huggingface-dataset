# JeonghyeokDo/GeoCR

## Resumen

GeoCR (Geospatial Cloud Removal) es un modelo generativo de eliminación de nubes para imágenes de teledetección desarrollado por el laboratorio KAIST-VICLab y publicado por el usuario JeonghyeokDo en Hugging Face. Unifica en una sola red la eliminación de nubes sobre observaciones RGB y multiespectrales, a partir de una o varias adquisiciones con nubes y con guiado SAR opcional. El modelo se presenta en el artículo aceptado en ICLR 2027 "GeoCR: Learning a Generalist Cloud Removal Prior from Heterogeneous Observations" (arXiv:2609.32510).

Técnicamente es un transformer de flow matching de 3.853B parámetros inicializado desde FLUX.2 klein 4B Base (Apache-2.0). Extiende un autoencoder RGB congelado mediante stems compactos que admiten diez bandas TOA, diez bandas BOA, NIR y SAR, y un único transformer modela conjuntamente los latentes RGB y no RGB. Se distribuye en dos variantes: GeoCR (w/o FT), el checkpoint preentrenado sin ajuste, y GeoCR (LoRA), con adaptadores de rango 16 de 23,1M parámetros entrenados por conjunto de datos.

Es relevante porque aborda un problema recurrente en teledetección —la pérdida de observaciones por nubosidad en Sentinel-2 y sensores similares— con un prior generalista entrenado sobre diez conjuntos de datos (883.331 objetivos libres de nubes) que además generaliza a un conjunto no visto en preentrenamiento (SEN12MS-CR-TS) y admite adaptación few-shot mediante LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching (inicializado desde FLUX.2 klein 4B Base) con autoencoder congelado extendido por stems multiespectrales y SAR |
| Parametros totales | 3.853B (transformer); adaptadores LoRA de 23,1M (rango 16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | Mixta: CC BY-NC 4.0 para transformer/, stems/ y lora/; Apache-2.0 para vae/ae.safetensors; términos propios de cada método en baselines/ |
| Formato de pesos | safetensors (tres shards para el transformer, adaptadores safetensors, stems y VAE en safetensors) |

## Arquitectura y entrenamiento

GeoCR parte de FLUX.2 klein 4B Base, cuyo autoencoder se mantiene congelado. Sobre él se añaden stems compactos que proyectan bandas adicionales (diez bandas TOA, diez bandas BOA, NIR y SAR) al espacio latente del autoencoder, de modo que un único transformer de flow matching procesa conjuntamente latentes RGB y no RGB. La inferencia integra el flujo aprendido desde ruido gaussiano con cuatro pasos Euler en una rejilla temporal uniforme, sin classifier-free guidance y con una semilla de ruido fija por muestra. Para T-CLOUD, cuyos datos de preentrenamiento son solo RGB, el latente no RGB permanece a cero.

El preentrenamiento utiliza los splits de entrenamiento de diez conjuntos de eliminación de nubes: AllClear, SEN12MS-CR, WHUS2-CRv, Sen2_MTC_Old, Sen2_MTC_New, T-CLOUD, RICE1, RICE2, CUHK-CR1 y CUHK-CR2, sumando 883.331 objetivos libres de nubes. Cada adaptador LoRA se entrena sobre el split de entrenamiento de su conjunto de datos correspondiente. No se especifica en la información disponible el número total de tokens ni el uso de RLHF o DPO.

## Capacidades

- Eliminación de nubes en imágenes RGB y multiespectrales (bandas TOA y BOA, NIR).
- Eliminación de nubes a partir de una única adquisición o de varias adquisiciones temporales (multi-temporal).
- Guiado opcional con imágenes SAR (radar de apertura sintética).
- Un único modelo generalista para múltiples dominios y sensores sin reentrenamiento (variante w/o FT).
- Adaptación few-shot y específica por conjunto de datos mediante LoRA.
- Condicionamiento por tiempo de adquisición (descrito en el README del repositorio).
- Evaluación integrada con métricas FID, DISTS, KID, LPIPS, SSIM y PSNR.
- No es un modelo de texto: no soporta generación de lenguaje, tool calling ni agentes.

## Casos de uso

- Reconstrucción de series temporales de Sentinel-2: rellenar adquisiciones nubladas en una serie de un mismo punto para obtener series continuas de reflectancia, usando la variante multi-temporal con K adquisiciones cercanas a la fecha objetivo (se reportan mejoras de PSNR de 27,53 dB con K=1 hasta 31,11 dB con K=6 en SEN12MS-CR-TS).
- Productos multiespectrales de 13 bandas: generar superficies libres de nubes en todas las bandas (TOA, BOA y NIR) para índices de vegetación y análisis de superficie, no solo en RGB.
- Monitorización agrícola: sustituir escenas nubladas en campañas de seguimiento de cultivos donde la ventana de observación es corta y no se puede esperar una adquisición despejada.
- Fusión con radar: incorporar imágenes SAR como guía cuando la nubosidad es persistente y la señal óptica es insuficiente, aprovechando la penetración de las nubes del radar.
- Evaluación comparativa de métodos de eliminación de nubes: el repositorio incluye diez métodos de comparación reentrenados por conjunto de datos, lo que permite reproducir las tablas del artículo con el script `geocr.eval`.
- Adaptación a un sensor o región nuevos con pocos datos: entrenar un LoRA de rango 16 (23,1M parámetros) sobre el checkpoint preentrenado en lugar de reentrenar el transformer completo.
- Generación de conjuntos de datos anotados: producir escenas despejadas sintéticas para aumentar datasets de entrenamiento de modelos de segmentación o detección en teledetección.

## Benchmarks y rendimiento

Resultados publicados en las tablas 2, 3, 4 y 17b-d del artículo. Cada entrada muestra GeoCR (w/o FT) / GeoCR (LoRA). FID y DISTS se calculan sobre vistas RGB; PSNR depende de las bandas del ajuste.

| Ajuste | `--dataset` | FID↓ | DISTS↓ | PSNR↑ |
|---|---|---|---|---|
| SEN12MS-CR, banda completa | `sen12ms-cr` | 28,4 / 29,5 | 0,202 / 0,205 | 29,29 / 29,19 |
| Sen2_MTC_New, banda completa | `sen2-mtc-new` | 52,9 / 52,7 | 0,182 / 0,181 | 20,77 / 20,76 |
| WHUS2-CRv, banda completa | `whus2-crv` | 18,9 / 18,5 | 0,111 / 0,107 | 32,29 / 32,15 |
| T-CLOUD | `t-cloud` | 33,4 / 33,3 | 0,119 / 0,119 | 28,49 / 28,47 |
| CUHK-CR1 | `cuhk-cr1` | 80,4 / 81,5 | 0,125 / 0,125 | 23,88 / 23,83 |
| CUHK-CR2 | `cuhk-cr2` | 93,6 / 94,7 | 0,153 / 0,152 | 23,21 / 23,11 |
| SEN12MS-CR, solo RGB | `sen12ms-cr-rgb` | 43,9 / 52,1 | 0,244 / 0,263 | 22,15 / 24,59 |
| Sen2_MTC_New, solo RGB | `sen2-mtc-new-rgb` | 79,1 / 78,4 | 0,252 / 0,265 | 25,41 / 25,07 |
| WHUS2-CRv, solo RGB | `whus2-crv-rgb` | 21,6 / 20,7 | 0,137 / 0,138 | 27,16 / 25,35 |

Transferencia a conjunto no visto (SEN12MS-CR-TS, 1.713 secuencias de test, GeoCR w/o FT, PSNR sobre 13 bandas, LPIPS y DISTS sobre vistas RGB):

| Métrica | K = 1 | K = 2 | K = 3 | K = 4 | K = 6 |
|---|---|---|---|---|---|
| PSNR↑ | 27,53 | 29,22 | 29,83 | 30,55 | 31,11 |
| LPIPS↓ | 0,281 | 0,204 | 0,180 | 0,155 | 0,140 |
| DISTS↓ | 0,238 | 0,185 | 0,168 | 0,150 | 0,139 |

No se proporcionan en la información disponible resultados de los diez métodos de comparación individuales; el repositorio remite a MODEL_ZOO.md del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el paquete de pesos del transformer tiene 3.853B parámetros y el repositorio completo ocupa 58,3 GB (incluyendo baselines); los pesos del transformer en precisión de entrenamiento rondarían aproximadamente 7,7 GB en bf16, a lo que se suman el VAE congelado y los stems.
- GPU recomendadas: no disponibles de forma explícita en la model card; por tamaño del transformer y uso de flow matching con cuatro pasos Euler, se requiere una GPU con al menos 16 GB de VRAM para el transformer en bf16 más el VAE y los stems, aunque el dato no está confirmado en la documentación.
- Compatibilidad con GPU de consumo: no confirmada; la documentación no lista GPUs compatibles ni requisitos mínimos.
- Opciones de despliegue: solo el código oficial del repositorio KAIST-VICLab/GeoCR (`python -m geocr.infer`, `geocr.eval`) con pesos `safetensors`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a un modelo de imagen de difusión).
- Latencia y throughput: no disponibles.
- Nota práctica: el script de descarga sugerido excluye `baselines/*` para evitar arrastrar los checkpoints de los diez métodos de comparación.

## Comparativa con modelos similares

No se dispone de datos de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa figura como no disponible. Las alternativas relevantes son los diez métodos de comparación reentrenados en el repositorio (carpeta `baselines/<dataset>/<method>/`), cuyos resultados completos están en MODEL_ZOO.md y en las tablas del artículo, no en esta ficha.

| Aspecto | GeoCR | Métodos de comparación del artículo |
|---|---|---|
| Parametros | 3.853B (transformer) + LoRA 23,1M | No disponible |
| Contexto / entradas | Una o varias adquisiciones, RGB + multiespectral + SAR opcional | No disponible |
| Rendimiento | FID y PSNR por ajuste en la tabla anterior | No disponible |
| Licencia | CC BY-NC 4.0 (transformer, stems, lora) | Términos de cada código original |
| Disponibilidad | Pesos y código públicos | Checkpoints reentrenados incluidos en el repo |

## Limitaciones y advertencias

- Licencia no comercial: el transformer, los stems y los adaptadores LoRA están bajo CC BY-NC 4.0, lo que restringe su uso en producción comercial. El autoencoder VAE sí es Apache-2.0.
- Modelo heredado de FLUX.2 klein 4B Base: GeoCR no es un producto FLUX ni está respaldado por Black Forest Labs; las atribuciones figuran en el archivo NOTICE.
- Riesgo de alucinación visual: como modelo generativo de difusión/flow matching, las regiones reconstruidas bajo las nubes son síntesis plausibles, no observaciones reales; no deben usarse como verdad de terreno sin validación.
- Rendimiento desigual entre conjuntos de datos: FID en CUHK-CR1 y CUHK-CR2 supera 80, y el PSNR en Sen2_MTC_New ronda 20,8 dB, muy por debajo del resto de ajustes.
- En los ajustes solo RGB, el latente no RGB permanece a cero; no se obtienen bandas multiespectrales en esos modelos.
- Para T-CLOUD el latente no RGB también se mantiene a cero por construcción.
- Los datos de entrenamiento no se redistribuyen; es necesario descargar los diez conjuntos originales según DATA.md y aceptar sus términos.
- El repositorio completo ocupa 58,3 GB por incluir los baselines de comparación; planificar el espacio de disco o usar la descarga parcial.
- La inferencia no usa classifier-free guidance y fija la semilla de ruido por muestra; no está documentada la variabilidad entre semillas.
- No se especifican requisitos de hardware oficiales ni latencias; cualquier planificación de despliegue en producción debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/JeonghyeokDo/GeoCR
- Artículo (OpenReview, ICLR 2027): https://openreview.net/forum?id=ezxqO1qsZD
- arXiv: https://arxiv.org/abs/2609.32510
- Código: https://github.com/KAIST-VICLab/GeoCR
- Página del proyecto: https://kaist-viclab.github.io/GeoCR_site/
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Documentación de datos: https://github.com/KAIST-VICLab/GeoCR/blob/main/DATA.md
- Zoológico de modelos y resultados completos: https://github.com/KAIST-VICLab/GeoCR/blob/main/MODEL_ZOO.md
- Licencia de pesos: https://github.com/KAIST-VICLab/GeoCR/blob/main/LICENSE-WEIGHTS.md
- Atribuciones: https://github.com/KAIST-VICLab/GeoCR/blob/main/NOTICE
