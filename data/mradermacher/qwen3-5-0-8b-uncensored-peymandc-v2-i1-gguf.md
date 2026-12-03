# mradermacher/Qwen3.5-0.8B-Uncensored-Peymandc-V2-i1-GGUF

## Resumen

Qwen3.5-0.8B-Uncensored-Peymandc-V2-i1-GGUF es una cuantizacion GGUF del modelo Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2, un ajuste fino "uncensored" (abliterated/decensored) del modelo base Qwen3.5-0.8B de Alibaba. El trabajo de cuantizacion lo realiza mradermacher, un conocido publicador de versiones GGUF de modelos open source. El modelo esta pensado para ejecucion local en hardware modesto gracias a su reducido tamano (752 millones de parametros reales segun safetensors) y a la disponibilidad de cuantizaciones desde 0.4 GB hasta 0.6 GB.

El modelo se presenta como multimodal (vision-language) segun las etiquetas de la model card, lo que implica soporte de entrada de imagenes ademas de texto. La naturaleza "uncensored" indica que se ha aplicado una tecnica de eliminacion de rechazos (abliteration/heretic) sobre el modelo original, de modo que el modelo responde a peticiones que un modelo alineado convencional rechazaria. Esto lo hace relevante para investigacion sobre alineacion, red teaming y casos de uso donde los filtros de seguridad del modelo base resultan un obstaculo.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion. El repo ocupa 11.1 GB e incluye multiples variantes de cuantizacion (IQ1_S hasta Q6_K, ademas de Q4_0, Q4_1 y Q2_K). La fecha de creacion indicada es 2026-11-29, dato que conviene tratar con cautela por su caracter futuro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), multimodal vision-language segun etiquetas de la model card |
| Parametros totales | 752.393.024 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-Q4_K_S, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_1, i1-Q4_K_M (y superiores Q5/Q6 segun el listado de quants del repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3.5, un transformer decoder-only. El modelo base Qwen3.5-0.8B es un modelo pequeno de Alibaba, y sobre el se ha aplicado un proceso de "uncensoring" (abliteration/heretic) por parte de Peymandc, cuyo resultado es el modelo base de esta cuantizacion. La model card etiqueta el modelo como multimodal y vision-language, lo que sugiere que el modelo base incorpora un proyector visual (mmproj) y capacidad de procesar imagenes; sin embargo, los ficheros mmproj, si existen, se alojan en el repositorio estatico de cuantizaciones, no en este.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF/DPO en el ajuste fino. La cuantizacion emplea el metodo i1 (imatrix) de mradermacher, que utiliza un fichero imatrix (incluido en el repo, 0.1 GB) para calcular pesos de importancia por tensor y mejorar la calidad de las cuantizaciones de baja precision. El repo incluye tambien una version estatica de cuantizaciones en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidad multimodal (vision-language) segun las etiquetas del modelo; requiere el fichero mmproj del repositorio estatico para procesar imagenes.
- Respuestas sin filtros de rechazo (uncensored/abliterated): el modelo no aplica los mecanismos de negativa del modelo alineado original.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin rechazos, comparando sus respuestas con las del Qwen3.5-0.8B original para analizar que tipos de contenido se desbloquean tras la abliteration.
- Red teaming y evaluacion de filtros: util para generar prompts adversarios y medir la robustez de clasificadores de contenido o de sistemas de moderacion en produccion.
- Prototipado local en hardware de gama baja: con cuantizaciones de 0.4-0.6 GB cabe en CPU y en GPUs integradas, lo que permite experimentar con un pipeline conversacional sin infraestructura dedicada.
- Pruebas de concepto multimodales: si se descarga el mmproj del repo estatico, se puede validar la canalizacion de imagenes en un modelo de 0.8B antes de escalar a modelos mayores.
- Generacion de datos sinteticos para fine-tuning: el modelo puede producir respuestas que un modelo alineado rechazaria, util para construir datasets de entrenamiento en dominios sensibles bajo control de calidad.
- Educacion y demostraciones: su tamano minimo permite ejecutarlo en un portatil para ensenar el funcionamiento de un LLM cuantizado con llama.cpp u Ollama sin depender de la nube.
- Evaluacion de cuantizaciones: al ofrecer mas de 20 variantes, sirve para medir el impacto de la cuantizacion i1 en la calidad de un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~0.5 GB para i1-IQ1_S hasta ~0.6 GB para i1-Q4_K_M; las variantes Q5/Q6 del listado del repo pueden requerir algo mas.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050, RTX 3050, RTX 4060) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base en safetensors puede cargarse con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Uncensored-Peymandc-V2-i1-GGUF (este) | 752 M | no disponible | Apache 2.0 | GGUF | Cuantizacion i1 de un ajuste uncensored multimodal |
| Qwen3.5-0.8B (base original) | ~0.8 B | no disponible | Apache 2.0 | safetensors | Modelo alineado de referencia, con rechazos |
| Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2 | 752 M | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar de esta ficha |
| mradermacher/Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF | 752 M | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones estaticas (sin imatrix) del mismo modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored": no aplica los filtros de seguridad del Qwen3.5 original, por lo que puede generar contenido danino, ilegal o sesgado. No es apto para produccion orientada al usuario sin moderacion externa.
- Riesgo elevado de alucinacion por su reducido tamano (0.8B) y por el proceso de abliteration, que puede degradar la coherencia.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar casos de uso con contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la legalidad del contenido generado en cada jurisdiccion.
- La fecha de creacion del repo (2026-11-29) es futura respecto a la fecha habitual de publicacion, lo que conviene verificar antes de citar el modelo.
- El soporte multimodal depende de ficheros mmproj alojados en otro repositorio; sin ellos, el modelo funciona solo como texto.
- No hay benchmarks publicados que permitan validar la calidad frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-0.8B-Uncensored-Peymandc-V2-i1-GGUF
- Modelo base (safetensors): https://huggingface.co/Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Qwen3.5-0.8B-Uncensored-Peymandc-V2-i1-GGUF
- Modelo Qwen3.5-0.8B original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
