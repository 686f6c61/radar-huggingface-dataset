# mradermacher/Arkheon-Verdict-0.8B-GGUF

## Resumen

Arkheon-Verdict-0.8B-GGUF es la version cuantizada en formato GGUF del modelo Arkheon-Verdict-0.8B, publicado por el usuario mradermacher a traves de su pipeline habitual de conversion (llama.cpp). Se trata de un modelo de ~0,8 mil millones de parametros, un tamano propio de modelos ligeros orientados a inferencia en hardware de consumo. El repositorio no incluye model card propia mas alla de los metadatos de la conversion, por lo que la informacion sobre arquitectura interna, datos de entrenamiento y capacidades es muy limitada.

La relevancia de este artefacto es practica: ofrece los pesos originales (presumiblemente en safetensors) convertidos a GGUF con un conjunto amplio de cuantizaciones (desde Q2_K hasta F16, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS), lo que permite ejecutar el modelo con llama.cpp, Ollama o cualquier runtime compatible con GGUF en CPU o GPU modestas.

Dado que el repositorio se creo y actualizo el mismo dia (8 de diciembre de 2026) y no cuenta con descargas ni likes, debe considerarse un artefacto reciente y sin validacion comunitaria. No se dispone de informacion sobre el autor original del modelo base ni sobre su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ~0,8B; presumiblemente transformer, sin confirmar) |
| Parametros totales | ~0,8 mil millones (segun el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos originales del modelo base presumiblemente en safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base Arkheon-Verdict-0.8B en la informacion disponible. Por el tamano (~0,8B) y el pipeline de conversion empleado (convert_type: hf, es decir, conversion desde un checkpoint de Hugging Face a GGUF mediante llama.cpp), lo mas probable es que se trate de un transformer decoder-only, pero esto no puede confirmarse con los datos proporcionados.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Los metadatos de la conversion indican `quantize_version: 2` y `output_tensor_quantised: 1`, parametros internos del script de cuantizacion de mradermacher, sin relevancia sobre el entrenamiento. No se ha documentado ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, modo thinking, etc.).

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguaje de ~0,8B, aunque sin confirmacion documental.
- Razonamiento y matematicas: no disponible; los modelos de este tamano suelen tener rendimiento limitado en tareas de razonamiento multi-paso.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

Nota: al no existir model card del modelo base en la informacion proporcionada, esta seccion no puede completarse con datos verificados. Cualquier afirmacion sobre capacidades concretas seria especulativa.

## Casos de uso

- Prototipado local de chatbots: al ser un GGUF de ~0,8B, puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, lo que permite iterar en el diseno de prompts y flujos conversacionales sin coste de API.
- Pruebas de integracion en pipelines GGUF: util para validar que un runtime (llama.cpp, Ollama, LM Studio) carga correctamente distintas cuantizaciones antes de desplegar modelos mayores con el mismo formato.
- Clasificacion y extraccion de texto en entornos con recursos limitados: modelos pequenos como este son adecuados para tareas de etiquetado simple o extraccion de entidades cuando la latencia y el coste importan mas que la precision.
- Educacion e investigacion: sirve como ejemplo practico de cuantizacion GGUF y comparacion de calidad entre niveles (Q2_K frente a Q8_0) en un mismo modelo.
- Despliegue en dispositivos edge: el tamano reducido permite embeberlo en aplicaciones de escritorio o moviles con runtimes GGUF, siempre que la licencia lo permita (dato no disponible).
- Generacion de texto auxiliar offline: redaccion de borradores o resumenes en entornos sin conectividad, aceptando la menor calidad esperable de un modelo de 0,8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, calculada por el tamano de los ficheros GGUF tipicos para 0,8B):
  - Q2_K: ~0,4-0,5 GB
  - Q4_K_M: ~0,6-0,7 GB
  - Q8_0: ~0,9-1,0 GB
  - F16: ~1,6-1,8 GB
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; tambien funciona en CPU pura.
- Cabe en GPU de consumo: si, en practicamente todas (GTX 1050, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI requeririan los pesos originales en safetensors, no disponibles en este repo.
- Latencia y throughput estimados: no disponibles; en CPU moderna se espera un throughput de decenas de tokens por segundo para este tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Arkheon-Verdict-0.8B-GGUF | ~0,8B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Qwen2.5-0.5B-Instruct | 0,49B | 32 768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face (Qwen) |
| Llama 3.2 1B Instruct | 1,24B | 128 000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face (Meta) |
| SmolLM2-1.7B-Instruct | 1,7B | 8 192 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face (HuggingFaceTB) |

La comparativa se ofrece como referencia de categoria (modelos ligeros de menos de 2B); no se dispone de datos de rendimiento del modelo Arkheon para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones, lo que impide auditar el modelo.
- Licencia no especificada: no puede confirmarse si se permite uso comercial; debe contactarse con el autor original (Arkheon) antes de cualquier despliegue en produccion.
- Riesgo de alucinacion elevado: los modelos de ~0,8B generan con frecuencia contenido plausible pero incorrecto, especialmente en tareas factuales o de razonamiento.
- Contexto desconocido: sin dato de ventana de contexto, no debe asumirse soporte para conversaciones largas o documentos extensos.
- Idiomas no confirmados: aunque probablemente soporte ingles, no hay garantia de calidad en castellano.
- Artefacto sin validacion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de que las cuantizaciones funcionen correctamente.
- Fecha de creacion futura en los metadatos (2026-12-08): conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Arkheon-Verdict-0.8B-GGUF
- Modelo base: https://huggingface.co/Arkheon/Arkheon-Verdict-0.8B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
