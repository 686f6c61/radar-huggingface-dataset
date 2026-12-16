# mradermacher/Luminescent-Moonlight-26B-A4B-i1-GGUF

## Resumen

Luminescent-Moonlight-26B-A4B-i1-GGUF es una cuantizacion en formato GGUF del modelo Luminescent-Moonlight-26B-A4B, publicada por el usuario mradermacher en Hugging Face. El nombre del modelo indica una arquitectura de tipo Mixture of Experts (MoE) con aproximadamente 26.000 millones de parametros totales y 4.000 millones de parametros activos por token, aunque estos datos no estan confirmados en los metadatos disponibles. El repositorio se creo el 16 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

El valor principal de esta publicacion es que ofrece el modelo original en multiples niveles de cuantizacion GGUF (desde IQ1_S hasta Q6_K), lo que facilita su despliegue en hardware con recursos limitados mediante llama.cpp, Ollama u otros motores compatibles con GGUF. La model card indica que se trata de cuantizaciones con imatrix ("weighted/imatrix quants") generadas a partir del modelo base Sorihon/Luminescent-Moonlight-26B-A4B.

No se dispone de informacion sobre la licencia, los idiomas soportados, la longitud de contexto ni los datos de entrenamiento en la informacion proporcionada, por lo que estos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 28.444.095 (metadatos del Hub; el nombre indica ~26B, discrepancia no aclarada) |
| Parametros activos | no disponible (el nombre sugiere ~4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la informacion proporcionada. El nombre "Luminescent-Moonlight-26B-A4B" sugiere una arquitectura Mixture of Experts con aproximadamente 26.000 millones de parametros totales y 4.000 millones activos, pero este dato no esta confirmado por la model card ni por los metadatos del Hub. Los metadatos del Hub indican 28.444.095 parametros de pesos completos, cifra que no coincide con el "26B" del nombre y cuya causa no se explica.

La model card solo documenta el proceso de cuantizacion: se trata de cuantizaciones ponderadas con matriz de importancia (imatrix) generadas a partir del modelo base Sorihon/Luminescent-Moonlight-26B-A4B, con `quantize_version: 2` y `output_tensor_quantised: 1`. No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas.

## Capacidades

No se dispone de informacion detallada sobre las capacidades del modelo en la informacion proporcionada. A partir del nombre y del formato se puede inferir lo siguiente, siempre con caracter orientativo:

- Generacion de texto en formato GGUF, ejecutable con llama.cpp y motores compatibles.
- Posible soporte de razonamiento y generacion de codigo, no confirmado.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

Dado que no se dispone de informacion sobre las capacidades reales del modelo, los siguientes casos de uso son orientativos y se basan en el formato GGUF y en el posible caracter MoE del modelo:

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs consumer con 16-24 GB de VRAM mediante llama.cpp u Ollama, sin necesidad de infraestructura en la nube.
- Prototipado rapido de aplicaciones de texto: la disponibilidad de cuantizaciones desde IQ1_S hasta Q6_K permite ajustar el equilibrio entre calidad y consumo de memoria segun el hardware disponible.
- Integracion en pipelines de inferencia con llama.cpp: el formato GGUF es compatible con servidores ligeros y permite servir el modelo en entornos con restricciones de recursos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes de cuantizacion, lo que facilita medir el impacto de la cuantizacion en la calidad de salida para un mismo modelo base.
- Uso en entornos aislados o sin conexion: al ser un unico archivo GGUF, el modelo puede distribuirse y ejecutarse en maquinas sin acceso a internet.
- Experimentacion academica con modelos MoE: si se confirma la arquitectura MoE con ~4B parametros activos, el modelo seria adecuado para estudiar el comportamiento de modelos dispersos en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el nombre (26B totales, 4B activos) y en el formato GGUF, las cuantizaciones Q4_K_M ocuparian aproximadamente 15-16 GB y las Q2_K alrededor de 9-10 GB, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar ejecucion en GPUs con 24 GB o mas (RTX 3090, RTX 4090, A5000) para cuantizaciones Q4 o superiores, y en GPUs de 16 GB para cuantizaciones mas agresivas (Q2, IQ2, IQ3).
- Cabe en GPU consumer: probablemente si en RTX 3090/4090 con cuantizaciones Q4 o inferiores, segun el calculo orientativo anterior; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos similares. El modelo base es Sorihon/Luminescent-Moonlight-26B-A4B, que seria el punto de referencia natural, pero no se han proporcionado datos de rendimiento, contexto ni licencia de ninguno de los dos. Como alternativas de la misma categoria (modelos MoE de ~26B totales con ~4B activos en formato GGUF) podrian considerarse familias como Qwen3-30B-A3B o Mixtral-8x7B, pero no se dispone de datos comparativos en la informacion proporcionada, por lo que la comparativa se marca como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: la licencia no esta indicada en el repositorio, por lo que no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base Sorihon/Luminescent-Moonlight-26B-A4B antes de cualquier uso en produccion.
- Las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS) pueden degradar notablemente la calidad de salida; se recomienda validar el comportamiento en la tarea concreta antes de usarlas.
- El repositorio no registra descargas ni likes, y la model card es minima: no hay garantia de mantenimiento ni de soporte del autor.
- La discrepancia entre el nombre (26B) y los metadatos del Hub (28.444.095 parametros) no esta explicada y conviene verificarla antes de dimensionar el hardware.
- No se dispone de informacion sobre el pipeline de la tarea ni sobre los idiomas soportados, lo que limita la evaluacion de su idoneidad para aplicaciones multilingues.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Luminescent-Moonlight-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Luminescent-Moonlight-26B-A4B
- Perfil del autor: https://huggingface.co/mradermacher
