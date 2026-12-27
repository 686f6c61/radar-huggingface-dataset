# 1c99/midnight-p150

## Resumen

`1c99/midnight-p150` es un paquete de despliegue para Tenstorrent p150 del modelo `kaiko-ai/midnight` (Midnight-12k), un codificador de visión ViT-g/14 de 1.140 millones de parámetros entrenado sobre imágenes de histología y derivado de la arquitectura DINOv2. El paquete no modifica los pesos: publica un contenedor y una configuración de servidor que permiten ejecutar el modelo sobre aceleradores Tenstorrent p150 mediante `tt-cli` o `tt-model-manager`.

El modelo resuelve la extracción de características de parches (tiles) histológicos de 224 x 224 píxeles a 0,5 micrómetros por píxel, devolviendo un vector de 3072 valores formado por la concatenación del token CLS y la media de los 256 tokens de parche. Es relevante porque ofrece una ruta reproducible para ejecutar un codificador de patología de tamaño medio en hardware Tenstorrent, con perfiles de precisión seleccionables (`fast` y `accurate`) y un servidor HTTP propio con tiempos de inferencia medidos de 20,9 a 23,3 ms por tile en batch 1.

El modelo base es un ViT-g/14 con MLP SwiGLU, sin tokens de registro, y el paquete ocupa 2,8 GB en el repositorio de Hugging Face (los pesos originales se descargan en tiempo de servicio desde `kaiko-ai/midnight`). La licencia es MIT y se distribuye con el propósito declarado de investigación en representaciones de patología, no para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g/14 (DINOv2) con MLP SwiGLU y sin tokens de registro |
| Parametros totales | 1.140 millones (1,14B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 1 tile de 224 x 224 RGB a 0,5 mpp (256 tokens de parche + token CLS) |
| Tipos de cuantizacion | bfloat8_b en matmuls de bloque (perfil `fast`, excepto fc2 en bf16); bf16 en perfil `accurate`; acumulacion fp32 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` en `kaiko-ai/midnight`, descargado al servir) |

## Arquitectura y entrenamiento

El modelo base es Midnight-12k, un ViT-g/14 con arquitectura DINOv2, MLP SwiGLU y sin tokens de registro, desarrollado por kaiko.ai y entrenado sobre imágenes de histología. El paquete `1c99/midnight-p150` no modifica los pesos: empaqueta el modelo con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1) para ejecutarlo en Tenstorrent p150, con dos perfiles de precisión: `fast` (bfloat8_b en matmuls de bloque salvo fc2 en bf16, matmuls HiFi3, atención y LayerNorm HiFi4, acumulación fp32) y `accurate` (bf16 en pesos y HiFi4 en todas las operaciones).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La referencia técnica del entrenamiento y la evaluación es Karasikov et al. 2025 (arXiv:2504.05186), citada en la model card del paquete.

## Capacidades

- Extracción de características de tiles histológicos: una imagen de 224 x 224 RGB a 0,5 mpp produce un embedding de 3072 valores (CLS concatenado con la media de los 256 tokens de parche).
- Procesamiento por lotes mediante la API Python `tt_midnight.api.Midnight.embed_tiles` (batch en una llamada al dispositivo) y `embed_slide` (troceado de una diapositiva completa en el host y embedding de cada tile).
- Servidor HTTP propio con `POST /predict` (un tile por petición en formato JSON con la imagen en base64), `GET /health` y `GET /info`.
- Normalización de entrada esperada: media y desviación típica de 0,5.
- No expone API de chat compatible con OpenAI; el contrato de petición y respuesta es el del propio modelo.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multimodalidad de audio o lenguaje.

## Casos de uso

- Búsqueda y recuperación de tiles en repositorios de patología: los embeddings de 3072 valores permiten construir índices vectoriales para recuperar regiones morfológicamente similares a partir de una consulta.
- Agrupamiento no supervisado de tejidos: los vectores de tiles se agrupan con algoritmos como k-means o HDBSCAN para descubrir patrones morfológicos en grandes colecciones de diapositivas.
- Entrenamiento de sondas lineales: el embedding actúa como representación congelada sobre la que se entrenan clasificadores lineales para tareas supervisadas de investigación.
- Agregadores a nivel de diapositiva: `embed_slide` trocea una whole-slide image y agrega los embeddings de sus tiles para obtener una representación global de la muestra.
- Investigación sobre reproducibilidad en hardware alternativo: el paquete permite ejecutar el mismo codificador en p150 con perfiles de precisión distintos (bfloat8_b frente a bf16) y contrastar los resultados frente a la versión fp32 en CPU.
- Validación de pipelines de despliegue con Tenstorrent: la compilación de kernels en el primer arranque y los perfiles `fast`/`accurate` sirven para medir latencia y throughput de inferencia (101,7 tiles/s en `fast` y 85,1 tiles/s en `accurate` con batch 64 en reproductor de trazas del dispositivo).
- Evaluación de similitud entre parches en herramientas de apoyo a la anotación: la similitud coseno entre embeddings de azulejos puede ordenar candidatos para revisión manual.

## Benchmarks y rendimiento

La model card no publica resultados de benchmark clásicos (MMLU, HumanEval, GSM8K, etc.). Sí reporta tiempos de inferencia medidos en una p150a con Ryzen 7 9700X, 64 GB DDR5, PCIe Gen5 x16, Ubuntu 24.04.5 y tt-metal v0.81.0-rc1 `18b718f8`:

| Medida | Perfil `fast` | Perfil `accurate` |
|---|---|---|
| Encoder, reproductor de trazas, batch 1 (p50, N=50) | 20,9 ms | 23,3 ms |
| Encoder, reproductor de trazas, batch 64 (p50, N=50) | 629,1 ms | 751,6 ms |
| Throughput encoder en batch 64 (tiles/s) | 101,7 | 85,1 |
| API Python `embed_tiles`, eager, batch 1 (p50, N=50) | 21,6 ms | 23,7 ms |
| `POST /predict` servido, tiempo de pared del cliente (p50, N=50) | 25,5 ms | 27,9 ms |

La comprobación de exactitud v2 sobre la p150a del equipo de pruebas (puntuada el 2026-12-15) registra: veredicto de puerto PASS; en `accurate`, 9 PASS y 3 NOT-GATED; en `fast`, 9 PASS y 3 NOT-GATED. Esta comprobación mide la concordancia con el mismo modelo en fp32 en CPU, no exactitud clínica. No se ejecutó el simulador ttsim. No se realizó evaluación de tareas en el dispositivo; la exactitud aguas abajo corresponde a la model card original.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p150 (una p150a en la máquina de pruebas); no se documenta soporte para otras GPU.
- Espacio en disco: 4,5 GB libres para la descarga de pesos de `kaiko-ai/midnight` (`model.safetensors`); el repositorio del paquete ocupa 2,8 GB.
- No caben en GPU de consumo en el sentido documentado: la ejecución descrita es sobre p150 con Docker y el CLI `tt`.
- Despliegue: `tt serve 1c99/midnight-p150` (mediante `tt-cli`, instalable con `uv tool install tenstorrent`) o `tt-model serve 1c99/midnight-p150` sin `tt-cli`. Requiere Docker.
- Selección de perfil: `--profile fast` o `--profile accurate` (este último por defecto).
- Arranque: el primer arranque compila kernels para el dispositivo y tarda varios minutos; el servidor queda listo cuando registra `Application startup complete`. Atiende en el puerto 20000 o en el siguiente libre.
- Latencias y throughput: 20,9–27,9 ms por tile en batch 1 según el punto de medida y el perfil; 101,7 tiles/s (`fast`) y 85,1 tiles/s (`accurate`) con batch 64 en reproductor de trazas del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| `1c99/midnight-p150` | 1,14B | Tile 224 x 224 RGB a 0,5 mpp | MIT | Tenstorrent p150 | Paquete de despliegue, pesos sin modificar, servidor HTTP propio |
| `kaiko-ai/midnight` | 1,14B | Tile 224 x 224 RGB a 0,5 mpp | MIT | CPU/GPU (no disponible en la información) | Modelo base original; incluye el entrenamiento y la evaluación de referencia |
| Otras variantes DINOv2 ViT-g/14 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros codificadores de patología en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico, no sirve para diagnóstico ni para decisiones clínicas; los embeddings son características para sondas y agregadores de investigación.
- Entrada restringida: un único tile de 224 x 224 RGB a 0,5 micrómetros por píxel; los tiles de otro tamaño lanzan `ValueError`.
- `POST /predict` acepta un tile por petición; los lotes requieren la API Python (`embed_tiles`, `embed_slide`).
- No es una API de chat compatible con OpenAI: los formatos de petición y respuesta son los propios del modelo y hay que consultar las notas del autor.
- No se ejecutó evaluación de tareas en el dispositivo; la exactitud aguas abajo es la de la model card original.
- Resultados medidos en un único host con una p150a: velocidad del 2026-12-10, comprobación de exactitud v2 del 2026-12-15 y bit check del 2026-12-17; el simulador ttsim no se ejecutó.
- No se publican datos de sesgo, idiomas ni de alucinación aplicables, ya que el modelo no genera texto.
- La licencia MIT se aplica a los pesos originales de `kaiko-ai/midnight` (commit `adc6b15679c981cce6f9b018bbad09d16eeeda9f`), descargados en tiempo de servicio y no redistribuidos en este repositorio.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1c99/midnight-p150
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Paper (Karasikov et al. 2025): https://arxiv.org/abs/2504.05186
- Repositorio del paquete: https://github.com/1c99/midnight-p150
- Exactitud: https://github.com/1c99/midnight-p150/blob/main/docs/ACCURACY.md
- Rendimiento: https://github.com/1c99/midnight-p150/blob/main/docs/PERFORMANCE.md
- Evidencias de rendimiento en p150: https://github.com/1c99/midnight-p150/tree/main/packaging/evidence/p150/wavefive-r7-9700x
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Tile de muestra: https://huggingface.co/1c99/midnight-p150/resolve/main/code/tt_midnight/samples/cmu1_t0.png
