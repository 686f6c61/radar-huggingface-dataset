# Gokul0703/chennai-metro-slm-gguf

## Resumen

chennai-metro-slm-gguf es un modelo de lenguaje pequeno (SLM) publicado por el usuario Gokul0703 en Hugging Face. Por el nombre y la licencia declarada, se trata de un ajuste fino (fine-tuning) de un modelo de la familia Gemma de Google, orientado presumiblemente a tareas relacionadas con el metro de Chennai (India), y distribuido en formato GGUF para su uso con motores de inferencia local como llama.cpp u Ollama.

La model card publicada es practicamente vacia: solo contiene la declaracion de licencia `gemma` y ningun otro metadato tecnico. No se especifican parametros, arquitectura, longitud de contexto, idiomas ni datos de entrenamiento. El repositorio registra cero descargas y cero likes en el momento de la consulta, y su fecha de creacion aparece como 2026-12-08, lo que resulta anomala y sugiere un artefacto de prueba o un repositorio generado automaticamente.

Por tanto, esta ficha debe leerse como una evaluacion de disponibilidad mas que de capacidades: el modelo existe como artefacto descargable, pero no hay informacion verificable sobre su rendimiento ni sobre el proceso de entrenamiento. Cualquier uso en produccion requeriria una evaluacion empirica propia por parte del equipo que lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer derivado de Gemma) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el sufijo GGUF indica al menos una cuantizacion GGUF, nivel no especificado) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador del repositorio incluye el sufijo `gguf`, lo que indica que los pesos estan empaquetados en el formato GGUF empleado por llama.cpp y ecosistemas compatibles (Ollama, LM Studio, koboldcpp). El prefijo `slm` sugiere un modelo de talla pequena, pero no se especifica el numero de parametros.

Respecto al entrenamiento, no hay datos sobre volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni proceso de cuantizacion. La licencia `gemma` implica que el modelo deriva de la familia Gemma de Google y queda sujeto a los terminos de uso de dicha familia, pero no se indica cual de las variantes (Gemma 1, 2 o 3, ni el tamano) sirvio de base.

## Capacidades

- Generacion de texto: capacidad esperada por herencia de la familia Gemma, aunque no verificada para este ajuste concreto.
- Dominio especifico: por el nombre, se presume especializacion en informacion o tareas relacionadas con el metro de Chennai; no hay evidencia documentada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente de informacion sobre el metro de Chennai: el modelo podria responder preguntas sobre lineas, estaciones y horarios si el ajuste fino se realizo con datos de ese dominio; requiere validacion empirica antes de desplegarlo.
- Prototipado local en estaciones o quioscos sin conectividad: al estar en formato GGUF, puede ejecutarse en hardware modesto con llama.cpp u Ollama, lo que facilita demostraciones offline.
- Base para experimentacion academica: util como punto de partida para estudiar ajustes finos de modelos Gemma en dominios de transporte publico.
- Generacion de respuestas en un chatbot de atencion al viajero: siempre que se valide la calidad y se anada una capa de recuperacion de informacion (RAG) para evitar alucinaciones sobre horarios.
- Evaluacion comparativa de cuantizaciones GGUF: el artefacto permite medir degradacion de calidad frente al modelo base, si se dispone de este.
- Integracion en pipelines de traduccion o resumen de avisos de servicio: solo tras verificar el soporte multilingue real del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el numero de parametros. Como referencia general, un modelo de 2B en cuantizacion Q4 requiere aproximadamente 1,5-2 GB de VRAM; uno de 7B en Q4, unos 4-5 GB.
- GPU recomendadas: no disponible. Dependera del tamano real del modelo.
- Cabe en GPU de consumo: probablemente si, dado el sufijo `slm` y el formato GGUF, pero no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gokul0703/chennai-metro-slm-gguf | no disponible | no disponible | gemma | GGUF | Hugging Face, 0 descargas |
| Gemma 2 2B (Google) | 2B | 8K | gemma | safetensors, GGUF | Amplia, con benchmarks publicos |
| Gemma 2 9B (Google) | 9B | 8K | gemma | safetensors, GGUF | Amplia, con benchmarks publicos |
| Qwen2.5 1.5B (Alibaba) | 1,5B | 32K | Apache 2.0 | safetensors, GGUF | Amplia, con benchmarks publicos |

La comparativa es orientativa: al desconocerse el tamano del modelo evaluado, no puede establecerse una equivalencia directa con las alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card tecnica, lo que impide conocer el dataset, el proceso de entrenamiento y las limitaciones conocidas.
- Riesgo elevado de alucinacion en datos facticos (horarios, tarifas, estaciones) si el ajuste no se acompana de recuperacion de informacion.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use de Google, que imponen restricciones y obligaciones de atribucion; debe revisarse antes de cualquier despliegue productivo.
- Idiomas no declarados: no puede asumirse soporte de castellano ni de idiomas distintos del ingles o del tamil.
- Cero traccion en la comunidad (0 descargas, 0 likes): no hay evidencia de validacion por terceros.
- Fecha de creacion anomala (2026): sugiere que el repositorio podria ser un artefacto de prueba; conviene verificar la integridad de los pesos antes de usarlos.
- Sin garantias de mantenimiento ni soporte por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gokul0703/chennai-metro-slm-gguf
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
