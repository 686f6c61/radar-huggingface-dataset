# Alex-CT/Qwen4-35B-A3B-Pascal-IQ4_XS-dv64k-GGUF

## Resumen

Qwen4-35B-A3B-Pascal-IQ4_XS-dv64k-GGUF es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, capaz de procesar imagen y texto (image-text-to-text). La publica el usuario Alex-CT como una build personal de llama.cpp orientada a GPUs Pascal, con el objetivo de que el modelo pueda ejecutarse en hardware antiguo con un consumo de VRAM contenido.

La ficha tecnica del autor indica que el paquete incluye el modelo principal cuantizado a IQ4_XS (40 GB), un proyector de vision en Q8_0 (586 MB) y una plantilla de chat. Ademas incorpora un borrador MTP (multi-token prediction) con vocabulario reducido a 64k tokens ("dv64k") para decodificacion especulativa, una tecnica que acelera la generacion al proponer varios tokens por paso y validarlos en paralelo.

El interes de esta publicacion es doble: por un lado, demuestra que un MoE de 35B puede servirse en GPUs consumer de gama alta o en estaciones con Pascal mediante cuantizacion agresiva; por otro, expone un ecosistema de parches (fork de llama.cpp) que anade decodificacion especulativa MTP y optimizaciones para Pascal. No obstante, al ser una build casera con cero descargas y sin benchmarks publicados, su adopcion en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 56.510.908.288 (dato de safetensors del modelo base); la model card indica 35B totales |
| Parametros activos | 3B (segun la model card del autor) |
| Longitud de contexto | no disponible (el sufijo "dv64k" se refiere al vocabulario del borrador MTP, no al contexto) |
| Tipos de cuantizacion | IQ4_XS (modelo principal); Q8_0 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Es multimodal: acepta entradas de imagen y texto y genera texto, mediante un proyector de vision separado que en esta publicacion se distribuye en Q8_0. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta build es la decodificacion especulativa mediante un borrador MTP con vocabulario reducido a 64k tokens (dv64k). El borrador propone secuencias de tokens que el modelo principal valida en un solo paso, acelerando la generacion. Ademas, la build incluye optimizaciones especificas para GPUs Pascal y requiere un fork de llama.cpp (llama.cpp-pascal) con runtime `-lp45` o superior; no funciona con el llama.cpp upstream sin parchear. No se dispone de informacion sobre la estrategia de atencion, el tipo de positional encoding ni detalles del entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta en texto (image-text-to-text) mediante el proyector mmproj en Q8_0.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base, no verificadas en esta cuantizacion).
- Decodificacion especulativa con borrador MTP dv64k para acelerar la inferencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla de chat propia (`chat_template.jinja`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones con GPU Pascal: la build esta optimizada para GPUs de arquitectura Pascal, lo que permite reutilizar hardware antiguo (por ejemplo, Tesla P40 o GTX 1080 Ti) para servir un MoE de 35B en IQ4_XS.
- Asistente multimodal en local: con el proyector Q8_0 se pueden procesar imagenes y mantener conversaciones sobre ellas sin depender de APIs externas, util para prototipos de accesibilidad o analisis de documentos escaneados.
- Aceleracion de inferencia con decodificacion especulativa: el borrador MTP dv64k reduce la latencia en generacion de texto largo, adecuado para chatbots interactivos donde el tiempo por token es critico.
- Laboratorio de pruebas de llama.cpp: sirve como banco de experimentos para validar el fork llama.cpp-pascal, comparar throughput con y sin MTP y medir el impacto de IQ4_XS en calidad.
- Procesamiento de documentos con imagen y texto: extraccion y resumen de informacion de capturas, formularios o diagramas en entornos con requisitos de privacidad (todo en local).
- Generacion de codigo asistida en equipos con VRAM limitada: al activar solo 3B parametros por token, el modelo puede caber en GPUs consumer y usarse en editores o pipelines de CI/CD, siempre que se valide la calidad de la cuantizacion IQ4_XS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de velocidad (tokens/s), y el repositorio registra cero descargas, por lo que no hay evidencia externa de rendimiento.

## Requisitos de hardware

- VRAM estimada: el fichero principal pesa 40 GB en IQ4_XS; se necesita al menos esa cantidad mas overhead de contexto y KV cache, por lo que en la practica se requieren 44-48 GB de VRAM para un contexto moderado.
- Proyector de vision: 586 MB adicionales en Q8_0.
- GPU recomendadas: A100 80 GB, H100, RTX 6000 Ada (48 GB) o configuraciones multi-GPU. En Pascal, una Tesla P40 (24 GB) no basta para el modelo completo; harian falta al menos dos.
- GPU consumer: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) con esta cuantizacion; requeriria descarga a RAM/CPU o cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: exclusivamente llama.cpp con el fork llama.cpp-pascal (runtime `-lp45` o superior). No se garantiza compatibilidad con vLLM, TGI, Ollama ni llama.cpp upstream.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP deberia reducirlos frente a generacion autoregresiva estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pascal-IQ4_XS (esta ficha) | 35B (56,5B en safetensors) | 3B | no disponible | Apache-2.0 | GGUF | Build casera para Pascal, MTP dv64k, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | safetensors | Modelo original, sin cuantizar, multimodal |
| Otras cuantizaciones GGUF del mismo base | 35B | 3B | no disponible | Apache-2.0 | GGUF | No se dispone de datos de builds alternativas en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros fabricantes (por ejemplo, alternativas MoE de tamano similar) en la documentacion proporcionada.

## Limitaciones y advertencias

- Build casera sin benchmarks ni descargas: no hay evidencia de calidad tras la cuantizacion IQ4_XS ni de estabilidad del fork.
- Dependencia de un fork no oficial de llama.cpp (llama.cpp-pascal, runtime `-lp45` o superior); no funciona con llama.cpp upstream, lo que complica el mantenimiento y la integracion en produccion.
- Discrepancia en el numero de parametros: la model card indica 35B totales, mientras que el dato de safetensors del modelo base refleja 56,5B; conviene verificar antes de dimensionar hardware.
- El sufijo "dv64k" se refiere al vocabulario del borrador MTP, no a la ventana de contexto; la longitud de contexto real no esta documentada.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la cuantizacion a 4 bits.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero el fork de llama.cpp y las optimizaciones Pascal deben revisarse por separado.
- Requiere al menos 44-48 GB de VRAM en la practica, lo que excluye GPUs consumer de 24 GB.
- Sin garantias de soporte, actualizaciones ni correccion de errores por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alex-CT/Qwen4-35B-A3B-Pascal-IQ4_XS-dv64k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp: https://github.com/AlexSkellington/llama.cpp-pascal
