# mradermacher/Carangas-4B-GGUF

## Resumen

Carangas-4B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base Carangas-4B, publicada por el usuario mradermacher en Hugging Face. El modelo original pertenece a Carangueijo-Labs y, por el nombre, se trata de un modelo de aproximadamente 4.000 millones de parametros, aunque no se dispone de informacion detallada sobre su arquitectura, datos de entrenamiento o capacidades en la model card proporcionada.

La relevancia de esta publicacion radica en que facilita el despliegue del modelo en entornos con recursos limitados mediante cuantizacion GGUF, un formato optimizado para inferencia en CPU y GPU con llama.cpp y derivados. La ficha se elabora con la informacion disponible, que es muy escasa: la model card solo enumera los tipos de cuantizacion generados y enlaza al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 4.000 millones (inferido del nombre del modelo, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones generadas a partir del modelo base en formato Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Carangas-4B: no se indica si emplea un transformer denso, una arquitectura MoE, SSM o hibrida, ni el numero de capas, dimensiones de atencion o mecanismos de atencion utilizados. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO.

La unica informacion tecnica disponible en la model card corresponde al proceso de cuantizacion: se indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere que las cuantizaciones se generaron a partir de pesos en formato Hugging Face mediante una herramienta de conversion a GGUF (probablemente llama.cpp). Se ofrecen cuantizaciones desde 2 bits (Q2_K) hasta 16 bits (x-f16), incluyendo una variante IQ4_XS de cuantizacion de importancia.

## Capacidades

No se han documentado capacidades especificas en la informacion disponible. Por el formato GGUF y el tamano inferido, cabe esperar las capacidades tipicas de un modelo de lenguaje de 4.000 millones de parametros (generacion de texto), pero no hay confirmacion de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales como thinking mode o vision.

- Generacion de texto: no confirmado en la documentacion disponible
- Soporte de tool calling / function calling: no disponible
- Soporte de agentes y multi-step reasoning: no disponible
- Capacidades multilingues: no disponible
- Capacidades especiales (thinking mode, vision, audio): no disponible

## Casos de uso

Dado que no se dispone de documentacion sobre las capacidades del modelo, los casos de uso se plantean como escenarios genericos de despliegue de un modelo de ~4B en formato GGUF, sujetos a validacion previa:

- Inferencia local en equipos de consumo: el formato GGUF con cuantizaciones Q4_K_M o Q5_K_M permite ejecutar el modelo en GPUs de gama media (8-12 GB de VRAM) o en CPU mediante llama.cpp, adecuado para prototipos y pruebas offline.
- Integracion en aplicaciones de escritorio: las cuantizaciones Q3_K_S o Q2_K reducen el peso a unos pocos gigabytes, lo que facilita empaquetar el modelo en aplicaciones locales sin conexion.
- Experimentacion academica: investigadores que necesiten un modelo de ~4B para estudios comparativos pueden desplegar las variantes de cuantizacion para medir el impacto de la precision en la calidad de salida.
- Servidores de bajo coste: las variantes Q4_K_M y Q5_K_M ofrecen un equilibrio entre calidad y memoria, utiles para servicios de generacion de texto con presupuesto reducido.
- Pipelines de evaluacion: el modelo puede integrarse en frameworks como vLLM (si soporta GGUF) o Ollama para ejecutar baterias de evaluacion reproducibles.
- Generacion de texto generica en entornos sin GPU: la variante x-f16 o Q8_0 en CPU permite obtener salidas de mayor fidelidad cuando el hardware no dispone de aceleracion grafica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (para un modelo de ~4B, estimacion orientativa segun cuantizacion): x-f16 ~8-9 GB; Q8_0 ~4,5-5 GB; Q6_K ~3,5-4 GB; Q5_K_M ~3-3,5 GB; Q4_K_M ~2,5-3 GB; Q3_K_M ~2-2,5 GB; Q2_K ~1,5-2 GB. Estas cifras son estimaciones basadas en el tamano nominal y no estan confirmadas por el autor.
- GPU recomendadas: no disponible en la documentacion; por tamano, cabria en RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores con las cuantizaciones Q4/Q5, y en GPUs de datacenter (A100, H100) sin problemas.
- Cabe en GPU de consumo: previsiblemente si, en GPUs con 6-8 GB o mas usando cuantizaciones Q4_K_M o inferiores (no confirmado).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI solo si soportan el formato GGUF en la version desplegada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a aspectos estructurales con modelos de tamano similar en formato GGUF. Los datos de los modelos comparados son orientativos y no provienen de la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Carangas-4B-GGUF | ~4B (inferido) | no disponible | no disponible | Si |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community | Si |
| Qwen2.5 3B Instruct | 3,1B | 32K | Apache 2.0 | Si |
| Phi-3.5 Mini Instruct | 3,8B | 128K | MIT | Si |

La comparativa de rendimiento no esta disponible al no existir benchmarks publicados para Carangas-4B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no documentarse los datos de entrenamiento, no es posible evaluar sesgos.
- Riesgo de alucinacion: no evaluado; se recomienda validar las salidas antes de uso en produccion.
- Limitaciones de contexto o idioma: no disponible; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia: la licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar el uso comercial. Es imprescindible consultar la licencia del modelo base Carangas-4B antes de cualquier despliegue.
- Caveats para produccion: la model card no incluye informacion sobre arquitectura, entrenamiento ni evaluacion; el modelo no tiene descargas ni likes registrados en el momento de la consulta, lo que sugiere una publicacion reciente o poco validada por la comunidad. Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad de salida.
- El modelo base se encuentra en https://huggingface.co/Carangueijo-Labs/Carangas-4B; se recomienda revisar su documentacion para obtener los datos ausentes en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Carangas-4B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-4B
