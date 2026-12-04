# endefur/Qwen3.8-27B-Palimpsest-NVFP4-MTP-capy-flash

## Resumen

Qwen3.8-27B-Palimpsest-NVFP4-MTP-capy-flash es un artefacto cuantizado del modelo Qwen3.8-27B-Palimpsest, un fine-tune experimental de Qwen3.8-27B orientado a prosa literaria, continuidad narrativa, uso estructurado de herramientas y comportamiento en contexto largo. El fine-tune original y las fusiones de adaptadores son obra de xero0000; este repositorio, publicado por endefur, se limita a convertir el checkpoint BF16 fusionado ya publicado a un unico artefacto NInfer v3 compatible con el runtime capy-flash.

La conversion conserva los tres componentes del modelo original: texto, vision y MTP (multi-token prediction). El resultado es un unico fichero de 16,89 GB con cuantizacion NVFP4 en las proyecciones de atencion, GDN y MLP del bloque de texto, formatos mixtos Q4/Q5/Q6/Q8 en vision y Q8 en el tallo del modulo MTP. El contexto nativo configurado es de 262.144 tokens, aunque la asignacion real en servicio depende de los ajustes del runtime y de la memoria disponible.

El interes practico de este artefacto es acotado pero concreto: permite ejecutar un modelo de 27B con capacidades multimodales y contexto muy largo en dos GPU de 16 GB mediante el perfil `27b` de capy-flash, sobre hardware Blackwell. No es un modelo nuevo ni una evaluacion de calidad: es un empaquetado de inferencia. La model card es explicita al senalar que no se han publicado mediciones de calidad, throughput ni benchmarks de imagen o video especificos de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion/GDN y modulo MTP; componentes de texto, vision y MTP (detalle de capas no disponible) |
| Parametros totales | 27B (heredados del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos configurados; la asignacion real depende del runtime y la memoria |
| Tipos de cuantizacion | NVFP4 en proyecciones de texto (con activaciones de 16 bits, A16Only); Q8 en tallo y proyecciones de entrada de atencion del MTP; Q4/Q5/Q6/Q8 mixtos en vision; BF16/FP32 en tensores pequenos; embedding y cabeza de salida en FP8 con escalado por fila |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v3 (fichero unico `.ninfer`); no compatible con Transformers ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B-Palimpsest es un fine-tune experimental de Qwen3.8-27B realizado por xero0000, centrado en prosa literaria, continuidad, uso estructurado de herramientas y comportamiento en contexto largo. Los detalles de entrenamiento, composicion del dataset, numero de tokens y posibles fases de RLHF o DPO no estan disponibles en la informacion proporcionada; la model card remite a la ficha del modelo original para esa informacion.

Este repositorio no anade entrenamiento ni fusiones de adaptadores. La conversion se realizo en CPU con la receta oficial de capy-flash `qwen3_8_27b_bf16_nvfp4_rtn_all`, en bloques de 128 filas y sin dataset de calibracion. Las escalas NVFP4 se seleccionan mediante criterio MSE del conversor. Es importante subrayar que las proyecciones NVFP4 usan activaciones de 16 bits (`A16Only`), por lo que no se trata de un artefacto W4A4 calibrado por activaciones. La cuantizacion es con perdida. El artefacto conserva el tokenizer, la plantilla de chat, la configuracion de generacion y el preprocesado de imagen y video embebidos, sin necesidad de descargar recursos adicionales.

## Capacidades

- Generacion de texto y prosa literaria, con enfasis del fine-tune original en continuidad narrativa.
- Razonamiento y modo thinking, con ajustes de muestreo diferenciados para thinking y no-thinking.
- Uso estructurado de herramientas (tool use), segun los tags del modelo base.
- Comportamiento en contexto largo, con 262.144 tokens nativos configurados.
- Vision: procesamiento de imagen y video integrado en el artefacto (pipeline image-text-to-text).
- MTP (multi-token prediction) habilitado en el perfil `27b` del runtime capy-flash.
- Capacidades multilingues: los metadatos solo declaran ingles (`en`); no se documentan otros idiomas.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Generacion de ficcion y prosa larga: el fine-tune esta orientado a prosa literaria y continuidad, y el contexto de 262.144 tokens permite mantener arcos narrativos extensos sin truncar el material de referencia.
- Edicion y continuacion de manuscritos: se puede cargar un capitulo completo o una novela corta en el contexto y solicitar reescrituras coherentes con el tono y los personajes previos.
- Asistentes con acceso a herramientas: el soporte de tool use del modelo base permite integrarlo en flujos donde el modelo decide que funcion invocar y con que argumentos, por ejemplo consultas a APIs internas.
- Procesamiento de documentos con imagen: al conservar el componente de vision, puede extraer y razonar sobre contenido de capturas, diagramas o fotogramas de video junto con texto.
- Analisis de conversaciones o registros extensos: con contexto de 262.144 tokens es viable resumir hilos de soporte, actas o logs largos en una sola pasada.
- Despliegue en hardware de gama media-alta: el perfil `27b` apunta a dos GPU de 16 GB en Blackwell, lo que permite servir el modelo en estaciones de trabajo con dos aceleradores consumer o profesionales de esa clase.
- Prototipado de pipelines multimodales: al ser un fichero unico con tokenizer y preprocesado embebidos, simplifica la puesta en marcha de demos de image-text-to-text sin gestionar recursos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reportan mediciones de calidad, throughput ni benchmarks de imagen o video especificos de esta cuantizacion NVFP4, y que las evaluaciones BF16 y de adaptadores del modelo original, asi como las mediciones de GGUF derivados, no son puntuaciones de este artefacto.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 16,89 GB en disco; el perfil `27b` de capy-flash esta disenado para dos GPU de 16 GB, por lo que se requiere un total de al menos 32 GB de VRAM repartidos entre ambas.
- GPU compatibles: hardware Blackwell soportado por capy-flash; no se especifican modelos concretos en la informacion disponible.
- GPU consumer: el perfil apunta a dos GPU de 16 GB, categoria en la que encajan aceleradores consumer de gama alta con 16 GB, siempre que sean Blackwell y esten soportados por el runtime.
- Opciones de despliegue: exclusivamente capy-flash mediante `ninfer-serve` con el fichero `.ninfer`. No es compatible con Transformers, llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-Palimpsest-NVFP4-MTP-capy-flash | 27B | 262.144 tokens | Si | Apache-2.0 | NInfer v3 / capy-flash |
| xero0000/Qwen3.8-27B-Palimpsest (BF16) | 27B | 262.144 tokens (segun artefacto derivado) | Si | Apache-2.0 | safetensors / Transformers |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | safetensors / Transformers |

La comparacion se limita a la relacion de derivacion, ya que no se dispone de datos de rendimiento del artefacto cuantizado ni de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 es con perdida; no se han publicado evaluaciones de calidad que cuantifiquen la degradacion respecto al BF16 original.
- No es un artefacto W4A4 calibrado: usa activaciones de 16 bits (`A16Only`), lo que condiciona el ahorro real de memoria y el rendimiento esperado.
- El contexto nativo es de 262.144 tokens, pero los experimentos de posiciones virtuales del modelo original no demuestran inferencia residente de un millon de tokens para esta cuantizacion.
- Solo se declara soporte de ingles en los metadatos; el rendimiento en castellano u otros idiomas no esta documentado.
- Compatibilidad restringida: solo funciona con capy-flash sobre hardware Blackwell; no es utilizable en Transformers, llama.cpp ni otros runtimes habituales.
- Riesgo de alucinacion y sesgos: no documentados para este artefacto; deben heredarse las advertencias del modelo original, no incluidas aqui.
- La validacion realizada se limita a comprobar el encuadre del artefacto, los recursos de texto embebidos y el SHA256; una conversion correcta no equivale a una validacion de inferencia.
- Licencia Apache-2.0 permite uso comercial, pero el artefacto no es una release oficial de xero0000 ni de Qwen, y las condiciones del modelo base deben verificarse en su ficha.
- Los ajustes de muestreo sugeridos (temperatura 1.0, top-p 0.95, top-k 20 para thinking; temperatura 0.7, top-p 0.80, top-k 20 y penalizacion de presencia 1.5 para no-thinking) son recomendaciones del autor del modelo fuente, no mediciones de esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/endefur/Qwen3.8-27B-Palimpsest-NVFP4-MTP-capy-flash
- Modelo base (fine-tune): https://huggingface.co/xero0000/Qwen3.8-27B-Palimpsest
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime capy-flash: https://github.com/ValerioDolci/capy-flash
