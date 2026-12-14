# cookieshake/ZETIC-Qwen4-35B-A3B-Korean-oQ4

## Resumen

ZETIC-Qwen4-35B-A3B-Korean-oQ4 es una cuantizacion de 4 bits del modelo ZETIC-ai/Qwen4-35B-A3B-Korean, publicada por el usuario cookieshake mediante la herramienta oMLX 0.8.5 con su metodo oQ en nivel 4. El modelo base es una variante afinada para coreano de la familia Qwen4, con arquitectura MoE (mezcla de expertos) segun indican las etiquetas `qwen4-moe`, y un tamano nominal de 35B parametros totales con 3B activos por token, aunque el autor advierte que el recuento de parametros no esta verificado. La cuantizacion conserva los pesos originales de la release "Model Soup 35%" del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una variante cuantizada pensada exclusivamente para el stack MLX de Apple Silicon (no para CUDA ni llama.cpp), y por otro ilustra el estado de verificacion tipico de muchas publicaciones de cuantizacion de terceros, donde solo se ha comprobado la carga del modelo y una unica generacion en coreano, sin benchmarks ni evaluacion de calidad mas alla de esa prueba puntual.

La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales conocidas, aunque el autor no aporta terminos propios. El repositorio ocupa 34,7 GB y fue creado y actualizado el 14 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, familia Qwen4 (segun etiquetas `qwen4_moe`) |
| Parametros totales | 35B (nominal, segun el nombre del modelo; no verificado por el autor) |
| Parametros activos | 3B (nominal, segun el nombre del modelo; no verificado por el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ nivel 4 de oMLX 0.8.5); no se documentan otros niveles en este repo |
| Idiomas soportados | no disponible en la model card; el modelo base esta especializado en coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `mlx`), con `tokenization_qwen4.py` incluido en el repo |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de las etiquetas, que apuntan a un transformer con mezcla de expertos (`qwen4_moe`) de la familia Qwen4. El nombre indica 35B parametros totales y 3B activos, un patron habitual en modelos MoE de activacion dispersa, pero el propio autor advierte explicitamente que el recuento de parametros no esta verificado, por lo que estas cifras deben tratarse como nominales y no como medidas.

Respecto al entrenamiento, la informacion disponible es minima: se sabe que el modelo base es una release "Model Soup 35%", es decir, una fusion de pesos (model soup) con un coeficiente del 35%, y que esta especializado en coreano. No se documentan volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de atencion o decodificacion. La cuantizacion se realizo con oMLX 0.8.5 en nivel oQ4, con la sensibilidad medida frente a un proxy uniforme de 4 bits mediante `sensitivity_model_path` explicito, sin proxy automatico.

## Capacidades

- Generacion de texto en coreano: el unico caso verificado por el autor es una comprobacion de generacion en coreano con un unico prompt.
- Generacion de texto general: la pipeline declarada es `text-generation`, aunque no hay evaluacion publicada de calidad.
- Razonamiento y codigo: no disponible; no se documentan capacidades especificas ni resultados que las respalden.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el modelo base esta orientado al coreano y la model card no detalla otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion con `trust_remote_code`: requiere activar esta opcion porque el tokenizer referencia el codigo `tokenization_qwen4.py`, incluido en el repo.
- Offload a SSD: el autor lo cargo con la opcion `qwen4_ple_ssd_offload` activada en oMLX.

## Casos de uso

- Prototipado de generacion de texto en coreano sobre Apple Silicon: el modelo esta cuantizado en 4 bits para MLX y se ha cargado en un Mac Studio de 64 GB de memoria unificada, por lo que sirve para experimentar localmente con generacion en coreano sin GPU dedicada.
- Evaluacion de cuantizaciones oQ4: util para investigadores que quieran comparar la calidad de esta cuantizacion frente al modelo base ZETIC-ai/Qwen4-35B-A3B-Korean en tareas coreanas, teniendo en cuenta que el autor no publica benchmarks.
- Desarrollo de asistentes en coreano para entornos macOS: al ejecutarse en oMLX, puede integrarse en aplicaciones locales de escritorio que necesiten generacion de texto sin enviar datos a la nube, siempre que se valide la calidad previamente.
- Pruebas de integracion con `trust_remote_code`: sirve como caso de prueba para pipelines que necesiten cargar tokenizers personalizados (`tokenization_qwen4.py`) en MLX.
- Investigacion sobre model soups: al derivar de una release "Model Soup 35%", puede usarse para estudiar como se comporta una fusion de pesos cuantizada a 4 bits frente al modelo original.
- Despliegue experimental con offload a SSD: el uso de `qwen4_ple_ssd_offload` permite probar escenarios de memoria limitada en equipos Apple, aunque el rendimiento no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los resultados de benchmarks y la calidad de salida mas alla de una unica comprobacion de generacion en coreano no estan verificados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma verificada; el repo ocupa 34,7 GB en safetensors y el autor lo cargo en un Mac Studio con 64 GB de memoria unificada.
- GPU recomendadas: el modelo es exclusivo de MLX, por lo que el hardware objetivo son chips Apple Silicon (serie M). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (el autor lo probo con 64 GB); no se indica el minimo exacto.
- Opciones de despliegue: exclusivamente oMLX (probado en la version 0.8.5). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZETIC-Qwen4-35B-A3B-Korean-oQ4 (este) | 35B totales / 3B activos (nominal, no verificado) | no disponible | 4 bits oQ (MLX) | Apache-2.0 | Hugging Face, solo MLX |
| ZETIC-ai/Qwen4-35B-A3B-Korean (base) | 35B totales / 3B activos (nominal) | no disponible | pesos originales | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Verificacion minima: el autor solo comprobo la carga en oMLX 0.8.5 y una unica generacion en coreano; no hay benchmarks ni evaluacion de calidad adicional.
- Recuento de parametros no verificado: las cifras de 35B totales y 3B activos provienen del nombre del modelo y no han sido confirmadas.
- Dependencia de `trust_remote_code`: es obligatorio activarlo, lo que implica ejecutar codigo del repositorio (`tokenization_qwen4.py`) y supone un riesgo de seguridad en entornos no controlados.
- Compatibilidad restringida: solo funciona con MLX/oMLX; no es desplegable en vLLM, llama.cpp, Ollama ni TGI.
- Idioma: el modelo base esta especializado en coreano y no se documentan capacidades en castellano ni en otros idiomas.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados por el autor.
- Licencia: Apache-2.0 heredada del modelo base, sin restricciones adicionales conocidas para uso comercial, aunque conviene revisar los terminos del modelo base.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, sin comunidad que lo respalde.

## Enlaces

- Modelo cuantizado: https://huggingface.co/cookieshake/ZETIC-Qwen4-35B-A3B-Korean-oQ4
- Modelo base: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
