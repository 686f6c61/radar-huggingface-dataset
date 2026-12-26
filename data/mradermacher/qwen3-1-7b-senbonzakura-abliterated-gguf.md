# mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF

## Resumen

`mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF` es una coleccion de cuantizaciones estaticas en formato GGUF del modelo `senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated`, publicada por el usuario mradermacher. Se trata de un derivado del Qwen3 de 1.700 millones de parametros, al que se ha aplicado una tecnica de "abliteration" (eliminacion selectiva de direcciones de activacion asociadas a rechazos de seguridad) y un ajuste posterior bajo la marca Senbonzakura. El repositorio no contiene pesos nuevos entrenados, sino conversiones del modelo base a distintos niveles de cuantizacion para su uso en entornos con recursos limitados.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 1,7B en CPU, GPUs de consumo o dispositivos de borde mediante llama.cpp, Ollama y otros motores compatibles con GGUF, con 12 variantes de cuantizacion que cubren desde fp16 hasta Q2_K. El repositorio se creo el 25 de diciembre de 2026 y, en el momento de la consulta, no registraba descargas ni likes, por lo que se trata de una publicacion muy reciente y sin validacion comunitaria.

No obstante, la informacion disponible es minima: la model card solo contiene metadatos de la conversion y un enlace al modelo original, sin especificaciones de entrenamiento, licencia, idiomas ni resultados de evaluacion. Cualquier dato ausente se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3); detalles especificos del ajuste Senbonzakura no disponibles |
| Parametros totales | 1.700 millones (1,7B), segun el nombre del modelo |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original usa formato Hugging Face (convert_type: hf) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3 de Alibaba, un transformer decoder-only con atencion completa y mecanismos de razonamiento opcional mediante etiquetas think, segun el conocimiento general de la familia Qwen3. El repositorio no documenta la configuracion concreta (numero de capas, cabezas de atencion, dimension oculta, tipo de normalizacion ni funcion de activacion), por lo que esos datos deben considerarse no disponibles en esta ficha.

El ajuste "Senbonzakura-Abliterated" proviene de `senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated`, y la ablation se asocia habitualmente a la modificacion de pesos para reducir comportamientos de rechazo ante ciertas peticiones. Sin embargo, no se publica en la informacion disponible el procedimiento de abliteration (direccion calculada, capas intervenidas, fuerza de la ablacion), ni el dataset de entrenamiento, ni si hubo RLHF, DPO o SFT, ni el numero de tokens utilizados. Tampoco se documenta ninguna innovacion tecnica adicional de decodificacion o atencion.

## Capacidades

- Generacion de texto autoregresiva en el idioma de entrada (idiomas concretos no documentados).
- Razonamiento de tipo "thinking" heredado de la familia Qwen3, con etiquetas think (no verificable en la informacion disponible para este derivado).
- Generacion de codigo y matematicas: capacidad esperable por la familia Qwen3, aunque no hay evaluacion publicada para este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este derivado.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Vision, audio o multimodalidad: no disponibles; el repositorio es solo de texto GGUF.
- Reduccion de rechazos por abliteration: objetivo declarado implicitamente en el nombre del modelo, sin datos cuantitativos sobre su eficacia ni sobre el impacto en calidad.

## Casos de uso

