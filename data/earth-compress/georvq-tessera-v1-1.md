# earth-compress/georvq-tessera-v1.1

## Resumen

georvq Tessera v1.1 es un códec de compresión aprendida para los embeddings anuales TESSERA v1.1 (128 bandas, 10 m de resolución), un producto global de embeddings geoespaciales producido y alojado por dClimate y consumido por defecto por la librería geotessera 0.11 desde Source Cooperative. No es un modelo generativo ni un LLM: es un codificador/decodificador de cuantización vectorial (VQ) entrenado para comprimir representaciones densas por píxel manteniendo una métrica de error controlada. El repositorio aloja los pesos que descarga la librería georvq.

El códec transforma los embeddings originales (int8 con escalas float32 en shards de 4096 x 4096 píxeles) en almacenes Zarr de aproximadamente 21 MB por shard válido, legibles por ventana sobre HTTP en 42 niveles de calidad que van de 0,32 a 9,9 bits por píxel. La decodificación devuelve embeddings float32 en las unidades desquantizadas del origen (`q * scale`), con vectores nulos en zonas sin dato. La innovación central es la estructura en tres niveles (coarse-mid-fine) que permite lecturas parciales: cada lectura descarga solo los bytes de su nivel.

Es relevante porque resuelve un problema de infraestructura: servir petabytes de embeddings geoespaciales por HTTP con control fino de tasa y error, sin necesidad de descargar shards completos. El códec está atado exclusivamente a los embeddings TESSERA v1.1; los TESSERA v1 previos constituyen un espacio de embeddings distinto y no son compatibles. La licencia Apache 2.0 facilita su integración en pipelines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de cuantización vectorial aprendida (encoder/decoder) con estructura jerárquica en tres niveles (coarse-mid-fine) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (opera por ventana de 64 px y shards de 4096 x 4096 píxeles) |
| Tipos de cuantizacion | 42 niveles (rungs) de 0,32 a 9,9 bits por píxel; códigos int8 con escala float32 por codeword; pesos en float32; decodificación en bf16 sobre GPU |
| Idiomas soportados | no aplica (datos geoespaciales, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.npz` (float32), `codebooks.npz` (int8 + escala float32), `mean_channel.npz`, exportación ONNX en `onnx/` para decodificar sin torch |
| Tamano del repo | 1,1 GB (bundle completo); bundle solo decodificador de 270,1 MB |
| Version de embeddings | TESSERA v1.1 exclusivamente (128 bandas, 10 m) |
| Resolucion espacial | 10 m, cuadrícula UTM por zona, alineada a shards de 4096 x 4096 px |
| Carga segura | Arrays con `allow_pickle=False` |

## Arquitectura y entrenamiento

El códec se organiza en tres niveles de profundidad (coarse, mid, fine) que se combinan en 42 configuraciones de tasa. Cada ventana de 64 píxeles incluye un canal de media codificado en 1280 bits (0,31 bits por píxel), que domina el bitstream en los niveles más bajos. El bundle completo contiene el encoder y el decoder, con tensores en float32, codebooks int8 con escala float32 por codeword y las tablas del canal de media rotado. Existe una exportación ONNX que permite decodificar sin depender de torch.

No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un códec de compresión). La innovación técnica destacable es la lectura selectiva por nivel: una lectura solo descarga los bytes que su nivel requiere, lo que permite servir el mismo almacén a distintas calidades sin duplicar datos. El sistema también registra por ventana el error medido de cada nivel (estadístico `rel_l2`, media y percentil 99), lo que permite solicitar una cota como `quality="p99<=0.3"` y recibir automáticamente el nivel más barato que la cumple.

## Capacidades

- Compresión y descompresión de embeddings geoespaciales TESSERA v1.1 de 128 bandas a 10 m.
- Lectura por ventana sobre HTTP sin descargar el shard completo.
- Selección de calidad por cota de error relativo L2 (estadístico por ventana de 64 px).
- 42 niveles de tasa entre 0,32 y 9,9 bits por píxel con granularidad fina de compromiso tasa/error.
- Decodificación a float32 en las unidades desquantizadas del origen (`q * scale`), con vectores nulos en nodata.
- Lectura de tiles de 0,1 grado vía `georvq.tessera.read_tile` a través del índice de release (un tile cae en uno a cuatro almacenes).
- Exportación ONNX para decodificación sin torch.
- Verificación de integridad por hashes al descargar el bundle del decodificador.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Servicio de embeddings geoespaciales por HTTP: el códec permite exponer los embeddings TESSERA v1.1 como almacenes Zarr legibles por ventana, de modo que un cliente descarga solo el área y la calidad que necesita en lugar del shard completo de 4096 x 4096 píxeles.
- Análisis regional con presupuesto de ancho de banda: un equipo que estudia una cuenca concreta puede leer a 0,91 bits por píxel (nivel 20-13-0, error relativo L2 de 0,204) y reducir el tráfico un orden de magnitud frente a la tasa máxima, suficiente para tareas de segmentación gruesa.
- Pipelines de teledetección con cota de error garantizada: solicitando `quality="p99<=0.3"`, el lector devuelve por ventana el nivel más barato que cumple la cota, lo que automatiza el compromiso tasa/error en producción sin intervención manual.
- Entrenamiento de modelos de visión sobre embeddings comprimidos: el decodificador ONNX permite integrar la descompresión en el propio grafo de inferencia, evitando materializar los embeddings completos en disco.
- Archivado y distribución de productos anuales: los almacenes de ~21 MB por shard válido y año (2017 a 2025, latitudes 45 S a 72 N) facilitan la réplica y distribución de la serie completa frente al formato int8 + escalas original.
- Visualización interactiva de mapas: la lectura por ventana y la selección de nivel permiten servir tiles a resoluciones variables según el zoom, con calidad degradada en vistas alejadas y máxima en zoom alto.
- Validación de integridad en pipelines científicos: la verificación por hashes del bundle y la carga con `allow_pickle=False` reducen el riesgo de ejecución de código al consumir pesos de terceros.

## Benchmarks y rendimiento

Los datos publicados son de tasa y error de reconstrucción, no de benchmarks de tareas. La tabla siguiente recoge una selección de los 42 niveles, con error relativo L2 medio ponderado por píxeles válidos sobre los 17 almacenes de muestra (2017 a 2025, latitudes 45 S a 72 N), medido en bf16 sobre GPU:

| Nivel | bits/px | Lectura (bytes/px) | L2 relativo |
|---|---|---|---|
| 4-0-0 | 0,320 | 0,337 | 0,294 |
| 20-0-0 | 0,352 | 0,337 | 0,272 |
| 20-2-0 | 0,438 | 0,412 | 0,241 |
| 20-6-0 | 0,609 | 0,567 | 0,219 |
| 20-13-0 | 0,910 | 0,843 | 0,204 |
| 20-13-1 | 1,660 | 1,425 | 0,185 |
| 20-13-3 | 3,160 | 2,727 | 0,161 |
| 20-13-6 | 5,410 | 4,731 | 0,142 |
| 20-13-12 | 9,910 | 8,815 | 0,122 |

El error varía ampliamente entre almacenes: en el nivel 20-13-12 es de 0,027 en el casquete glaciar de Groenlandia y de 0,20 en los Hohe Tauern. Los valores almacenados están redondeados al alza en hasta un 7,5%; una decodificación de 68 bloques muestreados de 1024 px dio errores entre un 5% y un 6% inferiores. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el bundle del decodificador ocupa 270,1 MB en disco y la decodificación se ejecuta en bf16 sobre GPU, por lo que la huella es reducida y apta para GPUs de gama media.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con soporte bf16 debería bastar. El autor menciona decodificación en bf16 sobre GPU sin detallar el modelo empleado.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del bundle del decodificador, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería `georvq` (instalable desde el repositorio de GitHub), exportación ONNX para decodificar sin torch, lectura por HTTP de almacenes Zarr.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre códecs comparables en la documentación proporcionada. El propio autor indica que el códec es específico para TESSERA v1.1 y no compatible con TESSERA v1, pero no ofrece comparaciones con otros códecs de compresión geoespacial ni con alternativas genéricas como Zarr con compresión zstd o JPEG2000.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| georvq Tessera v1.1 | no disponible | por ventana de 64 px | L2 relativo 0,122-0,294 en 42 niveles | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El códec es exclusivo para los embeddings TESSERA v1.1; no decodifica TESSERA v1 ni otros espacios de embeddings. Los almacenes y bundles nombran la versión que codifican para evitar decodificaciones cruzadas.
- No es un modelo generativo: no soporta texto, código, razonamiento ni tool calling. Cualquier expectativa en ese sentido es un error de categoría.
- El error de reconstrucción varía mucho según la región (de 0,027 a 0,20 en el nivel máximo), por lo que una cota global de calidad no garantiza uniformidad geográfica.
- Los valores de calidad almacenados están redondeados al alza en hasta un 7,5%, lo que introduce un margen conservador pero no exacto.
- La lectura depende del índice de release y de la descarga del bundle del decodificador (270,1 MB) en la primera lectura de píxel, con verificación de hashes; sin acceso a ese bundle no hay decodificación.
- La licencia Apache 2.0 permite uso comercial, pero el producto de origen (embeddings TESSERA v1.1) puede tener sus propias condiciones de uso que no se detallan en esta ficha.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas por no tratarse de un modelo de lenguaje.
- El repositorio tiene 45 descargas y 0 likes en el momento de la consulta, lo que indica adopción temprana y poca validación comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/earth-compress/georvq-tessera-v1.1
- Dataset de muestra: https://huggingface.co/datasets/earth-compress/georvq-tessera-v1.1-sample
- Repositorio del código: https://github.com/earth-compress/georvq
- Source Cooperative (TESSERA): https://source.coop/tessera/tessera
- Paper de referencia: https://arxiv.org/abs/2506.20380
