# mradermacher/Inkling-2-Mini-3D-Coder-GGUF

## Resumen
Inkling-2-Mini-3D-Coder es un modelo de lenguaje especializado en la generación de código Three.js para la creación de escenas 3D, desarrollado originalmente por el usuario ccore y publicado en Hugging Face. La versión aquí documentada es la cuantización GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, reduciendo el peso desde los aproximadamente 26.000 millones de parámetros del modelo original hasta ficheros de entre 11 GB y 28 GB según el nivel de cuantización.

El modelo parte de una arquitectura transformer de 26.070.385.152 parámetros (dato real de safetensors) y ha sido afinado mediante LoRA sobre los datasets ccore/ThreeJS-3D-Scenes y ccore/ThreeJS-3D-Scenes-v2, lo que lo orienta específicamente a la producción de código JavaScript con la librería Three.js para construir escenas tridimensionales. Su licencia Apache 2.0 facilita el uso comercial y la integración en flujos de trabajo de desarrollo.

La relevancia de esta ficha radica en que combina un modelo base de gran tamano con cuantizaciones GGUF listas para desplegar en entornos locales, algo especialmente útil para equipos que necesitan generar código 3D sin depender de APIs externas. No obstante, la información pública disponible es limitada: no se detallan benchmarks, contexto máximo ni composición exacta del dataset de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ccore/Inkling-2-Mini-3D-Coder, afinado con LoRA) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer de aproximadamente 26.000 millones de parámetros, derivado del modelo base ccore/Inkling-2-Mini-3D-Coder, que a su vez fue afinado mediante LoRA sobre los datasets ccore/ThreeJS-3D-Scenes y ccore/ThreeJS-3D-Scenes-v2. La especialización se orienta a la generación de código Three.js para escenas 3D, por lo que el corpus de entrenamiento presumiblemente contiene pares de instrucciones y código JavaScript con la API de Three.js, aunque la model card no detalla el número de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

La versión documentada es una cuantización estática generada por mradermacher con la herramienta de conversión a GGUF (convert_type: hf, output_tensor_quantised: 1). Se ofrecen también ficheros mmproj (Q8_0 y f16) que actúan como suplemento multimodal, lo que sugiere que el modelo base podría tener capacidades de visión, aunque no se especifica su uso concreto. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de código Three.js para construir escenas 3D (geometrías, materiales, luces, cámaras, animaciones).
- Generación de texto y código en inglés, orientada a tareas de programación.
- Posible soporte multimodal a través de los ficheros mmproj incluidos (no detallado en la model card).
- Conversación multi-turno (etiqueta "conversational" en los tags del repositorio).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso
- Generación de prototipos de escenas 3D en Three.js: el modelo produce código JavaScript listo para pegar en un proyecto web, acelerando la creación de maquetas de visualización 3D.
- Asistencia en el desarrollo de visores 3D para e-commerce: se le puede pedir que genere escenas con modelos, iluminación y controles de órbita para integrar en una tienda online.
- Educación y aprendizaje de Three.js: sirve como generador de ejemplos comentados que ayudan a entender la API de la librería.
- Automatización de tareas repetitivas de modelado de escenas: creación de grids, entornos y configuraciones de cámara mediante prompts descriptivos.
- Integración en pipelines de CI/CD para generar escenas de prueba: al ser GGUF, puede ejecutarse en servidores sin GPU dedicada con llama.cpp y producir fixtures de código Three.js.
- Despliegue local en estaciones de trabajo de desarrolladores: las cuantizaciones Q4_K_M (17,6 GB) permiten ejecución en GPUs de consumo de gama alta, manteniendo el código generado en local sin enviar prompts a servicios externos.
- Generación de variaciones de escenas existentes: a partir de un fragmento de código Three.js, el modelo puede proponer modificaciones (cambiar materiales, añadir luces, reorganizar la escena).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia según cuantización: Q2_K ~11 GB, Q3_K_S ~12,7 GB, Q4_K_S ~16,2 GB, Q4_K_M ~17,6 GB, Q5_K_M ~20 GB, Q6_K ~23,6 GB, Q8_0 ~27,9 GB (más overhead de contexto y KV cache).
- GPU recomendadas: para Q4_K_M se recomienda una GPU con 24 GB de VRAM (RTX 3090, RTX 4090, A10G); para Q8_0 se necesita una A100 40 GB o H100; para Q2_K/Q3_K puede bastar una RTX 4080 de 16 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con Q2_K o Q3_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; los ficheros mmproj permiten su uso en frontends multimodales de llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que el modelo base ccore/Inkling-2-Mini-3D-Coder es la referencia directa, pero no se han publicado datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini-3D-Coder (GGUF) | 26,07 mil M | no disponible | Apache 2.0 | GGUF |
| ccore/Inkling-2-Mini-3D-Coder (base) | 26,07 mil M | no disponible | Apache 2.0 | safetensors |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al entrenarse principalmente con código Three.js en inglés, puede tener sesgos hacia patrones de esa librería y ese idioma.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir APIs inexistentes o código Three.js que no compile; requiere validación y pruebas.
- Limitaciones de contexto o idioma: solo se declara soporte de inglés; la longitud de contexto no está especificada, lo que impide garantizar el manejo de ficheros de código largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de entrenamiento.
- Caveats para producción: las cuantizaciones de baja calidad (Q2_K, Q3_K) degradan la fidelidad del código generado; se recomienda Q4_K_M o superior. El tamano del repositorio (190,5 GB) implica descargas pesadas si se quieren todas las variantes. No hay benchmarks publicados que permitan estimar la calidad real frente a alternativas.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Inkling-2-Mini-3D-Coder-GGUF
- Modelo base: https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-3D-Coder-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Inkling-2-Mini-3D-Coder-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Dataset de entrenamiento v2: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