- Asistente local en portatil o CPU: al ser un GGUF de 1,7B en cuantizaciones Q4_K_M o Q5_K_M, puede ejecutarse en ordenadores sin GPU dedicada mediante llama.cpp u Ollama, con un consumo de memoria inferior a 2 GB en Q4_K_M (estimacion por tamano de pesos, no confirmada en la model card).
- Prototipado rapido de chatbots conversacionales: la cuantizacion Q8_0 o x-f16 permite pruebas de calidad cercanas al modelo original antes de decidir un despliegue mayor, aunque la longitud de contexto real no esta documentada.
- Generacion de codigo en editores locales: integracion en extensiones tipo Continue o similar a traves de un servidor compatible con la API de OpenAI (por ejemplo, llama.cpp server u Ollama), aprovechando el bajo consumo de memoria de las variantes Q4 y Q5.
- Investigacion sobre abliteration y seguridad: comparar las respuestas de este modelo con el Qwen3-1.7B original para estudiar el efecto de la ablacion en tasas de rechazo, utilidad y alucinacion, siempre que se disponga de una evaluacion propia, ya que no hay benchmarks publicados.
- Experimentos academicos en entornos con recursos limitados: las variantes Q2_K y Q3_K permiten ejecutar el modelo en dispositivos de borde o Raspberry Pi con memoria muy reducida (estimacion por tamano, no verificada), a costa de una degradacion de calidad no cuantificada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que facilita estudios de la relacion tamano-calidad (por ejemplo, Q4_K_M frente a Q6_K y Q8_0) en tareas de generacion de texto y codigo.
- Servicio de generacion de texto en lote para resumenes o clasificacion: con vLLM o TGI en versiones GGUF compatibles o convertidas, se puede desplegar en una unica GPU de consumo, aunque latencia y throughput no estan documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (estimaciones por numero de parametros y bits de cuantizacion, no confirmadas en la model card):
  - x-f16: en torno a 3,4-3,8 GB (pesos de 16 bits).
  - Q8_0: en torno a 1,9-2,1 GB.
  - Q6_K: en torno a 1,5-1,7 GB.
  - Q5_K_M / Q5_K_S: en torno a 1,3-1,5 GB.
  - Q4_K_M / Q4_K_S: en torno a 1,1-1,3 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: en torno a 0,9-1,1 GB.
  - Q2_K: en torno a 0,7-0,8 GB.
  - IQ4_XS: en torno a 1,0-1,2 GB.
  - Hay que sumar la memoria para la ventana de contexto (KV cache), cuyo tamano real depende de la longitud de contexto, no disponible.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4; cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar las variantes Q4 y superiores con margen para contexto.
- Cabida en GPU de consumo: si, practicamente todas las GPU de consumo modernas con 4 GB o mas ejecutan cuantizaciones Q4 y Q5; modelos de 8 GB o mas permiten x-f16 y Q8_0 con contexto amplio.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, KoboldCpp, text-generation-webui y cualquier runtime compatible con GGUF (llama-cpp-python). Para vLLM o TGI se requeriria el formato Hugging Face del modelo original o soporte de GGUF, no documentado aqui.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un modelo de 1,7B, se esperan velocidades tipicas de decenas de tokens por segundo en GPU de consumo con Q4_K_M, pero es una estimacion no confirmada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF | 1,7B | no disponible | no disponible | no disponible | Hugging Face (GGUF, 12 cuantizaciones) |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | segun documentacion oficial de Qwen3, no disponible en esta ficha | no disponible en la informacion proporcionada | licencia del proyecto Qwen3, no detallada en esta ficha | Hugging Face (safetensors, GGUF oficiales) |
| senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated | 1,7B | no disponible | no disponible | no disponible | Hugging Face (pesos originales en formato HF) |
| Llama 3.2 1B Instruct | 1,2B | no disponible en esta ficha | no disponible en esta ficha | licencia de Llama 3.2, no detallada aqui | Hugging Face |

Solo se dispone de datos fiables para este mismo repositorio; los valores de los modelos comparados no estan verificados en la informacion proporcionada y deben consultarse en sus fichas oficiales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados para este derivado; hereda los sesgos del modelo base Qwen3-1.7B, no evaluados en la informacion disponible.
- Riesgo de alucinacion: propio de un modelo de 1,7B, y potencialmente agravado por la abliteration, sin evaluacion publicada que lo cuantifique.
- La abliteration puede degradar la coherencia y la utilidad general, asi como eliminar rechazos ante peticiones danadas; no se han publicado evaluaciones de seguridad ni de calidad tras el ajuste.
- No se documenta la longitud de contexto soportada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Idiomas no documentados; el comportamiento en castellano no esta verificado.
- Licencia no disponible: no puede asumirse uso comercial sin comprobar los terminos del modelo original de Qwen y del ajuste de senbonzakura-ai.
- El repositorio tiene escasa antiguedad y cero descargas o likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- Las cuantizaciones Q2_K, Q3_K_S y Q3_K_M introducen perdidas de precision significativas que pueden afectar a tareas de razonamiento y codigo.
- No se incluyen etiquetas de idioma, pipeline ni licencia en los metadatos de Hugging Face, lo que indica una publicacion incompleta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF
- Modelo original: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
