# mradermacher/aadesh-qwen3.5-4b-GGUF

## Resumen

aadesh-qwen3.5-4b es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en robótica y seguridad de robots, desarrollado por prabhsurat y publicado originalmente en Hugging Face. La versión aquí descrita es una recuantización a formato GGUF realizada por mradermacher, que facilita su despliegue en entornos de inferencia locales mediante llama.cpp y herramientas compatibles. El modelo se construye sobre una base Qwen3.5 y se ajusta mediante LoRA para tareas de seguridad robótica, con especial atención al multilingüismo y al code-mixing entre inglés e hindi (hinglish).

El modelo aborda un nicho concreto: la generación de respuestas y evaluaciones relacionadas con la seguridad en sistemas robóticos, incluyendo el contexto multilingüe de la India (inglés, hindi, panyabí, tamil y bengalí). Su pipeline declarado es "robotics", y los tags incluyen robot-safety, hinglish, code-mixing, indic, lora y autoscientist, lo que sugiere un uso orientado a la investigación y a la experimentación más que a un despliegue generalista.

La relevancia de esta ficha radica en que se trata de una recuantización GGUF de un modelo pequeño (4B), lo que permite ejecutarlo en hardware de consumo, pero con un propósito muy especializado y con información pública limitada sobre arquitectura detallada, datos de entrenamiento y benchmarks. La licencia Apache 2.0 facilita su uso comercial, aunque las capacidades reales del modelo no están documentadas con métricas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, según el nombre del modelo); detalles no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj-f16 y mmproj-Q8_0 (suplemento multimodal) |
| Idiomas soportados | en, hi, pa, ta, bn |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (recuantización); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo base es prabhsurat/aadesh-qwen3.5-4b, cuyo nombre sugiere una derivación de la familia Qwen3.5. El ajuste se realizó mediante LoRA (tag "lora") sobre dicha base, orientado a tareas de seguridad robótica (robot-safety) y con soporte para code-mixing hinglish e idiomas índicos. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La recuantización GGUF realizada por mradermacher incluye un suplemento multimodal (mmproj), lo que indica que el modelo base podría tener capacidades de visión, aunque no se confirma en la documentación. Los cuants son estáticos (no ponderados/imatrix), según indica el autor, y se ofrecen en múltiples niveles de calidad y tamaño, desde Q2_K (2,1 GB) hasta f16 (8,5 GB).

## Capacidades

- Generación de texto conversacional en inglés, hindi, panyabí, tamil y bengalí.
- Procesamiento de code-mixing hinglish (mezcla de inglés e hindi), relevante para contextos multilingües de la India.
- Enfoque especializado en robótica y seguridad de robots (robot-safety), según los tags y el pipeline declarado.
- Posible soporte multimodal gracias a los archivos mmproj incluidos en la recuantización (no confirmado explícitamente).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de políticas de seguridad en robots: el modelo puede generar y revisar descripciones de escenarios de riesgo en entornos robóticos, aprovechando su ajuste específico en robot-safety para asistir en la redacción de protocolos y comprobaciones.
- Asistencia multilingüe en contextos índicos: gracias a su soporte de hindi, panyabí, tamil y bengalí, puede emplearse para generar instrucciones o documentación técnica para operadores que trabajan en varios idiomas.
- Procesamiento de conversaciones hinglish: útil en centros de soporte o interfaces de voz donde los usuarios mezclan inglés e hindi, un caso frecuente en la India.
- Prototipado de asistentes para investigación robótica: al ser un modelo de 4B en GGUF, se puede desplegar en estaciones de trabajo para experimentar con diálogos técnicos sin depender de infraestructura en la nube.
- Generación de documentación técnica de seguridad: el modelo puede redactar borradores de manuales o checklists de seguridad para sistemas robóticos, que luego un experto revisa.
- Experimentación académica en code-mixing: investigadores pueden usar el modelo para estudiar cómo los LLM pequeños manejan la mezcla de idiomas en dominios técnicos.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M (2,8 GB) permite ejecutar el modelo en portátiles o dispositivos edge para tareas de asistencia textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (2,8 GB de pesos) más overhead de contexto; alrededor de 4,5-5 GB con Q8_0 (4,6 GB); unos 8,5-9 GB con f16.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (mediante importación de GGUF), LM Studio, y servidores compatibles con GGUF; el formato original en safetensors puede usarse con transformers y vLLM/TGI si se dispone del modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| aadesh-qwen3.5-4b (este) | 4,2B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en robot-safety y multilingüe índico |
| Qwen2.5-3B / Qwen3-4B (referencia de familia) | 3-4B | variable según versión | Apache 2.0 (mayoría) | safetensors, GGUF | Base generalista; no especializado en robótica |
| Llama 3.2 3B | 3,2B | 128k (según versión) | Llama 3.2 Community License | safetensors, GGUF | Generalista multilingüe; licencia con restricciones |
| Phi-3.5-mini | 3,8B | 128k | MIT | safetensors, GGUF | Generalista; buen rendimiento en razonamiento |

La comparación directa es limitada porque no hay benchmarks publicados para este modelo. Los alternativos son generalistas y no cubren el nicho de seguridad robótica ni el code-mixing hinglish.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas de robótica o multilingües no está cuantificado.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en dominios técnicos especializados como la seguridad robótica.
- La longitud de contexto no está documentada; no se debe asumir una ventana amplia.
- El soporte de idiomas se limita a en, hi, pa, ta y bn; no se garantiza un buen rendimiento en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de ajuste podrían tener condiciones adicionales no documentadas.
- Los cuants son estáticos (no imatrix), lo que puede implicar una pérdida de calidad algo mayor en cuantizaciones bajas (Q2_K, Q3_K_S).
- El pipeline "robotics" y los tags sugieren un uso experimental; no hay evidencia de validación en producción.
- La fecha de creación del repositorio (2026-12-08) es futura respecto a la información habitual, lo que puede indicar metadatos inconsistentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/aadesh-qwen3.5-4b-GGUF
- Modelo base: https://huggingface.co/prabhsurat/aadesh-qwen3.5-4b
- Página de descargas del autor: https://hf.tst.eu/model#aadesh-qwen3.5-4b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de comparación de cuants: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
