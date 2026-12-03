# mradermacher/Spire-9B-RL-i1-GGUF

## Resumen

Spire-9B-RL-i1-GGUF es la version cuantizada con imatrix del modelo Spire-9B-RL, un modelo de lenguaje de 9.197.093.888 parametros (~9,2 mil millones) afinado mediante aprendizaje por refuerzo (GRPO) y especializado en generacion de codigo para shaders y computacion en GPU. El autor del modelo original es sarimahsan101 y esta cuantizacion la publica mradermacher, un conocido creador de cuantizaciones GGUF. El modelo esta etiquetado como derivado de Qwen3.5, lo que sugiere que parte de una base de la familia Qwen para construir su especializacion.

La relevancia de este modelo radica en su nicho: no es un modelo generalista, sino uno orientado a Vulkan, SPIR-V, GLSL, WGSL, WebGPU y shaders, un area donde la mayoria de los LLM generales rinden de forma irregular. El afinado con GRPO (Group Relative Policy Optimization) indica un entrenamiento por refuerzo sobre tareas de codigo, presumiblemente con recompensas verificables de compilacion o correccion de shaders.

Esta ficha cubre la version GGUF cuantizada (estatica e imatrix), pensada para despliegue local con llama.cpp y entornos compatibles con GGUF. La model card del cuantizador es escasa en detalles tecnicos sobre el entrenamiento, por lo que varios apartados se marcan como no disponibles. El modelo base se distribuye bajo licencia Apache 2.0 y esta disponible en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (derivado de Qwen3.5, segun etiquetas del autor) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); versiones estaticas en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Spire-9B-RL emplea una arquitectura transformer de aproximadamente 9,2 mil millones de parametros, con etiquetas que lo vinculan a la familia Qwen3.5. El entrenamiento combina un ajuste por refuerzo con GRPO, una variante de optimizacion de politica que estima ventajas relativas dentro de grupos de respuestas, adecuada para tareas con recompensas verificables como la compilacion o validacion de shaders. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

La cuantizacion i1 (imatrix) aplica una matriz de importancia calculada sobre un corpus de calibracion para minimizar la perdida de calidad en bits bajos, lo que permite obtener cuantizaciones de 2 a 6 bits con mejor fidelidad que las estaticas equivalentes. El repositorio incluye el fichero imatrix para que terceros puedan generar sus propias cuantizaciones. La model card menciona que es un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico (Spire-9B-RL-GGUF). No se detalla ninguna innovacion arquitectonica adicional como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de codigo especializado en shaders: GLSL, WGSL, SPIR-V y codigo de computacion en GPU (Vulkan, WebGPU).
- Razonamiento y generacion de codigo general, potenciado por el entrenamiento con GRPO.
- Posible soporte de vision (el cuantizador indica que es un modelo de vision y remite a los mmproj del repositorio estatico); no confirmado en esta model card.
- Capacidades conversacionales (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de shaders para motores graficos: el modelo puede producir codigo GLSL o WGSL para efectos de postprocesado, iluminacion o particulas, aprovechando su afinado especifico en el dominio de shaders.
- Portabilidad de shaders entre APIs: dado su conocimiento de SPIR-V, Vulkan, WebGPU y WGSL, puede asistir en la traduccion de shaders entre GLSL y WGSL para migraciones a WebGPU.
- Desarrollo de kernels de computacion en GPU: puede generar codigo de compute shaders para tareas de procesamiento paralelo, un nicho donde los modelos generales suelen fallar en sintaxis y semantica.
- Asistente de depuracion de errores de compilacion de shaders: con su entrenamiento por refuerzo orientado a recompensas verificables, es adecuado para proponer correcciones a errores de compilacion de SPIR-V o WGSL.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_M (5,9 GB) e i1-Q5_K_M (6,8 GB) permiten ejecutarlo en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama.
- Prototipado rapido de pipelines de renderizado: integrado en entornos de desarrollo con soporte GGUF, puede generar y validar fragmentos de shaders durante la iteracion de un motor grafico.
- Educacion y documentacion tecnica de graficos: puede explicar y generar ejemplos de codigo de shaders para materiales formativos, dado su enfoque en ingles tecnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): ~4,1 GB (i1-Q2_K), ~5,6 GB (i1-Q4_K_S), ~5,9 GB (i1-Q4_K_M), ~6,8 GB (i1-Q5_K_M), ~7,7 GB (i1-Q6_K). Anadir 1-3 GB adicionales para KV cache y contexto segun longitud.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; en datacenter, A100 o H100 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con cuantizaciones Q3/IQ3 y de 12 GB con Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Spire-9B-RL (este) | ~9,2 B | no disponible | Shaders y computacion GPU | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-Coder-7B | 7,6 B | 32 K (tipico) | Codigo general | Apache 2.0 | safetensors, GGUF |
| CodeLlama-7B | 6,7 B | 16 K | Codigo general | Llama 2 | safetensors, GGUF |
| DeepSeek-Coder-6.7B | 6,7 B | 16 K | Codigo general | DeepSeek | safetensors, GGUF |

La comparativa con modelos de codigo general es orientativa: Spire-9B-RL se distingue por su enfoque en shaders y GPU compute, un nicho que los modelos de codigo general cubren de forma superficial. No se dispone de datos de benchmarks que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Modelo entrenado y evaluado principalmente en ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de codigo, puede heredar sesgos de los datos de entrenamiento de su base.
- Riesgo de alucinacion: como todo LLM, puede generar APIs, funciones o sintaxis de shaders inexistentes; se recomienda validar el codigo generado con compiladores reales (glslangValidator, naga, tint).
- Longitud de contexto no documentada: limita el uso en tareas que requieran contexto muy largo hasta confirmar el valor real.
- Nicho estrecho: su especializacion en shaders puede implicar menor rendimiento en tareas generales frente a modelos de proposito general del mismo tamano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- La model card del cuantizador no documenta el proceso de entrenamiento ni evaluaciones; la informacion tecnica detallada debe buscarse en el repositorio del modelo base.
- La mencion de capacidades de vision no esta confirmada en esta model card; los ficheros mmproj, si existen, estan en el repositorio estatico.

## Enlaces

- Repositorio Hugging Face (cuantizacion imatrix): https://huggingface.co/mradermacher/Spire-9B-RL-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Spire-9B-RL-GGUF
- Modelo base: https://huggingface.co/sarimahsan101/Spire-9B-RL
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Spire-9B-RL-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
