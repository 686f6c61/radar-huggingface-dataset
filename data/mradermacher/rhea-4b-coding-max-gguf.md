# mradermacher/Rhea-4B-Coding-max-GGUF

## Resumen

Rhea-4B-Coding-max-GGUF es la distribucion en formato GGUF del modelo Rhea-4B-Coding-max, un modelo de lenguaje de 4.022.468.096 parametros (aproximadamente 4B) especializado en generacion de codigo y tareas de agente. Lo desarrolla originalmente roskosmos19 y lo cuantiza mradermacher, un perfil conocido por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo esta liberado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo se presenta con etiquetas que indican enfoque en codigo, capacidades de agente, razonamiento multi-paso y ausencia de censura (uncensored). Se ha entrenado sobre los datasets Aquiles-ai/Athenea-Coding-100k y roskosmos19/Rhea-Coding, y esta pensado para su uso en ingles. Su tamano compacto lo hace adecuado para despliegues en hardware de consumo, aunque con las limitaciones propias de un modelo de 4B parametros.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de codigo especializado en local, con 12 variantes de cuantizacion que van desde 1,8 GB (Q2_K) hasta 8,2 GB (f16), cubriendo desde GPUs de gama baja hasta estaciones de trabajo. No obstante, la informacion publica disponible es escasa: no se detallan la longitud de contexto, los idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun la libreria transformers) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. La libreria indicada es transformers y el modelo base es roskosmos19/Rhea-4B-Coding-max, del que se han generado las cuantizaciones GGUF. El numero de parametros (4.022.468.096) sugiere un transformer denso de aproximadamente 4B, pero no se confirma si emplea innovaciones como atencion lineal, decodificacion especulativa o modos de razonamiento explicitos.

En cuanto al entrenamiento, la model card cita los datasets Aquiles-ai/Athenea-Coding-100k y roskosmos19/Rhea-Coding, orientados a codigo. Las etiquetas incluyen terminos como "multi-pass", "reasoning", "Claude" y "Mythos", que sugieren un enfasis en razonamiento multi-paso y posiblemente en la generacion de trazas de razonamiento, pero no se aportan detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el proceso de alineacion ni el tokenizador.

## Capacidades

- Generacion de codigo en ingles, con enfasis en tareas de programacion segun los datasets de entrenamiento.
- Capacidades de agente: las etiquetas "agent" y "multi-pass" indican soporte para flujos de varios pasos, aunque no se detalla el mecanismo.
- Razonamiento: la etiqueta "reasoning" sugiere capacidad de razonamiento, posiblemente con etiquetas think, aunque no se confirma en la model card.
- Modelo "uncensored": sin filtros de contenido declarados por el autor, lo que implica menor rechazo a peticiones, con los riesgos asociados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo gracias a sus cuantizaciones de 2-3 GB (Q4_K_M), ofreciendo autocompletado y generacion de funciones en ingles para desarrolladores que priorizan privacidad y no quieren enviar codigo a la nube.
- Generacion de tests unitarios: con un contexto limitado por la falta de datos, se puede usar para producir casos de prueba a partir de fragmentos de codigo, integrándolo en pipelines de CI/CD mediante llamadas a una API local compatible con OpenAI (endpoints_compatible).
- Refactorizacion asistida: el modelo puede reescribir funciones o traducir fragmentos entre lenguajes, aprovechando su entrenamiento en codigo; su tamano compacto permite iterar rapidamente en un portatil con GPU.
- Agente de automatizacion de tareas de desarrollo: las etiquetas "agent" y "multi-pass" sugieren uso en bucles de razonamiento para resolver issues o generar parches, aunque requiere validacion humana por el riesgo de alucinacion.
- Prototipado de chatbots tecnicos: al ser uncensored, puede emplearse en entornos internos para responder preguntas tecnicas sin rechazos, con la advertencia de que la falta de alineacion puede producir respuestas inapropiadas.
- Educacion en programacion: puede generar explicaciones de codigo y ejemplos en ingles para plataformas de aprendizaje, desplegado en servidores modestos con cuantizacion Q5_K_M (3,0 GB).
- Investigacion sobre cuantizacion: al ofrecer 12 variantes, sirve para estudiar el impacto de la cuantizacion en la calidad de generacion de codigo en modelos de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_K_M (2,6 GB de pesos mas overhead de contexto); 4,4-5,5 GB con Q8_0; 8,2-9,5 GB con f16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 para cuantizaciones altas; A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas; incluso en CPU con llama.cpp usando Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con endpoints OpenAI (la etiqueta endpoints_compatible lo indica); vLLM y TGI requeririan los pesos safetensors del modelo base, no los GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rhea-4B-Coding-max-GGUF | 4,02B | no disponible | Apache 2.0 | GGUF | Especializado en codigo, uncensored, 12 cuantizaciones |
| Qwen2.5-Coder-3B | 3,09B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo de codigo ampliamente adoptado, con benchmarks publicos |
| Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Uso general, no especializado en codigo |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 tokens (segun documentacion publica) | DeepSeek License | safetensors, GGUF | Modelo de codigo mas pequeno, con benchmarks publicos |

Nota: los datos de contexto y licencia de los modelos comparados provienen de su documentacion publica general; no se dispone de una comparacion de rendimiento directa con Rhea-4B-Coding-max porque este no publica benchmarks.

## Limitaciones y advertencias

- Ausencia de benchmarks publicos: no se puede verificar su calidad frente a alternativas como Qwen2.5-Coder-3B, que si publica resultados.
- Modelo uncensored: la falta de filtros puede producir contenido inapropiado, ofensivo o peligroso; no recomendado para aplicaciones orientadas al usuario final sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo de 4B, puede generar codigo sintacticamente plausible pero incorrecto o APIs inexistentes; requiere validacion con tests.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Contexto desconocido: no se documenta la ventana de contexto, lo que impide planificar su uso en tareas de repositorios grandes o conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad legal del uso recae en el integrador.
- Procedencia y mantenimiento: el modelo base pertenece a un perfil (roskosmos19) con poca documentacion; la cuantizacion la realiza un tercero (mradermacher), lo que anade una capa de intermediacion.
- Fecha de creacion futura (2026): la metadata indica fechas que no coinciden con el momento actual; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Rhea-4B-Coding-max-GGUF
- Modelo base: https://huggingface.co/roskosmos19/Rhea-4B-Coding-max
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Rhea-4B-Coding-max-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Rhea-4B-Coding-max-GGUF
- Dataset Athenea-Coding-100k: https://huggingface.co/datasets/Aquiles-ai/Athenea-Coding-100k
- Dataset Rhea-Coding: https://huggingface.co/datasets/roskosmos19/Rhea-Coding
- Licencia: https://huggingface.co/roskosmos19/Rhea-4B-Coding-max/blob/main/LICENSE
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
