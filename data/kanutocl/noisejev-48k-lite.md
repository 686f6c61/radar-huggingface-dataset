# kanutoCL/noiseJev-48K-Lite

## Resumen

noiseJev-48K-Lite es un repositorio de adaptador de entrada, no un modelo con pesos propios, publicado por el usuario kanutoCL. Su función es permitir que grabaciones de 48 kHz se alimenten directamente al detector de calidad de voz noiseJev-16k RC1, que trabaja de forma nativa a 16 kHz, mediante un filtro paso bajo causal y un submuestreo transparentes para el usuario.

El modelo real es una red de clasificación multi-etiqueta de audio que detecta la apertura y el cierre de doce fallos de calidad del habla, incluidos solapamientos entre ellos, sobre ventanas de 2,4 segundos evaluadas cada 0,48 segundos. Pertenece a la librería propia `noisejev` y su uso principal es el análisis de calidad en procesos de grabación, streaming y postproducción.

Es relevante ahora porque elimina la necesidad de preconvertir manualmente material de 48 kHz a 16 kHz antes de analizarlo, manteniendo exactamente las mismas etiquetas, umbrales y marcas temporales del detector original. El repositorio no contiene pesos duplicados ni parámetros aprendidos del adaptador: se descarga el modelo base de aproximadamente 699 MB desde noiseJev-16k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de clasificacion multi-etiqueta de audio (detalle no disponible); el adaptador 48K Lite aplica filtro paso bajo causal y submuestreo a 16 kHz |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 2,4 s evaluada cada 0,48 s |
| Tipos de cuantizacion | no disponible (la referencia usa FP32) |
| Idiomas soportados | no disponibles (el detector no esta orientado a idioma; procesa voz) |
| Licencia | Adaptador y runner: Apache-2.0; pesos del modelo base RC1: CC BY-NC-SA 4.0 |
| Formato de pesos | Adapter card en Hub; pesos RC1 descargados aparte desde noiseJev-16k (formato exacto no disponible) |

## Arquitectura y entrenamiento

El repositorio 48K Lite actúa como capa de adaptación de entrada sobre el detector congelado noiseJev-16k RC1. El pipeline aplica un filtro paso bajo causal que introduce 3,125 ms de retraso de señal (no de latencia de alerta) y submuestrea a 16 kHz, de modo que RC1 recibe la misma señal que recibiría en un flujo nativo de 16 kHz. No se añaden parámetros aprendidos ni se reentrena el modelo.

El detector RC1 opera sobre ventanas de 2,4 s con solapamiento de 0,48 s y emite alertas multi-etiqueta para doce fallos de calidad del habla. Los detalles sobre arquitectura interna, datos de entrenamiento, número de tokens o proceso de entrenamiento del modelo base no están disponibles en la información proporcionada. El runner fija `transformers==5.3.0` para garantizar reproducibilidad de las alertas.

## Capacidades

- Clasificación multi-etiqueta de doce fallos de calidad del habla, con detección de apertura y cierre de cada fallo y de solapamientos entre ellos.
- Procesamiento de audio mono de 48 kHz y PCM16LE en streaming mediante la clase `Stream48k`.
- Análisis por lotes de carpetas de WAV con generación de informes (`summary.json`, `files.csv`).
- Marcas temporales alineadas con el reloj interno de 16 kHz de RC1.
- Modo offline con pesos en caché tras la primera descarga.
- Ejecución en CPU por defecto o en GPU CUDA compatible mediante `--device cuda:0`.

## Casos de uso

- Validación de calidad en pipelines de grabación: analizar automáticamente lotes de WAV de 48 kHz de un estudio y generar informes con los fallos detectados por fichero.
- Monitorización de calidad en streaming de audio en vivo: integrar `Stream48k` para recibir alertas a medida que se abren y cierran fallos en la señal.
- Control de calidad de podcasting y locución: escanear carpetas de episodios grabados a 48 kHz y revisar `files.csv` para localizar tomas problemáticas.
- Procesos de postproducción: detectar segmentos con solapamiento de fallos antes de editar, usando las marcas temporales de las alertas.
- Automatización en CI o scripts de ingestión: ejecutar `noisejev-batch` sobre material recién llegado y abortar o marcar ficheros con alertas.
- Investigación sobre degradación de calidad de voz: obtener puntuaciones continuas (`--scores`) de doce etiquetas sobre material de 48 kHz sin preconversión manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión en la información disponible. La model card incluye una prueba de rendimiento en RTX 5070 sobre 6,604 horas de entrada sintética emparejada (312 entradas):

