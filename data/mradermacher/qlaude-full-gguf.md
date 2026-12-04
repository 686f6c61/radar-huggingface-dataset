# mradermacher/Qlaude-full-GGUF

## Resumen

Qlaude-full-GGUF es la distribucion en formato GGUF del modelo Qlaude-full, publicada por el usuario mradermacher (responsable de infinidad de cuantizaciones de la comunidad). El modelo original lo desarrolla lahyk y se construye sobre una base Gemma, afinada mediante LoRA para tareas de programacion. Con 30.697.345.596 parametros (aproximadamente 30,7 mil millones), se posiciona en la franja de modelos densos de gran tamano que requieren hardware de gama alta para inferencia comoda.

La relevancia de esta publicacion es practica: convierte un checkpoint en transformers (pesos completos) en una bateria de cuantizaciones GGUF listas para ejecutarse con llama.cpp y derivados (Ollama, LM Studio, etc.), desde Q2_K hasta Q8_0, ademas de los suplementos multimodales mmproj en f16 y Q8_0. Esto permite desplegar el modelo en estaciones de trabajo y servidores sin depender del stack de PyTorch.

La informacion disponible sobre el modelo base es escasa: la model card del repositorio GGUF solo documenta el proceso de cuantizacion, no los datos de entrenamiento, el contexto nativo ni los benchmarks. La licencia figura como "other" y los idiomas declarados en los metadatos son en, aunque las etiquetas mencionan russian, english y chinese, lo que sugiere un perfil multilingue no confirmado por documentacion oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Gemma, afinado con LoRA); detalles no disponibles |
| Parametros totales | 30.697.345.596 (aprox. 30,7 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0 |
| Idiomas soportados | en declarado; etiquetas mencionan russian, english, chinese (no confirmado) |
| Licencia | other (sin detalle de terminos en la informacion disponible) |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer denso derivado de Gemma, segun indican las etiquetas del repositorio (gemma, lora). El sufijo "full" y la etiqueta lora apuntan a un afinado mediante LoRA sobre el checkpoint base, aunque no se especifica si los adaptadores se fusionaron en los pesos finales ni cuantos tokens de entrenamiento se emplearon. Tampoco hay informacion sobre la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como atencion lineal o decodificacion especulativa.

La aportacion de este repositorio es exclusivamente de cuantizacion: mradermacher aplica el pipeline de conversion a GGUF con cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1) y publica ademas suplementos multimodales mmproj, lo que indica que el modelo base incorpora alguna capacidad de vision o audio que se conserva en formato f16/Q8_0. Los detalles de arquitectura interna (numero de capas, dimensiones, cabezas de atencion) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en los metadatos).
- Programacion y asistencia de codigo (etiqueta coding), presumiblemente el foco del afinado LoRA.
- Capacidad multimodal: el repositorio incluye ficheros mmproj, lo que sugiere soporte de entrada de imagenes o audio, aunque no se detalla la modalidad exacta.
- Multilingue parcial: ingles declarado; las etiquetas mencionan ruso y chino sin confirmacion documental.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en editores (por ejemplo, mediante extensiones que hablan con llama.cpp u Ollama) para autocompletado y explicacion de codigo, aprovechando su afinado especifico en coding y su ejecucion sin conexion.
- Revision de codigo en pipelines de CI: desplegado con llama.cpp en un servidor interno, puede analizar diffs y generar comentarios de revision antes de fusionar cambios, sin enviar codigo propietario a servicios externos.
- Generacion de documentacion tecnica: a partir de firmas de funciones y comentarios, el modelo puede redactar docstrings y guias de API en ingles, idioma declarado del modelo.
- Prototipado de aplicaciones conversacionales: con su etiqueta conversational, sirve para construir chatbots de dominio interno en fase de prueba, siempre que se valide la calidad con evaluaciones propias dado que no hay benchmarks publicados.
- Analisis de capturas o diagramas: gracias a los ficheros mmproj, puede emplearse en escenarios que requieran interpretar imagenes junto a texto (por ejemplo, explicar un diagrama de arquitectura), aunque la modalidad exacta debe verificarse empiricamente.
- Traduccion tecnica asistida: si se confirma el multilingue sugerido por las etiquetas, podria traducir documentacion entre ingles, ruso y chino; conviene validar la calidad antes de usarlo en produccion.
- Experimentacion e investigacion: como checkpoint de 30,7 B en GGUF, es util para estudiar el comportamiento de modelos densos grandes cuantizados en tareas de codigo, comparando calidad entre Q4_K_M y Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~12 GB, Q3_K_M ~15,4 GB, Q4_K_M ~18,8 GB, Q5_K_M ~21,9 GB, Q6_K ~25,3 GB, Q8_0 ~32,7 GB. Añadir varios GB para la cache KV segun la longitud de contexto.
- GPU recomendadas: para Q8_0, una RTX 4090 (24 GB) no basta sola; se necesita A100 40/80 GB, H100 o configuracion multi-GPU. Para Q4_K_M, una RTX 4090 de 24 GB o una RTX 3090 pueden alojar los pesos, con margen limitado para contexto.
- Cabe en GPU de consumo: si, en configuraciones de 24 GB con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con Q2_K/Q3_K y contexto corto, o mediante offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de suficiente VRAM.
- Latencia y throughput: no disponibles; dependeran de la GPU, la cuantizacion y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qlaude-full-GGUF | 30,7 B | no disponible | other | GGUF | Afinado LoRA sobre Gemma para coding; sin benchmarks publicados |
| Gemma 2 27B (referencia) | 27 B | 8K (tipico) | Gemma license | safetensors, GGUF | Base oficial de Google; benchmarks publicos |
| Qwen2.5-Coder 32B (referencia) | 32,5 B | 128K | Apache 2.0 | safetensors, GGUF | Especializado en codigo; benchmarks publicos |

La comparativa es orientativa: no hay datos de rendimiento del modelo evaluado, por lo que la eleccion frente a alternativas con benchmarks publicos debe basarse en pruebas propias.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentacion sobre entrenamiento: no es posible estimar su calidad frente a alternativas consolidadas.
- Licencia "other" sin terminos detallados en la informacion disponible: verificar en el repositorio del modelo base (lahyk/Qlaude-full) antes de cualquier uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de codigo puede generar APIs o funciones inexistentes.
- Contexto nativo desconocido: planificar el despliegue con contextos conservadores hasta medirlo.
- Idiomas: solo el ingles esta declarado oficialmente; el soporte de ruso y chino proviene de etiquetas no verificadas.
- El repositorio pesa 213,9 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- Modelo de 30,7 B: requiere hardware de gama alta para un rendimiento aceptable; las cuantizaciones Q2/Q3 degradan la calidad de forma notable.
- Autor de la cuantizacion distinto del autor del modelo: los posibles errores de conversion no estan cubiertos por el desarrollador original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qlaude-full-GGUF
- Modelo base: https://huggingface.co/lahyk/Qlaude-full
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qlaude-full-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qlaude-full-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
