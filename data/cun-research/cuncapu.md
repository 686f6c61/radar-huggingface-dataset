# cun-research/CunCAPU

## Resumen

CunCAPU es un modelo de restauración de mayúsculas y puntuación para vietnamita, desarrollado por Cún Research y publicado en Hugging Face bajo el identificador `cun-research/CunCAPU`. Su tarea consiste en tomar texto vietnamita sin mayúsculas ni signos de puntuación (por ejemplo, salidas de ASR, subtítulos o texto normalizado) y reconstruir la capitalización y la puntuación originales. Se distribuye como modelo ONNX cuantizado en INT8, pensado para inferencia offline en CPU y dispositivos de borde mediante ONNX Runtime.

Arquitectónicamente es una red convolucional temporal (TCN) de 6 bloques de convolución dilatada con dimensión oculta 256 y embeddings de 128, con dos cabezas de salida (puntuación y capitalización). El modelo es un estudiante destilado a partir de un profesor viBERT-CAPU GECToR. La versión principal (`cun-capu.onnx`) tiene 4.230.611 parámetros y ocupa 4,30 MB en INT8; existe además un perfil compacto (`cun-capu-compact.onnx`) de 2.109.699 parámetros y 2,17 MB. Su relevancia radica en que ofrece una alternativa aproximadamente 100 veces más pequeña y rápida en CPU que los backends del profesor, con una exactitud por frase en el conjunto gold de 0,80 frente a 0,68 del profesor FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN de 6 bloques de convolución dilatada, hidden 256, embeddings 128, dos cabezas (puntuación y capitalización) |
| Parametros totales | 4.230.611 (perfil `cun-capu.onnx`); 2.109.699 (perfil `cun-capu-compact.onnx`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la model card indica que las frases de más de 512 sílabas requieren troceado (chunking) |
| Tipos de cuantizacion | INT8 (perfiles recomendados); también se publica `model.onnx` en FP32 |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | CC-BY-SA-4.0 para los pesos (con atribución al profesor); Apache-2.0 para el código |
| Formato de pesos | ONNX (`model.onnx`, `cun-capu.onnx`, `cun-capu-compact.onnx`); librería `onnxruntime` |

## Arquitectura y entrenamiento

CunCAPU es una red convolucional temporal (TCN) con 6 bloques de convolución dilatada, dimensión oculta de 256 y embeddings de 128, que produce dos cabezas de clasificación por token: una para puntuación y otra para capitalización. El modelo se entrenó mediante destilación de conocimiento a partir de un profesor viBERT-CAPU GECToR (licencia CC-BY-SA-4.0), disponible en versiones ONNX int4 y fp32 que no se incluyen en el paquete publicado.

Los datos de entrenamiento combinan datos plateados etiquetados por el profesor con frases gold verificadas manualmente, además de texto de Wikipedia. Antes de cada ejecución se comprueba que los conjuntos de test congelados no se solapen con los datos de entrenamiento. La model card no detalla el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles. La innovación principal es la compresión extrema: el estudiante INT8 reduce el tamaño del profesor FP32 de 459,45 MB a 4,30 MB y el tiempo de inferencia en CPU de 130,8 ms por frase a 1,02 ms, manteniendo o mejorando la exactitud en el conjunto gold.

## Capacidades

- Restauración de puntuación en vietnamita (dos cabezas de clasificación por token).
- Restauración de mayúsculas y capitalización en vietnamita.
- Clasificación de tokens (`token-classification`) sobre texto sin formato.
- Inferencia offline en CPU y dispositivos de borde mediante ONNX Runtime.
- Perfiles de despliegue con distinto compromiso tamaño/exactitud: FP32, INT8 y compacto INT8.
- Procesamiento por lotes y troceado de frases largas (más de 512 sílabas) mediante chunking.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.
- Soporte multilingüe limitado al vietnamita (`vi`).

## Casos de uso

- Restauración de transcripciones de ASR: el modelo puede añadir puntuación y mayúsculas a salidas de reconocimiento de voz en vietnamita, mejorando la legibilidad de subtítulos y actas sin depender de un modelo grande.
- Normalización de texto para pipelines de NLP: antes de alimentar un modelo downstream (clasificación, NER, traducción), CunCAPU reconstruye la puntuación y las mayúsculas perdidas en textos normalizados o en minúsculas.
- Procesamiento en dispositivos de borde: con 4,30 MB en INT8 y 71 MB de RSS pico, puede ejecutarse en CPU de un solo hilo en dispositivos con recursos limitados, como asistentes de voz offline o terminales industriales.
- Limpieza de corpus vietnamitas: restaurar puntuación y capitalización en textos extraídos de fuentes sin formato (OCR, foros, chat) para construir datasets de entrenamiento o evaluación.
- Generación de subtítulos y transcripciones para accesibilidad: el bajo coste por frase (1,02 ms en CPU) permite procesar grandes volúmenes de audio transcrito en tiempo casi real.
- Integración en herramientas de edición de texto vietnamita: como paso de postprocesado en editores o correctores que reciben texto sin puntuación y necesitan una versión legible.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto `Cún Research held-out benchmarks`, métrica F1, valor 0,864, no verificado):

