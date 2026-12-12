# Bhima68/gemma-4-12b-abliterated-thai-story-GGUF

## Resumen

Bhima68/gemma-4-12b-abliterated-thai-story-GGUF es una cuantizacion GGUF de un modelo derivado de la familia Gemma 4 de 12B, orientada especificamente a la generacion de ficcion creativa en tailandes. El autor, Bhima68, parte del modelo lucifer053/gemma-4-12B-it-uncensored-th-abliterated, que a su vez es una version "abliterated" (con las capas de rechazo suprimidas) y ajustada para tailandes del Gemma 4 12B instruct. Esta publicacion no entrena pesos nuevos: su aportacion es la cuantizacion con calibracion imatrix sobre un corpus privado de ficcion tailandesa, lo que mejora la fidelidad de los pesos cuantizados en ese dominio concreto.

El modelo resuelve un problema muy especifico: disponer de un modelo de ~12B parametros ejecutable en CPU (o GPU de gama baja) que genere prosa tailandesa coherente y sin las restricciones de contenido del modelo original, para escritores y desarrolladores que trabajan con narrativa en ese idioma. Con 11.907.350.576 parametros reales y un repositorio de 37,4 GB que incluye las variantes IQ4_XS, IQ4_NL y F16, la ficha se centra en las versiones cuantizadas de ~6,6-7 GB, pensadas para llama.cpp y LM Studio.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de cuantizacion con imatrix especifico por idioma y dominio, y porque el ecosistema de modelos "abliterated" y de cuantizaciones comunitarias para lenguas de bajos recursos (como el tailandes) crece con independencia de los lanzamientos oficiales. La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque conviene verificar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, segun modelo base; detalles no disponibles) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16384 tokens (configuracion recomendada por el autor); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ4_XS, IQ4_NL, F16 |
| Idiomas soportados | Tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Gemma 4 en su variante de 12B parametros, un transformer decoder-only. El autor de esta ficha no aporta detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion del dataset de preentrenamiento, por lo que esos datos se consideran no disponibles. El modelo base lucifer053/gemma-4-12B-it-uncensored-th-abliterated incorpora dos modificaciones sobre el Gemma 4 12B instruct original: un ajuste para tailandes y una "abliteracion", tecnica que elimina o atenua la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo ante ciertos contenidos.

La contribucion tecnica de esta publicacion es la cuantizacion. Se genero una matriz de importancia (imatrix) a partir de un corpus privado de ficcion tailandesa de 501 fragmentos, que cubre aproximadamente el 100 % del archivo fuente segun la model card. Esa imatrix se usa para calibrar los pesos cuantizados IQ4_XS e IQ4_NL, de modo que los errores de cuantizacion se concentren menos en los canales relevantes para la prosa narrativa en tailandes. El resultado son dos variantes de ~6,64 GB (IQ4_XS) y ~6,98 GB (IQ4_NL), mas una referencia F16 de ~23,8 GB. No se documenta ningun proceso de RLHF, DPO o ajuste adicional en esta publicacion.

## Capacidades

- Generacion de texto narrativo y creativo en tailandes, con enfasis en ficcion y descripcion de escenas.
- Conversacion multi-turno (etiqueta conversational), adecuada para dialogos y continuaciones narrativas.
- Generacion de prosa larga dentro de una ventana de contexto de 16384 tokens.
- Escritura creativa con temperatura recomendada de 0,7-0,9, orientada a variacion estilistica.
- Comportamiento "uncensored" heredado del modelo base abliterated: menor tasa de rechazos ante contenido sensible, con variabilidad segun el caso.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue limitada al tailandes segun la model card; el rendimiento en otros idiomas no esta documentado.

## Casos de uso

