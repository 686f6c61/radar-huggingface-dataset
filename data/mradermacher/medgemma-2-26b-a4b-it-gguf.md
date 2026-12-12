# mradermacher/medgemma-2-26B-A4B-it-GGUF

## Resumen

`mradermacher/medgemma-2-26B-A4B-it-GGUF` es una cuantizacion estatica en formato GGUF del modelo `google/medgemma-2-26B-A4B-it`, un modelo medico conversacional desarrollado por Google dentro de su familia MedGemma. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 25.233.142.046 parametros totales y la designacion "A4B" en el nombre sugiere aproximadamente 4.000 millones de parametros activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano. Este repositorio concreto lo mantiene mradermacher y ofrece unicamente los pesos cuantizados, no el modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo medico de gran tamano en hardware mas modesto gracias a las cuantizaciones GGUF, que van desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), ademas de un modulo multimodal `mmproj` para el procesamiento de imagenes. El modelo esta orientado a tareas de salud y su licencia, `health-ai-developer-foundations`, impone condiciones especificas para uso comercial y clinico.

La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada: la model card del cuantizador es puramente tecnica sobre el proceso de cuantizacion y no reproduce la ficha del modelo original. Por tanto, varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la designacion "A4B" del nombre; detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (25,2 mil millones) |
| Parametros activos | aproximadamente 4 mil millones (inferido de "A4B"); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; modulo multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (terminos en developers.google.com) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo base es `google/medgemma-2-26B-A4B-it`, un modelo de la familia MedGemma orientado al dominio medico. La designacion "26B-A4B" indica una arquitectura de mezcla de expertos con 25,2 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, lo que permite un throughput mas alto que un modelo denso equivalente a costa de mayor complejidad de despliegue. El sufijo "it" indica que esta ajustado para seguir instrucciones (instruction-tuned).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada. La presencia de un modulo `mmproj` en el repositorio confirma capacidades multimodales (procesamiento de imagenes) en el modelo base. Este repositorio es una cuantizacion estatica generada con llama.cpp, con versiones imatrix disponibles en `mradermacher/medgemma-2-26B-A4B-it-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional en ingles orientada al dominio medico.
- Procesamiento de imagenes mediante el modulo multimodal `mmproj` (Q8_0 o f16), lo que sugiere capacidad de analisis de imagenes clinicas.
- Ajuste para seguir instrucciones (variante "it").
- Razonamiento y respuesta multi-turno, segun el tag `conversational`.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistencia clinica documental: el modelo puede resumir y estructurar informes medicos en ingles, aprovechando su ajuste al dominio sanitario para manejar terminologia especializada.
- Analisis de imagenes medicas: con el modulo `mmproj` cargado, permite describir o interpretar imagenes clinicas en flujos de triaje o preanalisis, siempre con supervision profesional.
- Formacion medica: generacion de explicaciones y material didactico en ingles sobre conceptos clinicos, con la ventaja de un vocabulario tecnico especializado.
- Investigacion biomedica: extraccion y sintesis de informacion de literatura cientifica en ingles dentro de pipelines de revision asistida.
- Despliegue local en entornos con requisitos de privacidad: las cuantizaciones Q4_K_S (15,6 GB) y Q4_K_M (16,9 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo alta, manteniendo los datos de pacientes en infraestructura propia.
- Prototipado de asistentes sanitarios: la compatibilidad con endpoints y el formato GGUF facilitan integrar el modelo en aplicaciones de chat mediante llama.cpp u Ollama antes de escalar a infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite medir el equilibrio entre calidad y VRAM en un caso de uso medico concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~10,7 GB; Q3_K_S ~12,3 GB; IQ4_XS ~14,2 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB; Q5_K_M ~19,2 GB; Q6_K ~22,7 GB; Q8_0 ~27,0 GB. Anadir ~0,9-1,3 GB si se carga el modulo multimodal.
- GPU recomendadas: para Q8_0, GPU de 32 GB o mas (A100 40 GB, H100, RTX 5090); para Q4_K_M, GPU de 24 GB (RTX 4090, RTX 3090, A10G); para Q2_K, GPU de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB con Q2_K o Q3_K_S, con margen ajustado para el contexto.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints; vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles. Al ser MoE con ~4 mil millones de parametros activos, se espera un throughput notablemente superior al de un modelo denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it (este, GGUF) | 25,2B totales, ~4B activos | no disponible | health-ai-developer-foundations | GGUF | Dominio medico, multimodal |
| google/medgemma-2-26B-A4B-it | 25,2B totales, ~4B activos | no disponible | health-ai-developer-foundations | safetensors | Modelo base original |
| mradermacher/medgemma-2-26B-A4B-it-i1-GGUF | 25,2B totales, ~4B activos | no disponible | health-ai-developer-foundations | GGUF (imatrix) | Variante con cuantizacion ponderada |

No se dispone de datos de rendimiento comparativo con otros modelos medicos (Med-PaLM, Meditron, BioMistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en dominio medico: no debe usarse como sustituto del criterio clinico profesional; las salidas pueden contener errores con consecuencias sanitarias.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion en este repositorio; en dominio medico el riesgo es especialmente critico.
- Solo soporta ingles; no se declaran capacidades multilingues.
- La licencia `health-ai-developer-foundations` impone condiciones especificas para uso comercial y sanitario; es imprescindible revisar los terminos enlazados antes de cualquier despliegue en produccion.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar la precision en tareas clinicas; se recomienda Q5_K_M o superior para uso sensible.
- El repositorio solo contiene pesos cuantizados; no incluye codigo de inferencia ni garantias del autor original.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#medgemma-2-26B-A4B-it-GGUF
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
