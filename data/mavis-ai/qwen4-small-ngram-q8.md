# mavis-ai/Qwen4-Small-NGram-Q8

## Resumen

`mavis-ai/Qwen4-Small-NGram-Q8` no es un modelo completo, sino un artefacto auxiliar: la tabla de embeddings de n-gramas de `Qwen/Qwen4-35B-A3B` cuantizada a 8 bits. Se publica para acompañar a los packs cuantizados `Qwen4-Small-MoE-Q3T`, `Qwen4-Small-MoE-Q4T` y `Qwen4-Small-MoE-Q5T` del mismo autor, que no incluyen la tabla en su interior y necesitan exactamente un repositorio NGram colocado junto a ellos.

La tabla contiene 160.003.584 filas de 128 valores, almacenadas como registros fijos de 144 bytes (128 bytes de códigos de 8 bits, 4 escalas BF16 y 4 sesgos BF16, con grupos de 32 valores). El repositorio ocupa 23,04 GB decimales (21,5 GiB) y redistribuye parte del modelo base de Qwen bajo licencia Apache 2.0.

Su relevancia es operativa: es la forma "estándar" con la que se midieron todas las cifras de KLD y velocidad publicadas en las model cards de los packs, y el runtime Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.5 o posterior la localiza por tamaño y digests, no por nombre de carpeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings de n-gramas (no es un modelo transformer; artefacto auxiliar del modelo base Qwen4-35B-A3B) |
| Parametros totales | No aplica como modelo; 160.003.584 filas x 128 valores (20.480.458.752 valores lógicos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del pack MoE con el que se use) |
| Tipos de cuantizacion | 8-bit affine, group size 32, escalas y sesgos reajustados por mínimos cuadrados en BF16, data-free |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`qelvari-ngram-v2.safetensors`, tensor U8 `ngram_records` de forma [160.003.584, 144]) |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una cuantización post-hoc de las filas de embeddings de n-gramas en BF16 del release `Qwen/Qwen4-35B-A3B` (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`). Cada grupo de 32 valores se ajusta por mínimos cuadrados para obtener escala y sesgo, redondeados a BF16, y cada valor se codifica con el código más cercano del par almacenado. El resultado se empaqueta en registros de 144 bytes dentro de un único tensor U8, con 128 shards lógicos de 1.250.028 filas cada uno.

El repositorio incluye además `qelvari-ngram-table.json` (declaración con los digests que fijan los packs), `qelvari-ngram-lineage.json` (digest de la fuente BF16 y del registro por shard lógico), `SHA256SUMS` y `LICENSE`. Los digests publicados son sha256 `07ceef878d78de9d6de406e4bc54ddebf435d04250d878671c27b566641d0844` para el fichero, `98ae699f9006ddbe22db97edd7465538ec73749336163b3e122221b7ceb09639` para la cabecera y `d676a03885a49993c493b3519e8d981b5a278b0cae6aa8dff78fbd9e142a9768` para el payload.

## Capacidades

- No genera texto ni razona por sí mismo: es una tabla de consulta de n-gramas.
- Proporciona al pack MoE asociado la tabla de embeddings de n-gramas necesaria para su decodificación especulativa o de borrador (drafter).
- Compatible con los packs `Qwen4-Small-MoE-Q3T`, `Q4T` y `Q5T`, y con los packs `Qwen4-Small-MLF-Q3T / Q4T / Q5T` (Multilingual-Fix).
- Integración con el runtime Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.5 o posterior, que la detecta por tamaño y digests bajo cualquier nombre de carpeta.
- Si coexisten las dos formas (8 bits y bits completos), el runtime toma la de 8 bits salvo que el Load indique lo contrario; el estado de conversación almacenado se conserva al cambiar de forma.
- Capacidades multilingües, tool calling, agentes o visión: no disponibles en este artefacto (dependen del modelo base y del pack).

## Casos de uso

- Despliegue de los packs Qwen4-Small-MoE en Apple Silicon: colocar este directorio junto al del pack en la misma carpeta padre permite a Q.E.L.V.A.R.I. cargar la tabla y ejecutar el pack con las cifras de KLD y velocidad publicadas.
- Reproducción de mediciones: al ser la tabla estándar con la que se midieron los KLD y las velocidades de los packs, es la pieza necesaria para replicar esos resultados.
- Ahorro de disco y memoria en inferencia local: la forma de 8 bits ocupa 23,04 GB frente a la tabla en BF16 completa (`mavis-ai/Qwen4-Small-NGram`), lo que reduce el espacio en disco del conjunto pack + tabla.
- Verificación de integridad en pipelines de descarga: los digests de `qelvari-ngram-table.json` y `SHA256SUMS` permiten comprobar que la tabla coincide con la que espera el pack antes de servir el modelo.
- Distribución de modelos en entornos con ancho de banda limitado: separar la tabla del pack permite descargar una vez la tabla y reutilizarla con varios packs (Q3T, Q4T, Q5T o los MLF).
- Uso con packs Multilingual-Fix: los packs `Qwen4-Small-MLF-Q3T / Q4T / Q5T` aceptan las mismas tablas, por lo que este repositorio sirve también para esos despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que con esta tabla se midieron las cifras de KLD, drafter y velocidad que figuran en las model cards de los packs, sin reproducir los valores.

## Requisitos de hardware

- Espacio en disco: 23,04 GB decimales (21,5 GiB) para el repositorio.
- VRAM/RAM: la tabla debe residir en memoria junto al pack; el requisito total depende del pack MoE elegido (no disponible en esta ficha).
- GPU recomendadas: no disponibles; el etiquetado del repositorio apunta a Apple Silicon (`apple-silicon`), sin modelos concretos especificados.
- Opciones de despliegue: runtime Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.5 o posterior; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card remite a las cifras de velocidad de los packs.

## Comparativa con modelos similares

| Artefacto | Forma | Tamano | Uso | Licencia |
|---|---|---|---|---|
| `mavis-ai/Qwen4-Small-NGram-Q8` | 8-bit affine, grupo 32 | 23,04 GB (21,5 GiB) | Forma estándar de los packs MoE | Apache 2.0 |
| `mavis-ai/Qwen4-Small-NGram` | BF16 (bits completos) | No disponible | Forma de bits completos del release | Apache 2.0 |
| `Qwen/Qwen4-35B-A3B` | Modelo base completo | No disponible | Modelo MoE de referencia | Apache 2.0 |

## Limitaciones y advertencias

- No es un modelo autónomo: sin un pack compatible colocado junto a él no produce inferencia.
- Un pack dentro de una carpeta de tabla no se lee: la tabla debe estar en la misma carpeta padre que el pack, no dentro de él.
- Si se colocan ambas formas junto al pack, se carga la de 8 bits salvo indicación explícita en el Load.
- La cuantización a 8 bits introduce pérdida respecto a la tabla BF16 original; no se publican métricas de esa pérdida en esta ficha.
- El autor no reclama propiedad sobre la tabla; todos los derechos son del Qwen Team y la redistribución se ampara en Apache 2.0, con aviso de modificación incluido.
- No se declaran idiomas soportados ni sesgos conocidos para este artefacto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria observable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla en bits completos: `mavis-ai/Qwen4-Small-NGram` (referenciada en la model card, sin URL directa proporcionada)
- Packs compatibles: `mavis-ai/Qwen4-Small-MoE-Q3T`, `mavis-ai/Qwen4-Small-MoE-Q4T`, `mavis-ai/Qwen4-Small-MoE-Q5T`, `mavis-ai/Qwen4-Small-MLF-Q3T`, `mavis-ai/Qwen4-Small-MLF-Q4T`, `mavis-ai/Qwen4-Small-MLF-Q5T` (referenciados en la model card, sin URL directa proporcionada)
- Informe técnico citado: "On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability", Qwen Team, Alibaba Group, agosto de 2026 (sin URL proporcionada)
