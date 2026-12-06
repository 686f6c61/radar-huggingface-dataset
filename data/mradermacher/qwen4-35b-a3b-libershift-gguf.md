# mradermacher/Qwen4-35B-A3B-LiberShift-GGUF

## Resumen

Qwen4-35B-A3B-LiberShift-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Qwen4-35B-A3B-LiberShift, publicada por el usuario mradermacher en Hugging Face. El repositorio no contiene pesos originales, sino conversiones del checkpoint base alojado en la cuenta de akumaburn, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF.

El nombre del modelo sugiere una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, aunque el dato real de parametros reportado en la ficha de safetensors asciende a 56.376.690.560 (unos 56.400 millones), lo que no coincide con la nomenclatura del nombre. Esta discrepancia no se aclara en la informacion disponible y debe tratarse con cautela.

La relevancia de este repositorio es practica: ofrece hasta doce variantes de cuantizacion (desde Q2_K hasta F16, incluyendo IQ4_XS) que cubren un rango amplio de requisitos de memoria, lo que facilita el despliegue local. No obstante, la model card es practicamente inexistente: no hay descripcion del modelo base, ni datos de entrenamiento, ni benchmarks, ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con 35B totales y 3B activos) |
| Parametros totales | 56.376.690.560 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre "Qwen4-35B-A3B" apunta a un transformer con capas de mezcla de expertos (MoE), con 35.000 millones de parametros totales y 3.000 millones activos por token, pero esta inferencia no esta confirmada por la model card. El dato de parametros totales en safetensors (56.376 millones) contradice esa nomenclatura y podria deberse a que el checkpoint incluye pesos adicionales, a un error de etiquetado o a una variante distinta del modelo base.

Tampoco hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o attention lineal. El sufijo "LiberShift" en el nombre del modelo base sugiere un ajuste fino o una variante de la comunidad sobre un modelo Qwen4, pero su naturaleza exacta no se documenta.

El proceso de cuantizacion si esta parcialmente documentado en los metadatos del README: se trata de cuantizaciones estaticas generadas con quantize_version 2, con cuantizacion de tensores de salida activada y conversion desde pesos en formato Hugging Face. No se indica la herramienta exacta empleada ni si se conserva el tensor mmproj (skip_mmproj vacio), lo que sugiere que no hay componente multimodal.

## Capacidades

- Generacion de texto conversacional: la unica etiqueta funcional declarada es "conversational", lo que indica un modelo ajustado para dialogo.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse a traves de infraestructura de inferencia estandar.
- Razonamiento, codigo y matematicas: no disponible, no hay documentacion que lo confirme.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la ausencia de mmproj en la cuantizacion apunta a que no hay vision.

## Casos de uso

- Despliegue local en estaciones de trabajo: las variantes Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM o en configuraciones CPU+GPU, gracias al formato GGUF y a llama.cpp.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" y la disponibilidad de cuantizaciones ligeras (Q2_K, Q3_K_S) facilitan pruebas rapidas de dialogo en hardware modesto.
- Evaluacion comparativa de cuantizaciones: al ofrecer doce variantes del mismo checkpoint, el repositorio sirve para medir la degradacion de calidad entre Q2_K y F16 en tareas concretas antes de fijar una configuracion de produccion.
- Inferencia en servidores sin GPU dedicada: las variantes Q4_K_S y Q3_K_M caben en memoria RAM de servidores convencionales y pueden servirse con llama.cpp en modo CPU.
- Integracion en pipelines de CI para pruebas de regresion: un modelo GGUF de este tamano puede levantarse en contenedores con recursos acotados para validar prompts y respuestas en cada cambio de codigo.
- Experimentacion academica con modelos MoE: si se confirma la arquitectura MoE con 3B activos, el modelo resulta util para estudiar el equilibrio entre coste de inferencia y calidad en entornos con presupuesto limitado.
- Fine-tuning posterior sobre GGUF: aunque el formato no es el ideal, las variantes F16 y Q8_0 permiten reconvertir a otros formatos para ajuste adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del repo de 36,7 GB y el numero de parametros):
  - F16: en torno a 110-115 GB (no cabe en una sola GPU de consumo).
  - Q8_0: en torno a 60 GB.
  - Q6_K: en torno a 46 GB.
  - Q5_K_M: en torno a 40 GB.
  - Q4_K_M: en torno a 34-36 GB.
  - Q3_K_M: en torno a 26-28 GB.
  - Q2_K: en torno a 20-22 GB.
  - IQ4_XS: en torno a 30-32 GB.
- GPU recomendadas:
  - F16 y Q8_0: A100 80 GB, H100 80 GB o multi-GPU.
  - Q4_K_M y Q5_K_M: A100 40 GB, RTX 6000 Ada (48 GB) o dos RTX 4090.
  - Q3_K_M y Q2_K: RTX 4090 (24 GB) con ajuste justo, o RTX 3090.
- Cabe en GPU de consumo: las variantes Q2_K y Q3_K_S son las unicas con opciones realistas en 24 GB, y con margen escaso para el contexto. En 16 GB no cabe ninguna variante completa.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni identificacion fiable del modelo base, por lo que no es posible establecer una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- La model card no documenta el modelo base, el proceso de ajuste "LiberShift" ni la procedencia de los pesos, lo que impide verificar su comportamiento y sus sesgos.
- Existe una discrepancia entre el nombre (35B) y los parametros reportados en safetensors (56.376 millones); conviene validar el modelo antes de usarlo en produccion.
- No se declara licencia, por lo que el uso comercial queda en un limbo legal hasta confirmar los terminos del modelo base original.
- No hay informacion sobre idiomas soportados; el rendimiento en castellano es desconocido.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de benchmarks y evaluaciones publicadas.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; no se recomiendan para tareas de razonamiento o codigo.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Al ser una cuantizacion de terceros, pueden existir diferencias respecto al checkpoint original no documentadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-LiberShift-GGUF
- Modelo base referenciado: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
