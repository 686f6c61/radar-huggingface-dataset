# mradermacher/Telemach-7B-GGUF

## Resumen

Telemach-7B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo LaertesAI/Telemach-7B, publicada por mradermacher el 23 de diciembre de 2026. El modelo original es un LLM de 7B parametros (7.615.616.512 pesos segun los metadatos del Hub) orientado a generacion de codigo y uso como agente, segun indican las etiquetas de la model card: code-generation, coding, grpo, rlvr, agent-harness, agent y evalplus.

La relevancia de esta publicacion es de caracter practico: el repositorio ofrece 12 cuantizaciones estaticas (desde Q2_K de 3,1 GB hasta f16 de 15,3 GB) que permiten ejecutar el modelo en GPU de consumo, portatiles y entornos locales mediante llama.cpp, Ollama, LM Studio o vLLM. El repositorio acumula 5926 descargas y 1 like en el momento de la consulta, con un tamano total de 68,1 GB.

La licencia es Apache 2.0, lo que facilita su adopcion comercial. Los idiomas declarados son ingles y aleman. No hay informacion publica en la model card sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer segun la libreria transformers; detalles no publicados) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (ademas de variantes imatrix/i1 en repositorio aparte) |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas; el modelo base original se distribuye en formato transformers/safetensors) |

Tabla de archivos disponibles:

| Tipo | Tamano (GB) | Notas de la model card |
|---|---|---|
| Q2_K | 3,1 | - |
| Q3_K_S | 3,6 | - |
| Q3_K_M | 3,9 | calidad inferior |
| Q3_K_L | 4,2 | - |
| IQ4_XS | 4,4 | - |
| Q4_K_S | 4,6 | rapido, recomendado |
| Q4_K_M | 4,8 | rapido, recomendado |
| Q5_K_S | 5,4 | - |
| Q5_K_M | 5,5 | - |
| Q6_K | 6,4 | muy buena calidad |
| Q8_0 | 8,2 | rapido, mejor calidad |
| f16 | 15,3 | 16 bpw, innecesario |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no detalla la arquitectura interna del modelo base LaertesAI/Telemach-7B. Los metadatos del Hub indican la libreria transformers y un total de 7.615.616.512 parametros, cifra coherente con un modelo denso de aproximadamente 7,6B. No se especifica si emplea atencion completa, atencion lineal, arquitectura hibrida o mecanismos de decodificacion especulativa.

Las etiquetas de la model card apuntan a un entrenamiento orientado a codigo y agentes: grpo (Group Relative Policy Optimization) y rlvr (Reinforcement Learning with Verifiable Rewards), tecnicas de aprendizaje por refuerzo con recompensas verificables habituales para mejorar la exactitud en tareas de programacion. Tambien aparecen las etiquetas agent-harness y evalplus, que sugieren entrenamiento o evaluacion con entornos de agente y con el benchmark EvalPlus. No se publica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de codigo: el modelo esta etiquetado como code-generation y coding, con entrenamiento por RL (GRPO/RLVR) orientado a tareas de programacion verificables.
- Uso como agente: etiquetas agent y agent-harness indican soporte previsto para flujos de agente y ejecucion de herramientas dentro de un entorno controlado, aunque la model card no detalla un formato de tool calling concreto.
- Razonamiento multi-paso: implicito en el entrenamiento por refuerzo y en el uso como harness de agente, sin detalles publicados sobre modo de pensamiento o etiquetas think.
- Conversacion: el modelo esta marcado como conversational y compatible con endpoints.
- Multilingue limitado: solo se declaran ingles y aleman.
- Compatibilidad de despliegue local: las cuantizaciones estan pensadas para ollama, lm-studio, vllm y llama.cpp.

## Casos de uso

