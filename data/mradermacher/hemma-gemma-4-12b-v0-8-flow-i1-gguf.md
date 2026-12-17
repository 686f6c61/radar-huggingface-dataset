# mradermacher/hemma-gemma-4-12b-v0.8-flow-i1-GGUF

## Resumen

`mradermacher/hemma-gemma-4-12b-v0.8-flow-i1-GGUF` es una coleccion de cuantizaciones en formato GGUF generadas por el usuario mradermacher a partir del modelo base `naiss-se/hemma-gemma-4-12b-v0.8-flow`. El modelo original tiene aproximadamente 11.907 millones de parametros (unos 11,9 B) y, por su nombre, deriva de la familia Gemma 4 de Google con un ajuste o variante denominada "flow" v0.8 realizada por el autor naiss-se. El repositorio publica unicamente los pesos cuantizados con el metodo de imatrix (etiqueta `i1`), no el modelo en precision completa.

La relevancia de este repositorio es practica: ofrece versiones comprimidas del modelo en un amplio rango de niveles de cuantizacion (desde Q2_K hasta Q6_K, pasando por IQ1, IQ2, IQ3, IQ4 y Q5), lo que permite ejecutar un modelo de casi 12 B de parametros en GPUs de consumo con VRAM limitada o en CPU mediante llama.cpp y derivados. El tamano total del repositorio es de 4,8 GB, lo que corresponde a la suma de todos los ficheros GGUF publicados.

No obstante, la informacion disponible es muy escasa: no se documentan la licencia, los idiomas soportados, la longitud de contexto, el pipeline ni resultados de benchmarks. El modelo base fue creado en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere derivada de Gemma 4; arquitectura exacta no documentada) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix, etiqueta i1) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base. El nombre `hemma-gemma-4-12b-v0.8-flow` sugiere que se trata de una variante o ajuste ("flow") sobre Gemma 4 de 12 B, pero la model card del repositorio GGUF no aporta descripcion tecnica, datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: el autor indica que se trata de cuantizaciones con pesos ponderados/imatrix (`weighted/imatrix quants`) del modelo `naiss-se/hemma-gemma-4-12b-v0.8-flow`, con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. El uso de imatrix permite asignar precision de forma adaptativa por tensor, lo que suele mejorar la calidad respecto a cuantizaciones uniformes en niveles bajos (IQ1, IQ2, Q3). No se documenta ninguna innovacion adicional como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no documentadas en la informacion disponible.
- Modo "thinking" o etiquetas think: no documentado.
- Capacidades de audio o vision: no documentadas.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con cuantizaciones Q4_K_M o IQ4_XS, un modelo de ~11,9 B puede ejecutarse en GPUs de 8-12 GB de VRAM mediante llama.cpp u Ollama, sirviendo como chatbot privado sin conexion a la nube.
- Prototipado de aplicaciones de chat en portatiles: las variantes Q3_K_M o IQ3_M reducen el peso a un rango manejable para equipos con 6-8 GB de VRAM o incluso CPU con suficiente RAM, permitiendo validar prompts y flujos conversacionales antes de desplegar en produccion.
- Servicio de inferencia en servidores sin GPU dedicada: las cuantizaciones Q2_K o IQ2 permiten ejecutar el modelo en CPU con llama.cpp, util para entornos de pruebas o demos de bajo coste.
- Evaluacion comparativa de calidad por nivel de cuantizacion: al publicarse un rango tan amplio de niveles (de Q2 a Q6 e IQ1 a IQ4), el repositorio sirve para medir la degradacion de calidad frente al modelo original en tareas de conversacion.
- Integracion en pipelines compatibles con endpoints: la etiqueta `endpoints_compatible` facilita desplegar el GGUF en servidores que exponen una API tipo OpenAI/Hugging Face, util para integrarlo en aplicaciones existentes.
- Investigacion sobre cuantizacion con imatrix: el repositorio documenta el proceso (version 2, tensor quantised) y permite reproducir o comparar el efecto de imatrix en modelos de ~12 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano de los pesos GGUF y el overhead de contexto):
  - Q2_K / Q2_K_S / IQ2_XXS: ~4-5 GB.
  - IQ3_M / Q3_K_M / Q3_K_S: ~5,5-6,5 GB.
  - Q4_K_M / IQ4_XS / IQ4_NL: ~7-8 GB.
  - Q5_K_M / Q5_K_S: ~8,5-9,5 GB.
  - Q6_K: ~10-11 GB.
  Estas cifras son estimaciones basadas en el numero de parametros (~11,9 B) y no estan confirmadas por el autor.
- GPU recomendadas: no documentadas por el autor. Por tamano, cabria esperar ejecucion comoda en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti (12 GB) con cuantizaciones Q4/Q5, y en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizaciones Q3/Q4; en tarjetas de 16-24 GB con Q5/Q6.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en infraestructura de endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de su model card original, por lo que no es posible comparar con alternativas de forma rigurosa. Como referencia estructural, modelos de tamano similar (~11-14 B) en formato GGUF incluyen variantes de Gemma 2 9B, Qwen2.5 14B o Llama 3.1 8B, pero no hay datos en la informacion proporcionada para establecer comparaciones de calidad, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hemma-gemma-4-12b-v0.8-flow (GGUF i1) | ~11,9 B | no disponible | no disponible | Hugging Face (mradermacher) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base `naiss-se/hemma-gemma-4-12b-v0.8-flow` antes de usarlo en produccion.
- Idiomas no documentados: no se puede garantizar el soporte de castellano ni de otros idiomas.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas.
- Riesgo de alucinacion: no evaluado; al ser un ajuste ("flow") sobre un modelo base sin documentacion de entrenamiento, no hay garantias sobre fidelidad factual.
- Cuantizaciones de baja precision (IQ1, IQ2, Q2): pueden degradar notablemente la calidad respecto al modelo original; se recomienda validar en la tarea concreta antes de desplegar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.
- Repositorio sin descargas ni likes: no hay senales de adopcion ni de validacion por parte de la comunidad.
- El autor del repositorio (mradermacher) es un cuantizador, no el desarrollador del modelo original; los problemas de calidad o licencia deben resolverse en el repositorio base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.8-flow-i1-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.8-flow
