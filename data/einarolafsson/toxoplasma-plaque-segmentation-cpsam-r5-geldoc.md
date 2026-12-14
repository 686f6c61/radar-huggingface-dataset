# einarolafsson/toxoplasma-plaque-segmentation-cpsam-r5-geldoc

## Resumen

Toxoplasma Plaque v3 es un modelo de segmentacion de imagenes especializado en la deteccion de placas de *Toxoplasma gondii* en ensayos de placa tenidos con violeta de cristal. Lo desarrolla el autor einarolafsson como parte del proyecto spaCR (model-zoo), y deriva del modelo base Cellpose-SAM (`cpsam`), sobre el que se ha realizado un ajuste fino especifico para este dominio microscopico. La version corresponde a la ronda de entrenamiento 5 (Gel Doc), con pesos identificados como `cpsam_plaque_r5_geldoc`.

El modelo resuelve la tarea de segmentacion automatica de placas en imagenes de ensayos de placa, un paso habitual en la cuantificacion de la virulencia y el crecimiento de *Toxoplasma*. Su relevancia es practica: permite sustituir el conteo manual de placas por un pipeline reproducible integrado en spaCR. Se trata de una version marcada como "Alternative" y no como modelo por defecto (el modelo por defecto en spaCR es `toxoplasma_plaque_v4`).

El repositorio ocupa 1.2 GB y la licencia es CC-BY-4.0. No se dispone de datos sobre numero de parametros, longitud de contexto ni idiomas (no aplica en un modelo de segmentacion de imagenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (derivado de `mouseland/cellpose-sam`, pesos `cpsam`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentacion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repositorio de 1.2 GB; pesos `cpsam_plaque_r5_geldoc`) |

## Arquitectura y entrenamiento

El modelo parte de Cellpose-SAM (`cpsam`), un modelo de segmentacion de imagenes basado en SAM adaptado por Cellpose para segmentacion celular general. Sobre esa base se ha realizado un ajuste fino especifico para placas de *Toxoplasma gondii* en ensayos de placa con tincion de violeta de cristal.

El entrenamiento se realizo el 2026-10-08 sobre 496 campos curados, de los cuales 34 estan revisados como vacios (sin placas). Las fuentes de datos incluyen figuras publicadas, placas de laboratorio en NAS, placas del equipo Bio-Rad Gel Doc y recortes de literatura preparados. No se dispone de informacion sobre numero de tokens, composicion exacta del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla del ajuste fino sobre Cellpose-SAM.

## Capacidades

- Segmentacion de imagenes de microscopia: deteccion de placas de *Toxoplasma gondii* en ensayos de placa tenidos con violeta de cristal.
- Segmentacion de instancias (plaque assay), orientada a la cuantificacion automatica de placas.
- Integracion con el pipeline spaCR mediante la clave `toxoplasma_plaque_v3`.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica a un modelo de vision).
- No se dispone de informacion sobre capacidades especiales adicionales (modo thinking, vision general, audio, etc.).

## Casos de uso

- Cuantificacion automatizada de ensayos de placa de *Toxoplasma*: el modelo segmenta las placas en imagenes de placa tenidas con violeta de cristal, permitiendo contar y medir placas de forma reproducible en lugar de hacerlo manualmente.
- Integracion en el pipeline spaCR: configurando `plaque_model` a `toxoplasma_plaque_v3`, spaCR descarga y verifica los pesos en el primer uso, de modo que el modelo se usa como paso de segmentacion dentro de un flujo de analisis de imagenes de laboratorio.
- Analisis de placas capturadas con Bio-Rad Gel Doc: el modelo fue entrenado con placas de laboratorio de ese equipo, por lo que es adecuado para imagenes procedentes de ese sistema de captura.
- Procesamiento de imagenes de figuras publicadas y recortes de literatura: al haberse entrenado con figuras publicadas y recortes de literatura, puede aplicarse a imagenes extraidas de publicaciones cientificas para reanalisis o comparacion.
- Control de calidad en laboratorio: la segmentacion automatica permite detectar campos vacios o mal tenidos y estandarizar la evaluacion entre operadores.
- Reproducibilidad de experimentos: al ser un modelo con pesos publicados y licencia CC-BY-4.0, permite reproducir y auditar la cuantificacion de placas en estudios de virulencia de *Toxoplasma*.
- Comparacion con el modelo por defecto: al estar marcado como "Alternative", puede usarse como referencia o comparativa frente a `toxoplasma_plaque_v4` en validaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye imagenes (`cards/page1.png`, `cards/page2.png`, `cards/page3.png`) que, segun su titulo, muestran puntuaciones frente al modelo stock y datos de entrenamiento, pero no se proporcionan cifras textuales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1.2 GB, lo que da una referencia del tamano de los pesos, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: integracion en spaCR (descarga y verificacion de pesos en el primer uso); no se especifican otros motores de despliegue como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de segmentacion de imagenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Toxoplasma Plaque v3 (`cpsam_plaque_r5_geldoc`) | Segmentacion de placas de *Toxoplasma* (Cellpose-SAM ajustado) | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| `cpsam` (mouseland/cellpose-sam) | Segmentacion celular general (Cellpose-SAM) | no disponible | no disponible | no disponible | Hugging Face |
| `toxoplasma_plaque_v4` | Segmentacion de placas de *Toxoplasma* (modelo por defecto en spaCR) | no disponible | no disponible | no disponible | spaCR model-zoo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Version marcada como "Alternative": no es el modelo por defecto en spaCR; el modelo por defecto es `toxoplasma_plaque_v4`.
- Dominio muy restringido: solo segmenta placas de *Toxoplasma gondii* en ensayos de placa tenidos con violeta de cristal; no se ha validado para otras tinciones, otros organismos ni otras modalidades de microscopia.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos o falsos negativos en la segmentacion; no se dispone de tasas de error publicadas.
- Limitaciones de contexto o idioma: no aplica (modelo de segmentacion de imagenes).
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; deben respetarse las condiciones de atribucion de la licencia.
- Caveats para produccion: el modelo se descarga y verifica en el primer uso mediante spaCR; no se dispone de informacion sobre latencia, throughput ni requisitos de hardware para planificar despliegues en produccion.
- El entrenamiento se realizo el 2026-10-08 y el modelo se actualizo el 2026-10-12; no se dispone de informacion sobre validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-plaque-segmentation-cpsam-r5-geldoc
- Modelo base Cellpose-SAM (`cpsam`): https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
