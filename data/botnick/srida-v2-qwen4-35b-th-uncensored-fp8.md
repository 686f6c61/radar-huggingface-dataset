# botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8

## Resumen

Srida v2 · Qwen4-35B-A3B · TH · Uncensored · FP8 es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B en su variante "uncensored", orientado al idioma tailandés y publicado por el usuario botnick. Se distribuye en formato FP8 (coma flotante de 8 bits) con pesos en safetensors y una licencia Apache 2.0. El modelo parte de OpenUncensored/Qwen4-35B-A3B-Uncensored y toma como referencia la variante tailandesa centillex/Qwen4-35B-A3B-TH-GGUF, lo que sugiere un proceso de adaptación lingüística al tailandés sobre una base ya "abliterada" o sin rechazos.

La arquitectura es de tipo mezcla de expertos (MoE), con 56.823.261.843 parámetros totales según los pesos reales del repositorio, aunque la nomenclatura del modelo indica 35B y 3B activos por token. El contexto, la composición exacta del dataset de entrenamiento y los detalles del proceso de ajuste no están documentados en la información disponible: la model card indica explícitamente que los archivos siguen subiéndose y que la documentación, benchmarks y guías de uso se publicarán más adelante.

Su relevancia es doble: por un lado, cubre el hueco de modelos abiertos con buen soporte de tailandés; por otro, forma parte de la ola de variantes "uncensored" de Qwen4-35B que, según la prensa especializada, han acumulado millones de descargas en Hugging Face. No obstante, al tratarse de una publicación en curso, con cero descargas y cero likes en el momento de redactar esta ficha, debe considerarse un artefacto en estado embrionario y no apto todavía para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (según safetensors); la nomenclatura indica 35B |
| Parametros activos | 3B (según la nomenclatura A3B; no verificado de forma independiente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta versión); el autor anuncia también NVFP4 y GGUF en repos separados |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |
| Tamano del repositorio | 60,2 GB |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Referencia tailandesa | centillex/Qwen4-35B-A3B-TH-GGUF |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo de mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 56.800 millones de parámetros totales y, según la nomenclatura del nombre, 3.000 millones activos por token. Esta configuración permite un coste de inferencia por token mucho menor que el de un modelo denso del mismo tamaño total, a cambio de un mayor consumo de memoria para almacenar todos los expertos. La versión publicada está cuantizada a FP8, lo que reduce el peso en memoria respecto a los pesos originales en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones de alineación. El calificativo "uncensored" y el modelo base OpenUncensored sugieren que se ha eliminado o reducido el comportamiento de rechazo típico de los modelos alineados, probablemente mediante técnicas de abliteration o ajuste fino sobre datos sin filtro, pero este extremo no está documentado en la información proporcionada. Tampoco se detalla la innovación técnica del ajuste tailandés más allá de la referencia al modelo centillex.

## Capacidades

- Generación de texto en tailandés e inglés, con especial énfasis en el primero según los tags del repositorio.
- Razonamiento y generación de código: capacidades heredadas de la familia Qwen4, aunque no verificadas en esta variante concreta.
- Comportamiento "uncensored": se espera una menor tasa de rechazos ante peticiones que los modelos alineados estándar rechazarían.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible; los tags no indican modalidad distinta de texto.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en tailandés: el modelo puede gestionar conversaciones multi-turno en tailandés, un idioma con menos cobertura en modelos abiertos, lo que lo hace útil para empresas que operan en Tailandia. La longitud de contexto no está documentada, por lo que habría que validarla antes de desplegarlo.
- Generación de contenido editorial en tailandés: redacción de artículos, descripciones de producto y material de marketing, aprovechando el ajuste específico al idioma.
- Investigación sobre alineación y censura: al ser una variante "uncensored", sirve para estudiar el comportamiento de modelos sin rechazos y comparar con la versión alineada de Qwen4-35B-A3B.
- Traducción inglés-tailandés: el modelo cubre ambos idiomas y puede emplearse en pipelines de traducción, aunque la calidad debe evaluarse empíricamente al no haber benchmarks publicados.
- Prototipado local con FP8: al publicarse en FP8, puede desplegarse en GPUs con suficiente memoria (ver sección de hardware) para experimentación en entornos con recursos limitados.
- Fine-tuning posterior en tailandés: al tener licencia Apache 2.0 y pesos abiertos, puede servir como base para ajustes específicos de dominio en tailandés.
- Evaluación comparativa de variantes cuantizadas: el autor publica FP8, NVFP4 y GGUF, lo que permite comparar calidad y rendimiento entre formatos en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las tablas de resultados se publicarán más adelante.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 57 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, se necesitan del orden de 64 GB o más.
- GPU recomendadas: H100 (80 GB), A100 80 GB, o configuraciones multi-GPU con A100 40 GB o L40S.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en FP8; sería necesario recurrir a la variante GGUF cuantizada a 4 bits o inferior, que el autor anuncia en un repositorio separado.
- Opciones de despliegue: vLLM y TGI para FP8 en servidor; llama.cpp u Ollama para las variantes GGUF; el formato NVFP4 anunciado apunta a GPUs Blackwell.
- Latencia y throughput: no disponibles; al ser un MoE con 3B activos, se espera un throughput por token relativamente alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Srida v2 Qwen4-35B TH Uncensored FP8 | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (en subida) | Ajuste tailandés uncensored, FP8 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B (nomenclatura) | no disponible | no disponible | Hugging Face | Modelo base sin ajuste tailandés |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8 | ~35B (nomenclatura) | no disponible | no disponible | Hugging Face | Variante FP8 del mismo linaje, sin foco en tailandés |
| Qwen4-35B-A3B (oficial) | ~35B (nomenclatura) | no disponible | Apache 2.0 (según enlace de licencia) | Hugging Face | Modelo alineado de referencia |

## Limitaciones y advertencias

- Estado de publicación: la model card advierte que los archivos siguen subiéndose y pide no descargar todavía; el repositorio tenía cero descargas y cero likes en el momento de la ficha.
- Ausencia de documentación: no hay información sobre contexto, dataset, benchmarks ni guía de uso; evaluar el modelo requiere pruebas propias.
- Comportamiento "uncensored": la reducción de rechazos implica un mayor riesgo de generar contenido dañino, ilegal o sesgado; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks no puede cuantificarse en esta variante.
- Cobertura lingüística limitada a tailandés e inglés; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base y de los datos de ajuste.
- Consumo de memoria elevado en FP8 (~57 GB de pesos), lo que excluye GPUs de consumo sin cuantización adicional.
- Posible deriva del ajuste tailandés sobre la base uncensored: sin evaluación, no puede descartarse degradación en tareas de razonamiento o código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8
- Variante NVFP4: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4
- Variante GGUF: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF
- Versión v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Referencia tailandesa GGUF: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Variante FP8 relacionada: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Artículo de Cybernews sobre el auge de variantes uncensored: https://cybernews.com/security/qwen4-35b-sparks-uncensored-ai-boom-millions-downloads/
- Guía de ejecución local de Qwen 4 35B uncensored: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Leaderboard de modelos uncensored: https://unrestricted.ai/