- Escritura de ficcion en tailandes: el modelo esta calibrado con imatrix sobre corpus narrativo tailandes, por lo que genera prosa y descripciones con mayor fidelidad que una cuantizacion generica del mismo base. Se usaria como asistente de redaccion en un editor o en LM Studio.
- Continuacion de relatos y novelas por capitulos: con 16384 tokens de contexto puede mantener personajes, tramas y estilo a lo largo de fragmentos extensos, aprovechando la temperatura alta para variar el registro.
- Generacion de dialogos para guiones o videojuegos en tailandes: la naturaleza conversacional del modelo permite producir intercambios multi-turno entre personajes con coherencia de voz.
- Prototipado de herramientas de escritura creativa en local: al ser GGUF de ~6,6 GB, cabe en equipos sin GPU dedicada y permite iterar sin coste de API, integrado via llama.cpp o LM Studio.
- Investigacion sobre cuantizacion con imatrix por dominio: el repositorio sirve como caso de estudio reproducible de como una imatrix de ficcion afecta a la calidad de IQ4_XS frente a IQ4_NL en una lengua de bajos recursos.
- Generacion de contenido narrativo para audiencias tailandesas en entornos con requisitos de privacidad: al ejecutarse en local (CPU, 0 capas offloaded a GPU), los textos no salen del equipo, lo que encaja en flujos editoriales confidenciales.
- Educacion y practica del tailandes como lengua extranjera: el modelo puede producir textos de ejemplo y variaciones de estilo para materiales de lectura, siempre con revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta cifras de velocidad en CPU con las opciones recomendadas (contexto 16384, KV cache Q8_0, 0 capas en GPU, hilos iguales a nucleos fisicos): aproximadamente 3,4 tok/s con IQ4_XS y 1,6 tok/s con IQ4_NL. No se proporcionan datos de MMLU, HumanEval, GSM8K ni evaluaciones en tailandes.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU si se ejecuta en CPU; con offload completo, IQ4_XS necesita aproximadamente 6,6 GB mas overhead de KV cache, e IQ4_NL aproximadamente 7 GB mas overhead.
- KV cache: con contexto 16384 y cuantizacion Q8_0, el autor recomienda esa configuracion para reducir memoria; el consumo exacto de KV cache no esta documentado.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 3060 de 12 GB, RTX 4070, RTX 4090, A100 o H100 podrian alojar la variante IQ4_XS con offload total, aunque el autor plantea el uso en CPU.
- Cabe en GPU de consumo: si, las variantes IQ4 caben en GPUs con 8-12 GB de VRAM con contexto moderado; la F16 de 23,8 GB requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp y LM Studio son las documentadas; al ser GGUF, tambien es compatible con otros runners de llama.cpp (Ollama, por ejemplo), aunque no se mencionan explicitamente.
- Latencia y throughput: en CPU, ~3,4 tok/s (IQ4_XS) y ~1,6 tok/s (IQ4_NL) segun el autor; el rendimiento en GPU no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Bhima68/gemma-4-12b-abliterated-thai-story-GGUF | 11,9B | 16384 (recomendado) | Tailandes | Apache 2.0 | GGUF (IQ4_XS, IQ4_NL, F16) | Cuantizacion con imatrix de ficcion tailandesa |
| lucifer053/gemma-4-12B-it-uncensored-th-abliterated | 11,9B (segun base) | no disponible | Tailandes | no disponible en la informacion | safetensors (presumiblemente) | Modelo base sin cuantizar; permite otras cuantizaciones |
| Gemma 4 12B instruct (original) | ~12B | no disponible | Multilingue | licencia Gemma (no verificada aqui) | safetensors, GGUF oficiales | Referencia no abliterated; mayor filtrado de contenido |

La comparacion con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada. Conviene senalar que el modelo base declara una licencia distinta de la Apache 2.0 de esta cuantizacion, por lo que la comparativa de licencias debe verificarse en el repositorio original.

## Limitaciones y advertencias

- La abliteracion reduce los rechazos, pero no elimina sesgos ni garantiza un comportamiento seguro: el filtrado de contenido "puede variar" segun la propia model card.
- Riesgo de alucinacion inherente a los modelos de ~12B, especialmente en datos factuales; en ficcion el riesgo se traslada a incoherencias de trama o a mezclar elementos del corpus de calibracion.
- El modelo esta pensado exclusivamente para tailandes; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- La licencia declarada es Apache 2.0, pero el modelo base lucifer053/gemma-4-12B-it-uncensored-th-abliterated y el Gemma 4 original pueden imponer condiciones adicionales; verificar antes de uso comercial.
- El corpus de calibracion imatrix es privado (501 fragmentos de ficcion tailandesa), lo que impide auditar su composicion y sesgos.
- La velocidad en CPU es baja (~3,4 tok/s en IQ4_XS), lo que limita su uso interactivo; para produccion conviene evaluar offload a GPU.
- No hay benchmarks publicados, por lo que la calidad relativa frente a otras cuantizaciones o al modelo base no esta cuantificada.
- El contexto recomendado de 16384 tokens puede reducirse en funcion de la memoria disponible; superarlo no esta validado por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bhima68/gemma-4-12b-abliterated-thai-story-GGUF
- Modelo base: https://huggingface.co/lucifer053/gemma-4-12B-it-uncensored-th-abliterated
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- No se han encontrado en la informacion disponible papers, blogs, demos ni repositorios adicionales asociados a esta publicacion.
