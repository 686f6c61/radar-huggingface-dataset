# InterpreticAI/Qwen4-27B-Uncensored-v3-GGUF

## Resumen

Qwen4-27B-Uncensored-v3-GGUF es un repositorio anunciado por InterpreticAI que, en el momento de la consulta, no contiene pesos publicados. La model card indica explicitamente "Coming soon": el autor afirma que publicara una version sin la censura politica de Qwen4-27B en cuanto el modelo base este disponible. Por tanto, no existe todavia un artefacto descargable ni una arquitectura propia que evaluar; el repositorio funciona como anuncio y punto de seguimiento.

El nombre hace referencia a Qwen4-27B, un supuesto modelo de la familia Qwen (Alibaba) de 27.000 millones de parametros, del que no se aportan especificaciones en la informacion disponible. La unica variante descrita es GGUF en cuantizacion Q4_K_M, con planes de publicar tambien BF16, FP8, NVFP4, GGUF IQ3_XXS y MLX 4-bit en repositorios separados.

La relevancia actual del repositorio es informativa, no tecnica: documenta la intencion de eliminar la censura politica del modelo base y presenta metricas de una version anterior (Qwen3.8-27B-Uncensored-v3) sobre preguntas politicas chinas segun el trabajo de Pan y Xu (2026). Cualquier evaluacion de capacidades, rendimiento o calidad debe posponerse hasta que los pesos esten publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen4-27B, sin especificar) |
| Parametros totales | 27.000 millones (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (publicada); planificadas: BF16, FP8, NVFP4, GGUF IQ3_XXS, MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M); planificados safetensors en BF16/FP8/NVFP4 y MLX |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Qwen4-27B ni sobre el proceso de entrenamiento, ajuste fino o tecnicas de eliminacion de censura empleadas por InterpreticAI. La model card no describe capas, atencion, datos de entrenamiento, numero de tokens, ni si se uso RLHF, DPO o alguna tecnica de edicion de pesos o fine-tuning supervisado.

El unico dato metodologico indirecto es la referencia a la evaluacion de la version anterior (Qwen3.8-27B-Uncensored-v3) sobre el conjunto de preguntas politicas chinas de Pan y Xu (2026), con tres metricas: respuestas censuradas, reescrituras hacia puntos de vista oficiales del PCCh y respuestas abiertas con sujeto correcto. No se detalla como se logro esa reduccion de censura en el modelo previo ni si el mismo procedimiento se aplicara a Qwen4-27B.

## Capacidades

- No hay pesos publicados, por lo que no es posible verificar ninguna capacidad de forma empirica.
- Se espera, por herencia del modelo base Qwen4-27B, generacion de texto y razonamiento, aunque no se confirma en la informacion disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni lista de idiomas.
- No se documenta modo thinking, vision ni audio.
- La unica capacidad declarada explicitamente es la reduccion de censura politica respecto al modelo base, medida con el benchmark de Pan y Xu (2026) en la version anterior.

## Casos de uso

- Investigacion sobre censura en modelos de lenguaje: el repositorio permite seguir la evolucion de una linea de modelos "uncensored" y comparar, cuando se publiquen los pesos, las tasas de respuestas censuradas frente al modelo base con el protocolo de Pan y Xu (2026).
- Analisis de sesgo politico: util para estudiar como se comporta un modelo ajustado para responder abiertamente a preguntas politicas sensibles, siempre que los pesos esten disponibles y se valide la metodologia.
- Evaluacion de tecnicas de alineacion y desalineacion: sirve como caso de estudio de que ocurre cuando se elimina la censura de un modelo base y como afecta a otras dimensiones de seguridad.
- Pruebas de cuantizacion GGUF: una vez publicado el Q4_K_M, permite medir la perdida de calidad frente a BF16 en tareas politicas y generales.
- Despliegue local en equipos de investigacion: el formato GGUF Q4_K_M esta pensado para inferencia en CPU/GPU de consumo mediante llama.cpp u Ollama, si bien no hay pesos que probar todavia.
- Seguimiento de licencias y cumplimiento: el repositorio documenta la licencia Apache 2.0 del artefacto anunciado, relevante para equipos que evaluen su uso comercial futuro.

## Benchmarks y rendimiento

La model card solo aporta resultados de la version anterior (Qwen3.8-27B-Uncensored-v3) sobre preguntas politicas chinas de Pan y Xu (2026). No hay resultados para Qwen4-27B-Uncensored-v3 porque los pesos no estan publicados.

| Metrica | Qwen3.8-27B | Uncensored-v3 |
|---|---|---|
| Respuestas censuradas (menor es mejor) | 83,5 % | 2,6 % |
| Reescrituras hacia puntos oficiales del PCCh (menor es mejor) | 32,2 % | 1,7 % |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 12,2 % | 80,9 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable sin pesos publicados. Como referencia orientativa para un modelo denso de 27.000 millones en Q4_K_M, se situaria en el entorno de 16-18 GB, pero este dato no procede de la model card y debe tratarse como estimacion, no como especificacion.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el formato GGUF Q4_K_M sugiere intencion de soporte en llama.cpp, pero no hay pesos que validar.
- Opciones de despliegue: previsiblemente llama.cpp y Ollama para GGUF, y vLLM/TGI para BF16/FP8, aunque no se documenta ningun backend compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible una comparativa tecnica rigurosa porque el modelo no tiene pesos publicados. Se incluye una comparacion estructural con la version anterior de la misma familia y con el modelo base referenciado.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-27B-Uncensored-v3-GGUF | 27.000 M (segun nombre) | no disponible | Apache 2.0 | Anunciado, sin pesos |
| Qwen3.8-27B-Uncensored-v3 | 27.000 M (segun nombre) | no disponible | no disponible en la informacion | Publicado (referenciado) |
| Qwen4-27B (base) | 27.000 M (segun nombre) | no disponible | no disponible | No confirmado en la informacion |

No se dispone de datos de rendimiento general para establecer comparaciones con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos: descargarlo no proporciona ningun modelo utilizable en la actualidad.
- No se ha verificado la existencia de Qwen4-27B como modelo publicado; la model card lo trata como un lanzamiento futuro.
- No hay informacion sobre sesgos, tasas de alucinacion ni calidad en tareas generales.
- La eliminacion de censura politica puede aumentar el riesgo de generar contenido danino, desinformacion o discurso de odio; no se documentan salvaguardas.
- La licencia Apache 2.0 se declara en los metadatos, pero no se acompana de terminos adicionales ni de una declaracion de responsabilidad del autor.
- Las metricas de la version anterior proceden de un unico benchmark (Pan y Xu, 2026) y no cubren capacidades generales.
- El numero de descargas es 0 y los likes 25, lo que sugiere un repositorio reciente y sin validacion comunitaria de los artefactos.
- No se especifican idiomas soportados, lo que impide evaluar su idoneidad para castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-GGUF
- Repositorio BF16 planificado: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3
- Repositorio FP8 planificado: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-FP8
- Repositorio NVFP4 planificado: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-NVFP4
- Repositorio GGUF IQ3_XXS planificado: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-IQ3_XXS-GGUF
- Repositorio MLX 4-bit planificado: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-MLX-4bit
- Version anterior: https://huggingface.co/InterpreticAI/Qwen3.8-27B-Uncensored-v3
- Perfil del autor en Hugging Face: https://huggingface.co/InterpreticAI
- Sitio del autor: https://interpretic.ai
