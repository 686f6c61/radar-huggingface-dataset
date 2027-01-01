# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y geometría riemanniana, con un potencial escalar y dinámica de segundo orden (inercia y velocidad), perteneciente a la generación 3 del proyecto y entrenado específicamente sobre el corpus TinyStories.

El objetivo del experimento es de ablación de mecanismos: comparar si el núcleo conservativo de SemSimula necesita dinámica de segundo orden o si un modelo de primer orden entrenado de forma idéntica rinde igual. Este checkpoint concreto es la mitad de segundo orden del par de TinyStories, con un presupuesto de 315 millones de tokens de entrenamiento. Su perplexidad de validación declarada es de 5,16, prácticamente empatada con la variante de primer orden con reinicio de velocidad entre capas (5,13).

Su relevancia es puramente científica: sirve para estudiar alternativas no transformer con física explícita (potencial anisotrópico gaussiano, integradores BAOAB, espacio de Fock parcial) y no está pensado como modelo de producción. El repositorio ocupa 0,6 GB y la etiqueta de dimensión del nombre (d384, l2) sugiere una dimensión oculta de 384 y dos capas, aunque esos detalles no se documentan de forma explícita en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención: modelo de lenguaje conservativo con potencial escalar y dinámica lagrangiana de segundo orden (anisotropic Gaussian potential, integrador BAOAB, métrica de Jacobi) |
| Parametros totales | No disponible (el identificador indica d384 y l2, sin cifra explícita de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el benchmark se reporta a bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (library_name: pytorch) |

## Arquitectura y entrenamiento

SemSimula sustituye el bloque de autoatención por un núcleo conservativo con un potencial escalar anisotrópico de tipo gaussiano y dinámica de segundo orden (aceleración, velocidad e inercia) integrada con el esquema BAOAB y, según las etiquetas, formulación de espacio de Fock parcial y geometría riemanniana con métrica de Jacobi. El modelo es "fully-conservative" y forma parte de un estudio escalonado (ladder study) prerregistrado con gradientes en vivo (live gradients).

El entrenamiento se realizó sobre TinyStories (`roneneldan/TinyStories`) con un presupuesto de 315 millones de tokens, ajustado al de su par de primer orden para permitir la comparación directa. No se documenta en la información disponible si hubo RLHF, DPO u otra etapa de alineamiento. La perplexidad reportada es la media de las tres últimas evaluaciones de 500 pasos en el bloque 512, tras la fase de estabilización.

## Capacidades

- Generación de texto inglés de dominio restringido (estilo TinyStories), no de propósito general.
- Inferencia de dinámica de segundo orden con velocidad por capa, mecanismo central del experimento.
- Capacidad de ablación formal: comparación controlada frente a variantes de primer orden con el mismo presupuesto de tokens.
- Modelo de investigación con pesos disponibles para experimentación.
- No soporta tool calling, ni function calling, ni uso como agente.
- No dispone de razonamiento multi-paso explícito ni de modo de pensamiento.
- No tiene capacidades de visión ni de audio.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve para reproducir y ampliar la comparativa entre dinámica de primer y segundo orden en un entorno controlado, con presupuesto de tokens idéntico entre pares.
- Estudio de physics-informed AI: permite validar si el potencial escalar y la métrica de Jacobi admiten entrenamiento estable con gradientes en vivo, un resultado relevante para quien diseñe modelos conservativos.
- Comparación con un transformer de tamaño equivalente en TinyStories: ofrece una línea base no transformer con perplexidad de 5,16 para situar el coste o beneficio de eliminar el bloque de atención.
- Docencia en cursos de machine learning: su tamaño reducido (0,6 GB) y su comportamiento documentado lo hacen apto para mostrar cómo se mide una ablación de mecanismo de forma rigurosa.
- Evaluación de integradores numéricos: el uso de BAOAB con potencial anisotrópico permite estudiar estabilidad y coste computacional en la generación de secuencias.
- Reproducción de resultados prerregistrados: los enlaces a los pares FO-a, FO-b y variantes PMX del proyecto permiten verificar la cadena de la ladder study.
- Exploración sobre datos adicionales: serviría como punto de partida para aplicar el mismo núcleo conservativo a otros corpora pequeños y medir generalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No obstante, la model card incluye resultados de perplexidad declarados por el autor (no verificados) en la tarea de generación de texto sobre TinyStories, que se resumen a continuación junto a las variantes del par experimental:

| Configuracion | Tokens de entrenamiento | Segundo orden (perplexidad) | Primer orden (perplexidad) | Diferencia |
|---|---:|---:|---:|---:|
| TinyStories, sin pozos (SO-TS frente a FO-b-TS) | 315M | 5,16 | 5,28 | +2,3% a favor de segundo orden |
| TinyStories, FO-a (reinicio de velocidad entre capas) | 315M | 5,16 | 5,13 | −0,6% a favor de FO-a |
| TinyStories, con 2 pozos de modo Poisson | 315M | 4,99 | 4,96 | −0,5% a favor de primer orden |
| Código Python, sin pozos | 315M | 6,00 | 6,55 | +9,2% a favor de segundo orden |
| Código Python, con 2 pozos de modo Poisson | 315M | 5,71 | 5,62 | −1,6% a favor de primer orden |
| OpenWebText, sin pozos (referencia del proyecto) | 532,5M | 58,32 | 61,16 | +4,9% a favor de segundo orden |

El resultado métrico oficial declarado por el modelo es una perplexidad de validación de 5,16 en TinyStories en el bloque 512, media de las tres últimas evaluaciones de 500 pasos, marcada como no verificada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,6 GB de repositorio en PyTorch en precisión nativa, la inferencia requiere una GPU de gama media, aunque no hay cifras publicadas para FP16, BF16 o cuantización.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; adecuadas las RTX 3060, 4060, 4070 y 4090, así como A100 o H100 para entrenamiento o réplica del experimento.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU consumer moderna; no se reporta cuantización GGUF ni requisitos de CPU específicos.
- Opciones de despliegue: los pesos son de PyTorch (`library_name: pytorch`), por lo que la ejecución estándar será con un script de PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Resultado relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2 | Conservativo, segundo orden, TinyStories | No disponible (d384, l2) | No disponible (evaluado a 512) | Perplexidad 5,16 en TinyStories | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob | Conservativo, primer orden, TinyStories | No disponible | No disponible | Perplexidad 5,28 en TinyStories | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo | Conservativo, primer orden con reinicio de velocidad | No disponible | No disponible | Perplexidad 5,13 en TinyStories | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-code-d384-l2-none-norc-sr2 | Conservativo, segundo orden, código Python | No disponible | No disponible | Perplexidad 6,00 en Python | CC-BY-4.0 | Hugging Face |
| Otros modelos de la familia SMOL o transformers pequeños para TinyStories | Transformers pequeños | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de comparativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está destinado a uso en producción ni a tareas de propósito general.
- Dominio restringido: entrenado sobre TinyStories, un corpus de cuentos infantiles en inglés, por lo que su lenguaje será infantil y su vocabulario limitado.
- Sin atención: al carecer de bloque de atención, puede presentar limitaciones en dependencias de largo alcance no observadas en este corpus.
- Sesgos conocidos: no documentados en la model card; el sesgo provendría del corpus TinyStories y de la evaluación sin filtrado.
- Riesgo de alucinación: no evaluado; en modelos pequeños de dominio restringido, la coherencia fuera de distribución será baja.
- Contexto: el único dato de evaluación es el bloque 512; no se documenta longitud máxima de contexto nativa.
- Licencia: CC-BY-4.0, permite uso comercial con atribución; no obstante, el autor no proporciona garantías de robustez.
- Idoneidad para despliegue: los pesos son PyTorch sin cuantizaciones oficiales, por lo que la integración en servidores estándar requerirá escribir un backend propio.
- Resultados sin verificar: el benchmark de perplexidad está marcado como `verified: false`, por lo que debe tratarse como resultado preliminar del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Colección de primer frente a segundo orden (Generación 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección de la ladder de OpenWebText: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Par de primer orden con reinicio de velocidad: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Par de primer orden sin reinicio (FO-b): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Variante OpenWebText equivalente (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante de código Python: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante TinyStories con pozos de modo Poisson (PM2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
