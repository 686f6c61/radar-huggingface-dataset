# mradermacher/CRISP-Qwen3-4B-GGUF

## Resumen

CRISP-Qwen3-4B es un modelo de lenguaje de 4.022.468.096 parametros derivado de Qwen3-4B, especializado en matematicas mediante destilacion de conocimiento (knowledge distillation). El modelo original ha sido desarrollado por el usuario `yunjae-won`, y esta ficha corresponde a la version cuantizada en GGUF publicada por `mradermacher`, una de las fuentes mas habituales de cuantizaciones listas para usar en `llama.cpp`, Ollama y otros runners basados en GGUF.

La relevancia de esta publicacion radica en que permite ejecutar un modelo afinado especificamente para razonamiento matematico en hardware de consumo, con cuantizaciones que van desde 1,8 GB (Q2_K) hasta 8,2 GB (f16). El modelo base fue entrenado sobre el dataset `yunjae-won/openthoughts_math_30k_opsd_split` y esta asociado al preprint con identificador arXiv 2612.15491.

La model card de la cuantizacion no detalla la arquitectura interna, la ventana de contexto ni la licencia; esos datos no estan disponibles en la informacion proporcionada y se indican como tales en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3-4B; transformer segun la familia base) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repo | 36,4 GB |
| Cuantizado por | mradermacher |
| Modelo base | yunjae-won/CRISP-Qwen3-4B |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo mas alla de su origen: es una derivacion de Qwen3-4B con 4.022.468.096 parametros. La model card etiqueta el modelo con `math` y `knowledge-distillation`, lo que indica que el ajuste se ha realizado mediante destilacion de conocimiento orientada a matematicas, usando el dataset `yunjae-won/openthoughts_math_30k_opsd_split`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La publicacion de `mradermacher` es una conversion estatica a GGUF (`convert_type: hf`, `quantize_version: 2`, `output_tensor_quantised: 1`). El autor indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, y que podrian solicitarse mediante una discusion comunitaria.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Razonamiento matematico y resolucion de problemas numericos, objetivo principal del ajuste por destilacion.
- Capacidad de seguimiento de cadenas de razonamiento propias de la familia Qwen3 (incluido el modo de razonamiento con etiquetas think, segun la nomenclatura habitual de esa familia).
- Soporte multilingue limitado al ingles segun la model card; no se confirman otros idiomas.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos en local: el modelo puede ejecutarse en un portatil con GPU de consumo usando las cuantizaciones Q4_K_M o Q5_K_M, lo que permite resolver ejercicios de algebra, calculo y probabilidad sin depender de la nube.
- Tutoria educativa offline: integrado en un asistente de estudio que explique paso a paso la resolucion de problemas, aprovechando las etiquetas think de la familia Qwen3 para mostrar el razonamiento intermedio.
- Generacion de datasets sinteticos de matematicas: utilizado como modelo generador en pipelines de destilacion o aumento de datos, por su especializacion en el dominio y su bajo coste de inferencia.
- Evaluacion de pipelines de cuantizacion: al ofrecer 12 variantes GGUF del mismo modelo, sirve para medir el impacto de la cuantizacion en tareas matematicas comparando Q2_K con Q8_0 o f16.
- Prototipado de agentes de calculo simbolico: el modelo puede actuar como capa de razonamiento previa a la llamada a herramientas de algebra computacional (SymPy, Wolfram Alpha) en entornos con poca memoria.
- Despliegue en dispositivos con recursos limitados: las variantes Q2_K (1,8 GB) y Q3_K_S (2,0 GB) permiten ejecutar el modelo en Raspberry Pi o portatiles sin GPU dedicada mediante `llama.cpp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye tablas de MMLU, GSM8K, MATH ni HumanEval, y no se ha proporcionado informacion sobre el preprint arXiv 2612.15491.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas un margen para el contexto y las capas KV. Para Q2_K (1,8 GB) se requiere alrededor de 2,5-3 GB; para Q4_K_M (2,6 GB) unos 3,5-4 GB; para Q8_0 (4,4 GB) unos 5-6 GB; para f16 (8,2 GB) unos 9-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores para las cuantizaciones altas (Q6_K, Q8_0, f16). Para cuantizaciones bajas (Q2_K a Q4_K_M) basta una GPU de 6-8 GB.
- Cabe en GPU de consumo: si. Una RTX 3060 de 12 GB ejecuta sin problemas todas las cuantizaciones; una GTX 1660 de 6 GB es suficiente para Q4_K_M.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI basados en GGUF (el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia).
- Latencia y throughput: no disponible. Al tratarse de un modelo de 4.000 millones de parametros, se espera un rendimiento alto en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CRISP-Qwen3-4B-GGUF (este) | ~4,0 B | no disponible | no disponible | GGUF en Hugging Face |
| Qwen3-4B base | ~4,0 B | no disponible | Apache 2.0 (segun la familia Qwen3) | Hugging Face |
| CRISP-Qwen3-4B original | ~4,0 B | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico frente a modelos alternativos de tamano similar (por ejemplo, variantes destiladas de Llama-3.2-3B o Gemma-2-2B). Las licencias y contextos de los modelos comparados tam
  
poco estan documentados en la ficha de origen.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se han documentado sesgos especificos del ajuste matematico.
- Riesgo de alucinacion: `llama.cpp` y los formatos GGUF cuantizados introducen perdidas de precision; en cuantizaciones bajas (Q2_K, Q3_K_S) el riesgo de errores de calculo aumenta de forma notable.
- Limitacion de contexto e idioma: la model card solo declara ingles; el uso en castellano no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede confirmar la viabilidad comercial sin consultar al autor del modelo base `yunjae-won/CRISP-Qwen3-4B`.
- Caveats para produccion: al ser una cuantizacion estatica sin imatrix, la calidad puede ser inferior a la de cuantizaciones ponderadas equivalentes. Se recomienda validar Q4_K_M o superior en tareas matematicas criticas.
- El modelo es un ajuste destilado especificamente para matematicas; su rendimiento fuera del dominio puede degradarse respecto al Qwen3-4B original.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/CRISP-Qwen3-4B-GGUF
- Modelo original: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Preprint asociado: https://arxiv.org/abs/2612.15491
- Pagina de descargas del autor: https://hf.tst.eu/model#CRISP-Qwen3-4B-GGUF
- Guia sobre GGUFs: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
