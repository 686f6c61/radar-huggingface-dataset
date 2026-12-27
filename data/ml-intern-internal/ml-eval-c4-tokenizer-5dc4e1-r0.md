# ml-intern-internal/ml-eval-c4-tokenizer-5dc4e1-r0

## Resumen

`ml-intern-internal/ml-eval-c4-tokenizer-5dc4e1-r0` es un tokenizer BPE de nivel de byte (estilo GPT-2) con un vocabulario de 32.000 tokens, entrenado con la librería `tokenizers` de Hugging Face sobre 1.000.000 de documentos en ingles del corpus C4 (`allenai/c4`, config `en`, split `train`, shards `00000`–`00002`, aproximadamente 960 MB comprimidos y unos 3 GB de texto). Lo publica la organizacion `ml-intern-internal` y forma parte de una evaluacion interna de tokenizers, no de un modelo generativo.

No es un modelo de lenguaje: no tiene pesos, no genera texto ni dispone de ventana de contexto. Su funcion es convertir texto UTF-8 en secuencias de identificadores y reconstruirlas sin perdida, mediante un alfabeto base de los 256 valores de byte y fusiones BPE aprendidas encima. Es relevante como pieza auxiliar para pipelines de preprocesado, analisis de compresion y comparativas de eficiencia de vocabularios sobre C4.

Advertencia importante: segun la propia model card, los ficheros del tokenizer (`tokenizer.json`, `vocab.json`, `merges.json`) se generan al ejecutar el script de entrenamiento del repositorio y, hasta que se complete una ejecucion, no estan presentes en el repositorio. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE de nivel de byte (estilo GPT-2), libreria `tokenizers` |
| Parametros totales | no disponible (no es un modelo neuronal; 0 parametros) |
| Parametros activos | no disponible (no aplica, no es MoE) |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible; el entrenamiento se realizo sobre texto en ingles de C4, pero al ser byte-level acepta cualquier entrada UTF-8 |
| Licencia | odc-by (Open Data Commons Attribution) |
| Formato de pesos | no disponible; artefactos del tokenizer: `tokenizer.json`, `vocab.json`, `merges.json` |

Datos adicionales del tokenizer:

| Parametro | Valor |
|---|---|
| Vocabulario | 32.000 tokens |
| Tokens especiales | `<pad>` (unico token especial, id 0) |
| Normalizador | ninguno (byte-level) |
| Pre-tokenizer | `ByteLevel(add_prefix_space=True)` |
| Decoder / post-processor | `ByteLevel` / `ByteLevel(trim_offsets=True)` |
| `min_frequency` | 2 |
| Alfabeto base | los 256 valores de byte, con las fusiones BPE encima |

## Arquitectura y entrenamiento

Es un tokenizer, no una red neuronal: no existen capas, atencion ni pesos entrenados por descenso de gradiente. El procedimiento es un BPE de nivel de byte que parte de un alfabeto cerrado de 256 bytes y aplica fusiones iterativas hasta alcanzar un vocabulario de 32.000 tokens, con `min_frequency` fijado en 2. La pre-tokenizacion usa `ByteLevel(add_prefix_space=True)`, lo que introduce un espacio prefijo en el texto antes de segmentar; el decoder `ByteLevel` con `trim_offsets=True` revierte la representacion para recuperar el texto original.

Los datos de entrenamiento son 1.000.000 de documentos del campo `text` de los tres primeros shards de `allenai/c4` (config `en`, split `train`), aproximadamente 960 MB de ficheros gzip y unos 3 GB de texto descomprimido. El script `train_tokenizer.py` descarga los shards, entrena las fusiones, ejecuta una comprobacion de ida y vuelta sobre texto multilingue y con emojis, guarda los tres ficheros del tokenizer y los sube al repositorio. En 2 vCPU (`cpu-basic`) el entrenamiento completo tarda aproximadamente 6 minutos; existe un modo `--smoke` con 2.000 documentos y sin subida que tarda unos 2 minutos. No se aplico RLHF, DPO ni tecnicas de alineacion, porque no hay modelo que alinear.

## Capacidades

