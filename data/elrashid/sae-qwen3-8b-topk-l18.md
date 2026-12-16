# elrashid/sae-qwen3-8b-topk-l18

## Resumen

`elrashid/sae-qwen3-8b-topk-l18` es un sparse autoencoder (SAE) entrenado sobre la capa 18 del modelo Qwen/Qwen3-8B. Lo publica el usuario elrashid en Hugging Face y esta orientado a interpretabilidad mecanistica y seguridad en IA: descompone las activaciones internas del modelo base en caracteristicas dispersas y monitorizables.

A diferencia de un modelo generativo, este artefacto no produce texto: es una herramienta de analisis que se usa junto a Qwen3-8B para extraer caracteristicas interpretables de sus representaciones internas. Emplea una arquitectura TopK SAE, una variante que fuerza un numero fijo de caracteristicas activas por token, lo que facilita el control de dispersion y la comparacion entre capas.

Su relevancia es practica para equipos que hacen interpretabilidad o auditoria de modelos: permite identificar direcciones latentes asociadas a conceptos, detectar comportamientos anomalos y construir clasificadores o monitores sobre activaciones. El repo ocupa 2,1 GB y el acceso esta restringido mediante un acuerdo de uso para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK (SAE) sobre la capa 18 de Qwen3-8B |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible; el repo se distribuye en formato PyTorch |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen3-8B) |
| Licencia | research-use-access-agreement (acceso restringido, gated) |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repo 2,1 GB |
| Modelo base | Qwen/Qwen3-8B (capa 18) |
| Dataset de entrenamiento | monology/pile-uncopyrighted |
| DOI | 10.57967/hf/9451 |

## Arquitectura y entrenamiento

El artefacto es un sparse autoencoder con objetivo TopK: proyecta las activaciones de la capa 18 de Qwen3-8B a un espacio sobredimensionado de caracteristicas y retiene solo las k activaciones mayores por token. Este diseno sustituye la penalizacion L1 clasica por un limite duro de dispersion, lo que da un numero de caracteristicas activas determinista y simplifica el ajuste de hiperparametros.

El entrenamiento se realizo sobre el dataset `monology/pile-uncopyrighted`, segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens procesados, el tamano del diccionario de caracteristicas, el valor de k, la tasa de aprendizaje ni si hubo fases de ajuste adicionales. Tampoco se documenta si se aplicaron tecnicas de normalizacion, dead-feature resampling o decodificacion especulativa. Toda esta informacion figura como no disponible en la ficha publica.

## Capacidades

- Extraccion de caracteristicas dispersas de las activaciones de la capa 18 de Qwen3-8B.
- Analisis de interpretabilidad mecanistica: identificar direcciones latentes asociadas a conceptos, tokens o comportamientos.
- Monitorizacion de activaciones para seguridad en IA (deteccion de rasgos anomalos o no deseados).
- Soporte para experimentos de circuitos y atribucion de caracteristicas sobre el modelo base.
- Integracion con flujos de PyTorch para analisis offline de activaciones.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- No dispone de tool calling, modo thinking ni capacidades multimodales propias.

## Casos de uso

- Auditoria de seguridad de Qwen3-8B: cargar el SAE y analizar las activaciones de la capa 18 ante prompts sensibles para detectar caracteristicas asociadas a contenido no deseado y construir monitores de activacion.
- Investigacion en interpretabilidad mecanistica: estudiar que caracteristicas se activan en la capa 18 durante tareas concretas (razonamiento, codigo, matematicas) y relacionarlas con el comportamiento observado del modelo base.
- Deteccion de sesgos: identificar direcciones latentes correlacionadas con atributos demograficos o topicos controvertidos y cuantificar su frecuencia de activacion sobre un corpus de evaluacion.
- Construccion de clasificadores ligeros sobre activaciones: usar las caracteristicas dispersas como entrada para clasificadores de bajo coste que etiqueten respuestas o prompts sin reentrenar el modelo base.
- Analisis de robustez y jailbreaks: comparar patrones de activacion entre prompts normales y prompts adversariales para localizar caracteristicas que cambian de forma sistematica.
- Docencia y formacion tecnica: ilustrar conceptos de sparse autoencoders, dispersion TopK y analisis de representaciones internas con un artefacto real sobre un modelo de 8B.
- Reproducibilidad de experimentos: el DOI y el dataset declarado permiten referenciar el artefacto en publicaciones y comparar resultados con otros SAE entrenados sobre Qwen3-8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 2,1 GB en disco, por lo que la inferencia del SAE requiere cargar esos pesos mas las activaciones de la capa 18 del modelo base.
- El modelo base Qwen3-8B necesita aproximadamente 16 GB en FP16/BF16, unos 8-10 GB en cuantizacion de 8 bits y unos 5-6 GB en cuantizacion de 4 bits, ademas del espacio para el SAE.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para ejecutar el modelo base en BF16 junto al SAE.
- En GPU de consumo: cabe en RTX 4090 (24 GB) con el modelo base en BF16; en GPUs de 12-16 GB es necesario cuantizar Qwen3-8B.
- Opciones de despliegue: al ser un artefacto PyTorch para analisis de activaciones, no aplica vLLM, llama.cpp ni Ollama para el SAE; el modelo base puede servirse con vLLM o TGI y el SAE ejecutarse en un script PyTorch separado que consuma activaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Capa / base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| elrashid/sae-qwen3-8b-topk-l18 | SAE TopK | Capa 18 de Qwen3-8B | no disponible | no disponible | research-use-access-agreement | Gated en Hugging Face |
| SAE genericos sobre Llama/Qwen (comunidad) | SAE (L1 o TopK) | Variables | no disponible | no disponible | variable | Publicos en Hugging Face |
| Gemma Scope (Google DeepMind) | SAE y transcoders | Multiples capas de Gemma 2 | no disponible | no disponible | Gemma Terms of Use | Publico |
| Qwen3-8B (modelo base) | LLM denso | no aplica | 8B | 32K+ (segun configuracion) | Apache 2.0 (segun model card) | Publico |

La comparativa es aproximada: no se dispone de datos publicados de parametros del diccionario ni de metricas de reconstruccion para este SAE concreto. Gemma Scope es la referencia publica mas cercana en SAE de alta calidad, aunque sobre otra familia de modelos.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar un acuerdo de uso para investigacion en Hugging Face; no es de descarga libre.
- Licencia `research-use-access-agreement`: el uso comercial no esta permitido sin autorizacion expresa; revisar los terminos antes de cualquier despliegue productivo.
- No es un modelo generativo: no debe usarse como sustituto de Qwen3-8B para tareas de texto.
- Dependencia estricta de la capa 18 y del checkpoint exacto de Qwen3-8B: cambios en el modelo base invalidan el SAE.
- No se documentan el tamano del diccionario, el valor de k ni metricas de reconstruccion (L0, varianza explicada), lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de caracteristicas muertas o poco interpretables, comun en SAE; no se indica si se aplicaron tecnicas de mitigacion.
- Entrenado sobre `monology/pile-uncopyrighted`: puede heredar sesgos y limitaciones de ese corpus.
- No se proporcionan idiomas soportados ni evaluaciones multilingues.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas de interpretabilidad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/sae-qwen3-8b-topk-l18
- DOI: https://doi.org/10.57967/hf/9451
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset Pile uncopyrighted: https://huggingface.co/datasets/monology/pile-uncopyrighted
