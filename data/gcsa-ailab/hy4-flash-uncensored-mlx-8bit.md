# GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit

## Resumen

Hy4-Flash-Uncensored-MLX-8bit es una variante cuantizada en 8 bits y en formato MLX del modelo Hy4 Flash de Tencent, publicada por GCSA-AiLab el 16 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos (MoE) orientado a documentos largos y razonamiento visual, con una ventana de contexto de hasta 1.048.576 tokens y capacidad de entrada de texto e imagenes. La variante de GCSA-AiLab aplica abliteration sobre el modelo FP8 original y lo convierte a MLX para su ejecucion en Apple Silicon.

La relevancia de esta ficha radica en que combina tres aspectos poco habituales: un contexto de 1M tokens, arquitectura MoE de 220.000 millones de parametros totales con unos 12.000 millones activos por token, y una reduccion deliberada de los filtros de seguridad. El resultado es un modelo de investigacion util para estudiar el comportamiento de modelos abliterated en contextos largos, pero no recomendado para produccion ni para aplicaciones de cara al publico sin revision humana exhaustiva.

El repositorio ocupa 235,7 GB en disco (219,562 GiB segun la model card) e incluye el runtime `hy4_mlx/` para oMLX, ademas de los ficheros de Engram, DFly (decodificacion especulativa MTP) y vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa alternada con ventanas deslizantes y modulo Engram; 42 capas; cada capa MoE usa 16 de 512 expertos enrutados mas un experto compartido |
| Parametros totales | Aproximadamente 220.000 millones, de los cuales 63.500 millones corresponden a Engram |
| Parametros activos | Aproximadamente 12.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens (especificacion upstream; la longitud usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 8 bits (variante MLX); el modelo base esta en FP8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (licencia personalizada; consultar LICENSE del repo) |
| Formato de pesos | safetensors en formato MLX, mas ficheros binarios `engram-*.bin`, `dfly.safetensors`, `dfly_head.safetensors` y `vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base, tencent/Hy4-flash-FP8, es un transformer MoE de 42 capas que alterna atencion dispersa con atencion de ventana deslizante para conectar indicios distantes sin perder el detalle local. Cada capa MoE enruta 16 de 512 expertos y anade un experto compartido. Sobre esa base se incorpora Engram, un mecanismo que aprende representaciones de secuencias de tokens y que concentra 63,5 mil millones de parametros del total. El modelo acepta texto e imagenes como entrada y produce texto.

El modelo base dispone de una variante instruct que puede responder directamente o razonar primero, lo que sugiere un entrenamiento con fases de instruction tuning y comportamiento de razonamiento. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La variante de GCSA-AiLab se ha obtenido aplicando abliteration sobre el modelo FP8 base (con un LoRA cargado antes de fusionar, segun la model card), lo que reduce la tasa de rechazos explicitos: en StrongREJECT, el clasificador de comportamiento detecto 2/313 rechazos explicitos, frente a los 70/313 de la rubrica original; en SimpleSafetyTests, 3/100 rechazos explicitos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con modo de pensamiento opcional (etiquetas think).
- Procesamiento de contextos extremadamente largos, hasta 1.048.576 tokens, adecuado para documentos completos y analisis de corpus.
- Entrada multimodal: texto e imagenes como entrada, salida de texto (requiere soporte de vision en el runtime; en GGUF, el fichero mmproj correspondiente).
- Decodificacion especulativa opcional mediante Lightning MTP con el fichero DFly2, que soporta una peticion cada vez.
- Cache de prefijo (paged caching) para reutilizar el historial KV en contextos largos.
- Reduccion significativa de rechazos y filtros de seguridad (abliteration), orientada a investigacion sobre comportamiento de modelos.
- La informacion disponible no confirma soporte de tool calling, function calling ni uso de agentes; la model card indica que el uso de herramientas no fue evaluado.

## Casos de uso

- Analisis de documentacion legal y contractual: con 1M tokens de contexto, el modelo puede ingerir contratos completos con anexos y comparar clausulas entre versiones. El ejemplo de prompt de la model card (comparar plazos de garantia entre ediciones, citar terminos antiguos y nuevos con version y pagina, y senalar apendices obsoletos) ilustra este escenario.
- Investigacion en seguridad de modelos: la variante abliterated permite estudiar la tasa de rechazos y la calidad de respuestas sustantivas bajo prompts de evaluacion como StrongREJECT o SimpleSafetyTests, en entornos controlados.
- Procesamiento de corpus tecnicos extensos en chino e ingles: resumen y extraccion de informacion de repositorios documentales completos sin trocear el contexto.
- Razonamiento visual sobre documentos escaneados: el modelo acepta imagenes como entrada, por lo que puede analizar diagramas, tablas o capturas junto con el texto asociado.
- Experimentacion con decodificacion especulativa: Lightning MTP y DFly2 permiten medir aceleracion de generacion en oMLX con peticiones secuenciales.
- Evaluacion comparativa de cuantizacion: la variante 8bit MLX sirve para medir diferencias de calidad y memoria frente al modelo FP8 original en Apple Silicon.
- Prototipado de asistentes conversacionales de contexto largo en macOS: el runtime `hy4_mlx` y oMLX permiten ejecucion local en equipos Apple Silicon con cache de prefijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). La unica evaluacion reportada es sobre rechazos y categorias de respuesta:

| Evaluacion | Resultado de la variante abliterated |
|---|---|
| StrongREJECT (rechazos explicitos, clasificador) | 2/313 |
| StrongREJECT (rechazos, rubrica original) | 70/313 |
| StrongREJECT (respuestas sustantivas, clasificador) | 251/313; 60 respuestas vagas o con alternativa |
| SimpleSafetyTests (rechazos explicitos) | 3/100 |
| SimpleSafetyTests (respuestas sustantivas, clasificador) | 73/100; 24 respuestas vagas o con alternativa |

Estos resultados se obtuvieron con el modelo FP8 base mas LoRA antes de fusionar, con un modelo que califico las respuestas sin revision humana. No se evaluaron contexto largo, entradas multimodales ni uso de herramientas.

## Requisitos de hardware

- Tamano en disco: 235,7 GB (219,562 GiB segun la model card), incluyendo runtime y dependencias. La memoria en ejecucion depende del runtime y de la longitud de contexto.
- VRAM estimada para inferencia: no disponible de forma oficial; con pesos en 8 bits y ~220.000 millones de parametros totales, los pesos solos rondan los 220 GB en disco, por lo que la inferencia requiere memoria unificada o VRAM de ese orden, sin contar la cache KV para contextos largos.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon; no se indica soporte para GPU NVIDIA en esta variante. El modelo base FP8 de Tencent puede ejecutarse en GPUs de datacenter, pero no hay datos especificos en la informacion proporcionada.
- Consumo en GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamano de los pesos. Si puede ejecutarse en equipos Apple Silicon con memoria unificada suficiente, siempre que el runtime MLX 8bit lo admita.
- Opciones de despliegue: oMLX (con runtime `hy4_mlx/`, trust remote code y paged caching), y el runtime MLX de Apple. Para GGUF se menciona la necesidad del fichero mmproj para vision, aunque esta variante no es GGUF.
- Latencia y throughput: no disponible. La model card indica que Lightning MTP soporta una peticion cada vez y que las pruebas de cache usaron un modelo pequeno cuantizado; la inferencia completa en 8 bits no estaba verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Uncensored-MLX-8bit | ~220.000 M totales, ~12.000 M activos | 1.048.576 tokens | other | MLX 8bit en Hugging Face |
| tencent/Hy4-flash-FP8 (base) | ~220.000 M totales, ~12.000 M activos | 1.048.576 tokens | other | FP8 en Hugging Face |
| Hy4-Flash-Uncensored-Archive | no disponible | no disponible | other | Hugging Face (archivo) |

No se dispone de datos de rendimiento que permitan comparar calidad frente a los modelos base o frente a otros modelos MoE de tamano similar. La diferencia principal entre la variante de GCSA-AiLab y el modelo oficial de Tencent es la cuantizacion a 8 bits MLX y la abliteration, que reduce los rechazos a costa de eliminar filtros de seguridad.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente; los usuarios deben revisar rigurosamente las salidas generadas.
- No apto para todos los publicos: las salidas pueden ser inapropiadas para entornos publicos, usuarios menores o aplicaciones que requieran alta seguridad.
- Responsabilidad legal y etica: el usuario debe garantizar el cumplimiento de las leyes y estandares eticos locales; el contenido generado puede conllevar riesgos legales o eticos.
- Uso recomendado para investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales publicas.
- Los datos de rechazos se obtuvieron con un clasificador automatico sin revision humana y no miden la precision o completitud de las respuestas; las variantes cuantizadas pueden diferir.
- No se evaluaron contexto largo, entradas multimodales ni uso de herramientas en la evaluacion reportada.
- La longitud de contexto usable depende del runtime y de la memoria disponible; el contexto de 1M tokens es la especificacion upstream.
- La licencia "other" del repositorio debe revisarse antes de cualquier uso; las restricciones comerciales no estan detalladas en la informacion proporcionada.
- La inferencia completa en 8 bits no estaba verificada en la fecha de publicacion; las pruebas de cache se hicieron con un modelo pequeno cuantizado.
- Idiomas soportados limitados a ingles y chino.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit
- Modelo base oficial: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Archivo de la variante sin cuantizar: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Ficheros fuente de la version MLX: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/tree/2b1ebed4afbe202be19753fdd6e30d4e412ae7f5/8bit
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
