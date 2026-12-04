# mradermacher/Mistral-7B-Instruct-Ukrainian-GGUF

## Resumen

Mistral-7B-Instruct-Ukrainian-GGUF es la distribucion en formato GGUF del modelo Mistral-7B-Instruct-Ukrainian, un ajuste fino supervisado del conocido Mistral-7B-Instruct-v0.2 orientado a conversacion en ucraniano y publicado por el usuario SherlockAssistant. Esta version concreta la produce mradermacher, un cuantizador de referencia en el ecosistema Hugging Face que genera variantes estaticas de modelos populares para su uso con llama.cpp y herramientas compatibles. El modelo resuelve el problema de ejecutar un asistente conversacional de 7.000 millones de parametros en hardware modesto, incluido CPU y GPUs de consumo, sin necesidad de infraestructura de servidor.

El modelo hereda la arquitectura transformer densa de Mistral-7B, con 7.241.732.096 parametros totales y una ventana de contexto de 32.768 tokens en su version original (Mistral-7B-Instruct-v0.2). La cuantizacion en GGUF permite reducir el peso desde los aproximadamente 14,6 GB en f16 hasta los 2,8 GB del cuantizado Q2_K, manteniendo la posibilidad de ejecucion local. Es relevante ahora porque ofrece una via practica para desplegar un asistente multilingue (con enfasis en ucraniano) en entornos con recursos limitados, aunque la model card solo declara oficialmente el idioma ingles.

La ficha describe un artefacto de cuantizacion, no un modelo entrenado desde cero: las capacidades finales dependen del modelo base SherlockAssistant/Mistral-7B-Instruct-Ukrainian, del que no se proporcionan detalles de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Mistral-7B-Instruct-v0.2) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Mistral-7B-Instruct-v0.2 soporta 32.768 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (declarado en la model card); el nombre del modelo sugiere ucraniano, pero no se declara oficialmente |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.2: un transformer decoder-only denso con atencion de ventana deslizante (sliding window attention) y 7.000 millones de parametros. El modelo base SherlockAssistant/Mistral-7B-Instruct-Ukrainian se presenta como un ajuste fino de instrucciones sobre dicha arquitectura, presumiblemente mediante SFT sobre datos en ucraniano, aunque no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Esta publicacion concreta no entrena nada: mradermacher aplica cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) sobre los pesos del modelo base y los empaqueta en GGUF. Ademas, el autor ofrece cuantizaciones ponderadas con imatrix en el repositorio hermano Mistral-7B-Instruct-Ukrainian-i1-GGUF, que suelen preservar mejor la perplejidad a igual tamano. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal ni modos de razonamiento) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste de instrucciones del modelo base.
- Razonamiento basico y respuesta a preguntas en formato chat.
- Presunta capacidad de conversacion en ucraniano por el nombre y origen del modelo base, aunque la model card solo declara ingles.
- Capacidades de codigo y matematicas no documentadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.
- Modo thinking explicito: no disponible.

## Casos de uso

- Asistencia conversacional local en ucraniano: desplegar el modelo con llama.cpp u Ollama en una estacion de trabajo para atender consultas en ucraniano sin enviar datos a la nube, aprovechando los cuantizados Q4_K_M (4,5 GB) que caben en GPUs de consumo.
- Prototipado de chatbots en entornos con GPU limitada: usar el cuantizado Q4_K_S (4,2 GB) para iterar rapidamente sobre prompts y flujos conversacionales antes de escalar a un modelo mayor.
- Traduccion y adaptacion de contenido entre ucraniano e ingles: emplear el modelo como motor de traduccion asistida en pipelines internos, verificando la calidad por el sesgo declarado hacia el ingles.
- Educacion y tutoria en linea: integrar el modelo en una plataforma de aprendizaje para responder dudas de estudiantes en ucraniano, con contexto conversacional moderado.
- Procesamiento de documentos en CPU: ejecutar la variante Q3_K_M (3,6 GB) en servidores sin GPU para tareas de resumen y extraccion de informacion en ucraniano.
- Investigacion sobre cuantizacion: comparar la perplejidad y calidad de los distintos niveles GGUF (Q2_K a Q8_0) como banco de pruebas para estudiar el impacto de la cuantizacion en un modelo de 7B ajustado a un idioma minoritario.
- Despliegue en dispositivos de borde: usar Q2_K (2,8 GB) en mini-PCs o portatiles para asistentes offline con requisitos de memoria muy bajos, aceptando la perdida de calidad asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una grafica comparativa generica de perplejidad entre tipos de cuantizacion (enlace externo de ikawrakow) y no reporta metricas del modelo base ni de las variantes GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB para Q2_K, 4,5-5,5 GB para Q4_K_M, 6,5-7 GB para Q6_K y 8,5-9 GB para Q8_0, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para los cuantizados altos; A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas para Q4_K_M; Q8_0 requiere 10 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del cuantizado elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-Ukrainian-GGUF (este) | 7,24 B | no disponible | apache-2.0 | GGUF | Cuantizacion estatica de un ajuste ucraniano |
| Mistral-7B-Instruct-v0.2 (original) | 7,24 B | 32.768 tokens | apache-2.0 | safetensors | Base del ajuste; referencia en ingles |
| Mistral-7B-Instruct-v0.3 | 7,24 B | 32.768 tokens | apache-2.0 | safetensors | Version posterior con vocabulario ampliado |
| Llama-3.1-8B-Instruct | 8,03 B | 131.072 tokens | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto y rendimiento general, licencia mas restrictiva |

La comparacion directa de rendimiento no es posible porque no hay benchmarks publicados para este modelo en la informacion disponible.

## Limitaciones y advertencias

- La model card declara unicamente el idioma ingles, pese al nombre del modelo; la calidad real en ucraniano no esta documentada y debe validarse empiricamente.
- Riesgo de alucinacion inherente a los modelos de 7B ajustados por SFT, especialmente en tareas factuales y de codigo.
- Los cuantizados de baja calidad (Q2_K, Q3_K_M) degradan notablemente la perplejidad y pueden afectar a la coherencia conversacional.
- No se documentan sesgos especificos, pero el modelo hereda los del corpus de entrenamiento del ajuste, no descrito.
- Licencia apache-2.0 permisiva para uso comercial, aunque conviene verificar las condiciones del modelo base original (Mistral-7B-Instruct-v0.2, tambien apache-2.0).
- La ventana de contexto efectiva no esta confirmada en esta publicacion; asumir 32.768 tokens solo si se valida contra el modelo base.
- Es un artefacto de cuantizacion: cualquier problema de calidad del ajuste original se propaga sin cambios.
- Repositorio de 63,9 GB con todos los cuantizados; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mistral-7B-Instruct-Ukrainian-GGUF
- Modelo base: https://huggingface.co/SherlockAssistant/Mistral-7B-Instruct-Ukrainian
- Cuantizados imatrix: https://huggingface.co/mradermacher/Mistral-7B-Instruct-Ukrainian-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mistral-7B-Instruct-Ukrainian-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
