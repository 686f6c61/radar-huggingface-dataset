# kodaduo/Ollma-3B-Instruct

## Resumen

Ollma-3B-Instruct es un modelo de generacion de texto de la clase 3B desarrollado por kodaduo, especializado en uzbeko e ingles. Se construye como un ajuste fino por instrucciones (instruction tuning) sobre el modelo base uzlm/alloma-3B-Instruct, utilizando LoRA con la libreria Unsloth. El modelo se distribuye en formatos safetensors y GGUF, incluyendo una cuantizacion Q4_K_M de aproximadamente 1,88 GB y una version F16 de aproximadamente 5,99 GB.

El modelo resuelve el problema de disponer de un asistente conversacional en uzbeko con un tamano reducido que pueda ejecutarse en hardware modesto, incluyendo GPUs de consumo y despliegues locales mediante Ollama. Su relevancia actual radica en que el uzbeko es un idioma con escasa representacion en modelos abiertos, y esta variante ofrece una alternativa ligera y facil de desplegar para tareas de generacion de texto conversacional en dicho idioma.

El repositorio tiene un tamano de 2,2 GB y el modelo esta etiquetado como compatible con endpoints y con la libreria transformers. No se dispone de informacion publicada sobre el numero exacto de parametros, la longitud de contexto de entrenamiento ni la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia alloma/llama, detalles no especificados) |
| Parametros totales | no disponible (clasificado como clase 3B por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea max_seq_length=2048) |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~1,88 GB), F16 (GGUF, ~5,99 GB) |
| Idiomas soportados | uzbeko (uz), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El autor lo describe como un modelo de la clase 3B construido sobre uzlm/alloma-3B-Instruct, con etiquetas que hacen referencia a llama, alloma y ollma, lo que sugiere una arquitectura de tipo transformer decoder-only de la familia Llama, aunque no se confirma explicitamente.

El entrenamiento se realizo mediante ajuste fino con LoRA utilizando Unsloth, segun indica la model card y las etiquetas del repositorio (unsloth, lora, peft). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en uzbeko e ingles.
- Ajuste por instrucciones (instruction-tuned), orientado a interacciones de tipo asistente.
- Soporte de inferencia mediante transformers y mediante Ollama con el formato GGUF.
- Compatibilidad con endpoints (segun la etiqueta endpoints_compatible).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas a uzbeko e ingles segun la model card.

## Casos de uso

- Asistente conversacional en uzbeko: el modelo puede gestionar dialogos multi-turno en uzbeko gracias a su ajuste por instrucciones, siendo adecuado para aplicaciones de chat local en entornos con recursos limitados.
- Despliegue local con Ollama: mediante el comando `ollama run hf.co/kodaduo/Ollma-3B-Instruct:Q4_K_M`, el modelo puede ejecutarse en estaciones de trabajo sin GPU dedicada o con GPU de consumo, facilitando prototipos rapidos.
- Traduccion y asistencia bilingue uzbeko-ingles: el soporte de ambos idiomas permite tareas de reescritura, resumen o generacion de contenido en contextos donde se combinan uzbeko e ingles.
- Educacion y formacion en uzbeko: generacion de explicaciones, ejercicios o material didactico en uzbeko para plataformas educativas locales.
- Integracion en pipelines con transformers: el formato safetensors y la compatibilidad con la libreria transformers permiten incorporar el modelo en aplicaciones Python existentes mediante Unsloth o la API estandar.
- Investigacion sobre modelos de bajo recurso: util como punto de partida para experimentos de ajuste fino con LoRA en uzbeko, dado que el autor documenta el flujo con Unsloth.
- Atencion al cliente en uzbeko: respuestas automatizadas de primer nivel en un idioma con poca cobertura en modelos comerciales, ejecutandose en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en los tamanos de fichero publicados: la version Q4_K_M (~1,88 GB) requiere aproximadamente 2-3 GB de VRAM o memoria unificada; la version F16 (~5,99 GB) requiere aproximadamente 6-8 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, la version Q4_K_M puede ejecutarse en GPUs de consumo como RTX 3060, RTX 4060 o superiores; la version F16 requiere al menos 8 GB de VRAM, como RTX 3070, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, en ambas cuantizaciones segun la estimacion anterior.
- Opciones de despliegue: Ollama (documentado en la model card), transformers con Unsloth (documentado), y presumiblemente llama.cpp por el formato GGUF, aunque no se documenta explicitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ollma-3B-Instruct (este modelo) | clase 3B (no disponible exacto) | no disponible | uz, en | no disponible | safetensors, GGUF |
| uzlm/alloma-3B-Instruct (modelo base) | clase 3B | no disponible | no disponible | no disponible | no disponible |
| Modelos Llama 3B de la familia Llama | 3B | no disponible | multilingue | licencia Llama | safetensors, GGUF |

No se dispone de datos de rendimiento comparativos publicados para realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre un modelo base de bajo recurso, es probable que herede sesgos del corpus de entrenamiento en uzbeko e ingles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de 3B suelen presentar mayor riesgo de alucinacion en tareas factuales.
- Limitaciones de contexto o idioma: el soporte linguistico se limita a uzbeko e ingles; no se documenta la longitud de contexto maxima real, y el ejemplo de uso emplea 2048 tokens.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor o al modelo base.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria; no hay benchmarks publicados ni documentacion de seguridad; el autor no especifica detalles de arquitectura ni de entrenamiento, lo que dificulta evaluar su robustez en produccion.
- El modelo base uzlm/alloma-3B-Instruct no dispone de informacion detallada en la informacion proporcionada, lo que limita la trazabilidad de sus datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/kodaduo/Ollma-3B-Instruct
- Modelo base: https://huggingface.co/uzlm/alloma-3B-Instruct
- GGUF F16: https://huggingface.co/kodaduo/Ollma-3B-Instruct-F16-GGUF
- Archivo central: https://huggingface.co/kodaduo/kodaduo-models
