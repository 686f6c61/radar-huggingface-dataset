# mavis-ai/DSv4.1F-1017-NGram

## Resumen

`mavis-ai/DSv4.1F-1017-NGram` no es un modelo completo, sino un artefacto auxiliar: las dos tablas n-gram (denominadas Engram) del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` de DeepSeek, extraidas de las capas 1 y 14 y redistribuidas por el usuario mavis-ai para su motor R.E.V.I.S. en Apple silicon. Cada tabla contiene aproximadamente 384 millones de filas de 264 bytes (256 valores FP8 E4M3 mas 8 escalas E8M0), lo que da un total de unos 202,8 GB en el repositorio.

El artefacto es un requisito obligatorio del paquete cuantizado `mavis-ai/DSv4.1F-1017-Q2.5T` a partir de R.E.V.I.S. v1.3.5: debe colocarse junto al directorio del pack para que el motor lo localice. Una sola copia sirve para todos los niveles de cuantizacion del modelo, ya que las tablas Engram se mantienen en su forma original FP8 sin redondear.

La relevancia es acotada: no se trata de un modelo entrenado ni ajustado, sino de una redistribucion fiel de tensores oficiales bajo licencia MIT, pensada exclusivamente para usuarios del ecosistema R.E.V.I.S. que ejecutan DeepSeek-V4.1-Flash en hardware Apple. No aporta capacidades nuevas por si mismo; su funcion es puramente de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas n-gram (Engram) del modelo base DeepSeek-V4.1-Flash-1017; no es un modelo autonomo |
| Parametros totales | No disponible (el artefacto contiene ~384 M de filas por tabla en dos tablas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | FP8 E4M3 con escala E8M0 por cada 32 valores; sin otras anchuras de bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`engram-L01.safetensors`, `engram-L14.safetensors`) + `engram-token-map.bin` + `engram-artifact.json` |
| Tamano del repositorio | 202,8 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Revision de origen | 1bae0e1088993b9b82de08f59de5be5a34e42170 |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una re-disposicion (re-layout) de dos tensores Engram del checkpoint oficial. Cada tabla original se reorganiza fila a fila, de modo que cada registro contiene 256 valores FP8 E4M3 seguidos de 8 escalas E8M0, detras de una cabecera safetensors de 4096 bytes. La model card afirma que ningun valor fue modificado: cada valor multiplicado por su escala es exacto respecto al original. Las tablas corresponden a las capas 1 y 14 del modelo base y suman 384.006.168 filas (capa 1) y 384.016.682 filas (capa 14).

El repositorio incluye ademas `engram-token-map.bin`, el mapa de tokens comprimido oficial (int32 x 129.280; 99.092 clases), y `engram-artifact.json` con las constantes de hash, el shard de origen de cada tabla y los digests de payload. El archivo `SHA256SUMS` permite verificar la integridad de todos los ficheros tras la descarga. No hay informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones de decodificacion, porque el artefacto no es un modelo entrenado.

## Capacidades

- No genera texto, codigo ni razonamiento por si mismo: es una dependencia de datos para el motor R.E.V.I.S.
- Habilita el funcionamiento del paquete `mavis-ai/DSv4.1F-1017-Q2.5T` en Apple silicon (R.E.V.I.S. v1.3.5 y posteriores).
- Una unica copia sirve para todos los niveles de cuantizacion del modelo base.
- Incluye mapa de tokens oficial comprimido (129.280 entradas int32, 99.092 clases) para la resolucion de n-gramas.
- No soporta tool calling, agentes, vision ni audio de forma directa; esas capacidades pertenecen al modelo base.
- No dispone de modo thinking ni etiquetas think propias.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash-1017 en Apple silicon: colocar este directorio junto al pack `DSv4.1F-1017-Q2.5T` permite que el motor R.E.V.I.S. localice las tablas Engram y arranque el modelo cuantizado en Mac con chip de la serie M.
- Verificacion de integridad en pipelines de descarga: usar `SHA256SUMS` y `engram-artifact.json` para validar que las tablas no se han corrompido durante la transferencia de 202,8 GB, algo critico en entornos de produccion.
- Migracion desde versiones anteriores de R.E.V.I.S.: si el usuario tenia la carpeta `engram/` dentro del pack, moverla fuera junto al pack la convierte en este repositorio sin necesidad de una nueva descarga, ahorrando ancho de banda.
- Auditoria de procedencia: los digests y la revision de origen permiten rastrear cada tabla hasta los shards `model-00047` y `model-00048-of-00048` del checkpoint oficial de DeepSeek.
- Reproducibilidad en investigacion: al conservar la forma exacta FP8/E8M0 sin redondeo, sirve como referencia para comparar resultados de inferencia entre distintas implementaciones del motor.
- Distribucion en espejos internos: al ser un artefacto estatico bajo MIT, un equipo puede alojarlo en un servidor interno y servir una unica copia a todos los nodos que ejecuten el modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo evaluable de forma independiente; su rendimiento depende del modelo base y del motor R.E.V.I.S.

## Requisitos de hardware

- Espacio en disco: 202,8 GB para el repositorio completo (101,4 GB por tabla aproximadamente, mas ficheros auxiliares).
- VRAM/RAM: no disponible de forma aislada; el consumo depende del modelo base cuantizado y de como el motor R.E.V.I.S. cargue las tablas Engram.
- Hardware objetivo: Apple silicon (tag `apple-silicon` en la model card); no se documentan requisitos para GPU NVIDIA.
- GPU recomendadas: no disponible para este artefacto; el modelo base podria requerir A100/H100 en configuraciones CUDA, pero no se especifica.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: exclusivamente el motor R.E.V.I.S. (v1.3.5 o posterior) segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen artefactos publicos equivalentes de tablas Engram extraidas para otros modelos, y la informacion proporcionada no incluye alternativas comparables.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede usarse para inferencia sin el pack `mavis-ai/DSv4.1F-1017-Q2.5T` y el motor R.E.V.I.S.
- Dependencia estricta de version: R.E.V.I.S. v1.3.5 ya no lee una tabla dentro del pack, por lo que versiones anteriores pueden comportarse de forma distinta.
- Solo se distribuye la forma FP8 original; no hay otras anchuras de bit, lo que limita adaptaciones a hardware con menos memoria.
- El tag `image-text-to-text` del pipeline puede inducir a error: el artefacto no procesa imagenes ni texto por si mismo.
- Riesgo de corrupcion en descargas de gran tamano: es imprescindible verificar con `SHA256SUMS` antes de usar.
- La licencia MIT se hereda del release de DeepSeek; mavis-ai no reclama propiedad, pero el usuario debe respetar los terminos del modelo base para uso comercial.
- No se documentan sesgos, alucinaciones ni limitaciones de idioma propias, porque el artefacto no genera contenido.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica adopcion practicamente nula y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/DSv4.1F-1017-NGram
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pack dependiente: https://huggingface.co/mavis-ai/DSv4.1F-1017-Q2.5T
- Revision de origen del checkpoint: `1bae0e1088993b9b82de08f59de5be5a34e42170`
