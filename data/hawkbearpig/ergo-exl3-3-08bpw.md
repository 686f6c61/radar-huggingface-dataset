# HawkBearPig/Ergo-EXL3-3.08bpw

## Resumen

Ergo EXL3 3.08bpw es una cuantización de precisión mixta en formato EXL3 del modelo Ergo de Amazon, publicado por el usuario independiente HawkBearPig. El modelo base, Amazon-FMR/Ergo-bf16, es un transformer de arquitectura MoE (mixture of experts) orientado a generación de texto en inglés. Esta versión comprime los pesos a aproximadamente 3,08 bits por peso, reduciendo el peso total del repositorio hasta unos 435 GB frente a los 537,7 GB del repo completo en Hugging Face, lo que facilita su despliegue en clústeres multinodo con menos memoria por nodo.

La relevancia de esta ficha radica en que se trata de una cuantización de un modelo de gran escala pensada para inferencia distribuida: el autor indica que en un despliegue de cuatro nodos se ahorran unos 5,5 GiB de memoria por nodo y que cada token decodificado lee aproximadamente un 9 % menos de bytes de pesos. No obstante, el repositorio está marcado como incompleto en el momento de la consulta (los ficheros de capas llegan de forma incremental, de `layer-000` a `layer-063`), y el propio autor advierte de que debe esperarse al fichero `SHA256SUMS` antes de usar los pesos.

La información disponible sobre el modelo base es escasa: no se detallan el número de parámetros totales ni activos, la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks. Esta ficha recoge únicamente los datos verificables en la model card y en los metadatos de Hugging Face, indicando explícitamente "no disponible" en el resto de apartados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), según tags del repo; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE, pero sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,08 bits por peso, precisión mixta (menos bits en expertos, 5 bits en atención y matrices de expertos compartidos) |
| Idiomas soportados | en (inglés) |
| Licencia | amazon-ergo-open-weight-license (con Acceptable Use Policy) |
| Formato de pesos | EXL3 (ficheros por capa, `layer-000` a `layer-063`); no se indica safetensors ni GGUF |
| Tamano del repositorio | 537,7 GB (repo completo en Hugging Face); pesos cuantizados ~435 GB según el autor |
| Modelo base | Amazon-FMR/Ergo-bf16 |
| Pipeline | text-generation |
| Autor de la cuantización | HawkBearPig (no afiliado a Amazon) |

## Arquitectura y entrenamiento

El modelo base es Amazon Ergo, un transformer con arquitectura de mezcla de expertos (MoE) según los tags del repositorio. No se dispone de información publicada en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se detallan innovaciones técnicas del modelo original como atención lineal, decodificación especulativa o mecanismos híbridos.

La contribución de esta versión es exclusivamente de cuantización: se aplica el formato EXL3 con precisión mixta, asignando menos bits a las matrices de expertos y 5 bits a las matrices de atención y de expertos compartidos. El objetivo declarado es reducir el coste de decodificación (menos bytes leídos por token, aproximadamente un 9 % menos) y la huella de memoria por nodo en despliegues distribuidos (unos 5,5 GiB menos por nodo en una partición de cuatro nodos). No se documenta el proceso de calibración ni el algoritmo exacto de asignación de bits por capa.

## Capacidades

- Generación de texto en inglés: pipeline declarado como `text-generation`.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible; el modelo base no detalla capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language` del repo.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Despliegue en clúster multinodo: el formato EXL3 por capas está pensado para particionar el modelo entre varios nodos.

## Casos de uso

- Inferencia distribuida de gran escala: el formato EXL3 por capas permite repartir el modelo entre varios nodos; el autor cuantifica un ahorro de unos 5,5 GiB por nodo en una partición de cuatro, lo que reduce los requisitos de memoria agregada del clúster.
- Servicio de generación de texto en inglés: al ser un modelo de tipo `text-generation`, puede emplearse como backend de APIs de completado de texto, siempre que se cumplan los términos de la licencia de Amazon.
- Investigación sobre cuantización de MoE: sirve como caso de estudio de precisión mixta (menos bits en expertos, 5 bits en atención y expertos compartidos) y de su impacto en el coste de decodificación.
- Evaluación comparativa de formatos de cuantización: permite contrastar EXL3 a 3,08 bpw con la variante 3.25bpw del mismo autor en términos de memoria por nodo y bytes leídos por token.
- Despliegue en entornos con presupuesto de memoria ajustado: la reducción de tamaño (~435 GB frente al repo completo de 537,7 GB) facilita alojar el modelo en infraestructuras con menos VRAM agregada.
- Reproducción de pipelines de cuantización: el repo documenta la generación incremental de capas y los checksums, lo que resulta útil para validar flujos de cuantización reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas operativas de la cuantización: aproximadamente 435 GB de pesos, unos 5,5 GiB menos de memoria por nodo en una partición de cuatro nodos y un 9 % menos de bytes de pesos leídos por token decodificado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el peso de los ficheros ronda los 435 GB, por lo que la inferencia requiere memoria agregada muy superior a la de una GPU individual.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del modelo, se deduce un despliegue multinodo con GPUs de centro de datos (A100, H100 u equivalentes), aunque el autor no lo confirma.
- ¿Cabe en GPU de consumo? No, según el tamaño de los pesos (~435 GB) y el diseño multinodo descrito.
- Opciones de despliegue: no se indican frameworks compatibles (vLLM, llama.cpp, Ollama, TGI); el formato EXL3 y la estructura por capas sugieren un runtime específico para EXL3, no documentado en la información disponible.
- Latencia y throughput: no disponibles; solo se indica una reducción relativa del 9 % en bytes leídos por token decodificado respecto a la variante 3.25bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HawkBearPig/Ergo-EXL3-3.08bpw | no disponible | no disponible | EXL3 3,08 bpw, mixta | amazon-ergo-open-weight-license | Repo incompleto en la fecha de consulta |
| HawkBearPig/Ergo-EXL3-3.25bpw | no disponible | no disponible | EXL3 3,25 bpw | amazon-ergo-open-weight-license | Publicado por el mismo autor |
| Amazon-FMR/Ergo-bf16 | no disponible | no disponible | bf16 (sin cuantizar) | amazon-ergo-open-weight-license | Modelo base original de Amazon |

No se dispone de datos de rendimiento (benchmarks) para ninguno de los tres, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Repositorio incompleto: el autor indica que los ficheros de capas llegan de forma incremental y que debe esperarse al fichero `SHA256SUMS` antes de usar los pesos; usarlo antes puede producir cargas corruptas o incompletas.
- Licencia restrictiva: la Amazon Ergo Open-Weights License incluye una Acceptable Use Policy; es obligatorio revisar sus términos antes de cualquier uso comercial o redistribución.
- Falta de aval de Amazon: el autor declara explícitamente que Amazon no produjo ni respaldó esta cuantización.
- Idiomas: solo inglés según los metadatos; no hay soporte multilingüe documentado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización agresiva (3,08 bpw), es esperable cierta degradación de calidad respecto al modelo en bf16, aunque no se cuantifica.
- Sin benchmarks: no hay datos que permitan evaluar la pérdida de rendimiento frente al modelo base.
- Requisitos de infraestructura: el tamaño (~435 GB) y el diseño multinodo hacen inviable su uso en hardware de consumo.
- Metadatos incompletos: no se especifican parámetros, contexto ni framework de inferencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw
- Variante 3.25bpw del mismo autor: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Modelo base Amazon Ergo (bf16): https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia del modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
