# bikashkalita0rrr/Q-mini-v1-2m

## Resumen

Q-mini-v1-2m es un modelo de lenguaje experimental de 1.887.644 parámetros desarrollado por Bikash Kalita (usuario `bikashkalita0rrr` en Hugging Face). Se presenta como un modelo "Add/Sub" construido desde cero, con pesos cuantizados a 2 bits sobre un alfabeto de cinco símbolos, cuatro capas, dos expertos y sin mecanismo de atención. No es un transformer convencional ni un modelo de propósito general: es un experimento de arquitectura y cuantización extrema orientado a explorar representaciones de muy baja precisión.

El modelo se distribuye principalmente como un archivo empaquetado `qmini_2m_packed.qma` de 579.346 bytes en un formato binario propietario `QMA5` (cabecera JSON y carga comprimida con zlib), acompañado de un checkpoint SFT en formato PyTorch (`.pt`) con pesos maestros en float32. La model card es inusualmente honesta: documenta que el archivo `.qma` no ha sido probado en inferencia, que no puede cargarse con el código publicado y que el checkpoint SFT sí probado obtuvo 0 respuestas coherentes de 15 en una prueba conversacional.

Su relevancia es, por tanto, documental y de investigación, no práctica. Resulta útil como caso de estudio sobre verificación de arquitecturas, cuantización de pesos a 2 bits y los riesgos de confundir la convergencia de la pérdida de entrenamiento con la adquisición de capacidades conversacionales. No debe evaluarse como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Add/Sub, sin atención, 4 capas, 2 expertos, kernel_size 7 |
| Parametros totales | 1.887.644 (123 tensores, pesos maestros float32) |
| Parametros activos | no disponible (arquitectura con 2 expertos, sin datos de enrutamiento) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Pesos de 5 símbolos (-1.5, -0.5, 0.0, 0.5, 1.5) con escala por tensor (mean\|w\| * 1.4); empaquetado en formato QMA5 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.qma` (QMA5, binario propietario) y `.pt` (checkpoint PyTorch) |
| d_model | 128 |
| d_hidden | 448 |
| Vocabulario | 264 (tokenizador BPE a nivel de byte) |
| Tamano del repo | 0.0 GB (archivo `.qma` de 579.346 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una red Add/Sub de cuatro capas con dos expertos, dimensión de modelo 128, dimensión oculta 448 y tamaño de kernel 7. No incorpora atención, lo que la aleja del paradigma transformer y la sitúa en la familia de modelos convolucionales o de mezcla local con enrutamiento por expertos. Los pesos se almacenan sobre un alfabeto de cinco símbolos con una escala por tensor, lo que equivale a una cuantización efectiva de aproximadamente 2 bits por peso. El vocabulario es de 264 tokens mediante BPE a nivel de byte.

El entrenamiento se realizó en dos fases documentadas: un checkpoint SFT en el paso 2000 y un empaquetado posterior en el paso 12000 bajo la etapa `auto_liquid_c1`. La model card indica que la pérdida de entrenamiento descendió, pero que la capacidad conversacional no se materializó. No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF, DPO u otras técnicas de alineamiento. La verificación de la arquitectura se realizó cargando el checkpoint con `torch.load(weights_only=True)` y contando los tensores almacenados.

## Capacidades

- Generación de texto: técnicamente produce secuencias de tokens, pero sin coherencia semántica verificada.
- Razonamiento: no demostrado; la prueba conversacional de 15 preguntas obtuvo 0 respuestas sensatas.
- Código y matemáticas: no soportados según la propia model card (no cuenta, no sigue instrucciones de formato).
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el tokenizador es BPE a nivel de byte, lo que en teoría permitiría cualquier byte, pero no hay evidencia de competencia lingüística.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Estudio de cuantización extrema: sirve para analizar cómo se comporta una red con pesos de cinco símbolos y escala por tensor, comparando la pérdida de entrenamiento con la calidad de generación en un entorno controlado y reproducible.
- Verificación de arquitecturas y formatos: el repositorio incluye documentos de verificación (`VERIFICATION_ARCHITECTURE.md`, `VERIFICATION_QMA.md`) que pueden usarse como plantilla para auditar checkpoints y formatos binarios propios.
- Docencia sobre evaluación de modelos: el caso 0/15 es un ejemplo concreto de por qué la pérdida de entrenamiento no es un indicador suficiente de capacidad conversacional y de la necesidad de pruebas de inferencia independientes.
- Investigación en tokenizadores de byte: con vocabulario de 264 tokens, puede emplearse para experimentos sobre cómo afecta un vocabulario mínimo a la representación de texto en lenguas con alfabetos no latinos.
- Pruebas de pipelines de carga: el código de `load_addsub_export` y el CLI de generación permiten practicar la integración de checkpoints PyTorch con tokenizadores y validación de hashes SHA-256.
- Referencia negativa en comparativas: útil como línea base de muy bajo rendimiento para calibrar métricas automáticas de coherencia en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación documentada es una prueba conversacional de 15 preguntas ejecutada en Google Colab el 28 de noviembre de 2026, con decodificación greedy, temperatura 0, máximo 64 tokens y penalización de repetición 1.18, que arrojó 0 respuestas sensatas de 15. Ejemplos citados: "Hi" produjo "The company of the subjective of the stream of the state of the"; "How are you?" produjo "The completion of the subs are a good of the state of the compan"; y "Count from 1 to 10" produjo "The company of the subside of the stream of the state of the col". No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra suite estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el checkpoint float32 (1,89 M de parámetros); el archivo `.qma` ocupa 579.346 bytes, por lo que cabría en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna específica; el modelo se ejecutó en CPU en Google Colab.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria; también en Raspberry Pi y entornos embebidos.
- Opciones de despliegue: el repositorio `lion36508/Q-mini-light-0.7M` incluye un CLI propio (`python -m qmini_addsub.generate`) con PyTorch CPU-only. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el formato `.qma` no tiene decodificador publicado.
- Latencia y throughput: no disponibles. La prueba se ejecutó con 64 tokens máximos en CPU sin métricas de tiempo publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| Q-mini-v1-2m | 1,89 M | 512 | Add/Sub, sin atención, 2 expertos, 2 bits | Apache 2.0 | Experimental; 0/15 en prueba conversacional |
| Q-mini-light-0.7M (lion36508) | 0,7 M (según nombre) | no disponible | no disponible | no disponible | Repositorio de referencia citado por el autor |
| Modelos transformer pequeños (p. ej. familia TinyLlama) | 1,1 B | 2048 | Transformer decoder | Apache 2.0 | Uso general con capacidades conversacionales verificadas |

La comparación con modelos de la misma categoría es limitada porque Q-mini-v1-2m no es un transformer de propósito general y no comparte escala ni objetivos con los modelos pequeños habituales. El repositorio `lion36508/Q-mini-light-0.7M` es la referencia más cercana mencionada, pero no se dispone de sus especificaciones completas.

## Limitaciones y advertencias

- El modelo no responde preguntas, no cuenta, no narra historias ni sigue instrucciones de formato; la propia model card desaconseja explícitamente usarlo como chatbot.
- El archivo `qmini_2m_packed.qma` no ha sido probado en inferencia y no puede cargarse con el código publicado: usa un formato `QMA5` sin decodificador, mientras que `load_addsub_export` espera un ZIP.
- El archivo `.qma` corresponde al paso 12000 (`auto_liquid_c1`), mientras que la prueba de inferencia se hizo sobre el checkpoint SFT del paso 2000; son pesos de ejecuciones distintas.
- El archivo `.qma` no almacena hash de integridad, por lo que no es posible detectar corrupción desde el propio archivo.
- No se incluye un runtime de inferencia solo para enteros; el repositorio es un modelo de referencia y entrenamiento en PyTorch.
- Riesgo de alucinación: total, dado que la salida es ensalada de palabras independiente de la entrada.
- Sesgos conocidos: no documentados, pero el vocabulario de 264 tokens y la ausencia de datos de entrenamiento publicados impiden evaluar sesgos lingüísticos o culturales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado técnico del modelo hace inviable cualquier despliegue en producción.
- Idiomas soportados: no documentados; no hay evidencia de competencia en ningún idioma.

## Enlaces

- Hugging Face: https://huggingface.co/bikashkalita0rrr/Q-mini-v1-2m
- Repositorio de código citado: https://github.com/lion36508/Q-mini-light-0.7M
- Repositorio de referencia en Hugging Face: https://huggingface.co/lion36508/Q-mini-light-0.7M
- Documentos de verificación mencionados en la model card: `VERIFICATION_ARCHITECTURE.md`, `VERIFICATION_QMA.md`, `INFERENCE_TESTS.md` (incluidos en el repositorio del modelo)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