- Asistente de programacion en el IDE: con Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB) se puede ejecutar en una GPU de consumo de 8-12 GB y ofrecer autocompletado y generacion de funciones en local, sin enviar codigo propietario a la nube.
- Agente de reparacion de codigo en CI: el entrenamiento con RLVR y las etiquetas evalplus/agent-harness encajan con pipelines que generan un parche, lo ejecutan contra tests y reintentan; el modelo puede actuar como generador de candidatos dentro del bucle.
- Generacion de tests unitarios: dado un modulo en Python o TypeScript, el modelo produce casos de prueba que se validan en el propio pipeline antes de aceptarse.
- Chat tecnico en local para desarrolladores: la cuantizacion Q4_K_S (4,6 GB, marcada como "fast, recommended") permite un asistente de documentacion y preguntas tecnicas en un portatil con GPU de 6-8 GB.
- Traduccion tecnica ingles-aleman: al declarar en y de como idiomas, puede usarse para localizar documentacion de API y mensajes de error entre ambos idiomas.
- Automatizacion de refactorizaciones pequenas: dentro de un harness de agente, el modelo puede aplicar cambios acotados (renombrado, extraccion de funciones) y verificarse con el compilador o los tests.
- Evaluacion y benchmarking de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que permite medir la degradacion de calidad frente a f16 en tareas de codigo con EvalPlus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni EvalPlus, pese a que la etiqueta evalplus aparece en el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los pesos mas overhead de contexto; la KV cache depende de la longitud de contexto, que no esta publicada):
  - Q2_K: 3,1 GB de pesos, aproximadamente 4-5 GB en total.
  - Q4_K_S / Q4_K_M: 4,6-4,8 GB de pesos, aproximadamente 6-7 GB en total.
  - Q5_K_M: 5,5 GB de pesos, aproximadamente 7-8 GB en total.
  - Q6_K: 6,4 GB de pesos, aproximadamente 8-9 GB en total.
  - Q8_0: 8,2 GB de pesos, aproximadamente 10-11 GB en total.
  - f16: 15,3 GB de pesos, aproximadamente 17-18 GB en total.
- GPU recomendadas: para las cuantizaciones Q4_K_M y Q5_K_M, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 o RTX 4090; para Q8_0 y f16, RTX 4090 (24 GB), L40S, A10G, A100 o H100.
- Cabe en GPU de consumo: si, desde Q4_K_S/Q4_K_M en una GPU de 8 GB, y Q8_0 en una de 12 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, vLLM (las etiquetas lo mencionan) y TGI no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Telemach-7B que permitan una comparativa cuantitativa con alternativas de la misma categoria. La model card no cita modelos comparables. A modo de referencia estructural, todos los modelos de la tabla tienen 7B parametros densos y distribucion en GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Datos de rendimiento |
|---|---|---|---|---|---|
| Telemach-7B-GGUF | aproximadamente 7,6B | no disponible | Apache 2.0 | si (12 cuantizaciones) | no disponible |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32K tokens (dato del modelo original, no de esta ficha) | Apache 2.0 | si | no disponible en esta ficha |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16K tokens | licencia propia de DeepSeek | si | no disponible en esta ficha |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: inherente a los LLM de 7B; el entrenamiento con RLVR reduce errores en tareas verificables de codigo, pero no elimina alucinaciones en prosa o APIs inexistentes.
- Cobertura idiomatica limitada: solo se declaran ingles y aleman, por lo que el castellano no esta soportado de forma oficial.
- Contexto: no se publica la longitud de contexto, un dato critico para planificar el uso como agente y para calcular la memoria de KV cache.
- Cuantizaciones de baja precision: la propia model card marca Q3_K_M como "lower quality" y desaconseja f16 por ser "overkill" para el uso previsto; Q2_K y Q3_K_S implican degradacion de calidad no cuantificada.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y con las clausulas habituales de la licencia; conviene revisar el modelo base LaertesAI/Telemach-7B por si anade condiciones adicionales no reflejadas en esta ficha.
- Formato GGUF sin licencia de pesos separada: las cuantizaciones son derivadas del modelo base y heredan sus terminos.
- Ausencia de benchmarks: no hay evidencia publicada de calidad que permita justificar su eleccion en produccion frente a alternativas con datos conocidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Telemach-7B-GGUF
- Modelo base: https://huggingface.co/LaertesAI/Telemach-7B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Telemach-7B-i1-GGUF
- Visor y lista de descargas: https://hf.tst.eu/model#Telemach-7B-GGUF
- FAQ sobre peticiones y cuantizaciones de mradermacher: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidades de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH: https://www.nethype.de/