| Ruta de entrada | Tiempo de scoring | Throughput |
|---|---:|---:|
| Control preconvertido a 16 kHz | 89,05 s | 267,0x tiempo real |
| 48 kHz a traves de Lite | 118,57 s | 200,5x tiempo real |

La ruta de 48 kHz tardó 29,52 s más en esa ejecución, incluyendo la lectura adicional de datos. Las 592.488 puntuaciones y 2.184 transiciones de alerta coincidieron exactamente con el control, incluidas sus marcas temporales. Esta prueba verifica compatibilidad y velocidad, no precisión de detección.

## Requisitos de hardware

- La primera ejecución descarga y verifica los pesos RC1, aproximadamente 699 MB.
- CPU es el dispositivo por defecto; GPU CUDA compatible mediante `--device cuda:0`.
- MSE estimada de VRAM: no disponible.
- Prueba de referencia en RTX 5070 con Ryzen 9 9900X, batch de 64, FP32 y caché de ficheros caliente: 200,5x tiempo real por la ruta de 48 kHz.
- Compatibilidad con GPU de consumo no confirmada más allá de la RTX 5070 de la prueba.
- Requiere Python 3.10+ con Git instalado y el paquete instalado desde el repositorio GitHub (`runner-v0.2.0-rc.2`).

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. La propia model card diferencia este adaptador de una hipotética línea de investigación nativa a 48 kHz no publicada, que retendría frecuencias superiores a 8 kHz.

| Aspecto | 48K Lite | Investigacion nativa 48 kHz |
|---|---|---|
| Entrada | 48 kHz | 48 kHz |
| Señal usada para decidir | Filtrada y submuestreada a 16 kHz | Retendria frecuencias altas |
| Modelo | RC1 congelado, mismas 12 etiquetas y umbrales | Direccion separada, no publicada |
| Licencia | Apache-2.0 (adaptador) / CC BY-NC-SA 4.0 (pesos RC1) | no disponible |

## Limitaciones y advertencias

- Lite es un adaptador de entrada, no un modelo más pequeño ni una versión mejorada del detector.
- No puede detectar un fallo que solo sea visible por encima de 8 kHz, ya que submuestrea la señal.
- El filtro causal añade 3,125 ms de retraso de señal, no de alerta.
- El runner no repara el audio ni determina la causa de una alerta.
- Los ficheros omitidos en un análisis por lotes no deben interpretarse como limpios.
- Un lote parcial puede terminar con código 0 y un aviso; si hay WAV pero ninguno puntuable, el comando termina con código 1.
- Las entradas de 16 kHz y 48 kHz deben procesarse en ejecuciones separadas.
- Las pruebas de rendimiento usaron señales sintéticas repetidas, no 312 grabaciones reales independientes.
- Cambios de versión en el runtime pueden alterar las alertas con audio y pesos idénticos; el runner fija `transformers==5.3.0`.
- Los pesos RC1 se distribuyen bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial; el adaptador Apache-2.0 no cambia esos términos.
- No hay endpoint de inferencia alojado en el Hub.
- La licencia del repositorio del adaptador figura como "no disponible" en la ficha del Hub, aunque la model card remite a Apache-2.0 para el código y CC BY-NC-SA 4.0 para los pesos RC1.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de precisión del detector en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kanutoCL/noiseJev-48K-Lite
- Modelo base noiseJev-16k: https://huggingface.co/kanutoCL/noiseJev-16k
- Pesos RC1 originales: https://huggingface.co/kanutoCL/noiseJev-16k/tree/6af51818202c2110e94bd0f424ac155a4f64e7e4
- Release runner v0.2.0-rc.2: https://github.com/KanuToCL/noiseJev/releases/tag/runner-v0.2.0-rc.2
- Documentación de la API de streaming: https://github.com/KanuToCL/noiseJev/blob/runner-v0.2.0-rc.2/USAGE.md#48-khz-input
- Licencia del runner: https://github.com/KanuToCL/noiseJev/blob/runner-v0.2.0-rc.2/LICENSE
- Avisos de terceros: https://github.com/KanuToCL/noiseJev/blob/runner-v0.2.0-rc.2/NOTICE
- Licencia de los pesos RC1: https://huggingface.co/kanutoCL/noiseJev-16k/blob/rc1-hub1/LICENSE
