# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2` es un modelo de lenguaje de investigación de 76,8 millones de parámetros desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. No es un transformer: es un modelo de lenguaje conservativo formulado como sistema lagrangiano con potencial escalar, en el que la generación se integra mediante un paso de BAOAB y las dependencias contextuales se modelan con un campo de intercambio (una "atención conservativa" de 8 cabezas) que empuja el token como una fuerza conservativa dentro del integrador.

El modelo es la variante "generation 3" de un estudio escalera (ladder study) pre-registrado que compara mecanismos de lectura de contexto bajo presupuesto de tokens idéntico. En concreto, sustituye el término de contenido de los canales de contexto por medias móviles con decaimiento entrenado y coloca en la ranura de pares un campo de intercambio basado en softmax de query contra key sobre tokens anteriores, con pesos "RFQK". Sobre OpenWebText (split de validación), declara una perplejidad asentada de 58,78 a bloque 512, en línea con la variante SR2-NP (58,51).

Su relevancia es metodológica: sirve como evidencia controlada sobre si la lectura de contexto direccionada por contenido puede implementarse como una fuerza conservativa dentro de un integrador físico, y qué coste tiene en perplejidad frente a canales de contexto con término de contenido. El contexto nominal de trabajo en las evaluaciones es de 512 tokens (bloque 512), y el modelo está entrenado solo en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo lagrangiano con potencial escalar, canales de contexto por media móvil y campo de intercambio (atención conservativa) en la ranura de pares |
| Parametros totales | 76.839.819 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Evaluado a bloque 512; longitud máxima no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (repo de 0,3 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura abandona el bloque de atención estándar. El estado del token se describe como un sistema físico con potencial escalar y se evoluciona con un integrador BAOAB (dinámica de Langevin de segundo orden), de modo que la lectura de tokens anteriores se introduce como fuerza conservativa: el campo de intercambio calcula, por cabeza, un softmax de query contra key sobre los tokens previos y empuja el token con los valores ponderados. Con los pesos fijos, esa fuerza es menos el gradiente de un potencial en el estado del propio token, lo que da al modelo su carácter completamente conservativo. El modelo tiene 2 capas y 8 cabezas en el campo de intercambio.

Los canales de contexto (cinco) son medias móviles con decaimiento entrenado y sin término de contenido ("no content term"), a diferencia de las variantes SR2-NP y SR2. El entrenamiento usa OpenWebText con idéntico conjunto de datos, calendario, lotes y semilla que SR2-NP, y un presupuesto de tokens de 0,53B. Se mencionan etiquetas del autor como "live gradients", "cfc", "fock-space", "parflm", "riemannian-geodesics" y "jacobi-metric", que describen componentes del marco experimental; no hay información sobre el proceso de alineamiento (RLHF/DPO) en la model card.

## Capacidades

- Generación de texto en inglés mediante simulación física discreta del estado del token.
- Modelado de dependencias de contexto mediante el campo de intercambio (atención conservativa de 8 cabezas).
- Recuperación de tokens lejanos por contenido: según el autor, desactivar el campo cuesta 1,58 nats por token lejano recordado.
- Copia de secuencias aleatorias repetidas: el autor reporta aproximadamente 6,2 nats en la segunda copia, mejor que SR2 y SR2-NP.
- Autorreporte de que tres cabezas de la segunda capa apuntan al token recordado.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Multilingüismo: no disponible; solo inglés.

## Casos de uso

- **Investigación sobre arquitecturas no transformer:** el modelo permite reproducir ablaciones controladas de mecanismos de contexto (término de contenido frente a campo conservativo) con presupuesto de tokens y semilla fijos, comparando perplejidad a bloque 512.
- **Estudio de memoria de largo alcance en modelos pequeños:** gracias a su capacidad declarada de recordar tokens lejanos por contenido (1,58 nats de coste al desactivar el campo), sirve para experimentos de recuperación de información en ventanas de 512 tokens.
- **Validación de modelos físicos/informados por física:** útil para grupos que trabajan con integradores BAOAB, potenciales gaussianos anisotrópicos o formulaciones lagrangianas aplicadas a secuencias, como banco de pruebas reproducible.
- **Análisis de interpretabilidad de cabezas de atención conservativa:** el autor documenta que tres cabezas de la segunda capa señalan al token recordado, lo que permite estudiar circuitos de copia en un modelo de 76M de parámetros entrenable en hardware modesto.
- **Evaluación de copia de secuencias:** el rendimiento reportado (~6,2 nats en la segunda copia de una secuencia aleatoria) lo hace adecuado como referencia en experimentos de copia y memorización frente a variantes con registros Fock.
- **Docencia y divulgación:** con 76,8M de parámetros y pesos de 0,3 GB, es viable ejecutarlo en un portátil con GPU consumer para demostrar dinámicas conservativas aplicadas a generación de texto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Canales de contexto | Ranura de pares | Parametros | PPL asentada (OpenWebText val, bloque 512) |
|---|---|---:|---:|---:|
| Este modelo (SR2-NP-NC-XF) | medias móviles, sin término de contenido | campo de intercambio, 8 cabezas | 76.839.819 | 58,78 |
| SR2-NP | con término de contenido | vacía | 76.434.307 | 58,51 |
| SR2 | con término de contenido | fuerza de pares enrutada (16 tokens) | 76.572.110 | 58,32 |
| SR2-NC | medias móviles, sin término de contenido | fuerza de pares enrutada | No disponible en el extracto | No disponible en el extracto |
| SR2-NP-NC-RC (brazo compañero) | sin término de contenido | lectura de 32 registros Fock | No disponible | 64,06 |
| SR2-NP-NC-XF-L8 (8 capas) | sin término de contenido | campo de intercambio | No disponible | 55,13 |
| SR2-NP-L8 (8 capas) | con término de contenido | vacía | No disponible | 49,27 |

La métrica declarada es la perplejidad de validación a bloque 512, media de las tres últimas evaluaciones cada 500 pasos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos (76,8M parámetros) más estados de activación; el autor no publica cifras.
- VRAM estimada en fp16/bf16: alrededor de 0,15 GB de pesos; no confirmado por el autor.
- GPU recomendadas: no especificadas. Por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4090) es sobrada; también A100/H100 para barridos de ablación en lote.
- Cabe en GPU consumer: sí, por tamaño de parámetros (0,3 GB de repo).
- Opciones de despliegue: PyTorch (librería declarada). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput: no disponibles. El coste por token incluye pasos de integración BAOAB, cuyo número no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OWT val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (SR2-NP-NC-XF) | 76,8M | 512 (evaluado) | 58,78 | CC-BY-4.0 | Hugging Face, pesos PyTorch |
| SR2-NP | 76,4M | 512 (evaluado) | 58,51 | No disponible en el extracto | Hugging Face |
| SR2 | 76,6M | 512 (evaluado) | 58,32 | No disponible en el extracto | Hugging Face |
| SR2-NP-NC-RC | No disponible | 512 (evaluado) | 64,06 | No disponible en el extracto | Hugging Face |
| SR2-NP-NC-XF-L8 | No disponible (8 capas) | 512 (evaluado) | 55,13 | No disponible en el extracto | Hugging Face |

