# mradermacher/Qwen4-35B-A3B-Uncensored-v2-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v2. No se trata de un modelo entrenado por mradermacher, sino de una distribucion de pesos cuantizados en formato GGUF pensada para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.). El nombre sugiere una arquitectura Qwen de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos, y la etiqueta "Uncensored" indica que el modelo base ha sido modificado para eliminar o reducir los mecanismos de rechazo.

El repositorio contiene unicamente los ficheros cuantizados (26 GB en total), con variantes que van desde IQ1_S hasta Q6_K, generadas mediante cuantizacion con matriz de importancia (imatrix o weighted quants). La metadata real de safetensors del repositorio informa de 56.376.690.560 parametros totales, un dato que no coincide con el "35B" del nombre y que conviene tratar con cautela.

La relevancia de esta ficha es limitada: el modelo se publico el 5 de diciembre de 2026, no tiene descargas registradas y la model card no aporta informacion sobre arquitectura, licencia, idiomas ni datos de entrenamiento. Todo lo que sigue se basa en los metadatos disponibles y en las convenciones de nomenclatura; los campos no confirmados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer MoE, sin confirmar) |
| Parametros totales | 56.376.690.560 (metadata de safetensors); el nombre indica 35B |
| Parametros activos | 3B segun el sufijo A3B del nombre (no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, IQ4_XS, IQ4_NL (small), Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo original en safetensors no se incluye en este repo |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base. El sufijo "A3B" en el nombre es la convencion habitual de Qwen para modelos Mixture of Experts con 3.000 millones de parametros activos, y "35B" indicaria los parametros totales, pero la metadata de safetensors del repo declara 56.376.690.560 parametros, lo que contradice esa lectura. Sin acceso al modelo original de InterpreticAI no es posible resolver la discrepancia.

Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste fino adicional. La unica informacion tecnica concreta es el proceso de cuantizacion: el autor indica que se trata de cuantizaciones con imatrix (weighted quants) del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v2, con convert_type hf y quantize_version 2, lo que implica conversion desde pesos Hugging Face y uso de una matriz de importancia para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repo y el pipeline de chat indican uso previsto para dialogo multi-turno.
- Razonamiento y generacion general: capacidades heredadas del modelo base Qwen, sin detalle verificado.
- Codigo y matematicas: previsible en la familia Qwen, pero no confirmado en esta publicacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Modo "uncensored": el modelo base ha sido modificado para reducir rechazos, lo que implica una politica de seguridad relajada.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, aunque el tamano real de los pesos determina el limite; util para prototipado sin depender de APIs.
- Experimentacion con modelos sin filtros: investigadores que estudian el comportamiento de modelos "uncensored" pueden comparar respuestas frente al modelo base con alineamiento estandar.
- Generacion de texto creativo sin restricciones tematicas: narrativa, guiones o contenido que los modelos alineados suelen rechazar, siempre que el uso cumpla la legislacion aplicable.
- Evaluacion de cuantizaciones: el repositorio ofrece 25 variantes del mismo modelo, lo que permite medir la degradacion de calidad entre IQ1_S y Q6_K en tareas concretas.
- Integracion en llama.cpp u Ollama: el formato GGUF es directamente compatible con estos motores, lo que facilita montar un endpoint local compatible con la API de OpenAI.
- Fine-tuning ligero sobre pesos cuantizados: no es el flujo recomendado (conviene partir del safetensors original), pero puede servir para pruebas de concepto con LoRA sobre versiones Q4/Q5 en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion elegida y del tamano real de los pesos. Con 56.376 millones de parametros, una cuantizacion de 4 bits ronda los 28-32 GB; una de 2 bits, los 14-16 GB. Si el modelo real fuese de 35B totales, las cifras serian aproximadamente un 40 % menores. No hay ficheros individuales listados, por lo que no se puede dar un desglose exacto.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q5_K_M, Q6_K) sin offload; RTX 4090 (24 GB) para Q4_K_M o IQ4_XS con offload parcial a RAM; RTX 3090/4080 para cuantizaciones de 3 bits o inferiores.
- GPU de consumo: si, en el rango de 12-24 GB con cuantizaciones IQ2/IQ3/Q4 y offload de capas a memoria del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no cargan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo en safetensors.
- Latencia y throughput: no disponibles. Al ser un supuesto MoE con 3B activos, la velocidad de decodificacion seria alta en relacion al tamano total, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2 (este, GGUF) | 35B nominales / 56,4B en metadata | no disponible | no disponible | GGUF | Cuantizaciones de terceros, sin benchmarks |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2 | 35B nominales | no disponible | no disponible | safetensors | Modelo original del que deriva este repo |
| Familia Qwen MoE de referencia (p. ej. Qwen3-30B-A3B) | 30B totales / 3B activos | variable segun version | Apache 2.0 en versiones abiertas | safetensors, GGUF | Alternativa con licencia y benchmarks publicos |
| Mistral Small 3 / Mixtral 8x7B | 24B / 46B | 32K-128K | Apache 2.0 | safetensors, GGUF | Referencia de MoE abiertos con documentacion completa |

La comparativa es aproximada: no hay datos verificados de rendimiento para este modelo y la discrepancia entre el nombre y la metadata impide una comparacion rigurosa de parametros.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card tecnica, ni licencia, ni idiomas declarados, ni resultados de evaluacion.
- Discrepancia de parametros: el nombre indica 35B y la metadata de safetensors 56,4B; conviene verificar el modelo original antes de dimensionar hardware.
- Modelo "uncensored": la reduccion de rechazos implica mayor probabilidad de contenido toxico, ilegal o danino; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks, no se puede estimar su fiabilidad en tareas factuais.
- Licencia incierta: al no declararse, no se puede garantizar el uso comercial; hay que consultar la licencia del modelo original de InterpreticAI.
- Contexto desconocido: sin longitud de contexto declarada, no se puede planificar su uso en tareas de contexto largo.
- Repositorio sin traccion: cero descargas y un solo "like" en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS): degradacion notable de calidad; no recomendadas para tareas sensibles.
- Fecha de publicacion futura (diciembre de 2026): los metadatos pueden ser inconsistentes o provisionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v2-i1-GGUF
- Modelo original: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- llama.cpp (motor compatible con GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue local de GGUF): https://ollama.com
