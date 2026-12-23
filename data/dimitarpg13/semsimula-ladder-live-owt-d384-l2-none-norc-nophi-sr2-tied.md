# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied` (abreviado SR2-NP-T) es un modelo de lenguaje de investigación de 57,1 millones de parámetros desarrollado por el usuario dimitarpg13 dentro del programa *semsimula*. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar, integrador exacto (BAOAB) y geometría riemanniana (métrica de Jacobi), sin bloque de atención ni fuerza de pares enrutada. Se entrenó desde cero sobre OpenWebText con un presupuesto de 532,48 millones de tokens.

El experimento concreto que documenta esta ficha es un estudio de ablación preregistrado sobre el emparejamiento (*tying*) de la matriz de embeddings de entrada y la cabeza de salida: una única matriz de 50.257 × 384 usada en ambos extremos, lo que reduce el total de parámetros en un 25% (19,3 millones menos) respecto a SR2-NP. La hipótesis registrada antes del entrenamiento era que la perplejidad se mantendría dentro del 1% de la del modelo sin emparejar; el resultado fue un fallo (59,35 frente a 58,51, un +1,44%), por lo que el autor concluye que la cabeza de salida separada es un requisito medido del núcleo de la generación 3.

Su relevancia es metodológica más que de producto: es un punto de datos reproducible y preregistrado en la línea de investigación sobre modelos de lenguaje no transformer con dinámica conservativa, con presupuesto de tokens, semilla y lotes de validación idénticos a los del resto de la escalera de ablaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer: modelo de lenguaje conservativo con potencial escalar, formulación lagrangiana, espacio de Fock, potencial gaussiano anisotrópico, integrador exacto BAOAB y métrica de Jacobi (geodésicas riemannianas); sin bloque de atención |
| Parámetros totales | 57.135.619 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación y entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (librería `pytorch`; tamaño del repositorio 0,5 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia *semsimula* de "conservative language models": en lugar de un stack de atención, la dinámica del estado se define mediante un potencial escalar sobre un espacio de configuración y se integra con un esquema BAOAB (familia CFC), lo que lo convierte en un modelo basado en energía con dinámica hamiltoniana/lagrangiana aproximada. La variante SR2-NP ("no pair force") elimina la fuerza de pares enrutada presente en SR2, y esta versión concreta añade *tied embeddings*: la misma matriz de 50.257 × 384 sirve para proyectar el token de entrada al paisaje de potencial y para leer el token siguiente, conservando el sesgo de salida. El nombre del checkpoint codifica la configuración: dimensión 384, 2 capas, sin RoPE ni PHI, SR2 con emparejamiento.

El entrenamiento se realizó desde cero sobre el split de entrenamiento de `Skylion007/openwebtext` con exactamente 532.480.000 tokens (32.500 pasos × lote 32 × bloque 512), el mismo corpus, tokenizador, semilla, calendario y lotes de validación que el resto de modelos de la tabla comparativa. No se documenta RLHF ni DPO. El autor registró tres predicciones antes del run (TE1, TE2, TE3): TE1 se cumplió como fallo (la perplejidad estabilizada queda un 1,44% por encima de la de SR2-NP, fuera de la tolerancia del 1%), mientras que TE2 y TE3 se cumplieron (ningún quintil de frecuencia de vocabulario colapsa y el quintil más raro queda a 0,36 nats de SR2-NP). El análisis por pasos muestra que la brecha no aparece en la fase estable (diferencia media de −0,003 nats entre los pasos 1.625 y 21.125) sino en la fase de decaimiento de la tasa de aprendizaje (+0,015 nats de media en las últimas 14 evaluaciones, con error estándar de 0,09% en perplejidad emparejada).

## Capacidades

- Generación de texto en inglés mediante pipeline `text-generation`, con ventana de 512 tokens.
- Modelado de lenguaje autorregresivo entrenado con pérdida de entropía cruzada sobre OpenWebText.
- Capacidad de modelado de tokens raros: el diagnóstico por quintiles de frecuencia muestra que todos los quintiles superan al prior unigrama entre 2,84 y 5,03 nats, y el quintil más raro obtiene 11,115 nats frente a 11,473 de SR2-NP.
- No se documenta soporte de *tool calling*, *function calling*, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento (*thinking*).
- Multilingüismo: únicamente inglés; no hay evidencia de transferencia a otros idiomas.
- No dispone de mecanismo de atención, por lo que no hay recuperación de contexto largo más allá del bloque de 512 tokens.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el checkpoint sirve como punto de referencia reproducible para estudiar dinámicas conservativas, integradores BAOAB y geometría riemanniana en modelado de lenguaje, comparando siempre contra el resto de la escalera de ablaciones con el mismo presupuesto de tokens.
- Estudios de ablación sobre emparejamiento de embeddings: es el brazo emparejado del par SR2-NP / SR2-NP-T, útil para cuantificar el coste en perplejidad (+1,4%) de eliminar la cabeza de salida separada en arquitecturas no transformer.
- Análisis de asignación de capacidad por frecuencia de token: el diagnóstico por quintiles permite reproducir cómo se distribuye la pérdida entre tokens frecuentes y raros en arquitecturas sin atención.
- Validación de protocolos preregistrados en IA: el modelo documenta predicciones registradas antes del entrenamiento con sus resultados (aciertos y fallos), lo que lo hace útil como caso de estudio metodológico en evaluación honesta de hipótesis.
- Experimentos de dinámica de entrenamiento: las curvas de perplejidad por fase (warm-up, estable, decaimiento) permiten estudiar cuándo se abre la brecha entre variantes arquitectónicas.
- Generación de texto de baja latencia en entornos de investigación: con 57 millones de parámetros y bloques de 512 tokens, es viable para pruebas de concepto en una única GPU consumer, aunque su calidad (perplejidad 59,35 en OpenWebText) no lo hace apto para aplicaciones de producción orientadas al usuario.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad estabilizada en bloque 512 (media de las tres últimas evaluaciones de 500 pasos) | 59,35 |

Comparación interna publicada en la model card (mismos datos, calendario y semilla):

| Modelo | Cabeza de salida | Parámetros | PPL estabilizada | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|
| SR2-NP-T (este modelo) | emparejada | 57.135.619 | 59,35 | — | 1,192× |
| SR2-NP | separada | 76.434.307 | 58,51 | +1,4% | 1,175× |
| SR2 (con fuerza de pares) | separada | 76.572.110 | 58,32 | +1,8% | 1,171× |
| gpt2-matched | emparejada | no disponible | 49,81 | +19,2% | 1,000× |

Otros datos aportados: mejor perplejidad 57,22 en el paso 31.000 (SR2-NP: 56,71, también en el paso 31.000); salud del run sin pasos omitidos ni disparos de watchdog; norma global de gradiente por encima de 1,0 en 13 de 650 pasos registrados (máximo 2,16 en el paso 450, durante el warm-up); 0,72 s por paso en una A100 40 GB, con pico de memoria de entrenamiento de 14,7 GB (19,0 GB con evaluación).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 57,1 millones de parámetros en precisión de 32 bits serían unos 0,23 GB de pesos, y el repositorio completo ocupa 0,5 GB, por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el autor reporta entrenamiento en una A100 40 GB (0,72 s/paso, pico de 14,7 GB), pero la inferencia de un modelo de este tamaño es viable en GPUs de gama media y en CPU.
- Cabe en GPU consumer: sí, con margen amplio; no se han publicado mediciones específicas de latencia en consumer.
- Opciones de despliegue: el modelo es PyTorch puro y no transformer, por lo que no es compatible con vLLM, TGI, llama.cpp ni Ollama; el despliegue requiere cargar los pesos con PyTorch y ejecutar el código del integrador de la familia semsimula.
- Latencia y throughput: no disponibles para inferencia; solo se conoce el tiempo de entrenamiento (0,72 s por paso con lote 32 y bloque 512 en A100 40 GB).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | PPL (OpenWebText val) | Licencia |
|---|---|---:|---:|---:|---|
| SR2-NP-T (este modelo) | Conservativa, sin atención, embeddings emparejados | 57,1 M | 512 | 59,35 | CC-BY-4.0 |
| SR2-NP | Conservativa, sin atención, cabeza separada | 76,4 M | 512 | 58,51 | no disponible |
| SR2 | Conservativa, sin atención, con fuerza de pares | 76,6 M | 512 | 58,32 | no disponible |
| gpt2-matched | Transformer GPT-2 con presupuesto de tokens emparejado | no disponible | no disponible | 49,81 | no disponible |

Los tres modelos de la familia semsimula comparten corpus, tokenizador, presupuesto de 532,48 millones de tokens y lotes de validación, lo que permite comparaciones limpias. La alternativa transformer emparejada en presupuesto (gpt2-matched) obtiene una perplejidad un 19,2% menor que este modelo.

## Limitaciones y advertencias

- Calidad de modelado limitada: la perplejidad de 59,35 en OpenWebText está un 19,2% por encima de la del transformer emparejado en presupuesto de tokens, por lo que la generación libre será de baja calidad.
- Ventana de contexto de solo 512 tokens y ausencia de mecanismo de atención, lo que impide tareas que requieran contexto largo o recuperación de información distante.
- Solo inglés; no hay soporte multilingüe documentado.
- No es compatible con los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) al no ser un transformer; requiere código de inferencia específico de la familia semsimula.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; dado el tamaño y la perplejidad, el riesgo es alto.
- Sesgos: entrenado únicamente con OpenWebText (texto web en inglés), por lo que hereda los sesgos de ese corpus; no se documentan análisis de sesgo.
- La métrica de perplejidad está marcada como no verificada (`verified: false`) en el `model-index`.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de idoneidad para producción.
- El resultado principal del estudio es un fallo de la hipótesis preregistrada (TE1): el emparejamiento de embeddings cuesta un 1,44% de perplejidad, por lo que no debe interpretarse como una mejora de eficiencia sin coste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied
- SR2-NP (modelo base sin emparejar): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- gpt2-matched (referencia transformer emparejada): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota metodológica de la etapa 3b (configuración y puntuación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3b_SR2_NP_Tied_Embeddings.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
