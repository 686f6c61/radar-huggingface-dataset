# mradermacher/GigaChat3.1-10B-A1.8B-GGUF

## Resumen

GigaChat3.1-10B-A1.8B-GGUF es la distribucion en formato GGUF del modelo GigaChat3.1-10B-A1.8B, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo de GigaChat (Sber) y publicado en Hugging Face bajo el identificador airparadox/GigaChat3.1-10B-A1.8B. Esta version concreta ha sido cuantizada y empaquetada por mradermacher, un conocido publicador de cuantizaciones GGUF, para facilitar su ejecucion en entornos de inferencia locales como llama.cpp u Ollama.

El modelo cuenta con 10.672.535.616 parametros totales, de los cuales solo 1.800 millones estan activos por token gracias a su arquitectura MoE, lo que permite un equilibrio interesante entre capacidad y coste computacional. Esta disenado para tareas de instruccion, uso de herramientas (tool calling), contexto largo y soporte multilingue (ruso e ingles), y se distribuye con licencia MIT, lo que facilita su adopcion tanto en investigacion como en productos comerciales.

La relevancia de esta ficha radica en que la cuantizacion GGUF permite desplegar un modelo MoE de 10B en hardware de consumo, algo impensable con los pesos originales en fp8. El repositorio incluye hasta doce variantes de cuantizacion, desde Q2_K hasta f16, cubriendo un rango de 4,1 GB a 21,5 GB de tamano en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer |
| Parametros totales | 10.672.535.616 |
| Parametros activos | 1.800 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) sobre un transformer, con 10.672 millones de parametros totales y aproximadamente 1.800 millones activos por token. Esta configuracion permite que el coste de inferencia se acerque al de un modelo denso de ~2B mientras se preserva la capacidad representacional de un modelo de ~10B. El modelo esta etiquetado como instruct, lo que indica un ajuste fino supervisado orientado a seguir instrucciones, y como tool-use, lo que sugiere entrenamiento especifico para invocar funciones o herramientas externas.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. El modelo base se distribuye en formato fp8, lo que reduce el peso original y facilita su cuantizacion posterior a GGUF. La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf), e incluye variantes con y sin imatrix (estas ultimas en el repositorio -i1-GGUF).

## Capacidades

- Generacion de texto conversacional e instruccional en ruso e ingles.
- Razonamiento de multiples pasos y seguimiento de instrucciones complejas.
- Uso de herramientas y function calling (tool-use), adecuado para agentes.
- Soporte de contexto largo (long-context), aunque la longitud exacta no se detalla.
- Capacidades multilingues limitadas a ruso e ingles segun la model card.
- Modo instruct para dialogos multi-turno.
- No se mencionan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en ruso e ingles: el modelo puede gestionar conversaciones multi-turno con contexto largo, manteniendo coherencia en dialogos extensos gracias a su ventana de contexto etiquetada como long-context.
- Asistentes de codigo y automatizacion de tareas: su soporte de tool calling permite integrarlo en pipelines que invocan APIs, ejecutan comandos o consultan bases de datos, con un coste de inferencia bajo al activar solo 1,8B parametros.
- Agentes autonomos de multiples pasos: la combinacion de razonamiento, instrucciones y tool-use lo hace adecuado para flujos de trabajo que requieren planificacion y ejecucion de acciones encadenadas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (6,6 GB) y Q4_K_S (6,2 GB) permiten ejecutar el modelo en GPUs consumer con 8 GB de VRAM, ideal para prototipos y desarrollo local.
- Procesamiento de documentos largos en ruso: resumen, extraccion de informacion y respuesta a preguntas sobre textos extensos, aprovechando la ventana de contexto larga.
- Traduccion y localizacion ru-en: el modelo bilingue puede emplearse para traduccion asistida y adaptacion de contenido entre ambos idiomas.
- Investigacion en eficiencia de modelos MoE: su reducido numero de parametros activos lo convierte en un banco de pruebas accesible para estudiar tecnicas de cuantizacion y despliegue eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,1 GB; Q4_K_M ~6,6 GB; Q5_K_M ~7,7 GB; Q6_K ~8,9 GB; Q8_0 ~11,5 GB; f16 ~21,5 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q6; RTX 4090 24 GB para Q8_0 o f16; A100/H100 para despliegues de alta concurrencia.
- Cabe en GPU consumer: si, con cuantizaciones Q2_K a Q6_K en GPUs de 8-12 GB; Q8_0 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors/fp8.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con 1,8B activos, se espera un throughput superior al de un denso de 10B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GigaChat3.1-10B-A1.8B (este) | 10,67B | ~1,8B | no disponible | MIT | GGUF, safetensors |
| Modelos MoE similares de ~10B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables de parametros, contexto y rendimiento. Se recomienda consultar el repositorio del modelo base para obtener una comparativa actualizada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente en ruso e ingles, puede presentar sesgos culturales y linguisticos de esos corpus.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad para esta version.
- Limitaciones de contexto e idioma: solo se declaran ruso e ingles; el rendimiento en castellano no esta garantizado. La longitud exacta de contexto no se especifica.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero se recomienda verificar los terminos del modelo base y de los datos de entrenamiento originales.
- Caveats para produccion: las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar el rendimiento; se recomienda Q4_K_M o superior para uso real. La cuantizacion estatica puede diferir de las variantes imatrix en calidad.
- El repositorio tiene pocas descargas y likes, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/GigaChat3.1-10B-A1.8B-GGUF
- Modelo base: https://huggingface.co/airparadox/GigaChat3.1-10B-A1.8B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/GigaChat3.1-10B-A1.8B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#GigaChat3.1-10B-A1.8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
