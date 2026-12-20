# anujs/role-gen-qwen3-0.6b-offer

## Resumen

`role-gen-qwen3-0.6b-offer` es un ajuste fino completo (full fine-tuning) de `Qwen/Qwen3-0.6B` desarrollado por el usuario anujs, orientado a la extracción de un único campo descrito en lenguaje natural a partir de cartas de oferta laboral (offer letters), con la particularidad de que el modelo puede responder `null` cuando el campo no está presente. Se trata de una línea de investigación sobre selectividad y abstención en extracción de información, y actúa como baseline generativo para compararlo con un verificador cross-encoder de 142M parámetros.

El modelo recibe un prompt con el texto de la carta y la descripción del campo a extraer, y devuelve una única línea con el valor, una cita corta que permite localizarlo en el documento, o `null`. Con 596 millones de parámetros, licencia Apache 2.0 y entrenamiento sobre 12.480 ejemplos sintéticos generados a partir de 960 cartas de oferta, su relevancia actual es metodológica: documenta de forma medible cómo un modelo pequeño ajustado en un dominio sintético se comporta en distribución y cómo degrada su recall cuando cambia el estilo de redacción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B, revisión `c1899de`) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B` y se somete a un ajuste fino completo, sin adaptadores, con pesos en fp32 y autocast en bf16. El entrenamiento se realizó durante 1 época con learning rate 2e-5, decaimiento lineal, 50 pasos de warm-up, batch efectivo de 8 (batch 4 × acumulación de gradiente 2) y semilla 0, sobre hardware Apple M5 Pro con backend MPS durante 6.340 segundos. La pérdida se calcula únicamente sobre los tokens de la respuesta.

Los datos provienen de 12.480 ejemplos, uno por cada par (carta, campo), extraídos de 960 cartas de oferta sintéticas generadas por un generador G1 con 13 campos. Cada ejemplo utiliza una descripción de campo de entrenamiento elegida al azar, disjunta de las siete descripciones empleadas en evaluación. No se menciona uso de RLHF, DPO ni decodificación especulativa. El formato de salida es una línea con `valor ||| cita` o `null`, y la puntuación de confianza se obtiene como 1 − P(" null") en el primer token de la respuesta.

## Capacidades

- Extracción de información de un único campo descrito en lenguaje natural a partir de un documento.
- Abstención explícita: devuelve `null` cuando el campo solicitado no aparece en el texto, con puntuaciones de primer token muy bajas (en torno a 0,001) en los casos de abstención.
- Localización del valor extraído mediante una cita corta que permite recuperar su span en el documento original.
- Generación de texto conversacional básica heredada del modelo base Qwen3-0.6B.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Baseline de investigación en extracción de información: sirve para medir si el ajuste fino por sí solo, sin diseño cross-encoder, confiere selectividad a un modelo pequeño frente a campos ausentes.
- Evaluación de abstención en pipelines de extracción documental: el modelo permite estudiar tasas de falsos positivos sobre campos ausentes en cartas de oferta.
- Prototipado de extracción de campos en cartas de oferta sintéticas: con recall de 0,963 en el conjunto de test sintético (generador G2), es adecuado para validar esquemas de prompt y formatos de salida antes de escalar a modelos mayores.
- Generación de conjuntos de datos etiquetados de forma automática: la salida con cita permite localizar el span en el documento y construir etiquetas de entrenamiento verificables.
- Pruebas de robustez ante cambio de dominio: su caída de recall (0,179 en cartas dev de estilo distinto) lo convierte en una herramienta útil para cuantificar la brecha entre datos sintéticos y documentos reales.
- Integración en pipelines de extracción de documentos largos solo tras validación: no está pensado para CUAD o FCC, cuyos documentos son entre 10 y 30 veces más largos que las cartas de entrenamiento.

## Benchmarks y rendimiento

Los resultados fueron medidos localmente por el autor, con intervalos de confianza del 95 % obtenidos por bootstrap.

Test sintético (generador G2, distinto del de entrenamiento; recall sobre las siete descripciones de evaluación):

| Sistema | Recall | Peor de 7 descripciones | Falsos positivos en campos ausentes | F1 | Pares de intercambio correctos |
|---|---|---|---|---|---|
| Este modelo, tal cual se devuelve | 0,963 [0,95; 0,97] | 0,948 | 0,013 [0,00; 0,03] | 0,972 [0,96; 0,98] | 751/896 |
| Este modelo, umbral calibrado 0,999 | 0,894 | 0,858 | 0,002 | 0,940 | 546/896 |
| Verificador de 142M (candidatos tipados, t=0,97) | 0,862 | 0,781 | 0,080 | 0,905 | 563/896 |
| qwen3.5:9b, extracción de carta completa, sin ajuste | 0,960 | 0,937 | 0,185 | 0,953 | 817/896 |

Cartas dev (estilo de redacción distinto, descripción d1):

| Sistema | Recall | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|
| Este modelo, tal cual se devuelve | 0,179 [0,11; 0,25] | 0,003 | 0,225 |
| Este modelo, umbral calibrado 0,999 | 0,079 | 0,000 | 0,147 |
| Verificador de 142M | 0,388 | 0,010 | 0,451 |
| qwen3.5:9b, extracción de carta completa | 0,600 | 0,027 | 0,575 |

Cartas de oferta reales de informes SEC (20 cartas EX-10 de 8-K, una por empresa, 2017 o posterior, descripción d1):

| Sistema | Recall | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|
| Verificador de 142M (candidatos tipados, t=0,97) | 0,314 | 0,060 | 0,375 |
| Qwen3-0.6B ajustado, tal cual se devuelve | 0,440 | 0,179 | 0,484 |
| GLiNER2.5-base | 0,497 | 0,762 | 0,424 |
| qwen3.5:9b, extracción de carta completa | 0,766 | 0,071 | 0,759 |
| gemma4:e4b, extracción de carta completa | 0,771 | 0,155 | 0,750 |
| qwen3.5:4b, extracción de carta completa | 0,720 | 0,071 | 0,730 |
| ministral-3:8b, extracción de carta completa | 0,691 | 0,095 | 0,680 |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,2 GB en bfloat16 para los pesos (596M parámetros), más la memoria de las cachés KV y del contexto; no se proporcionan cifras exactas de pico.
- GPU recomendadas: no se especifican; el autor entrenó en Apple M5 Pro con MPS y el ejemplo de inferencia usa PyTorch con `dtype=torch.bfloat16`.
- Cabe en GPU de consumo: sí, por tamaño de pesos es compatible con tarjetas de 8 GB o menos en bfloat16, aunque no se documenta una prueba concreta en RTX 4090 ni similares.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (`AutoTokenizer` y `AutoModelForCausalLM`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación de ejemplo limita la salida a 48 tokens nuevos con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (F1 en cartas SEC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| role-gen-qwen3-0.6b-offer | 596M | no disponible | 0,484 | Apache 2.0 | Hugging Face |
| role-verifier-offer-small | 142M | no disponible | 0,375 | no disponible | Hugging Face |
| qwen3.5:9b (extracción de carta completa) | 9B (según nombre) | no disponible | 0,759 | no disponible | no disponible |
| gemma4:e4b (extracción de carta completa) | no disponible | no disponible | 0,750 | no disponible | no disponible |
| GLiNER2.5-base | no disponible | no disponible | 0,424 | no disponible | no disponible |

## Limitaciones y advertencias

- Un solo experimento: una semilla, un tamaño de modelo (0,6B) y un único dominio (cartas de oferta sintéticas, dev y cartas SEC). No se probó en CUAD ni en FCC, cuyos documentos son entre 10 y 30 veces más largos que las cartas de entrenamiento.
- Entrenamiento exclusivamente sintético: sobre un estilo de redacción nuevo el modelo responde `null` en la mayoría de los casos (63 de 70 consultas de empleador y 37 de 80 de agencia en dev), por lo que debe tratarse como baseline en distribución y no como extractor desplegable.
- La calibración de umbral empeora los resultados: el conjunto de calibración está en el estilo de entrenamiento y es casi perfecto, por lo que la regla elige 0,999 y reduce el recall en ambos conjuntos. Se recomienda usar las respuestas tal cual se devuelven.
- Respuestas no localizables: en calibración, 319 de 8.736 respuestas no pudieron localizarse en la carta y cuentan como erróneas si se aceptan.
- Tasa de falsos positivos en campos ausentes de 0,179 sobre cartas SEC reales, notablemente superior a la de modelos locales de 4–9B (0,071–0,155).
- Las etiquetas de las cartas SEC fueron redactadas por Claude y revisadas por el autor, sin un segundo anotador.
- El texto de las cartas SEC no se redistribuye; debe obtenerse de SEC EDGAR mediante `edgar_prep.py`.
- Sesgos conocidos: no se documentan sesgos específicos más allá de los heredados del modelo base y de los datos sintéticos.
- Riesgo de alucinación: no cuantificado de forma separada; la abstención explícita mitiga parcialmente el riesgo en campos ausentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como baseline de investigación y su autor desaconseja su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anujs/role-gen-qwen3-0.6b-offer
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo comparado (verificador): https://huggingface.co/nirmimite/role-verifier-offer-small
- Dataset: https://huggingface.co/datasets/nirmimite/role-contrast-offer-letters
- Repositorio de código: https://github.com/asadani/nlu-regex
- Informe completo: https://github.com/asadani/nlu-regex/blob/master/next_v2/experi (enlace truncado en la información proporcionada)
