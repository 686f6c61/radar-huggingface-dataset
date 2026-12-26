# mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF

## Resumen

Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de la familia Qwen4, con 56.376.690.560 parametros totales segun los metadatos del Hub y una nomenclatura que indica 35B de parametros totales y 3B activos. El modelo base es un merge de tipo delta-transplant etiquetado como "token-efficient", orientado a codigo y con soporte multimodal declarado en sus etiquetas.

El repositorio ofrece cuantizaciones estaticas en formato GGUF desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), ademas de dos ficheros mmproj (Q8_0 y f16) para el componente multimodal, y una variante con cuantizaciones ponderadas por imatrix en un repositorio hermano. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el modelo esta etiquetado unicamente para el idioma ingles.

La relevancia de esta ficha radica en que permite ejecutar en hardware local un modelo de gran tamano con aritmetica MoE y capacidad multimodal mediante llama.cpp u otros motores compatibles con GGUF. No se dispone de informacion publicada sobre la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de la familia Qwen4; tags: qwen4, qwen4_moe, moe |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B |
| Parametros activos | 3B (indicado en el nombre del modelo, sufijo A3B); no confirmado en metadatos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes ponderadas/imatrix en repositorio i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos (MoE) derivada de Qwen4, segun las etiquetas `qwen4` y `qwen4_moe`. La nomenclatura "A3B" apunta a aproximadamente 3.000 millones de parametros activos por token, lo que explica el interes en las cuantizaciones para inferencia local: el coste computacional por token seria el de un modelo de ~3B, mientras que el consumo de memoria corresponde a los ~35-56B de parametros almacenados. Los tags `merge` y `delta-transplant` indican que el checkpoint se ha construido mediante fusion de pesos y transplante de deltas sobre otro modelo, no mediante un entrenamiento completo desde cero.

Las etiquetas adicionales `thinkingcap`, `unbound`, `token-efficient`, `coding` y `multimodal` describen las capacidades previstas por el autor del merge: modo de razonamiento (probablemente mediante etiquetas think, no confirmadas en la informacion disponible), eficiencia de tokens, enfoque en codigo y soporte de entrada multimodal (los ficheros mmproj sugieren vision). No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco hay detalles sobre tecnicas de atencion, decodificacion especulativa o mecanismos de eficiencia distintos de la propia arquitectura MoE.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento en modo "thinking" (etiquetas think segun la etiqueta `thinkingcap`; su funcionamiento exacto no esta documentado).
- Generacion y asistencia en codigo (etiqueta `coding`).
- Entrada multimodal, probablemente vision, mediante los ficheros mmproj-Q8_0 y mmproj-f16 incluidos en el repositorio.
- Eficiencia de tokens (etiqueta `token-efficient`).
- Arquitectura MoE con activacion dispersa, lo que reduce el coste de inferencia por token.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles de forma explicita en la informacion proporcionada.
- Idiomas distintos del ingles: no declarados.

## Casos de uso

