# mradermacher/NQLSG-Qwen2.5-14B-MegaFusion-v9.4-Coder-GGUF

## Resumen

NQLSG-Qwen2.5-14B-MegaFusion-v9.4-Coder-GGUF es una compilacion de cuantizaciones GGUF del modelo Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.4-Coder, un merge de modelos construido con mergekit sobre la base de Qwen2.5-14B. El autor de esta publicacion es mradermacher, un conocido cuantizador de la comunidad de Hugging Face que distribuye versiones estaticas (sin imatrix) de modelos populares en formato GGUF para su uso con llama.cpp y herramientas compatibles.

El modelo subyacente es un fusion de varias variantes afinadas de Qwen2.5-14B orientadas a codigo y conversacion, con 14.765.947.904 parametros totales (aproximadamente 14,7 mil millones). Al tratarse de una cuantizacion, el interes principal de esta ficha es la disponibilidad de pesos ligeros ejecutables en hardware de consumo, no las capacidades intrinsecas del modelo, que hereda de su base.

La relevancia actual radica en que permite desplegar un modelo de ~14B con calidad de codigo en GPUs de consumo mediante cuantizaciones de 4 bits (Q4_K_M, 9,1 GB), y en que la model card indica compatibilidad con endpoints (endpoints_compatible) y uso conversacional. La licencia no esta declarada en la informacion disponible, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-14B, fusion via mergekit) |
| Parametros totales | 14.765.947.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-14B, no confirmada) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo base es un merge construido con mergekit a partir de variantes afinadas de Qwen2.5-14B, una arquitectura transformer densa con atencion por ventanas deslizantes y RoPE, disenada originalmente por Alibaba para contextos largos y con un tokenizador multilingue. Al tratarse de una fusion de pesos (model merging), no hay un entrenamiento adicional documentado en la informacion disponible: el proceso combina los tensores de varios modelos padre mediante una receta de mergekit (probablemente linear o task arithmetic, aunque la receta exacta no se detalla).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantizacion realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin imatrix; el autor publica una version con imatrix en un repositorio separado (NQLSG-Qwen2.5-14B-MegaFusion-v9.4-Coder-i1-GGUF), que suele ofrecer mejor calidad por tamano.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-14B.
- Generacion de codigo y asistencia de programacion, dado el sufijo "Coder" del modelo base.
- Razonamiento y matematicas basicas a nivel de modelo de 14B.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible, aunque Qwen2.5 lo soporta de serie.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Capacidades multilingues: la model card declara solo "en", aunque la base Qwen2.5 es multilingue; no se confirma el alcance real.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistencia de codigo en local: con la cuantizacion Q4_K_M (9,1 GB) el modelo cabe en una RTX 4090 o 3090 y permite autocompletado, explicacion y refactorizacion de codigo sin conexion, lo que resulta util para entornos con requisitos de privacidad.
- Prototipado de agentes conversacionales: al ser compatible con endpoints y formato GGUF, se puede servir con llama.cpp o vLLM y usarse como backend de un chatbot multi-turno en fase de desarrollo.
- Generacion de documentacion tecnica: el modelo puede redactar docstrings, READMEs y comentarios de codigo a partir de fragmentos fuente, aprovechando su especializacion en codigo.
- Educacion y tutoria de programacion: responde preguntas y explica conceptos con ejemplos, ejecutable en hardware de consumo para estudiantes sin GPU de datacenter.
- Traduccion y reescritura de textos tecnicos en ingles: aunque el idioma declarado es solo "en", el tokenizador heredado permite cierto uso bilingue, no garantizado.
- Evaluacion comparativa de merges: sirve como banco de pruebas para comparar la receta de fusion frente al Qwen2.5-14B original en tareas de codigo, gracias a la disponibilidad de cuantizaciones de varios tamanos.
- Despliegue en edge o estaciones de trabajo sin GPU dedicada: la cuantizacion Q2_K (5,9 GB) permite ejecucion en CPU con llama.cpp, a costa de perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6 GB (Q2_K) y 16 GB (Q8_0) para los pesos, mas overhead de contexto (KV cache) que crece con la longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q8_0 y Q6_K con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q5_K_M o Q4_K_M con contexto moderado; RTX 3060 (12 GB) para Q4_K_S o Q3_K_L.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 12 GB o mas usando cuantizaciones de 4 bits; Q2_K y Q3_K_S caben en 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que para esos motores conviene el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NQLSG-Qwen2.5-14B-MegaFusion-v9.4-Coder-GGUF (este) | 14,7B | no disponible | no disponible | GGUF | Merge cuantizado, solo "en" declarado |
| Qwen2.5-14B-Instruct | 14,7B | 32.768 tokens (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Base original, multilingue, tool calling |
| Qwen2.5-Coder-14B-Instruct | 14,7B | 32.768 tokens (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Especializado en codigo, benchmarks publicos |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7B (2,4B activos, MoE) | 128K (segun model card oficial) | DeepSeek License | safetensors, GGUF | MoE, contexto largo, requiere mas VRAM total |

La comparativa se basa en caracteristicas publicas de los modelos de referencia; no se dispone de datos de rendimiento del merge para comparar numericamente.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; conviene contactar con el autor del modelo base antes de desplegarlo en produccion.
- Idioma declarado solo "en": el rendimiento en castellano no esta garantizado ni evaluado.
- Al ser un merge sin benchmarks publicados, la calidad real frente al Qwen2.5-14B original es incierta; los merges pueden degradar capacidades de forma no uniforme.
- Riesgo de alucinacion inherente a los modelos de 14B, especialmente en tareas de codigo y datos factuales.
- Las cuantizaciones Q2_K y Q3_K_S pierden calidad de forma notable; para produccion se recomienda Q4_K_M o superior, o la version imatrix del autor.
- La model card no documenta la receta de merge ni los datos de entrenamiento, lo que dificulta la reproducibilidad.
- El repositorio ocupa 102 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- Longitud de contexto no confirmada: no asumir 32K u otro valor sin verificar en el modelo base.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/NQLSG-Qwen2.5-14B-MegaFusion-v9.4-Coder-GGUF
- Modelo base: https://huggingface.co/Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.4-Coder
- Version con imatrix: https://huggingface.co/mradermacher/NQLSG-Qwen2.5-14B-MegaFusion-v9.4-Coder-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#NQLSG-Qwen2.5-14B-MegaFusion-v9.4-Coder-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
