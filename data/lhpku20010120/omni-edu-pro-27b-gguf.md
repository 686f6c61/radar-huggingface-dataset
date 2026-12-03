# lhpku20010120/Omni-Edu-Pro-27B-GGUF

## Resumen

Omni-Edu-Pro-27B es un modelo multimodal de tipo image-text-to-text orientado al ambito educativo, desarrollado por el usuario lhpku20010120 y publicado en Hugging Face. Esta ficha cubre su version cuantizada en formato GGUF, generada con llama.cpp a partir del modelo base Omni-Edu-Pro-27B. El modelo cuenta con aproximadamente 26.900 millones de parametros (26.895.998.464 segun los pesos en safetensors) y acepta tanto texto como imagenes como entrada, lo que lo situa en la categoria de modelos de vision-lenguaje de gran tamano.

Su relevancia practica radica en la disponibilidad de cuantizaciones GGUF listas para ejecutar con llama.cpp en hardware de consumo, algo poco habitual en modelos multimodales de casi 27B de parametros. El repositorio incluye cuatro variantes de cuantizacion (BF16, Q8_0, Q6_K y Q4_K_M) junto con un proyector multimodal (mmproj) compartido, lo que permite desplegar el modelo con llama-server y conectarlo a clientes compatibles con la API de OpenAI.

La licencia Apache 2.0 facilita el uso comercial y la modificacion, si bien la informacion publicada sobre arquitectura interna, datos de entrenamiento, idiomas soportados y rendimiento en benchmarks es muy limitada. Esta ficha refleja unicamente los datos disponibles en la model card y en los metadatos de Hugging Face, marcando explicitamente como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles internos no publicados) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | BF16 (sin cuantizar), Q8_0, Q6_K, Q4_K_M; proyector multimodal F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, atencion, posible mezcla de expertos, etc.) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, o innovaciones tecnicas concretas. La unica informacion estructural disponible es la derivada del pipeline declarado (image-text-to-text) y de los ficheros publicados: un modelo principal en GGUF mas un proyector multimodal independiente (`mmproj-OmniEdu-Pro-27B-F16.gguf`) en precision F16, compartido por las cuatro cuantizaciones. Este esquema es el habitual en llama.cpp para modelos de vision-lenguaje, donde el proyector traduce las representaciones visuales al espacio del modelo de lenguaje.

La conversion y cuantizacion se realizaron con llama.cpp, lo que implica que los pesos originales del modelo base fueron transformados al formato GGUF y posteriormente cuantizados a 8, 6 y 4 bits (Q8_0, Q6_K y Q4_K_M respectivamente). No se documentan detalles sobre el tokenizador, la ventana de contexto nativa ni la estrategia de entrenamiento multimodal.

## Capacidades

- Generacion de texto conversacional (el repositorio incluye la etiqueta `conversational`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con soporte para preguntas sobre imagenes a traves del proyector `mmproj`.
- Enfoque declarado al dominio educativo (etiqueta `education`), aunque no se detallan las tareas concretas cubiertas.
- Compatibilidad con endpoints de la API de OpenAI (`endpoints_compatible`), lo que permite integrarlo en clientes que hablan el protocolo `/v1`.
- Ejecucion local mediante llama.cpp y llama-server, con la opcion `--reasoning off` en el ejemplo de la model card, lo que sugiere la existencia de un modo de razonamiento desactivable (no documentado en detalle).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades de audio: no disponible.

## Casos de uso

- Tutoria educativa multimodal: el modelo puede recibir la fotografia de un ejercicio o de un diagrama y generar una explicacion en texto, aprovechando su naturaleza image-text-to-text y su orientacion declarada al ambito educativo.
- Asistencia al estudio en local: al disponer de cuantizaciones Q4_K_M de 15,41 GiB, es viable desplegarlo en una estacion de trabajo con GPU de consumo para que estudiantes o docentes lo usen sin enviar datos a servicios externos.
- Analisis de material didactico escaneado: apuntes, pizarras o paginas de libro pueden enviarse como imagen para obtener resumenes o aclaraciones, integrando el modelo en un flujo con llama-server y un cliente compatible con la API de OpenAI.
- Prototipado de aplicaciones de vision-lenguaje: el par de ficheros (modelo GGUF + mmproj F16) permite construir rapidamente demos de image-text-to-text sobre llama.cpp sin necesidad de infraestructura de servidores GPU dedicados.
- Despliegue en entornos con requisitos de soberania del dato: la licencia Apache 2.0 y la ejecucion local facilitan usar el modelo en instituciones que no pueden delegar contenido a APIs de terceros.
- Integracion en herramientas de escritorio: la model card menciona explicitamente la conexion desde Cherry Studio a `http://127.0.0.1:8080/v1`, lo que lo hace adecuado como backend local para asistentes de escritorio con soporte de imagenes.
- Evaluacion comparativa de cuantizaciones: al ofrecer BF16, Q8_0, Q6_K y Q4_K_M del mismo modelo, sirve para medir el impacto de la cuantizacion en calidad y velocidad en tareas educativas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero principal, sin contar el proyector ni el contexto):
  - BF16: 50,11 GiB.
  - Q8_0: 26,63 GiB.
  - Q6_K: 20,57 GiB.
  - Q4_K_M: 15,41 GiB.
