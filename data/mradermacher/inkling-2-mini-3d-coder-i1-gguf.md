# mradermacher/Inkling-2-Mini-3D-Coder-i1-GGUF

## Resumen

Inkling-2-Mini-3D-Coder es un modelo de lenguaje especializado en la generación de código Three.js y escenas 3D, desarrollado originalmente por el usuario ccore y publicado en Hugging Face. El repositorio que nos ocupa, mradermacher/Inkling-2-Mini-3D-Coder-i1-GGUF, es una cuantización GGUF realizada por mradermacher a partir del modelo base ccore/Inkling-2-Mini-3D-Coder, empleando el método i1 (imatrix) para producir versiones comprimidas que puedan ejecutarse en hardware de consumo. El modelo cuenta con 26.070.385.152 parámetros (aproximadamente 26.000 millones) según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0.

El modelo está orientado a una tarea muy concreta: transformar descripciones en lenguaje natural en código JavaScript/Three.js que genere escenas 3D funcionales. Para ello se ha afinado (fine-tuning) el modelo base con LoRA sobre los datasets ccore/ThreeJS-3D-Scenes y ccore/ThreeJS-3D-Scenes-v2, ambos centrados en pares de instrucciones y escenas 3D en Three.js. La model card indica además que se trata de un modelo de visión, ya que menciona la existencia de ficheros mmproj (proyector multimodal) en el repositorio estático.

La relevancia de esta ficha radica en que el repositorio GGUF acumula casi 6.000 descargas y ofrece un abanico amplio de cuantizaciones (desde IQ1_S de 8,7 GB hasta Q6_K de 23,6 GB), lo que permite desplegar un modelo de 26.000 millones de parámetros en GPUs de consumo. Sin embargo, la información pública disponible es escasa: no se detallan la longitud de contexto, la composición exacta del dataset ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica la variante exacta; el modelo base usa transformers) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; también existen cuantizaciones estáticas en el repositorio hermano |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base ccore/Inkling-2-Mini-3D-Coder es un transformer de aproximadamente 26.000 millones de parámetros, afinado mediante LoRA sobre los datasets ccore/ThreeJS-3D-Scenes y ccore/ThreeJS-3D-Scenes-v2. Estos datasets contienen pares de instrucciones y código Three.js para generar escenas 3D, lo que explica la especialización del modelo en generación de código 3D. La model card del repositorio GGUF no detalla el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO.

La model card indica que se trata de un modelo de visión, ya que menciona que los ficheros mmproj (proyector multimodal) estarán en el repositorio estático (mradermacher/Inkling-2-Mini-3D-Coder-GGUF). No obstante, no se especifica la arquitectura del codificador visual ni el número de tokens de contexto. La cuantización i1 emplea ficheros imatrix para ponderar la importancia de los tensores durante la compresión, lo que según el autor mejora la calidad frente a cuantizaciones estáticas de tamaño similar (por ejemplo, IQ3_S "beats Q3_K*").

## Capacidades

- Generación de código Three.js: el modelo está especializado en producir código JavaScript que construye escenas 3D con la librería Three.js, incluyendo geometrías, materiales, luces y cámaras.
- Generación de escenas 3D a partir de descripciones en lenguaje natural: traduce instrucciones textuales en código ejecutable para renderizado 3D.
- Capacidades de visión: la model card indica que es un modelo de visión y que los ficheros mmproj están disponibles en el repositorio estático, lo que sugiere soporte para entrada de imágenes (no se detalla el alcance).
- Conversacional: la etiqueta "conversational" en los tags indica que el modelo puede mantener diálogos multi-turno.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidad especial: etiquetas think no mencionadas en la model card.

## Casos de uso

- Generación automática de escenas 3D para prototipado web: un desarrollador describe una escena (por ejemplo, "una habitación con una mesa y una lámpara") y el modelo genera el código Three.js correspondiente, que se inserta directamente en una página web para visualización rápida.
- Educación en gráficos 3D: el modelo puede actuar como tutor generando ejemplos de código Three.js a partir de explicaciones en lenguaje natural, útil en cursos de computación gráfica.
- Integración en editores de código con asistencia 3D: mediante el formato GGUF, el modelo puede desplegarse en herramientas locales (por ejemplo, con llama.cpp) para autocompletar o generar fragmentos de código Three.js dentro de un IDE.
- Generación de contenido para configuradores de producto: crear escenas 3D interactivas de productos (muebles, vehículos) a partir de descripciones textuales, reduciendo el trabajo manual de modelado.
- Creación de demos y prototipos de realidad aumentada/web: el código Three.js generado puede servir como base para experiencias 3D en navegador, aprovechando la naturaleza web de la librería.
- Automatización de pruebas de renderizado: generar variaciones de escenas 3D mediante instrucciones para probar pipelines de renderizado o motores de física en entornos de desarrollo.
- Asistencia en docencia de programación gráfica: los estudiantes pueden solicitar ejemplos de código Three.js y el modelo responde con implementaciones concretas, gracias a su especialización en el dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Las versiones más pequeñas (i1-IQ1_S, 8,7 GB; i1-IQ2_XXS, 9,7 GB) requieren aproximadamente 10-12 GB de VRAM; las intermedias (i1-Q4_K_M, 17,6 GB; i1-Q5_K_M, 20,0 GB) requieren 20-24 GB; la más grande (i1-Q6_K, 23,6 GB) requiere alrededor de 24-28 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores se recomiendan GPUs con 24 GB o más (RTX 3090, RTX 4090, A100 40 GB, H100). Para cuantizaciones IQ2/IQ3 puede bastar con GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080).
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones IQ1_S (8,7 GB) e IQ2_XXS (9,7 GB) caben en GPUs de 12 GB como la RTX 3060 o la RTX 4070; las cuantizaciones Q4_K_M (17,6 GB) caben en GPUs de 24 GB como la RTX 3090 o la RTX 4090.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). El modelo base también puede ejecutarse con transformers.
- Latencia y throughput estimados: no disponible (no se proporcionan datos).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Se puede señalar que, dentro del ecosistema de modelos especializados en generación de código 3D, no se han identificado alternativas directas en la documentación disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini-3D-Coder (este) | 26,07 mil millones | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado únicamente en inglés y en el dominio de Three.js, puede presentar sesgos hacia patrones de código y escenas típicas de los datasets de entrenamiento.
- Riesgo de alucinación: como todo modelo generativo, puede producir código Three.js sintácticamente plausible pero funcionalmente incorrecto o con APIs inexistentes; se recomienda validación y pruebas del código generado.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés según la etiqueta de idioma; no se especifica la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas. El uso en otros idiomas puede degradar la calidad.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y se indique los cambios. No obstante, el modelo base y los datasets subyacentes podrían tener sus propias condiciones que conviene verificar.
- Caveats para producción: la cuantización i1 puede degradar la calidad en las versiones más agresivas (IQ1_S, IQ2_XXS); el autor advierte que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality". Para producción se recomienda Q4_K_M o superior. Además, el modelo está especializado en un dominio muy concreto (Three.js), por lo que su rendimiento en tareas generales de código o razonamiento no está documentado.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/Inkling-2-Mini-3D-Coder-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Inkling-2-Mini-3D-Coder-GGUF
- Modelo base: https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder
- Página de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-3D-Coder-i1-GGUF
- Dataset ThreeJS-3D-Scenes: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Dataset ThreeJS-3D-Scenes-v2: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
