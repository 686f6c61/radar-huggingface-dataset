# abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-STRATA

## Resumen

Inkling-2-Mini-abliterated-FITQ2-3.5bpw-STRATA es un paquete de pesos cuantizados del modelo Inkling-2-Mini en su variante "abliterated" (sin rechazo o abliteration) y asignación FITQ2 de 3.5 bits por peso (bpw). Lo publica el usuario abliter8-ai en Hugging Face el 24 de diciembre de 2026, y deriva directamente de `abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw`. No es un modelo entrenado desde cero, sino una reempaquetado en formato STRATA v1.1 que conserva los bloques de expertos en codificación nativa GGUF_RAW Q8_0.

La relevancia de este paquete es logística y técnica: redistribuye los pesos en un contenedor STRATA con 3072 bloques de expertos Q8_0 y 646 tensores de tronco, verificación de hashes mediante `SHA256SUMS` y un lanzador (`inkling.sh`) que configura `--layer-split auto --draft off --kv fp16`. El tamaño nativo de los pesos es de 27,275 GiB (el repositorio ocupa 29,3 GB), sin contar buffers de ejecución ni la caché KV.

La ficha no dispone de información sobre arquitectura original, número de parámetros, contexto, idiomas, licencia ni benchmarks: la model card únicamente documenta el proceso de empaquetado y validación. Cualquier evaluación de calidad debe remitirse al checkpoint padre, cuyos valores de perplejidad y KL no son transferibles a este paquete según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (contiene bloques de expertos, lo que sugiere arquitectura MoE en el modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 3.5 bpw en el modelo padre; expertos en GGUF_RAW Q8_0 dentro del paquete STRATA; KV cache en fp16 segun el lanzador |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | STRATA v1.1 (contenedor propio) con bloques GGUF_RAW Q8_0 |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo base Inkling-2-Mini ni sobre su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). El nombre del checkpoint padre indica que se trata de una variante "abliterated", es decir, una modificación destinada a eliminar mecanismos de rechazo, aunque el autor no detalla el método ni el alcance. Tampoco se documenta la asignación FITQ2 de 3,5 bpw más allá de que define la asignación de precisión por peso.

Lo que sí describe la model card es el empaquetado STRATA: 3072 bloques de expertos codificados en Q8_0 nativo y 646 tensores de tronco, con verificación de cada hash de sección mediante una autocomprobación en CPU. El autor advierte que la codificación nativa puede alterar la calidad y que las métricas de perplejidad y KL del checkpoint padre solo aplican a ese checkpoint, no a esta redistribución. En las pruebas del autor, el cargador rápido estándar de una sola GPU produjo texto incorrecto, y con las opciones del lanzador (`--layer-split auto --draft off --kv fp16`) sobre una B200 el modelo respondió 62 a 37 + 25 y Tokyo a la capital de Japón, con secuencias de tokens idénticas a la importación GGUF de Strata.

## Capacidades

- Generación de texto y razonamiento básico: el autor reporta aciertos en dos preguntas de control (una suma y una pregunta de conocimiento).
- Funcionamiento como modelo de lenguajes de tipo conversacional, siempre que se use el lanzador incluido.
- Compatibilidad con el ecosistema Strata mediante importación GGUF, lo que abre la puerta a herramientas de cuantización GGUF existentes.
- Exclusión explícita de visión y de DSpark: estas capacidades del modelo padre no están presentes en este paquete.
- Tool calling, uso de agentes, capacidades multilingües, código, matemáticas avanzadas o modo de pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Validación de portabilidad de cuantizaciones: usar este paquete para comprobar que la importación STRATA/GGSF reproduce exactamente las secuencias de tokens del checkpoint padre, tal como hizo el autor en CPU y en B200.
- Experimentos en máquinas con memoria limitada: el reparto por capas (`--layer-split auto`) permite distribuir los 27,275 GiB de pesos nativos entre varias GPU, lo que facilita probar el modelo en configuraciones multi-GPU modestas en vez de exigir una GPU de gran memoria.
- Pipelines de verificación de integridad de artefactos de modelos: el paquete incluye `SHA256SUMS` y hashes por sección, por lo que encaja en flujos MLOps que exigen comprobar la integridad de pesos antes de servir.
- Investigación sobre alineación y rechazo: al derivar de un checkpoint "abliterated", sirve para estudios comparativos sobre el efecto de eliminar el rechazo, siempre que se respeten las restricciones legales y éticas aplicables y la licencia del modelo base.
- Despliegue local con cuantización agresiva: la asignación de 3,5 bpw del padre busca reducir el espacio de pesos; este paquete permite servir esa variante con KV en fp16 y sin decodificación especulativa (`--draft off`).
- Evaluación comparativa de cargadores: útil para contrastar el comportamiento del cargador estándar frente al lanzador recomendado, que en pruebas del autor dio texto correcto donde el cargador rápido falló.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta dos comprobaciones cualitativas: la respuesta 62 a 37 + 25 y Tokyo a la capital de Japón, y la coincidencia de secuencias de tokens con la importación GGUF de Strata.

