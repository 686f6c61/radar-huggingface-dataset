# mradermacher/Qwen4-35B-A3B-Faithful-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Faithful-GGUF` es una coleccion de cuantizaciones GGUF del modelo `abacusai/Smaug-Qwen4-35B-A3B-Faithful`, un derivado afinado de la familia Qwen4 con arquitectura MoE (Mezcla de Expertos) orientado a tareas de resumen y fidelidad textual (reduccion de alucinaciones). Lo publica mradermacher, autor habitual de cuantizaciones en el ecosistema GGUF, y el modelo base lo desarrolla Abacus.AI sobre Qwen4.

El interes practico esta en que traduce un modelo MoE de gran tamano a formatos ejecutables en llama.cpp y hardware consumer. El nombre indica 35B de parametros totales con 3B activos por token, aunque los metadatos del Hub registran 56.376.690.560 parametros totales (la discrepancia no se aclara en la model card). Los ficheros abarcan desde 25,7 GB (Q2_K) hasta 60,4 GB (Q8_0), e incluyen suplementos multimodales mmproj.

Su relevancia actual radica en el nicho de resumen fiable: el modelo base incorpora tecnicas de fidelidad (etiquetado `faithfulness`, `hallucination`) que buscan reducir afirmaciones no sustentadas por el texto fuente, algo critico en resumen automatico de documentos legales, medicos o periodisticos. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre base Qwen4 |
| Parametros totales | 35B segun nombre del modelo; 56.376.690.560 segun metadatos del Hub (discrepancia sin aclarar) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado via llama.cpp); base original en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) heredada de Qwen4, con activacion dispersa de aproximadamente 3B parametros por token frente a ~35B totales. Esto permite throughput propio de un modelo mucho menor manteniendo la capacidad de representacion de uno grande, una ventaja clave para inferencia en produccion y en equipos consumer.

El afinado posterior (Smaug-Qwen4-35B-A3B-Faithful, de Abacus.AI) esta orientado a fidelidad y reduccion de alucinaciones en tareas de resumen, segun los tags de la model card (`summarization`, `faithfulness`, `hallucination`, `dial`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones de mradermacher son estaticas (quantize_version 2, salida con tensor quantised) y existe una version alternativa con cuantizaciones ponderadas por imatrix (`Qwen4-35B-A3B-Faithful-i1-GGUF`).

## Capacidades

- Generacion de texto y resumen extractivo y abstractivo con enfasis en fidelidad al documento fuente.
- Mitigacion de alucinaciones en resumen (principal punto de diferenciacion del afinado).
- Conversacion multi-turno (tag `conversational`).
- Capacidades multimodales: el repositorio incluye ficheros `mmproj` (proyecciones de vision), lo que indica soporte de entrada de imagen en el modelo base.
- Soporte multilingue limitado al ingles segun la model card; no se declaran otros idiomas.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Resumen de documentacion legal: el modelo puede condensar contratos y sentencias manteniendo trazabilidad hacia el texto original gracias al afinado en fidelidad, reduciendo el riesgo de atribuciones erroneas en un dominio de alto coste.
- Resumen de historiales clinicos para equipos medicos: la orientacion anti-alucinacion lo hace adecuado como primera capa de abstraccion, siempre con revision humana, sobre informes extensos en ingles.
- Extraccion de resumenes en pipelines de noticias (newsroom): ejecutable con llama.cpp en hardware modesto gracias a la activacion dispersa de 3B parametros, permitiendo procesar volumen alto de articulos en local sin enviar datos a la nube.
- Analisis de informes financieros: con cuantizacion Q4_K_M (36,7 GB) corre en GPU de 48 GB o en configuraciones multi-GPU consumer, generando resumenes ejecutivos de documentos largos.
- Resumen multimodal de documentos con graficos: las proyecciones mmproj permiten procesar imagenes embebidas (tablas, figuras) junto con el texto del documento.
- Cumplimiento normativo y auditoria interna: el modelo puede resumir registros y politicas internas en local, respetando la soberania del dato y con licencia Apache 2.0 para uso comercial sin restricciones contractuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de fichero GGUF, mas overhead de KV cache segun contexto):
  - Q2_K: ~25,7 GB
  - Q3_K_M: ~29,6 GB
  - IQ4_XS: ~31,8 GB
  - Q4_K_S: ~35,3 GB (recomendado por el autor para velocidad)
  - Q4_K_M: ~36,7 GB (recomendado por el autor para velocidad)
  - Q5_K_M: ~41,6 GB
  - Q6_K: ~51,8 GB (marca como calidad muy buena)
  - Q8_0: ~60,4 GB (calidad maxima)
- GPU recomendadas: A100 80GB o H100 para Q6_Q8 con contexto largo; A6000/L40S 48GB o RTX 4090 24GB con cuantizaciones Q3/Q4 (la activacion dispersa de 3B parametros reduce la carga computacional, pero los pesos del MoE deben residir en memoria: en 24GB solo entran Q2_K y como mucho Q3_K_S con margen reducido).
- Cabe en consumer GPU: si, con Q2_K/Q3_K_S en RTX 4090 24GB; para Q4 en adelante se recomienda 48GB o repartir en dos GPU (por ejemplo, 2x RTX 3090/4090).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI; los ficheros mmproj son para servidores compatibles con llama.cpp multimodal (llama-server).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Faithful (este, GGUF) | ~35B totales / 3B activos | no disponible | Resumen y fidelidad | Apache 2.0 | Hugging Face (solo GGUF) |
| abacusai/Smaug-Qwen4-35B-A3B-Faithful | ~35B totales / 3B activos | no disponible | Base original (transformers) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Faithful-i1-GGUF | ~35B totales / 3B activos | no disponible | Cuantizaciones imatrix | Apache 2.0 | Hugging Face (mradermacher) |
| Modelos comparables de otros laboratorios (por ejemplo, en la franja 30-40B MoE) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con terceros no es posible con los datos disponibles; el uso alternativo mas directo es la version `i1` con cuantizaciones imatrix, que suele ofrecer mejor relacion calidad/tamano para el mismo formato.

## Limitaciones y advertencias

- El modelo declara solo ingles: el rendimiento en castellano y otros idiomas no esta soportado oficialmente y debe medirse antes de usarlo en produccion.
- Discrepancia entre el nombre (35B) y los metadatos del Hub (56.376.690.560 parametros): conviene verificar en el modelo base antes de planificar dimensionamiento de hardware.
- Los cuantizados Q2_K y Q3_K pueden introducir degradacion notable de calidad; el propio autor marca Q3_K_M como "lower quality".
- Riesgo de alucinacion no eliminado: el afinado en fidelidad reduce, pero no garantiza, la fidelidad de los resumenes; en dominios criticos se requiere verificacion humana o grounded checking.
- Licencia Apache 2.0 sin restricciones comerciales; no obstante, se debe revisar la licencia del modelo base original de Qwen4 para confirmaciones adicionales.
- Al ser cuantizaciones estaticas, la calidad puede ser inferior a las versiones imatrix (`i1`) a igual tamano; considerar esas alternativas si prima la precision.
- No hay informacion sobre longitud de contexto: planificar con contexto conservador hasta verificar en ejecucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Faithful-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful
- Vista general y lista de descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Faithful-GGUF
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF
- Preguntas frecuentes sobre cuantizaciones de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de ficheros GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