| Metrica | Valor |
|---|---|
| Benchmark summary (F1) | 0,864 |

Tabla comparativa de artefactos publicada por el autor:

| Artefacto | Tamano | Gold sentence-exact | Held-out punct+case acc | Wiki-gold punct+case acc | Hard-text both acc |
|---|---:|---:|---:|---:|---:|
| `model.onnx` (FP32) | 16,94 MB | 0,80 | 0,9613 | 0,8696 | 0,864 |
| `cun-capu.onnx` (INT8, recomendado) | 4,30 MB | 0,80 | 0,9610 | 0,8691 | 0,864 |
| `cun-capu-compact.onnx` (INT8) | 2,17 MB | 0,76 | 0,9611 | 0,8693 | 0,865 |

Comparación con los backends del profesor (protocolo CPU/1 hilo):

| Backend | Tamano | Gold exact | Wiki exact | Warm ms/frase | Cold start | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| viBERT-CAPU FP32 (profesor) | 459,45 MB | 0,68 | 0,337 | 130,8 | 2,33 s | 623 MB |
| viBERT-CAPU INT8 (profesor) | 115,71 MB | 0,76 | 0,340 | 43,1 | 0,74 s | 249 MB |
| viBERT-CAPU INT4 pruned (despliegue Cun) | 49,03 MB | 0,60 | 0,300 | 137,1 | 0,59 s | 155 MB |
| CunCAPU v1.0.0 (INT8) | 4,30 MB | 0,80 | 0,189 | 1,02 | 0,29 s | 71 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU mediante ONNX Runtime.
- Memoria en CPU: 71 MB de RSS pico en el perfil INT8 recomendado, según la model card.
- GPU recomendadas: no disponibles; el modelo no está orientado a GPU.
- Cabe en cualquier CPU consumer y en dispositivos de borde; el tamaño de 4,30 MB permite ejecución en memoria muy reducida.
- Opciones de despliegue: ONNX Runtime (librería oficial `onnxruntime`); el paquete Python `cuncapu` del repositorio de GitHub es opcional.
- Latencia y throughput estimados: 1,02 ms por frase en caliente con CPU de un solo hilo y arranque en frío de 0,29 s para el perfil INT8 recomendado; el perfil FP32 tarda 130,8 ms por frase en el caso del profesor, pero para CunCAPU FP32 no se detalla latencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CunCAPU v1.0.0 (INT8) | 4,23 M / 4,30 MB | Frases de hasta 512 sílabas (chunking para más) | Gold exact 0,80; held-out 0,9610; wiki-gold 0,8691 | CC-BY-SA-4.0 (pesos), Apache-2.0 (código) | Hugging Face y GitHub |
| viBERT-CAPU FP32 (profesor) | 459,45 MB | No disponible | Gold exact 0,68; wiki exact 0,337; 130,8 ms/frase | CC-BY-SA-4.0 | No incluido en la release de CunCAPU |
| viBERT-CAPU INT8 (profesor) | 115,71 MB | No disponible | Gold exact 0,76; wiki exact 0,340; 43,1 ms/frase | CC-BY-SA-4.0 | No incluido en la release de CunCAPU |
| viBERT-CAPU INT4 pruned | 49,03 MB | No disponible | Gold exact 0,60; wiki exact 0,300; 137,1 ms/frase | CC-BY-SA-4.0 | Despliegue Cun |

No se dispone de información sobre otros modelos comparables de restauración de puntuación y capitalización en vietnamita en la información proporcionada.

## Limitaciones y advertencias

- No existen etiquetas propias para `;` y `…`: se mapean a `,` o se mantienen tal cual, lo que degrada la fidelidad en textos que usan esos signos.
- Las comillas simples curvas se protegen, pero CDATA y HTML no se tratan como spans protegidos.
- Las puntuaciones de confianza no están calibradas.
- Las frases de más de 512 sílabas requieren troceado manual (chunking).
- En el conjunto wiki-gold la exactitud por frase es notablemente inferior a la del profesor (0,189 frente a 0,337-0,340), por lo que no sustituye al profesor en todos los casos de uso.
- El perfil compacto intercambia algo de exactitud gold (0,76 frente a 0,80) por un tamaño aproximadamente 50% menor.
- La licencia CC-BY-SA-4.0 de los pesos exige atribución al profesor y comparte-alike; el uso comercial requiere revisar `LICENSE`, `NOTICE.md` y `MODEL_LICENSE.md`.
- El modelo solo cubre vietnamita; no hay soporte multilingüe.
- El benchmark summary declarado (F1 0,864) está marcado como no verificado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/cun-research/CunCAPU
- GitHub: https://github.com/cun-research/CunCAPU
- Contrato ONNX (referenciado en la model card): `docs/ONNX_CONTRACT.md` en el repositorio de GitHub
- Manifiesto de métricas por clase (referenciado): `models/manifest.json` en el repositorio de GitHub
