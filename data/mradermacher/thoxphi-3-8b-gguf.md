# mradermacher/ThoxPhi-3.8B-GGUF

## Resumen

ThoxPhi-3.8B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo ThoxPhi-3.8B, un modelo de lenguaje de 3.836.021.856 parametros (~3,8B) desarrollado por Thox-ai y cuantizado por mradermacher. Se trata de un modelo afinado mediante SFT (supervised fine-tuning) sobre el dataset Thox-ai/thox-factory-sft-v5 y derivado de la familia Phi, orientado a despliegue local y edge AI, con soporte para Ollama y llama.cpp.

La relevancia de esta publicacion radica en que ofrece 12 variantes de cuantizacion que van desde 1,8 GB (Q2_K) hasta 7,8 GB (f16), lo que permite ejecutar el modelo en hardware muy modesto, incluidos equipos de consumo, manteniendo la licencia MIT del modelo base. El repositorio acumula 2.675 descargas y esta etiquetado como compatible con endpoints, conversacional y local-first.

Al estar distribuido unicamente en ingles y sin datos publicados de benchmarks, su utilidad principal es la experimentacion local y el prototipado en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi; detalles concretos no disponibles) |
| Parametros totales | 3.836.021.856 (~3,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers) |

## Arquitectura y entrenamiento

El modelo base ThoxPhi-3.8B pertenece a la familia Phi, lo que implica una arquitectura transformer densa de aproximadamente 3,8B de parametros. El modelo ha sido afinado mediante SFT sobre el dataset Thox-ai/thox-factory-sft-v5 y publicado como modelo fusionado (merged). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion de esta publicacion es exclusivamente la cuantizacion: mradermacher ha generado 12 variantes GGUF estaticas (convert_type: hf) con distintos niveles de precision, desde Q2_K hasta f16, e indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (ThoxPhi-3.8B-i1-GGUF). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational).
- Razonamiento y generacion de codigo: capacidades esperables en la familia Phi, aunque no documentadas explicitamente en la informacion disponible.
- Despliegue local y edge AI: etiquetas edge-ai, local-first y ollama.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Prototipado local en equipos de consumo: la variante Q4_K_M (2,6 GB) permite ejecutar el modelo en portatiles con 8 GB de RAM mediante llama.cpp u Ollama, ideal para pruebas rapidas de prompts y flujos conversacionales sin depender de la nube.
- Asistentes conversacionales en ingles para entornos sin conectividad: el modelo puede desplegarse en dispositivos edge (Raspberry Pi con 8 GB, mini-PC) usando Q3_K_M o IQ4_XS, ofreciendo respuestas en ingles sin enviar datos a servidores externos.
- Generacion de texto en pipelines de automatizacion: al ser compatible con endpoints y con licencia MIT, puede integrarse en servicios internos que necesiten completar o resumir texto en ingles con coste cero de licencia.
- Experimentacion academica con cuantizacion: las 12 variantes permiten estudiar el impacto de la precision (Q2_K a f16) en la calidad de salida, util para investigaciones sobre compresion de modelos.
- Educacion y demostraciones: el tamano reducido (1,8-4,2 GB) facilita su inclusion en talleres y cursos sobre IA local, donde los asistentes pueden descargar y ejecutar el modelo en su propio hardware.
- Evaluacion comparativa de modelos Phi: al derivar de la familia Phi y estar disponible en GGUF, sirve como punto de referencia para comparar el rendimiento de afinados SFT frente a los modelos Phi originales en tareas de generacion de texto en ingles.
- Integracion en aplicaciones de escritorio: mediante Ollama, el modelo puede incrustarse en herramientas de escritorio que requieran un asistente de texto en ingles sin dependencias de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB (Q2_K) hasta 4,2 GB (Q8_0); f16 requiere ~7,8 GB. Con overhead de contexto, se recomienda sumar 1-2 GB adicionales.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutar las variantes Q4_K_M a Q8_0 con holgura; A100 y H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y en iGPU con memoria unificada suficiente. La variante Q4_K_S (2,4 GB) es la recomendada por el autor como "fast, recommended".
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama), y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxPhi-3.8B-GGUF | ~3,8B | No disponible | MIT | GGUF | 12 cuantizaciones, solo ingles |
| Phi-3-mini (Microsoft) | ~3,8B | 4K/128K (segun variante) | MIT | safetensors, GGUF | Modelo original de la familia Phi; benchmarks publicados |
| Llama-3.2-3B | ~3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Multilingue, benchmarks publicados |
| Qwen2.5-3B | ~3,1B | 32K | Apache 2.0 | safetensors, GGUF | Multilingue, benchmarks publicados |

Nota: los datos de los modelos comparables provienen de conocimiento general de la familia; la informacion proporcionada no incluye comparativas directas con ThoxPhi-3.8B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un afinado SFT sobre datos no documentados, pueden heredarse sesgos del dataset thox-factory-sft-v5.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, el riesgo es desconocido.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene verificar la licencia del modelo base Thox-ai/ThoxPhi-3.8B y del dataset de entrenamiento.
- Caveats para produccion: ausencia de benchmarks publicados, de documentacion sobre tool calling y de informacion sobre el proceso de entrenamiento; las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad. El autor marca Q3_K_M como "lower quality" y f16 como "overkill".
- El repositorio ocupa 35,6 GB en total, aunque cada archivo individual es mucho menor; es necesario descargar solo la variante deseada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ThoxPhi-3.8B-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxPhi-3.8B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ThoxPhi-3.8B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#ThoxPhi-3.8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
