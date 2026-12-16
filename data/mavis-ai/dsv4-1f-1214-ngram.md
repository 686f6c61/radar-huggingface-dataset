# mavis-ai/DSv4.1F-1214-NGram

## Resumen

`mavis-ai/DSv4.1F-1214-NGram` no es un modelo completo, sino un repositorio de artefactos derivados de `deepseek-ai/DeepSeek-V4.1-Flash-1214`: concretamente las dos tablas n-gram (Engram) de las capas 1 y 14 del checkpoint oficial, reempaquetadas para su uso con el runtime R.E.V.I.S. sobre Apple silicon. El autor, mavis-ai, no reclama propiedad sobre los tensores: son una copia reordenada del checkpoint original de DeepSeek, redistribuida bajo licencia MIT.

Cada tabla contiene 384 millones de filas de 264 bytes (256 valores FP8 E4M3 seguidos de 8 escalas E8M0, una por cada 32 valores), lo que da un total de aproximadamente 202,8 GB en dos ficheros `safetensors`. No se modifica ningún valor: el reempaquetado es exacto (valor multiplicado por escala sin redondeo) y solo cambia la disposición de los registros detrás de una cabecera de 4.096 bytes.

Su relevancia es operativa: el pack cuantizado `mavis-ai/DSv4.1F-1214-Q2.5T` (R.E.V.I.S. v1.3.7 y posteriores) requiere estas tablas para cargar el modelo, y Q.E.L.V.A.R.I. selecciona la tabla cuyos digests coinciden con los que declara el `config.json` del pack. Es, por tanto, una dependencia obligatoria para ejecutar esa variante del modelo en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas n-gram (Engram) extraidas de un transformer DeepSeek-V4.1-Flash-1214; no es un modelo completo |
| Parametros totales | No disponible como modelo; cada tabla tiene 384.006.168 (capa 1) y 384.016.682 (capa 14) filas de 264 B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) con escala E8M0 por cada 32 valores; sin otras anchuras de bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`engram-L01.safetensors`, `engram-L14.safetensors`) mas `engram-token-map.bin`, `engram-artifact.json`, `qelvari-pack.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El repositorio no entrena nada: redistribuye dos tensores Engram del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `1589ebaad349c28fa53ee02584ff0b48c1728522`, shards `model-00047` y `model-00048-of-00048`). Las tablas Engram son estructuras de búsqueda n-gram asociadas a capas concretas del transformer (capas 1 y 14 en este caso), con 384 millones de entradas cada una; el mapa de tokens comprimido oficial es un `int32` de 129.280 entradas con 99.092 clases.

El único procesamiento aplicado es de reempaquetado: cada fila se reordena para colocar sus 256 valores FP8 seguidos de sus 8 escalas E8M0, detrás de una cabecera safetensors de 4.096 bytes. No hay redondeo ni cambio de precisión, de modo que cada valor multiplicado por su escala es exacto respecto al original. El repositorio incluye `engram-artifact.json` con las constantes de hash y el digest de cada tabla y de su payload, y `qelvari-pack.json` con la identidad de la tabla (`ds1017/DSv4.1F-1214-NGram/table/r1`) y los tres ficheros que lee el cargador.

## Capacidades

- No es un modelo generativo: no produce texto, codigo ni razonamiento por si mismo.
- Aporta las tablas n-gram (Engram) de las capas 1 y 14 que el runtime R.E.V.I.S. necesita para ejecutar `mavis-ai/DSv4.1F-1214-Q2.5T`.
- Incluye el mapa de tokens comprimido oficial (`engram-token-map.bin`, 129.280 entradas `int32`, 99.092 clases) necesario para indexar las tablas.
- Proporciona verificacion de integridad mediante `SHA256SUMS` y digests en `engram-artifact.json`.
- Soporte de tool calling, agentes, vision o audio: no aplica, al no ser un modelo completo.
- Multilingue: no disponible.

## Casos de uso

- Despliegue de R.E.V.I.S. en Apple silicon: colocar este directorio junto al del pack `mavis-ai/DSv4.1F-1214-Q2.5T` permite que Q.E.L.V.A.R.I. localice la tabla cuyos digests coinciden con los del `config.json` del pack.
- Gestion de varias versiones del modelo: como la seleccion se hace por digest y no por nombre de carpeta, las tablas de distintas versiones pueden convivir en el mismo directorio sin ambiguedad.
- Verificacion de integridad tras la descarga: ejecutar la comprobacion contra `SHA256SUMS` antes de montar el runtime evita cargar tablas corruptas de 100 GB.
- Auditoria de procedencia: `engram-artifact.json` registra el shard de origen, su digest y el digest del payload, lo que permite trazar cada tabla hasta el checkpoint oficial de DeepSeek.
- Reconstruccion de las tablas originales: al no haber redondeo, los valores pueden revertirse a la disposicion del checkpoint de DeepSeek sin perdida.
- Integracion en pipelines de empaquetado: los ficheros JSON de identidad y tamanos permiten automatizar la validacion de que el pack y las tablas son compatibles antes de arrancar la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 202,8 GB para los dos ficheros `safetensors` (101.377.632.448 B para la capa 1 y 101.380.408.144 B para la capa 14), mas 517.120 B del mapa de tokens y los JSON auxiliares.
- VRAM/RAM para inferencia: no disponible como modelo aislado; el consumo depende del pack `DSv4.1F-1214-Q2.5T` con el que se use.
- GPU recomendadas: no disponible; el destino declarado es Apple silicon (etiqueta `apple-silicon`).
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime R.E.V.I.S. v1.3.7 o posterior con Q.E.L.V.A.R.I.; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `mavis-ai/DSv4.1F-1214-NGram` | Tablas Engram reempaquetadas | 202,8 GB (dos tablas) | No disponible | MIT | Dependencia obligatoria de `DSv4.1F-1214-Q2.5T` |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Modelo completo | No disponible | No disponible | No disponible | Checkpoint original del que se extraen las tablas |
| `mavis-ai/DSv4.1F-1214-Q2.5T` | Pack cuantizado | No disponible | No disponible | No disponible | Requiere este repositorio para cargar |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo utilizable por si solo: sin el pack `DSv4.1F-1214-Q2.5T` y el runtime R.E.V.I.S. no produce ninguna salida.
- Solo se distribuye la forma FP8 (E4M3) con escalas E8M0; no se ofrece ninguna otra anchura de bit.
- El repositorio no incluye informacion sobre sesgos, alucinacion, idiomas ni contexto, porque esos atributos pertenecen al modelo base.
- La licencia MIT se aplica a la redistribucion, pero mavis-ai no reclama propiedad sobre los tensores; los derechos siguen siendo de los autores originales de DeepSeek.
- El aviso de modificacion indica que solo se reordeno cada fila; cualquier discrepancia con el checkpoint oficial debe verificarse con `SHA256SUMS` y los digests de `engram-artifact.json`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-16, por lo que no hay historial de uso publico.
- El pipeline declarado (`image-text-to-text`) corresponde al modelo base, no a este repositorio de tablas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mavis-ai/DSv4.1F-1214-NGram
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack que lo requiere: https://huggingface.co/mavis-ai/DSv4.1F-1214-Q2.5T
- Licencia: https://huggingface.co/mavis-ai/DSv4.1F-1214-NGram/blob/main/LICENSE