## Requisitos de hardware

- Peso nativo: 27,275 GiB (repositorio de 29,3 GB). Sumar buffers de ejecución, el espacio de activaciones y la caché KV en fp16.
- En una B200 el autor obtuvo respuestas correctas con `--layer-split auto --draft off --kv fp16`; no reporta latencia ni tokens por segundo.
- El reparto por capas automático permite distribuir el modelo entre varias GPU, opción recomendable para configuraciones por debajo de los 27 GiB de memoria libre.
- No se indica si el modelo cabe en GPU de consumo (RTX 4090, etc.); dado el tamaño de los pesos, sería necesario un reparto entre varias tarjetas o un sistema con memoria unificada, dato no confirmado por el autor.
- El cargador rápido estándar de una sola GPU produjo salida incorrecta en las pruebas del autor, por lo que debe usarse el lanzador `inkling.sh` con la versión de `strata-inkling` de la revisión `1503ce9f3b2b175c7b1feb74c1f2dd5cf58656e2`.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este paquete.

## Comparativa con modelos similares

| Modelo | Relación | Estado |
|---|---|---|
| abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw | Checkpoint padre con la misma asignación de 3,5 bpw en formato convencional | Disponible en Hugging Face |
| Paquete STRATA de este repositorio | Redistribución con expertos en Q8_0 GGUF_RAW, lanzador y verificaciones | Disponible en Hugging Face |

No se dispone de modelos comparables externos en la información proporcionada: no hay datos de parámetros, contexto, rendimiento ni licencia del modelo base, por lo que no es posible construir una comparativa cuantitativa fiable frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay licencia declarada en la información disponible: debe consultarse la del modelo base antes de cualquier uso comercial o redistribución.
- La cuantización FITQ2 de 3,5 bpw y la reecondificación nativa de los bloques de expertos pueden degradar la calidad; el propio autor advierte que las métricas del checkpoint padre no son transferibles.
- El cargador rápido estándar de una sola GPU produjo texto incorrecto en las pruebas del autor; el uso sin el lanzador recomendado conlleva riesgo de salidas corruptas.
- La variante "abliterated" implica que los mecanismos de rechazo del modelo han sido modificados: esto incrementa el riesgo de contenido inapropiado, sesgos y salidas no seguras en producción, especialmente en aplicaciones de cara al usuario.
- Riesgo de alucinación y sesgos: no hay información publicada sobre evals de seguridad, sesgo o robustez para este paquete.
- Vision y DSpark no están incluidos, por lo que no pueden usarse capacidades multimodales del modelo padre.
- El contexto máximo efectivo no está documentado; no debe asumirse una ventana larga sin medirla.
- La memoria necesaria es elevada (27,275 GiB de pesos más caché KV y buffers), lo que restringe el despliegue a sistemas con varias GPU o nodos de gran memoria.
- Al tratarse de un repositorio recién creado (0 descargas, 0 likes) no hay evidencia comunitaria de fiabilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-STRATA
- Checkpoint padre: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw
