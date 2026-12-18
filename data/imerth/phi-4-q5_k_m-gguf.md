# Imerth/phi-4-Q5_K_M-GGUF

## Resumen
Imerth/phi-4-Q5_K_M-GGUF es una cuantizacion en formato GGUF (nivel Q5_K_M) del modelo microsoft/phi-4, generada automaticamente mediante el espacio GGUF-my-repo de ggml.ai a partir de los pesos originales de Microsoft. No es un modelo nuevo ni entrenado por Imerth: se trata de un artefacto de conversion pensado para su uso con llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, etc.).

El modelo base, phi-4, es un transformer decoder-only de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) desarrollado por Microsoft, orientado a razonamiento, matematicas y generacion de codigo en ingles. Esta cuantizacion Q5_K_M reduce el peso del repositorio a unos 10,5 GB, lo que facilita el despliegue en equipos con GPU consumer de gama alta o incluso en CPU con suficiente RAM.

Su relevancia practica radica en que permite ejecutar un modelo de ~14,7B con calidad cercana al original en entornos locales sin necesidad de infraestructura de servidor dedicada, manteniendo la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base phi-4) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M (GGUF); el repositorio contiene esta unica variante |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero phi-4-q5_k_m.gguf) |

## Arquitectura y entrenamiento
El modelo base phi-4 es un transformer decoder-only de ~14,7B parametros. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en la model card original de microsoft/phi-4.

Esta ficha corresponde exclusivamente al proceso de cuantizacion: la conversion a GGUF Q5_K_M se realizo con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai. La cuantizacion Q5_K_M aplica cuantizacion de 5 bits con mezcla de precision (algunas capas en precision superior) para reducir el tamano del modelo manteniendo un compromiso razonable entre calidad y consumo de memoria. No hay innovaciones tecnicas adicionales atribuibles al autor de esta conversion.

## Capacidades
- Generacion de texto en ingles con enfasis en tareas de razonamiento.
- Resolucion de problemas matematicos y de logica (segun los tags del modelo base: math).
- Generacion y asistencia en codigo (tag code).
- Uso conversacional y de chat multi-turno (tags chat, conversational).
- Inferencia local mediante llama.cpp, tanto en modo CLI como en servidor HTTP (llama-server).
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers/llama-cpp.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Asistencia de programacion en local: el modelo puede generar y explicar codigo en un editor o IDE integrado via llama-server, sin enviar datos a la nube, gracias a su cuantizacion Q5_K_M que cabe en una GPU consumer de gama alta.
- Resolucion de problemas matematicos y de logica: adecuado para tutoria o generacion de ejercicios resueltos en ingles, aprovechando el enfasis del modelo base en razonamiento y matematicas.
- Chatbot conversacional autoalojado: se puede desplegar con llama-server -c 2048 como backend de un asistente en ingles para uso interno, con la ventaja de la licencia MIT para uso comercial.
- Prototipado rapido de pipelines de NLP: al ser un GGUF compatible con llama.cpp, permite experimentar con generacion de texto en estaciones de trabajo sin GPU dedicada, usando CPU y RAM.
- Evaluacion comparativa de cuantizaciones: util como referencia Q5_K_M frente a otras cuantizaciones (Q4, Q8) del mismo phi-4 para medir el impacto en calidad y latencia.
- Generacion de texto offline en entornos aislados: al no requerir conexion a servicios externos, sirve para procesar documentacion tecnica en ingles en redes sin acceso a internet.
- Integracion en aplicaciones de escritorio: mediante la libreria llama-cpp o bindings, se puede incrustar el modelo en herramientas locales de escritura o analisis.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 10,5 GB para cargar el fichero GGUF Q5_K_M completo; con overhead de contexto y KV cache, se recomienda contar con 12-16 GB de VRAM o RAM.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080 (16 GB) o superiores; GPUs profesionales como A100 o H100 tambien son compatibles pero sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM; en GPUs de 8 GB requeriria cuantizaciones menores (no incluidas en este repositorio).
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama (importando el GGUF), LM Studio, y cualquier runtime compatible con GGUF. No es directamente compatible con vLLM o TGI en formato GGUF sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Imerth/phi-4-Q5_K_M-GGUF | 14,66B | No disponible | MIT | GGUF (Q5_K_M) | Hugging Face |
| microsoft/phi-4 (original) | 14,66B | No disponible | MIT | Safetensors | Hugging Face |
| Otras cuantizaciones GGUF de phi-4 (Q4_K_M, Q8_0) | 14,66B | No disponible | MIT | GGUF | Hugging Face (terceros) |

La comparativa se limita al mismo modelo base en distintos formatos, ya que la informacion proporcionada no incluye datos de rendimiento ni de modelos alternativos de otros autores.

## Limitaciones y advertencias
- El modelo esta entrenado y documentado unicamente en ingles; el rendimiento en castellano no esta garantizado.
- Al ser una cuantizacion Q5_K_M, puede existir una perdida menor de calidad frente a los pesos originales en safetensors, especialmente en tareas de razonamiento complejo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- La longitud de contexto no se especifica en la informacion disponible; el ejemplo de la model card usa -c 2048, pero no confirma el maximo soportado.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base microsoft/phi-4.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de la calidad de la conversion.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Imerth/phi-4-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
