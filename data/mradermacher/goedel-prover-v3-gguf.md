# mradermacher/Goedel-Prover-V3-GGUF

## Resumen

Goedel-Prover-V3 es un modelo de lenguaje especializado en demostración automática de teoremas en Lean 4, desarrollado por PrincetonPLI (Princeton Programming Languages and Intelligence). El modelo original se distribuye bajo licencia Apache 2.0 y esta disenado para la formalización y demostración interactiva de teoremas matemáticos mediante un bucle de agente que interactúa con el comprobador Lean 4.

La versión aquí descrita es una cuantización GGUF estática realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base cuenta con aproximadamente 26.900 millones de parámetros (26,9B), lo que lo sitúa en la gama de modelos medianos-grandes, y esta entrenado específicamente sobre el dataset PrincetonPLI/Goedel-Prover-V3-train.

La relevancia de este modelo radica en su especialización: a diferencia de los modelos de propósito general, Goedel-Prover-V3 está optimizado para generar tácticas y pruebas válidas en Lean 4, lo que lo hace útil para investigación en matemáticas formales, verificación de software y automatización de pruebas. La disponibilidad de cuantizaciones GGUF facilita su despliegue en entornos sin GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en el modelo base PrincetonPLI/Goedel-Prover-V3; detalles especificos no disponibles) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. Se trata de un transformer de 26,9B parámetros, pero no se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni si emplea innovaciones como atención lineal o decodificación especulativa. El modelo está etiquetado como "agent" y "conversational", lo que sugiere que ha sido entrenado o ajustado para operar en un bucle de agente con Lean 4, generando pasos de prueba y recibiendo retroalimentación del comprobador.

El dataset de entrenamiento es PrincetonPLI/Goedel-Prover-V3-train, pero no se detalla su composición, número de tokens, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo con verificación formal. La model card del modelo base no está incluida en la información proporcionada, por lo que estos datos deben considerarse no disponibles. La cuantización GGUF realizada por mradermacher es estática (no imatrix), según se indica en la model card.

## Capacidades

- Generación de demostraciones formales en Lean 4: el modelo está especializado en producir tácticas y pruebas que el comprobador Lean 4 puede verificar.
- Razonamiento matemático formal: orientado a la resolución de teoremas y la formalización de enunciados.
- Operación como agente: etiquetado como "agent", lo que implica que puede integrarse en bucles multi-paso con retroalimentación del entorno (Lean 4).
- Conversación: etiquetado como "conversational", lo que sugiere soporte para interacción multi-turno.
- Soporte multimodal: la presencia de ficheros mmproj (multi-modal supplement) indica que el modelo base podría tener capacidades multimodales, aunque no se detalla su alcance.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Demostración automática de teoremas en Lean 4: el modelo genera tácticas y pruebas que se envían al comprobador Lean 4; si fallan, el bucle de agente reintenta con la retroalimentación. Es adecuado por su entrenamiento específico en Lean 4 y su etiqueta de agente.
- Asistencia a investigadores en matemáticas formales: dado un enunciado en Lean 4, el modelo propone una prueba inicial que el investigador puede refinar, acelerando la formalización de resultados.
- Verificación de software formal: integrado en pipelines de verificación donde se generan obligaciones de prueba en Lean 4 y el modelo intenta descargarlas automáticamente.
- Generación de lemas auxiliares: el modelo puede proponer lemas intermedios que faciliten la prueba de un teorema principal, actuando como asistente de demostración.
- Automatización de tareas de CI en proyectos Lean: ejecución del modelo en un contenedor con llama.cpp para intentar cerrar goals abiertos en un repositorio Lean 4 antes de la revisión humana.
- Educación en lógica y matemáticas formales: el modelo puede generar pruebas paso a paso que sirvan como material didáctico, aunque requiere supervisión por riesgo de alucinación.
- Prototipado rápido en entornos con hardware limitado: gracias a las cuantizaciones Q4_K_M (16,9 GB) y Q5_K_M (19,5 GB), puede ejecutarse en GPUs de consumo para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~11,2 GB
  - Q3_K_S: ~12,2 GB
  - Q3_K_M: ~13,6 GB
  - Q3_K_L: ~14,9 GB
  - Q4_K_S: ~15,7 GB
  - Q4_K_M: ~16,9 GB
  - Q5_K_S: ~18,8 GB
  - Q5_K_M: ~19,5 GB
  - Q6_K: ~22,2 GB
  - Q8_0: ~28,7 GB
  - mmproj (si se usa multimodal): ~0,7-1,0 GB adicionales
- GPU recomendadas: para Q8_0 se recomienda una GPU con 32 GB o más (A100 40GB, H100, RTX 5090). Para Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente. Para Q2_K y Q3_K_S, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4_K_M o superiores; en GPUs de 16 GB con Q3_K_M o Q4_K_S; en GPUs de 12 GB con Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). Para el modelo base en safetensors: vLLM, TGI, transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Goedel-Prover-V3 (este) | 26,9B | no disponible | Lean 4 / demostración formal | Apache 2.0 | GGUF, safetensors |
| DeepSeek-Prover-V2 | no disponible en la información | no disponible | Lean 4 / demostración formal | no disponible | no disponible |
| Kimina-Prover | no disponible en la información | no disponible | Lean 4 / demostración formal | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para Lean 4 y matemáticas formales; su rendimiento en tareas generales de lenguaje probablemente sea inferior al de modelos de propósito general del mismo tamaño.
- Idioma: solo soporta inglés según la model card, lo que limita su uso en entornos en castellano.
- Riesgo de alucinación: como todo modelo generativo, puede producir pruebas sintácticamente válidas pero semánticamente incorrectas; la verificación con Lean 4 es imprescindible.
- Contexto: no se ha especificado la longitud de contexto, lo que impide evaluar su idoneidad para teoremas con muchas definiciones previas.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M pueden degradar la calidad de las pruebas generadas; se recomienda Q4_K_M o superior para uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al autor original (PrincetonPLI) y al cuantizador (mradermacher).
- Sin datos de benchmarks: no hay evidencia publicada en la información disponible sobre su rendimiento en benchmarks estándar (MiniF2F, ProofNet, etc.), lo que dificulta la comparación objetiva.
- Dependencia de Lean 4: el modelo requiere un entorno Lean 4 configurado para el bucle de agente, lo que añade complejidad operativa.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/mradermacher/Goedel-Prover-V3-GGUF
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Dataset de entrenamiento: https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train
- Página de descargas del cuantizador: https://hf.tst.eu/model#Goedel-Prover-V3-GGUF
- Repositorio de peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