- El proyector multimodal `mmproj-OmniEdu-Pro-27B-F16.gguf` debe cargarse adicionalmente y es comun a las cuatro variantes; su tamano no se especifica en la model card.
- GPU recomendadas: para Q4_K_M, una GPU con 24 GB de VRAM (por ejemplo, RTX 3090 o RTX 4090) es el punto de partida razonable; para Q6_K y Q8_0 se necesitan 24-32 GB o mas; para BF16 se requiere hardware de clase A100/H100 de 80 GB o reparto entre varias GPU.
- Cabe en GPU de consumo: Q4_K_M (15,41 GiB) es la unica variante con margen comodo para GPUs de 16-24 GB; Q8_0 y BF16 no caben en tarjetas de consumo actuales.
- Opciones de despliegue: llama.cpp (llama-server) segun la model card; tecnicamente los GGUF tambien son compatibles con otros runners basados en llama.cpp, pero no se documentan en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas suficientes para establecer una comparativa rigurosa con modelos de la misma categoria. La tabla siguiente recoge unicamente los datos verificables de este modelo; las columnas de los comparables quedan como "no disponible" al no haberse proporcionado informacion sobre ellos.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Omni-Edu-Pro-27B (GGUF) | ~26,9B | no disponible | Apache 2.0 | GGUF (BF16, Q8_0, Q6_K, Q4_K_M) | no disponible |
| Alternativa comparable 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa comparable 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre arquitectura, datos de entrenamiento y evaluacion: no es posible verificar la calidad del modelo ni su comportamiento en dominios distintos del educativo.
- Riesgo de alucinacion: al no publicarse benchmarks ni detalles de alineacion, no hay evidencia sobre la fiabilidad de sus respuestas, especialmente en tareas de razonamiento o matematicas.
- Idiomas soportados no declarados: se desconoce si el modelo esta entrenado en castellano o en otros idiomas, lo que impide garantizar un rendimiento adecuado fuera del idioma o idiomas originales.
- Longitud de contexto no documentada: el ejemplo de la model card usa 8192 tokens, pero se desconoce el maximo nativo; configurar contextos mayores puede degradar la calidad o fallar.
- El modo de razonamiento (`--reasoning off`) aparece en el ejemplo sin explicacion; su comportamiento y su impacto en la calidad no estan descritos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar los ficheros LICENSE y NOTICE del repositorio antes de un despliegue en produccion.
- El repositorio tiene un volumen de 122 GB y muy pocas interacciones sociales (2 likes), lo que sugiere una validacion comunitaria escasa; no hay evidencia de que el modelo haya sido auditado por terceros.
- El proyector multimodal es imprescindible para el modo imagen-texto; omitirlo limita el modelo a texto y puede producir errores si se envian imagenes.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-27B-GGUF
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-27B
- llama.cpp (herramienta de conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
- Cherry Studio (cliente mencionado en la model card): https://cherry-ai.com
