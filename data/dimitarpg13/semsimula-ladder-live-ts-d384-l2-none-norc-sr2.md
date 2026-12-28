# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2` (abreviado SO-TS en la model card) es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto Semantic Simulation (semsimula). No es un transformer: se trata de un modelo generativo de orden superior basado en un potencial escalar y dinámica lagrangiana (modelo de energía con geometría riemanniana, métrica de Jacobi y potencial gaussiano anisotrópico), sin bloque de atención. Tiene 2 capas y dimensión de modelo de 384, y se entrenó desde cero sobre 315.392.000 tokens de TinyStories.

Forma parte de un estudio pre-registrado de tipo "ladder" (Gen 3) que compara, con presupuesto de tokens idéntico, modelos de primer orden frente a modelos de segundo orden con inercia. La pregunta concreta que responde este modelo es si el núcleo conservativo necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado igual rinde lo mismo. La conclusión del autor es que el modelo de segundo orden empata con el primer orden reiniciado en cada capa (5,16 frente a 5,13 de perplejidad en validación) y supera al primer orden verdadero en un 2,3 % (5,16 frente a 5,28).

Es relevante para investigadores que exploran arquitecturas alternativas al transformer, modelos basados en energía y métodos físicos de integración (BAOAB, Fock space), más que para despliegues de producción. La perplejidad declarada es de 5,16 en el bloque de 512 sobre la validación de TinyStories.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo conservativo basado en potencial escalar con dinámica lagrangiana de segundo orden, integrador BAOAB, potencial gaussiano anisotrópico y métrica de Jacobi (espacio de Fock); sin bloque de atención |
| Parametros totales | No disponible (dimensión de modelo 384 y 2 capas según el nombre del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluación se realiza por bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible (no se documentan GGUF ni cuantizaciones de otro tipo) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pesos PyTorch (repo de 0,6 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la línea semsimula y sustituye el bloque de atención por un núcleo conservativo: la dinámica del estado se deriva de un potencial escalar y se integra con un esquema tipo BAOAB en un espacio de Fock, con métrica de Jacobi para los modos. En la variante de segundo orden ("sr2") el estado incorpora velocidad e inercia, de modo que las capas internas pueden rotar los modos rígidos. El nombre del checkpoint indica 384 dimensiones, 2 capas y ausencia de componentes "rc" (sin restricción adicional identificable en la información disponible).

El entrenamiento se realizó sobre TinyStories con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512): los primeros 16.250 pasos con el planificador WSD del estudio y los 3.000 finales a la tasa de aprendizaje mínima, después de que la comprobación de estabilización fallase en el paso 16.250 y de extender ambas ramas del par por igual. El diseño es pre-registrado y compara "live gradients", primer y segundo orden con presupuesto de tokens emparejado, y variantes con pozos de modo de Poisson. No se documentan RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a relatos cortos y sintaxis sencilla propias de TinyStories.
- Modelado de lenguaje puro: no se documentan capacidades de razonamiento avanzado, matemáticas ni código en este checkpoint (el par de código es SO-CODE, publicado aparte).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés declarado.
- Capacidad especial: dinámica conservativa de segundo orden con integración BAOAB y métrica de Jacobi, pensada como objeto de estudio de ablación de mecanismos.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de referencia reproducible (315M tokens, hiperparámetros documentados) para medir si la atención es imprescindible en modelado de lenguaje a pequeña escala.
- Ablación de mecanismos de primer frente a segundo orden: al compartir presupuesto de tokens y planificador con sus pares FO-TS y FO-b-TS, permite aislar el efecto de la inercia en la perplejidad con una diferencia medible del 2,3 %.
- Estudio de modelos basados en energía: la formulación con potencial escalar y métrica de Jacobi puede reutilizarse para analizar la estabilidad y la naturaleza de los modos rígidos dentro de cada capa.
- Reproducción de experimentos pre-registrados: el diseño y los criterios de estabilización están publicados, lo que permite repetir el entrenamiento y verificar la perplejidad declarada de 5,16.
- Validación de integradores físicos en aprendizaje automático: implementaciones BAOAB y de pozos de Poisson pueden probarse aquí antes de escalarlas a corpus mayores como OpenWebText (532,5M tokens).
- Generación de texto sintético para prototipado de juguetes lingüísticos: el modelo produce texto sencillo en inglés adecuado para pruebas de tuberías de inferencia PyTorch, no para aplicaciones de cara al usuario.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados):