- Asistente de programacion en local: con cuantizaciones Q4_K_M (36,7 GB) o menores, el modelo puede ejecutarse en estaciones de trabajo con GPU de 48 GB o en configuraciones con descarga parcial a CPU, ofreciendo asistencia de codigo sin enviar datos a servicios externos.
- Analisis de imagenes en entornos con requisitos de privacidad: los ficheros mmproj permiten procesar imagenes junto al modelo de texto en llama.cpp, util para revision de capturas, diagramas o documentacion tecnica escaneada.
- Prototipado de aplicaciones conversacionales con el SDK de transformers o un servidor GGUF: la licencia Apache 2.0 y la disponibilidad de cuantizaciones de distintos tamanos facilitan validar ideas en un portatil con 32 GB de RAM usando Q3_K_M (29,6 GB) o Q4_K_S (35,3 GB).
- Procesamiento de codigo en pipelines internos: el sesgo hacia codigo y la eficiencia MoE lo hacen adecuado para tareas de generacion de tests, resumen de diffs o documentacion de funciones en repositorios privados.
- Educacion y experimentacion con modelos MoE: investigadores pueden comparar el comportamiento de variantes cuantizadas a distinta profundidad (Q2_K frente a Q8_0) para estudiar el impacto de la cuantizacion en tareas de razonamiento.
- Entorno de desarrollo sin conexion: en escenarios de redes aisladas, el despliegue con llama.cpp y los GGUF permite disponer de un asistente conversacional local sin dependencia de APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del fichero GGUF mas la caché KV. Orientativamente: Q2_K ~26 GB, Q3_K_S ~28 GB, Q4_K_S ~35 GB, Q4_K_M ~37 GB, Q5_K_M ~42 GB, Q6_K ~52 GB, Q8_0 ~60 GB. A estos valores hay que anadir 1 GB si se carga el mmproj f16 o 0,7 GB con mmproj Q8_0.
- GPU recomendadas: para Q4_K_M en su totalidad, A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB cumplen sin problemas; en GPUs de 24 GB (RTX 4090) o de 32 GB solo caben parcialmente, con descarga de capas a CPU (offload).
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) ejecutando cuantizaciones Q2_K o Q3_K_S con offload parcial a RAM; en equipos con 64 GB o 128 GB de RAM y GPU de 24 GB la ejecucion completa es viable con llama.cpp.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF y de mmproj), Ollama, LM Studio, kobold.cpp y otros motores compatibles con GGUF. vLLM y TGI requieren conversion a safetensors del modelo base; no se documenta compatibilidad directa con GGUF en la informacion proporcionada.
- Latencia y throughput: no disponible. Dado que el modelo activa ~3B parametros por token, el throughput deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF | ~35B totales (56,38B en metadatos), 3B activos | no disponible | Apache 2.0 | GGUF | Merge MoE con multimodal y foco en codigo |
| Qwen4 MoE de referencia | no disponible | no disponible | no disponible | safetensors/GGUF | No hay datos de la familia base en la informacion proporcionada |
| Alternativas Qwen2.5-MoE / Qwen3-MoE | no disponible | no disponible | no disponible | safetensors/GGUF | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de una comparativa cuantitativa fiable con otros modelos de la misma categoria porque la informacion proporcionada no incluye benchmarks ni detalles de los modelos de referencia. Las filas anteriores se incluyen solo como contexto; los datos de las alternativas figuran como no disponibles.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente como ingles; no hay datos que confirmen calidad en castellano u otros idiomas.
- Alucinacion: no existen benchmarks ni evaluaciones publicadas en la informacion disponible; el riesgo de alucinacion no esta cuantificado.
- Procedencia del checkpoint: se trata de un merge delta-transplant de un modelo cuantizado; no se documentan los datos de entrenamiento ni las evaluaciones, lo que dificulta auditar su comportamiento.
- Metadatos contradictorios en parametros: el nombre del modelo indica 35B totales/3B activos pero los metadatos del Hub reflejan 56.376.690.560 parametros; conviene verificar la arquitectura antes de dimensionar infraestructura.
- Multimodalidad: aunque se incluyen ficheros mmproj, no se documenta que tipo de modalidad (imagen, audio) ni su calidad.
- Modo thinking: la etiqueta `thinkingcap` sugiere funcionalidad de razonamiento, pero no hay documentacion sobre su activacion ni sobre su impacto en latencia y tokens consumidos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del repositorio SharkQuant por si imponen restricciones adicionales.
- Produccion: no hay datos de estabilidad, contexto maximo efectivo ni evaluaciones de seguridad; no se recomienda uso en produccion sin pruebas propias.
- Tamano del repositorio: 413 GB, lo que implica descargar cuantizaciones concretas en lugar del repositorio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF
- Pagina de descarga y vision general: https://hf.tst.eu/model#Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico de perplexidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