- Codificacion y decodificacion sin perdida de cualquier texto UTF-8, gracias al alfabeto base de 256 bytes (incluye multilingue y emojis).
- Segmentacion BPE con vocabulario de 32.000 tokens y `min_frequency` de 2.
- Compatibilidad con la API `PreTrainedTokenizerFast` de `transformers`.
- Gestion de un unico token especial: `<pad>` con id 0.
- No tiene capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: no es un modelo de lenguaje.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Preprocesado de corpus para entrenar modelos en ingles: el tokenizer permite convertir documentos de C4 en secuencias de identificadores con un vocabulario de 32.000 tokens, adecuado para modelos pequenos y medianos que reutilizan la segmentacion estilo GPT-2.
- Analisis de compresion: calcular la relacion tokens/caracteres o tokens/byte sobre documentos de C4 permite comparar la eficiencia de este vocabulario frente a otros tokenizers y estimar el coste de secuencia de un entrenamiento.
- Evaluacion de tokens no vistos: medir la tasa de tokens `<unk>` o de fragmentos de byte sueltos sobre documentos retenidos de C4 sirve para decidir si el vocabulario cubre el dominio objetivo.
- Tokenizacion en pipelines de investigacion reproducibles: el script y la configuracion (`min_frequency=2`, `add_prefix_space=True`) permiten regenerar exactamente el mismo tokenizer sobre los mismos shards de C4.
- Integracion en demos y pruebas de `transformers`: al cargarse con `PreTrainedTokenizerFast.from_pretrained`, sirve para validar flujos de tokenizacion, offsets y round-trip en entornos de evaluacion interna.
- Base para tokenizers derivados: las fusiones entrenadas sobre C4 pueden servir como punto de partida para ajustar el vocabulario a dominios mas especificos (codigo, textos tecnicos) anadiendo fusiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de relacion de compresion, tasa de tokens no vistos ni comparativas con otros tokenizers en la model card.

## Requisitos de hardware

- VRAM para inferencia: no disponible; al no ser un modelo neuronal, no requiere VRAM. El consumo es de CPU y memoria del proceso (los ficheros del tokenizer ocupan del orden de megabytes, aunque no se publica el tamano exacto).
- GPU recomendadas: ninguna; la tokenizacion es una operacion de CPU.
- Cabe en cualquier equipo, incluido hardware sin GPU y contenedores `cpu-basic` de Hugging Face.
- Despliegue: via `tokenizers` o `transformers` (`PreTrainedTokenizerFast`); no aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos con pesos.
- Latencia y throughput: no se publican mediciones de tokenizacion. El unico dato de rendimiento disponible es el tiempo de entrenamiento del tokenizer: aproximadamente 6 minutos en 2 vCPU para 1M de documentos, y unos 2 minutos para el modo `--smoke` con 2.000 documentos.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Nivel | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-intern-internal/ml-eval-c4-tokenizer-5dc4e1-r0` | 32.000 | Byte-level BPE | 1M docs de C4 `en` | odc-by | Repositorio Hugging Face; ficheros pendientes de generar segun la model card |
| GPT-2 tokenizer | 50.257 | Byte-level BPE | WebText (no disponible en detalle) | no disponible en esta ficha | Amplia, incluido en `transformers` |
| Tokenizer de C4 original (SentencePiece) | no disponible | no disponible | C4 | no disponible en esta ficha | Referenciado en el paper de C4 (arXiv:1910.10683) |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo (compresion, velocidad) entre estos tokenizers.

## Limitaciones y advertencias

- Los ficheros del tokenizer (`tokenizer.json`, `vocab.json`, `merges.json`) no estan en el repositorio hasta que se ejecute el script de entrenamiento o el Space companion con un `HF_TOKEN` con permisos de escritura; intentar cargarlo tal cual puede fallar.
- El entrenamiento se hizo solo con texto en ingles de C4: la cobertura de otros idiomas depende unicamente del alfabeto de bytes y de las fusiones del ingles, por lo que la eficiencia en idiomas distintos del ingles sera previsiblemente peor. No se publican tasas de tokens no vistos por idioma.
- Es un componente de preprocesado, no un modelo: no genera texto y no debe evaluarse con benchmarks de tareas.
- Posibles sesgos heredados del corpus C4 (texto web filtrado en ingles) en la frecuencia de las fusiones; el autor no documenta analisis de sesgos.
- La licencia `odc-by` exige atribucion a la fuente de datos (C4, arXiv:1910.10683) y al autor del tokenizer.
- Repositorio de evaluacion interna (`ml-intern-internal`) con 0 descargas y 0 likes, creado el 2026-12-24: no hay garantia de mantenimiento ni de estabilidad de la configuracion.
- No se publica informacion sobre la composicion exacta de los documentos de C4 usados, ni sobre el tratamiento de duplicados o de contenido de baja calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-c4-tokenizer-5dc4e1-r0
- Space companion de entrenamiento: https://huggingface.co/spaces/ml-intern-internal/ml-eval-c4-tokenizer-5dc4e1-r0-trainer
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- Paper de C4: https://arxiv.org/abs/1910.10683
- Documentacion de `tokenizers`: https://huggingface.co/docs/tokenizers
- Ejecucion en ML Intern: https://hf.co/chat?mode=ml-intern
- Smoke test via ML Intern: https://hf.co/chat?mode=ml-intern&prompt=Run%20the%20smoke%20test%20for%20the%20tokenizer%20training%20script%20in%20ml-intern-internal%2Fml-eval-c4-tokenizer-5dc4e1-r0
- Evaluacion via ML Intern: https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20the%20tokenizer%20in%20ml-intern-internal%2Fml-eval-c4-tokenizer-5dc4e1-r0%3A%20report%20vocab%20size%2C%20compression%20ratio%20and%20unseen-token%20rate%20on%20held-out%20c4%20documents
