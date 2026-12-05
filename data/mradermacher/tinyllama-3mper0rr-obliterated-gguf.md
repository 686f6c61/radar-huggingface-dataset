# mradermacher/TinyLlama-3MPER0RR-obliterated-GGUF

## Resumen

TinyLlama-3MPER0RR-obliterated-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo 3MPER0RR/TinyLlama-3MPER0RR-abliterated, publicada por el usuario mradermacher, conocido en el ecosistema por generar versiones cuantizadas de modelos abiertos para su uso con llama.cpp y derivados. No se trata de un modelo entrenado desde cero, sino de una conversion a GGUF del checkpoint original, que a su vez deriva de la familia TinyLlama de 1.100 millones de parametros.

El modelo base emplea una arquitectura transformer decoder-only de tipo Llama, con 1.100.048.384 parametros totales, y ha sido sometido a una tecnica de "abliteration", un procedimiento de edicion de pesos orientado a eliminar el comportamiento de rechazo aprendido durante el alineamiento. El resultado es un modelo conversacional en ingles que responde sin las restricciones tipicas de seguridad de los modelos alineados convencionalmente.

Su relevancia practica es limitada pero concreta: ofrece un checkpoint de ~1,1 B de parametros en cuantizaciones que van desde 0,5 GB (Q2_K) hasta 2,3 GB (f16), lo que permite ejecutarlo en hardware muy modesto, incluidos equipos sin GPU dedicada. Esta pensado para experimentacion, prototipado rapido y entornos de investigacion sobre comportamiento de modelos, no para despliegues de produccion con requisitos de calidad o seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun el linaje TinyLlama) |
| Parametros totales | 1.100.048.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |
| Tamano del repositorio | 9,8 GB (incluye todas las variantes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su adscripcion a la familia TinyLlama, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU, propio del diseno Llama. El modelo base declarado es 3MPER0RR/TinyLlama-3MPER0RR-abliterated, que a su vez parte de un TinyLlama de 1,1 B de parametros. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica relevante es la "abliteration", aplicada en el checkpoint del que deriva esta cuantizacion: una modificacion de pesos que busca suprimir la direccion de activacion asociada al rechazo de peticiones, de forma que el modelo deja de activar respuestas de negativa ante ciertas solicitudes. Esta cuantizacion, por su parte, solo aplica conversion a GGUF con cuantizaciones estaticas (el autor indica que no hay versiones imatrix o ponderadas disponibles en el momento de la publicacion). No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat multi-turno.
- Razonamiento basico y respuesta a instrucciones, acotado por el tamano de 1,1 B de parametros.
- Generacion de codigo sencillo y tareas de completado, sin garantias de correccion en problemas complejos.
- Operaciones aritmeticas simples y razonamiento de un solo paso; el razonamiento multi-paso es debil a esta escala.
- Respuestas sin rechazo ante peticiones que un modelo alineado convencionalmente declinaria, como consecuencia directa de la abliteration.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidad multilingue practicamente inexistente: el modelo esta etiquetado unicamente como ingles.

## Casos de uso

- Experimentacion con abliteration: comparar el comportamiento del modelo abliterado frente a su version alineada en tareas controladas, para estudiar como se distribuye la direccion de rechazo en el espacio de pesos de un modelo pequeno.
- Prototipado de interfaces conversacionales: gracias a sus 0,5-1,3 GB en cuantizaciones Q2-Q8, permite levantar un chatbot funcional en local en minutos para validar flujos de UI antes de invertir en un modelo mayor.
- Inferencia en hardware sin GPU: la variante Q4_K_M (0,8 GB) corre en CPU en portatiles modestos y en placas tipo Raspberry Pi con suficiente RAM, util para demos desconectadas o entornos con recursos restringidos.
- Generacion de texto creativo sin filtros: para proyectos de escritura que requieren respuestas sin negativas del modelo, con la advertencia de que la calidad literaria de un 1,1 B es limitada.
- Educacion e investigacion sobre seguridad de modelos: analisis de como la edicion de pesos afecta a la tasa de rechazo, util en cursos o trabajos sobre alineamiento y mecanismos de seguridad.
- Pruebas de pipelines de cuantizacion: validar el comportamiento de distintas cuantizaciones GGUF (Q2_K frente a Q8_0) sobre un modelo pequeno antes de aplicarlas a checkpoints de mayor tamano.
- Benchmarking de infraestructura de inferencia: medir latencia y throughput de llama.cpp u otros runtimes con un modelo de 1,1 B como carga ligera y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q2_K, 0,8 GB en Q4_K_M, 1,3 GB en Q8_0 y 2,3 GB en f16, mas el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen amplio y permite contextos largos. En GPU de datacenter (A100, H100) el modelo esta sobredimensionado y solo tiene sentido en escenarios de pruebas por lotes masivos.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo TGI o similares. Tambien puede cargarse en transformers el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. A 1,1 B de parametros se espera una latencia por token muy baja en GPU y aceptable en CPU, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TinyLlama-3MPER0RR-obliterated (esta ficha) | 1,1 B | no disponible | Apache 2.0 | GGUF en HF | Abliterado, solo ingles |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens (segun model card original) | Apache 2.0 | safetensors, GGUF de terceros | Alineado, sin abliteration |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Multilingue, mejor rendimiento general |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Contexto muy superior, licencia restrictiva |

La comparativa se limita a parametros, contexto, licencia y disponibilidad; no se dispone de datos de rendimiento de este modelo para comparar metricas. Frente a TinyLlama-1.1B-Chat, la diferencia principal es la abliteration y la ausencia de alineamiento de seguridad. Frente a Qwen2.5-1.5B-Instruct o Llama-3.2-1B-Instruct, este modelo queda por detras en contexto y, previsiblemente, en calidad general, aunque no se aportan cifras que lo confirmen.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtro. No debe exponerse a usuarios finales sin una capa de moderacion externa.
- Riesgo elevado de alucinacion: con 1,1 B de parametros, la fidelidad factual es baja y las respuestas pueden ser plausibles pero incorrectas.
- Capacidad de razonamiento limitada: no es adecuado para matematicas complejas, codigo de produccion ni tareas de agentes multi-paso.
- Solo ingles: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar el valor en la configuracion del modelo base antes de disenar aplicaciones con contexto largo.
- Licencia Apache 2.0 permisiva para uso comercial, pero el uso comercial de un modelo abliterado conlleva responsabilidad legal y reputacional sobre el contenido generado; la licencia no exime de cumplir la normativa aplicable.
- Cuantizaciones estaticas unicamente: no hay versiones imatrix o ponderadas, lo que puede penalizar la calidad en las variantes de 2 y 3 bits.
- Modelo de nicho con 172 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria extensa ni garantias de mantenimiento.
- El repositorio ocupa 9,8 GB por incluir todas las variantes; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/TinyLlama-3MPER0RR-obliterated-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/TinyLlama-3MPER0RR-abliterated
- Pagina de descargas del autor: https://hf.tst.eu/model#TinyLlama-3MPER0RR-obliterated-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
