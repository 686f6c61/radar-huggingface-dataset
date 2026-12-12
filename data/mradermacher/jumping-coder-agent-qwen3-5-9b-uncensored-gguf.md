# mradermacher/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, publicada por el usuario mradermacher. Se trata de un modelo de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) derivado de la familia Qwen3.5, orientado a tareas de generación de código y uso como agente con soporte de tool calling. La model card lo etiqueta como multimodal (VLM), uncensored y abliterated, es decir, con las capas de rechazo eliminadas mediante técnicas de abliteración.

El modelo base ha sido sometido a un post-entrenamiento específico para coding y uso agéntico, y se distribuye bajo licencia Apache 2.0. La versión que nos ocupa es una conversión estática a GGUF que facilita su despliegue en entornos de inferencia local como llama.cpp u Ollama, sin necesidad de GPUs de datacenter. El repositorio ocupa 85,6 GB e incluye múltiples niveles de cuantización, desde Q2_K hasta f16, además de los ficheros mmproj necesarios para las capacidades multimodales.

La relevancia de esta ficha radica en que combina tres características poco habituales en un mismo paquete: tamaño contenido (9B), capacidades multimodales y de agente, y ausencia de filtros de rechazo. Esto lo hace atractivo para investigación sobre alineación, para despliegues locales con requisitos de privacidad y para pipelines de generación de código donde los rechazos del modelo interrumpen el flujo. No obstante, la información pública disponible sobre el modelo base es muy limitada, por lo que muchos parámetros técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), multimodal con proyector mmproj; detalles exactos no disponibles |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Qwen3.5 y de su naturaleza multimodal, con un proyector visual separado (mmproj) que se distribuye como fichero adicional en el repositorio GGUF. El recuento de parámetros (9,2B) corresponde a los pesos en safetensors del modelo base, y no se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones propias de Qwen3.5.

Respecto al entrenamiento, la model card únicamente indica que el modelo ha recibido un post-entrenamiento orientado a coding, uso agéntico y tool use, y que ha sido sometido a abliteración para eliminar los comportamientos de rechazo (etiquetas "uncensored", "abliterated", "zero-refusal", "dual-mode-uncensored"). No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documenta el proceso concreto de abliteración aplicado. Esta ausencia de información es una limitación importante a la hora de evaluar la reproducibilidad y el comportamiento del modelo.

## Capacidades

- Generación de código: el modelo está post-entrenado específicamente para tareas de programación, según las etiquetas "coding" del repositorio.
- Uso como agente: soporta flujos multi-step y tool calling / function calling, orientado a tareas agénticas.
- Capacidades multimodales: incluye proyector visual (mmproj), lo que permite procesar imágenes además de texto, aunque no se detallan las tareas de visión soportadas.
- Modo dual sin rechazos: la abliteración elimina los comportamientos de negativa del modelo, de ahí las etiquetas "uncensored" y "zero-refusal".
- Multilingüe limitado: la model card declara soporte para inglés (en) y chino (zh); no se confirma soporte de castellano.
- Conversación multi-turno: el pipeline se marca como conversacional en las etiquetas del repositorio.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integración con infraestructuras de inferencia estándar.

## Casos de uso

- Generación de código en local: el modelo puede ejecutarse con llama.cpp u Ollama en una estación de trabajo con GPU de consumo, generando código en un entorno privado sin enviar datos a servicios externos. Su tamaño de 9B y las cuantizaciones Q4_K_M (5,9 GB) lo hacen viable en GPUs de 8-12 GB.
- Asistentes de programación integrados en IDE: gracias al soporte de tool calling y su orientación a agentes, puede conectarse a herramientas de edición, ejecución de tests y control de versiones dentro de un flujo de desarrollo.
- Pipelines de CI/CD con agentes: el modelo puede actuar como agente que interpreta errores de compilación, propone parches y ejecuta herramientas de build, siempre que se le proporcione el esquema de herramientas adecuado.
- Investigación sobre alineación y abliteración: al ser un modelo con los rechazos eliminados, resulta útil para estudiar el comportamiento de modelos sin filtros, comparar respuestas frente a la versión original y analizar sesgos residuales.
- Procesamiento de documentación técnica con imágenes: la componente multimodal permite extraer información de diagramas, capturas de pantalla o esquemas incluidos en documentación, combinándola con texto.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse íntegramente en hardware propio con pesos GGUF, es adecuado para organizaciones que no pueden enviar código o datos a APIs externas.
- Prototipado rápido de agentes conversacionales: su formato GGUF y compatibilidad con llama.cpp permiten montar un agente funcional en minutos sobre una GPU de consumo, útil para validar ideas antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~4,1 GB; Q4_K_M ~5,9 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB. A estas cifras hay que sumar el proyector multimodal (0,7-1,0 GB) si se usa la componente de visión.
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070 son suficientes; para Q8_0 o f16 se recomienda RTX 4090 (24 GB) o GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2 a Q6 en GPUs de 8-16 GB; la versión f16 requiere al menos 20 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors podría servirse con vLLM o TGI, aunque la versión aquí descrita es exclusivamente GGUF.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF | 9,2B | no disponible | Apache 2.0 | GGUF | Multimodal, abliterated, orientado a coding y agentes |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Alternativa abliterated de mayor tamaño de la familia Qwen3 |
| Qwen3.8-9B-Distill-uncensored-heretic (vía mradermacher) | 9B | no disponible | no disponible | GGUF | Otra cuantización uncensored de tamaño similar |

La comparación se limita a modelos de la misma familia y del mismo publicador, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas cercanas. No se han encontrado comparativas publicadas con modelos de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Ausencia de filtros de seguridad: la abliteración elimina los rechazos del modelo, por lo que puede generar contenido inapropiado, peligroso o ilegal sin advertir; no es apto para aplicaciones de cara al público sin una capa de moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de 9B, puede inventar APIs, funciones o hechos con aparente seguridad.
- Idiomas limitados: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- Documentación escasa: el modelo base carece de model card detallada, sin datos de entrenamiento, benchmarks ni proceso de abliteración, lo que dificulta la evaluación rigurosa y la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero el publicador de la cuantización no ofrece garantías sobre el comportamiento del modelo ni sobre posibles reclamaciones derivadas de su uso sin filtros.
- Fecha de creación futura: el repositorio figura creado el 2026-12-09, dato que conviene verificar antes de citarlo.
- Componente multimodal con soporte limitado: no se detallan las tareas de visión soportadas ni su calidad; el uso de mmproj requiere runtimes que lo soporten.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Página de descargas del publicador: https://hf.tst.eu/model#Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil de GitHub del publicador: https://github.com/mradermacher
