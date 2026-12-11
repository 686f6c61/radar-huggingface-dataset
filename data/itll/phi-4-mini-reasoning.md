# ITLL/Phi-4-mini-reasoning

## Resumen

Phi-4-mini-reasoning es un modelo de lenguaje compacto de 3.836 millones de parámetros desarrollado por Microsoft dentro de la familia Phi-4. Se trata de un transformer denso afinado específicamente para razonamiento matemático de múltiples pasos, construido sobre el modelo base Phi-4-Mini (3.8B) y entrenado con datos sintéticos de alta densidad de razonamiento generados por un modelo mucho mayor. Su propósito es ofrecer capacidad analítica avanzada en entornos con restricciones de memoria, cómputo o latencia, donde no es viable desplegar modelos de decenas de miles de millones de parámetros.

El modelo soporta una longitud de contexto de 128.000 tokens y un vocabulario de hasta 200.064 tokens, lo que le permite mantener el hilo de problemas extensos y cadenas de razonamiento largas. Esta publicado con licencia MIT, lo que facilita su integración en productos comerciales y su redistribución. La relevancia actual radica en que demuestra que un modelo de menos de 4.000 millones de parámetros puede acercarse a modelos de razonamiento varias veces mayores en benchmarks como AIME o MATH-500, habilitando su despliegue en GPUs de consumo, dispositivos edge y sistemas embebidos.

El repositorio `ITLL/Phi-4-mini-reasoning` es una réplica del modelo original de Microsoft (`microsoft/Phi-4-mini-reasoning`), publicada bajo el identificador de autor ITLL. La model card incluida corresponde a la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-4, tipo phi3) |
| Parametros totales | 3.836.021.760 (3,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion a GGUF/AWQ posible via herramientas externas) |
| Idiomas soportados | ingles (segun metadatos); la model card menciona comprension multilingue pero no detalla idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |
| Vocabulario | hasta 200.064 tokens |
| Tamano del repo | 7,7 GB |

## Arquitectura y entrenamiento

Phi-4-mini-reasoning es un transformer denso de 3,8B parámetros que parte del modelo base Phi-4-Mini. Sobre esa base, Microsoft aplico un ajuste fino supervisado con datos matematicos sinteticos generados por un modelo mas capaz (de mayor tamano, precision y seguimiento de instrucciones). El objetivo del entrenamiento fue reforzar el razonamiento de multiples pasos, la logica estructurada y la resolucion de problemas simbolicos y de enunciado. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

Entre las innovaciones destacables, el modelo emplea un tokenizador con vocabulario de hasta 200.064 tokens que incluye tokens de relleno reservados para ajuste fino posterior, y esta optimizado para mantener el contexto a lo largo de cadenas de razonamiento largas. El informe tecnico asociado (arXiv 2504.21233) documenta el proceso de construccion, pero los detalles concretos de la receta de entrenamiento no se reproducen en la model card disponible.

## Capacidades

- Razonamiento matematico de multiples pasos: resolucion de problemas algebraicos, calculo, ecuaciones y demostraciones.
- Generacion de pruebas formales y computacion simbolica.
- Resolucion de problemas de enunciado avanzados (word problems) con logica estructurada.
- Mantenimiento de contexto a lo largo de pasos intermedios gracias a la ventana de 128K tokens.
- Generacion de codigo y tareas de NLP segun los tags del repositorio (code, nlp).
- Formato conversacional con roles system/user/assistant (chat format).
- Capacidad multilingue segun la model card, aunque el modelo esta etiquetado principalmente para ingles.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Modo thinking: la model card no detalla etiquetas think; el modelo esta orientado a razonamiento paso a paso.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Tutoria matematica embebida: el modelo puede integrarse en aplicaciones educativas o dispositivos edge para resolver paso a paso problemas de algebra, calculo y estadistica, aprovechando su tamano reducido y su contexto de 128K para mantener el hilo de ejercicios extensos.
- Generacion de pruebas formales: util para asistentes de verificacion que necesitan producir demostraciones y justificaciones logicas estructuradas en entornos con latencia limitada.
- Resolucion de problemas de enunciado en produccion: adecuado para pipelines que procesan ejercicios o consultas matematicas de usuarios y requieren respuestas razonadas con bajo coste computacional.
- Asistente de investigacion en calculo simbolico: puede emplearse como componente de un sistema mayor que descompone problemas y delega la parte analitica en este modelo compacto.
- Despliegue en movil o IoT: al caber en GPUs de consumo y entornos con memoria restringida, sirve para aplicaciones de calculo y razonamiento offline sin conexion a la nube.
- Generacion de codigo matematico: soporta tareas de codigo relacionadas con algoritmos numericos y scripts de computacion, integrable en cuadernos o herramientas de analisis.
- Filtrado y validacion de razonamientos: puede usarse para comprobar cadenas de pasos generadas por otros sistemas en tareas de matematicas, gracias a su entrenamiento en logica estructurada.

