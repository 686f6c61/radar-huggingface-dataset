# mradermacher/Goedel-Prover-V3-GGUF

## Resumen

Goedel-Prover-V3 es un modelo especializado en demostración automática de teoremas en Lean 4, desarrollado originalmente por PrincetonPLI. Esta ficha cubre la versión cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y entornos compatibles con GGUF. El modelo base cuenta con 26.895.998.464 parámetros (aproximadamente 26,9 mil millones) y está diseñado específicamente para la generación de pruebas formales verificables en el asistente de demostración Lean 4.

A diferencia de los modelos de propósito general, Goedel-Prover-V3 está entrenado para producir tácticas y términos Lean 4 correctos sintácticamente y verificables por el kernel de Lean, lo que lo convierte en una herramienta para pipelines de verificación formal, investigación en matemáticas asistidas por ordenador y agentes que resuelven objetivos de demostración de forma iterativa. Su licencia Apache 2.0 facilita su integración en entornos comerciales y académicos sin restricciones de uso.

La relevancia de esta versión GGUF radica en que democratiza el acceso al modelo: los cuantizados incluidos van desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), lo que permite desplegarlo en GPUs de consumo con 12-24 GB de VRAM, algo imposible con los pesos completos en bf16/f16. El modelo se distribuye únicamente en inglés y está etiquetado como conversacional y compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no especificados en la información proporcionada) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizados); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos específicos en la información proporcionada. El modelo base PrincetonPLI/Goedel-Prover-V3 es un transformer de aproximadamente 26,9 mil millones de parámetros, especializado en Lean 4. El repositorio GGUF incluye archivos `mmproj` (multi-modal supplement), lo que sugiere que el modelo base incorpora algún componente multimodal, aunque la naturaleza exacta de dicha modalidad no se documenta en la model card disponible.

El conjunto de datos de entrenamiento referenciado es `PrincetonPLI/Goedel-Prover-V3-train`, pero no se especifican en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otros métodos de alineación. La model card del cuantizado no incluye detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal. Los cuantizados son estáticos (no ponderados por imatrix), según indica el autor.

## Capacidades

- Generación de demostraciones formales en Lean 4: produce tácticas y términos verificables por el kernel de Lean.
- Razonamiento matemático formal orientado a la resolución de objetivos de demostración.
- Modo agente: etiquetado como "agent", lo que sugiere capacidad de interacción iterativa con un entorno de verificación.
- Capacidad conversacional (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte multimodal potencial: la presencia de archivos `mmproj` indica algún tipo de entrada multimodal, aunque no se detalla su alcance.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Verificación formal de teoremas matemáticos: el modelo genera pruebas en Lean 4 que pueden comprobarse automáticamente con el kernel, integrándose en flujos de trabajo de matemáticas asistidas por ordenador.
- Investigación en demostración automática: sirve como base para experimentos en generación de pruebas y búsqueda de tácticas dentro de entornos Lean.
- Agentes de resolución de objetivos: al estar etiquetado como agente, puede emplearse en bucles de interacción donde propone tácticas, recibe el estado del objetivo y continúa hasta cerrar la demostración.
- Formación y docencia en lógica formal: permite generar ejemplos de demostraciones verificables para materiales educativos, con la ventaja de que la corrección es comprobable mecánicamente.
- Integración en pipelines de CI para verificación de pruebas: dado su formato GGUF y compatibilidad con llama.cpp, puede desplegarse en servidores modestos para validar automáticamente pruebas generadas por otros sistemas.
- Prototipado en hardware de consumo: los cuantizados Q4_K_M (16,9 GB) y Q5_K_M (19,5 GB) permiten experimentar localmente en GPUs de 24 GB sin necesidad de infraestructura de datacenter.
- Generación de borradores de pruebas para revisión humana: el modelo produce candidatos de demostración que un matemático puede revisar y refinar, acelerando el proceso de formalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~11,2 GB; Q3_K_S ~12,2 GB; Q4_K_S ~15,7 GB; Q4_K_M ~16,9 GB; Q5_K_M ~19,5 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB. Añadir margen para el contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) similar; A100/H100 para Q8_0 o para mayor contexto y throughput.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) hasta Q5_K_M en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y entornos compatibles con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Goedel-Prover-V3 (esta ficha, GGUF) | ~26,9 mil M | no disponible | Apache 2.0 | GGUF | Especializado en Lean 4, cuantizado por mradermacher |
| Goedel-Prover-V3 (modelo base) | ~26,9 mil M | no disponible | Apache 2.0 | safetensors | Pesos originales en PrincetonPLI |
| Otros demostradores formales (p. ej. DeepSeek-Prover, Kimina-Prover) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para Lean 4 y matemáticas formales; su rendimiento en tareas generales de texto no está documentado y probablemente sea limitado.
- Idioma: solo inglés según la etiqueta de idioma; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede producir demostraciones sintácticamente plausibles pero inválidas; la verificación con el kernel de Lean es imprescindible en producción.
- Cuantizados estáticos: el autor indica que no hay cuantizados ponderados por imatrix, lo que puede suponer una ligera pérdida de calidad frente a alternativas ponderadas.
- Contexto: no se especifica la longitud de contexto, lo que dificulta planificar despliegues con objetivos de demostración extensos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base original por si hubiera condiciones adicionales no reflejadas en la model card del cuantizado.
- Ausencia de benchmarks: no hay datos publicados de rendimiento en la información disponible, por lo que la evaluación debe hacerse empíricamente antes de adoptarlo en producción.
- Repositorio de gran tamaño (189,8 GB) con múltiples cuantizados; la descarga selectiva del archivo GGUF deseado es necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Goedel-Prover-V3-GGUF
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Dataset de entrenamiento: https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train
- Página de descargas del autor: https://hf.tst.eu/model#Goedel-Prover-V3-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes del cuantizador: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
