# daylight-00/af3-any-model

## Resumen

`daylight-00/af3-any-model` es un repositorio de pesos derivados de `biohub/esm3-sm-open-v1` (ESM3 Small Open, el modelo de proteinas de EvolutionaryScale/Biohub), reempaquetados en formato binario comprimido para su uso con la herramienta `cf-plm` de la rama ESM3 de [colabfold-cuda](https://github.com/daylight-00/colabfold-cuda/tree/pr/esm3-embeddings). No es un modelo entrenado desde cero: es una exportacion de los pesos originales de ESM3 Small Open modificada para integrarse en el pipeline de ColabFold-CUDA.

El paquete incluye tanto el backbone del modelo (encoder de estructura incluido) como dos tablas derivadas de confianza en FP32, y se distribuye en dos variantes: una con tensores BF16 originales (`esm3.bin.zst`) y otra con cuantizacion INT8 aplicada a 192 matrices de proyeccion del transformer (`esm3.int8.bin.zst`). Se omiten las cabezas de prediccion y los decoders del modelo original.

Su relevancia es practica: permite ejecutar extraccion de caracteristicas de proteinas con ESM3 Small en entornos ColabFold-CUDA sin depender del codigo original de ESM3, con verificacion de integridad por SHA-256 y con una opcion INT8 que reduce el espacio en disco a costa de de-cuantizar en carga. El repo ocupa 6,3 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ESM3 Small Open, backbone con encoder de estructura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original) e INT8 (192 matrices de proyeccion, escalas FP32) |
| Idiomas soportados | no disponible (modelo de proteinas, no de texto) |
| Licencia | MIT |
| Formato de pesos | binarios `.bin.zst` (Zstandard) para `cf-plm`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es ESM3 Small Open de Biohub, un modelo de lenguajes de proteinas basado en transformer que procesa secuencias y estructuras proteicas. El repo `af3-any-model` no aporta informacion sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO); esos datos corresponden a la publicacion de ESM3 y no estan incluidos en la model card proporcionada.

La contribucion tecnica de este repo es el reempaquetado: un script de exportacion (`dev/tools/export_esm3.py` en la rama `pr/esm3-embeddings` de `colabfold-cuda`) lee `esm3_sm_open_v1.pth` y `esm3_structure_encoder_v0.pth` de la revision `8a058b3477b2e03f5871cad06a8ead1c66077441` de Biohub ESM3 Small Open, verifica sus hashes SHA-256 y genera los bundles. Se anaden dos tablas de confianza derivadas en FP32 y se excluyen cabezas de prediccion y decoders. La variante INT8 cuantiza 192 matrices de proyeccion del transformer manteniendo escalas FP32. En ejecucion, el modo rapido por defecto usa proyecciones BF16 del backbone donde hay soporte y mantiene la tokenizacion de estructura en FP32; la bandera `--exact` fuerza inferencia FP32 de referencia (con INT8, de-cuantizando los pesos).

## Capacidades

- Extraccion de caracteristicas (embeddings) de proteinas, tarea principal (`pipeline: feature-extraction`).
- Procesamiento de estructura proteica mediante el encoder de estructura incluido.
- Generacion de embeddings para alimentar el pipeline de prediccion de estructura de ColabFold-CUDA (`cf-plm --model=esm3-small`).
- Inferencia en BF16 (modo rapido) o FP32 exacta (`--exact`).
- Carga de pesos cuantizados INT8 con de-cuantizacion al cargar.
- Verificacion de integridad de los ficheros descargados mediante SHA-256.
- No dispone de cabezas de prediccion ni decoders: no genera secuencias ni estructuras por si mismo.
- No es un modelo de texto: no hay soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Prediccion de estructura de proteinas con ColabFold-CUDA: el bundle se instala en `~/.cache/localfold/af3am-esm3` y se pasa a `cf-plm --model=esm3-small` como fuente de embeddings del backbone ESM3 Small.
- Entornos con disco limitado: la variante `esm3.int8.bin.zst` reduce el espacio ocupado frente a BF16 y se de-cuantiza en carga, util en instancias de Colab o contenedores con cuotas de almacenamiento.
- Reproducibilidad de inferencia: con `--exact` y el fichero BF16 se obtiene inferencia FP32 de referencia, util para validar resultados frente a ejecuciones en modo rapido.
- Integracion en pipelines de analisis proteico: el script de exportacion y los hashes documentados permiten reconstruir el bundle a partir de los pesos originales de Biohub y auditar la procedencia.
- Despliegue en servidores con GPU CUDA: el modo rapido aprovecha proyecciones BF16 del backbone cuando hay soporte, manteniendo la tokenizacion de estructura en FP32.
- Cacheo y gestion de versiones: la instalacion usa un directorio de cache por fichero (`~/.cache/localfold/<nombre>`), lo que permite mantener varias variantes (BF16 e INT8) en paralelo y cambiar entre ellas con `--bundle`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el paquete esta orientado a CUDA (rama `colabfold-cuda`), con soporte de BF16 en el backbone cuando la GPU lo permite.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `cf-plm` de la rama ESM3 de `colabfold-cuda` (carga de bundles `.bin.zst` con cache de descompresion en `~/.cache/localfold/`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repo ocupa 6,3 GB; la variante INT8 reduce el espacio en disco respecto a la BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| daylight-00/af3-any-model | no disponible | no disponible | Embeddings de proteinas para ColabFold-CUDA | MIT | Hugging Face, 0 descargas |
| biohub/esm3-sm-open-v1 | no disponible | no disponible | Modelo de proteinas ESM3 Small Open | MIT | Hugging Face (modelo base) |
| ESM2 (family) | no disponible | no disponible | Embeddings de proteinas | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No incluye cabezas de prediccion ni decoders: solo sirve para extraccion de caracteristicas y embeddings, no para generar secuencias o estructuras.
- Los pesos son una exportacion comunitaria de ESM3 Small Open; la model card no documenta validacion de calidad frente a los pesos originales mas alla de los hashes SHA-256 de los ficheros de entrada.
- La cuantizacion INT8 se aplica solo a 192 matrices de proyeccion del transformer y se de-cuantiza en carga; no hay datos publicados sobre el impacto en precision de los embeddings.
- El uso de `--exact` con el fichero INT8 implica de-cuantizar a FP32, con el coste de memoria correspondiente.
- Requiere un directorio de cache nuevo por fichero; si se actualiza desde la release FP32 anterior hay que apartar el directorio de cache completo antes de actualizar.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia de los pesos originales de Biohub ESM3 Small Open.
- El repo tiene 0 descargas y 0 likes, sin senales de adopcion ni mantenimiento comunitario.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica a un modelo de embeddings) ni limitaciones de idioma en la documentacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/daylight-00/af3-any-model
- Modelo base: https://huggingface.co/biohub/esm3-sm-open-v1
- Revision de pesos del modelo base: https://huggingface.co/biohub/esm3-sm-open-v1/tree/8a058b3477b2e03f5871cad06a8ead1c66077441/data/weights
- Rama ESM3 de colabfold-cuda: https://github.com/daylight-00/colabfold-cuda/tree/pr/esm3-embeddings
- Script de exportacion: https://github.com/daylight-00/colabfold-cuda/blob/pr/esm3-embeddings/dev/tools/export_esm3.py
- Release FP32 anterior: https://huggingface.co/daylight-00/af3-any-model/tree/fdfab2b86ddadeb4ac916ab81a821910bd409566