No se dispone de comparación con transformers convencionales del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Un solo seed: el propio autor advierte que la diferencia de 0,46% frente a SR2-NP está dentro de lo que resuelve una semilla.
- Escala de profundidad: a 8 capas el mismo diseño queda un 11,9% por encima de SR2-NP-L8 (55,13 frente a 49,27), por lo que la paridad a 2 capas no se traslada a profundidad.
- Presupuesto de entrenamiento reducido: 0,53B tokens; el autor indica que la variante de 8 capas no se entrena a 2B tokens según la regla fijada.
- Falta la ablación completa: el gemelo sin ninguna ruta (SR2-NP-NC) no se ha ejecutado, por lo que el valor del campo sin término de contenido no está medido.
- Idioma: solo inglés; no hay evaluación multilingüe.
- Contexto: evaluado a 512 tokens; comportamiento más allá no documentado.
- Riesgo de alucinación: no evaluado; es un modelo de investigación de 76M con perplejidad 58,78, no apto para uso en producción sin validación.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay garantías ni soporte del autor.
- No hay pesos cuantizados ni integración con servidores de inferencia estándar, lo que complica el despliegue fuera de PyTorch.
- La métrica de perplejidad está marcada como no verificada en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2
- SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-NC: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2
- SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-NP-NC-RC (brazo compañero): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-nophi-xinc-sr2
- SR2-NP-NC-XF-L8 (8 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-attention-potential-rfqk-norc-nophi-xinc-sr2
- SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Colección "channels without content term": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
