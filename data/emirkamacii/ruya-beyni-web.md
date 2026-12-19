# emirkamacii/ruya-beyni-web

## Resumen

Rüya Beyni (web) es un modelo de generacion de texto en turco derivado de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario emirkamacii en Hugging Face. Segun la model card, se trata del "interprete de sueños que funciona en el telefono" del sitio Türkiye ne gördü, es decir, un asistente conversacional especializado en la interpretacion de sueños pensado para ejecutarse en el navegador o en dispositivos con recursos limitados.

El modelo conserva la arquitectura Qwen2 del modelo base (transformer decoder-only de 0,5 mil millones de parametros) y se distribuye en formato ONNX para su uso con transformers.js, lo que permite inferencia local en cliente sin servidor. El repositorio ocupa aproximadamente 0,3 GB, coherente con una cuantizacion del modelo base de 0,5B.

Su relevancia radica en que ejemplifica el patron de ajuste ligero y despliegue web de modelos pequenos para nichos concretos: un caso de uso acotado (interpretacion de sueños), un idioma especifico (turco) y una via de ejecucion sin GPU (navegador via ONNX/transformers.js). No obstante, la informacion publicada es muy escasa: no hay detalles sobre el proceso de ajuste, datos de entrenamiento ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada del modelo base Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5 mil millones (heredados del modelo base; no se especifica si hubo cambios) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, pero no se confirma para este derivado) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; el nivel de cuantizacion no se detalla) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria transformers.js) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm y embeddings rotatorios (RoPE). Al estar etiquetado como `base_model:quantized:Qwen/Qwen2.5-0.5B-Instruct`, se infiere que parte de una version cuantizada del modelo base y que fue convertido a ONNX para su ejecucion con transformers.js.

No se dispone de informacion sobre el proceso de ajuste: no se indica si hubo fine-tuning supervisado, DPO/RLHF, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como decodificacion especulativa o atencion lineal. La unica descripcion funcional es que actua como interprete de sueños en turco para un sitio web. Tampoco se documenta si se modifico el tokenizador o si se anadieron tokens especiales.

## Capacidades

- Generacion de texto conversacional en turco, orientada a la interpretacion de sueños.
- Conversacion multi-turno (heredada del modelo base Instruct), aunque no se documenta la longitud efectiva de contexto en este derivado.
- Ejecucion en navegador o en dispositivo cliente mediante transformers.js y ONNX, sin necesidad de servidor.
- Capacidad multilingue limitada: la etiqueta de idioma es unicamente `tr`, por lo que el rendimiento fuera del turco no esta garantizado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- No se documentan capacidades de codigo ni matematicas mas alla de las heredadas del modelo base, sin evaluacion especifica.

## Casos de uso

- Interpretacion de sueños en una web turca: el modelo recibe la descripcion del sueño del usuario y genera una interpretacion conversacional en turco, ejecutandose en el navegador del visitante via transformers.js sin coste de servidor.
- Widget de chat en el cliente: al correr en ONNX dentro del navegador, permite ofrecer un asistente conversacional sin enviar datos del usuario a un backend, lo que reduce requisitos de privacidad y latencia de red.
- Aplicacion movil o PWA offline: el tamano de 0,3 GB del repositorio permite empaquetar el modelo en una aplicacion web progresiva o movil para uso sin conexion en turco.
- Prototipado rapido de asistentes de nicho: sirve como plantilla para adaptar Qwen2.5-0.5B a un dominio concreto (en este caso, sueños) y desplegarlo en web con coste minimo.
- Educacion y demostraciones: util para mostrar en talleres o articulos como convertir un modelo Instruct de 0,5B a ONNX y usarlo con transformers.js en turco.
- Filtrado o generacion de respuestas breves en turco: por su tamano reducido, puede emplearse en tareas de generacion de texto corto donde no se requiera alta precision, siempre con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (0,5B) y el repositorio de 0,3 GB en ONNX, la inferencia en CPU es viable y en GPU consumiria aproximadamente 1-2 GB en precision reducida (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en cliente (navegador via transformers.js/ONNX), por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en CPU, dado el tamano de 0,5B y el formato ONNX.
- Opciones de despliegue: transformers.js (libreria declarada), ONNX Runtime; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Rüya Beyni (web) | 0,5B (base Qwen2.5-0.5B-Instruct) | No disponible | Turco | Apache 2.0 | ONNX (transformers.js) | Ajuste de nicho para interpretacion de sueños en turco |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | Hasta 32 768 tokens (segun model card del base) | Multilingue | Apache 2.0 | Safetensors, GGUF, ONNX (segun disponibilidad) | Modelo base generalista; el derivado no documenta cambios de arquitectura |
| Qwen2.5-1.5B-Instruct | 1,5B | Hasta 32 768 tokens | Multilingue | Apache 2.0 | Safetensors, GGUF | Alternativa de mayor capacidad si el dispositivo lo permite |
| Modelos pequenos en turco (p. ej. derivados de Llama/Mistral) | Variable | Variable | Turco/multilingue | Variable | Variable | No se dispone de datos comparativos especificos en la informacion proporcionada |

## Limitaciones y advertencias

- Informacion muy escasa: no hay documentacion sobre el dataset de ajuste, el metodo de entrenamiento ni evaluaciones, lo que impide verificar la calidad del ajuste.
- Riesgo de alucinacion: como modelo de 0,5B, es propenso a generar interpretaciones plausibles pero no fundamentadas; en un dominio subjetivo como los sueños esto es especialmente relevante y debe presentarse como contenido no clinico ni psicologico.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B-Instruct, hereda los sesgos del modelo base y del corpus de ajuste, no evaluados en turco.
- Limitaciones de idioma: solo se declara turco; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveat para produccion: al ejecutarse en navegador, el modelo y sus pesos son descargables por el usuario; no debe usarse para datos sensibles ni como sustituto de asesoramiento profesional.
- No se documenta el nivel de cuantizacion del ONNX, por lo que la fidelidad respecto al modelo base no puede verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/emirkamacii/ruya-beyni-web
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Libreria transformers.js: https://github.com/huggingface/transformers.js
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos del modelo.
