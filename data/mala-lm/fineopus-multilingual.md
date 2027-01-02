# MaLA-LM/FineOPUS-Multilingual

## Resumen

FineOPUS-Multilingual es una coleccion de checkpoints exportados a Hugging Face de modelos de traduccion automatica multilingue entrenados desde cero por MaLA-LM, construidos sobre arquitecturas Qwen3 (modelos de lenguaje causales). El repositorio agrupa las exportaciones del ultimo checkpoint guardado de cada ejecucion de entrenamiento, organizadas por corpus de entrenamiento y tamano de parametros (por ejemplo `stage5/0.4B`). Los modelos se entrenaron sobre corpus derivados del proyecto FineOPUS, con nomenclatura que refleja la etapa de filtrado (`stageN`), MaLA-Bi (`mala`) o NLLB (`nllb`).

El modelo resuelve el problema de traduccion automatica multilingue mediante modelos causales de tipo decoder-only, una alternativa a las arquitecturas encoder-decoder clasicas tipo MarianMT que el propio proyecto ya publica bajo FineOPUS-MarianMT. Cada carpeta incluye tokenizer, pesos, configuracion y un `checkpoint_info.json` con el nombre original del modelo y la iteracion del checkpoint. El tamano del repositorio (5,6 GB) sugiere que contiene multiples variantes de distintos tamanos, aunque no se detalla el desglose.

Su relevancia radica en que publica modelos Qwen3 entrenados desde cero especificamente para traduccion con datos filtrados por etapas (FineOPUS), lo que permite evaluar el impacto del filtrado de corpus en tareas de traduccion y compararlo con enfoques encoder-decoder. La ficha presenta datos limitados: la model card no detalla parametros exactos, contexto, licencia ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal language model (decoder-only, transformer) |
| Parametros totales | no disponible (se mencionan variantes por tamano, p. ej. carpeta `0.4B`, sin desglose completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiquetado como multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Los modelos son Qwen3 causales (decoder-only) entrenados desde cero con Megatron, segun indica la model card al referirse a "Megatron checkpoints". El repositorio exporta unicamente el checkpoint final seleccionado de cada ejecucion de entrenamiento. La organizacion por carpetas separa los modelos segun el corpus de entrenamiento y el tamano de parametros; los modelos bilingues anaden un directorio adicional con el par de idiomas. La nomenclatura de corpus sigue la de FineOPUS-MarianMT: `stageN` corresponde a la etapa N de filtrado de FineOPUS, `mala` a MaLA-Bi y `nllb` a NLLB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada de los datasets, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas especificas mas alla del uso de la arquitectura Qwen3 y del pipeline de filtrado de datos FineOPUS. Cada carpeta de modelo incluye su tokenizer de entrenamiento, pesos, configuracion y `checkpoint_info.json` con el nombre original del modelo e iteracion del checkpoint.

## Capacidades

- Generacion de texto causal en modo decoder-only.
- Traduccion automatica multilingue (etiqueta `machine-translation`).
- Soporte de pares de idiomas bilingues mediante carpetas especificas por par de idiomas.
- Compatible con la libreria transformers de Hugging Face (carga mediante `AutoModelForCausalLM` y `AutoTokenizer` con parametro `subfolder`).
- Compatible con endpoints (`endpoints_compatible` como tag).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Traduccion automatica multilingue en produccion: el modelo se carga desde el subdirectorio correspondiente al corpus y tamano deseados para traducir texto entre los pares de idiomas soportados por la variante seleccionada.
- Evaluacion comparativa de filtrado de datos: las variantes `stageN`, `mala` y `nllb` permiten medir el efecto de distintas etapas de filtrado de corpus en la calidad de traduccion frente a la misma arquitectura.
- Investigacion en modelos decoder-only para traduccion: al ser Qwen3 causales entrenados desde cero, sirven para estudiar el rendimiento de arquitecturas solo-decoder frente a encoder-decoder (como FineOPUS-MarianMT) en tareas de traduccion.
- Integracion en pipelines de transformers: la carga por `subfolder` facilita incorporar variantes concretas en flujos existentes basados en Hugging Face sin cambiar la libreria.
- Experimentacion con modelos bilingues: las carpetas por par de idiomas permiten evaluar modelos especializados en pares linguisticos concretos.
- Reproducibilidad de experimentos: el `checkpoint_info.json` con nombre original e iteracion del checkpoint facilita trazar que version del entrenamiento genero cada exportacion y reproducir resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; para una variante de aproximadamente 0,4B parametros en precision de 16 bits se necesitarian del orden de 1 GB solo de pesos, mas el overhead de contexto y KV cache, aunque no se especifica la precision ni la configuracion recomendada.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible (previsiblemente si para las variantes de menor tamano como `0.4B`, pero sin datos confirmados en la informacion proporcionada).
- Opciones de despliegue: transformers (metodo documentado en la model card); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FineOPUS-Multilingual | Qwen3 causal (decoder-only) | variantes (p. ej. 0.4B) | no disponible | no disponible | Hugging Face (MaLA-LM) |
| FineOPUS-MarianMT | MarianMT (encoder-decoder) | no disponible | no disponible | no disponible | Hugging Face (MaLA-LM) |
| Otros modelos multilingues de traduccion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal disponible es con FineOPUS-MarianMT, del mismo autor, que emplea arquitectura encoder-decoder frente a los Qwen3 causales de este repositorio. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- La model card no especifica la licencia, por lo que el uso comercial no puede asumirse sin consultar al autor.
- No se detallan los idiomas concretos soportados por cada variante ni el contexto maximo; el etiquetado generico como "multilingue" no garantiza cobertura de un idioma concreto.
- Los repositorios agrupan multiples modelos de distintos tamanos y corpus; es necesario seleccionar correctamente el `subfolder` para cargar la variante deseada.
- Al tratarse de modelos causales de generacion de texto entrenados para traduccion, pueden presentar comportamiento menos controlado que modelos encoder-decoder especializados si no se formatea correctamente la entrada.
- Riesgo de alucinacion y sesgos: no documentado; sin benchmarks publicados no es posible evaluar calidad de traduccion ni sesgos.
- Descargas y likes registrados en el momento de la consulta: 0 descargas y 0 likes, lo que indica un modelo nuevo (creado el 31 de diciembre de 2026) sin validacion comunitaria.
- No se documenta soporte de cuantizacion ni de motores de inferencia optimizados como vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/MaLA-LM/FineOPUS-Multilingual
- FineOPUS-MarianMT: https://huggingface.co/MaLA-LM/FineOPUS-MarianMT
- Proyecto FineOPUS (codigo de entrenamiento y evaluacion de traduccion): https://github.com/MaLA-LM/FineOPUS