| Metrica | Dataset | Valor | Notas |
|---|---|---|---|
| Perplejidad de validación | TinyStories (validación), bloque 512 | 5,16 | Media de las tres últimas evaluaciones de 500 pasos a bloque 512; mejor valor 5,13 en el paso 18.000 |

Comparación del par declarada en la model card (perplejidad en validación):

| Modelo | Orden | Perplejidad | Diferencia frente al segundo orden |
|---|---|---|---|
| SO-TS (este modelo) | Segundo orden | 5,16 | — |
| FO-TS | Primer orden con reinicio por capa | 5,13 | −0,6 % |
| FO-b-TS | Primer orden verdadero | 5,28 | +2,3 % |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: repositorio de 0,6 GB en pesos PyTorch, lo que sugiere un número de parámetros muy inferior a 300 millones; cifra exacta no disponible.
- VRAM para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,6 GB) cabría en tarjetas de consumo con holgura, pero no se documentan requisitos.
- GPU recomendadas: no disponible.
- Consumo en GPU de consumo: probablemente sí por tamaño de pesos, aunque no está confirmado; el estado de segundo orden (velocidad) aumenta la memoria de activaciones en una cuantía no documentada.
- Opciones de despliegue: PyTorch (library_name declarado); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y no existen pesos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Capas / dimensión | Corpus y tokens | Perplejidad (TinyStories, bloque 512) | Licencia |
|---|---|---|---|---|---|
| SO-TS (este modelo) | Conservativa, segundo orden, sin atención | 2 / 384 | TinyStories, 315,4M | 5,16 | CC BY 4.0 |
| FO-TS | Conservativa, primer orden con reinicio por capa | 2 / 384 | TinyStories, 315,4M | 5,13 | CC BY 4.0 |
| FO-b-TS | Conservativa, primer orden verdadero | 2 / 384 | TinyStories, 315,4M | 5,28 | CC BY 4.0 |
| SO-CODE | Conservativa, segundo orden, sin atención | 2 / 384 | Python, 315M | 6,00 (corpus de código) | CC BY 4.0 |

La model card cita además variantes con pozos de Poisson (PM2-TS, 4,99) y pares sobre OpenWebText (SR2, 58,32). No se ofrecen comparaciones con transformers convencionales de tamaño similar en la información disponible.

## Limitaciones y advertencias

- Es un modelo de investigación con 315.392.000 tokens de entrenamiento, un corpus muy reducido que limita el vocabulario y la coherencia más allá de relatos sencillos.
- Perplejidad de 5,16 declarada sin verificación externa (el campo `verified` del model-index es falso).
- Solo inglés; no se documenta ningún otro idioma.
- La perplejidad se mide con bloques de 512 tokens; la longitud de contexto máxima real no está documentada, por lo que ventanas mayores podrían degradar la calidad.
- Riesgo de alucinación no evaluado; al no ser un modelo ajustado por instrucciones, no cabe esperar seguimiento fiable de órdenes ni diálogo.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero es una licencia de contenido, no de software; conviene revisar la procedencia de los pesos y las condiciones del repo antes de integrarlo en producción.
- No hay pesos cuantizados ni soporte de servidores de inferencia estándar, lo que complica el despliegue fuera de PyTorch.
- El resultado del empate con primer orden (5,13 frente a 5,16) es una diferencia del 0,6 %, dentro del margen de ruido entre evaluaciones (5,13, 5,16 y 5,19), por lo que no debe leerse como superioridad de segundo orden.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Par de primer orden con reinicio (FO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Par de primer orden verdadero (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Modelo equivalente en OpenWebText (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante con pozos de Poisson en TinyStories: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Variante de código con pozos de Poisson: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Colección primer frente a segundo orden (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (ladder de OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del documento pre-registrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_