## Benchmarks y rendimiento

Datos publicados en la model card del modelo original:

| Modelo | AIME | MATH-500 | GPQA Diamond |
|---|---|---|---|
| o1-mini* | 63,6 | 90,0 | 60,0 |
| DeepSeek-R1-Distill-Qwen-7B | 53,3 | 91,4 | 49,5 |
| DeepSeek-R1-Distill-Llama-8B | 43,3 | 86,9 | 47,3 |
| Bespoke-Stratos-7B* | 20,0 | 82,0 | 37,8 |
| OpenThinker-7B* | 31,3 | 83,0 | 42,4 |
| Llama-3.2-3B-Instruct | 6,7 | 44,4 | 25,3 |
| Phi-4-Mini (base, 3.8B) | 10,0 | 71,8 | 36,9 |
| **Phi-4-mini-reasoning (3.8B)** | **57,5** | **94,6** | **52,0** |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y KV cache (que crece con el contexto; a 128K tokens el KV cache puede superar varios GB adicionales).
- En cuantizacion de 8 bits: en torno a 4 GB de pesos; en 4 bits: en torno a 2 GB, aunque estos valores son estimaciones y no estan confirmados en la informacion proporcionada.
- GPUs recomendadas: A100, H100 o L40S para contexto completo de 128K y alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB de VRAM en cuantizaciones de 8 o 4 bits, y en FP16 en GPUs de 16 GB o mas con contexto reducido.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF), endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME | MATH-500 | GPQA Diamond | Licencia |
|---|---|---|---|---|---|---|
| Phi-4-mini-reasoning | 3,8B | 128K | 57,5 | 94,6 | 52,0 | MIT |
| DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible | 53,3 | 91,4 | 49,5 | no disponible en esta ficha |
| DeepSeek-R1-Distill-Llama-8B | 8B | no disponible | 43,3 | 86,9 | 47,3 | no disponible en esta ficha |
| Llama-3.2-3B-Instruct | 3B | no disponible | 6,7 | 44,4 | 25,3 | no disponible en esta ficha |

Phi-4-mini-reasoning ofrece el mejor equilibrio tamano/rendimiento de la comparativa: supera a destilaciones de 7B y 8B en AIME y GPQA Diamond con menos de la mitad de parametros, y queda por debajo de o1-mini solo en AIME y GPQA. Su licencia MIT es mas permisiva que la de la mayoria de alternativas.

## Limitaciones y advertencias

- El modelo esta disenado y evaluado exclusivamente para razonamiento matematico; no se ha probado para todos los propositos downstream.
- Capacidad limitada para almacenar conocimiento factual: la model card advierte de posibles inexactitudes factuales por su tamano reducido, mitigables con RAG o busqueda externa.
- Riesgo de alucinacion en dominios fuera de matematicas y en problemas que requieran conocimiento enciclopedico.
- Diferencias de rendimiento entre idiomas: el modelo esta etiquetado principalmente para ingles y no se detalla su calidad en castellano u otros idiomas.
- La ventana de 128K tokens incrementa el consumo de memoria del KV cache en contextos largos, lo que puede limitar el despliegue en GPUs de consumo.
- Licencia MIT: permite uso comercial y redistribucion, pero el desarrollador debe evaluar y mitigar riesgos de precision, seguridad y equidad antes de usarlo en escenarios de alto riesgo.
- Este repositorio en concreto (`ITLL/Phi-4-mini-reasoning`) es una replica de terceros con 0 descargas y 0 likes; para produccion conviene verificar la integridad frente al repositorio oficial de Microsoft.

## Enlaces

- Repositorio Hugging Face (esta replica): https://huggingface.co/ITLL/Phi-4-mini-reasoning
- Modelo original: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Blog Phi-4-mini-reasoning: https://aka.ms/phi4-mini-reasoning/blog
- Articulo para desarrolladores: https://techcommunity.microsoft.com/blog/azuredevcommunityblog/make-phi-4-mini-reasoning-more-powerful-with-industry-reasoning-on-edge-devices/4409764
- Informe tecnico: https://aka.ms/phi4-mini-reasoning/techreport
- Paper en Hugging Face: https://huggingface.co/papers/2504.21233
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Phi Portal: https://azure.microsoft.com/en-us/products/phi
- Prueba en Azure: https://aka.ms/phi4-mini-reasoning/azure
- Phi-4-reasoning: https://huggingface.co/microsoft/Phi-4-reasoning
- Phi-4-multimodal-instruct: https://huggingface.co/microsoft/Phi-4-multimodal-instruct
- Phi-4-mini-instruct: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Licencia: https://huggingface.co/microsoft/Phi-4-mini-instruct-reasoning/resolve/main/LICENSE
