# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia "SemSimula" (Generation 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y flujo de gradiente de primer orden (sin velocidades), entrenado sobre OpenWebText. La arquitectura prescinde por completo de bloques de atención y de la fuerza de pares enrutada, de modo que los tokens solo interactúan entre sí a través de cinco canales de contexto ξ enrutados por contenido.

El modelo tiene 76.440.514 parámetros entrenables y una dimensión de modelo de 384 con 2 capas, y se entrenó desde cero con un presupuesto de 532.480.000 tokens. Su relevancia radica en que es un experimento de ablación de mecanismos pre-registrado: demuestra que eliminar la fuerza de pares mejora el modelo en flujo de primer orden (perplejidad de validación de 53,39 frente a 53,73 de su gemelo con fuerza de pares), lo que aporta evidencia sobre el papel de las interacciones de pares en arquitecturas conservativas no-transformer.

La ficha describe un artefacto de investigación, no un modelo listo para producción: su interés es científico (estudio de arquitecturas alternativas a la atención) y su licencia CC-BY-4.0 permite reutilización con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo (energy-based) con potencial escalar gaussiano anisotrópico, flujo de gradiente de primer orden, integrador exacto BAOAB/CFC, geometría riemanniana (métrica de Jacobi), 16 pozos de modo Poisson, sin bloque de atención |
| Parametros totales | 76.440.514 entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,9 GB; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" de primer orden: no hay velocidades en ningún punto de la dinámica, y los pozos y los modos rígidos de V_θ se relajan de forma exacta mediante un integrador exacto (BAOAB con integrador CFC). La interacción entre tokens se modela con un potencial escalar gaussiano anisotrópico en un espacio de Fock, con 16 pozos de modo Poisson y cinco canales de contexto ξ enrutados por contenido. A diferencia de su modelo padre FO-b-PMX-K16, esta variante se entrenó sin la fuerza de pares enrutada V_φ: no hay red de score, ni enrutamiento top-k, ni potencial de pares. La dimensión del modelo es 384, con 2 capas y sin canal inverso ni ruta de registros.

El entrenamiento se realizó desde cero sobre OpenWebText con el mismo corpus, tokenizador, horario, lotes y semilla que su gemelo FO-b-PMX-K16, lo que permite una comparación emparejada. El presupuesto fue de 532.480.000 tokens (32.500 pasos × 32 × 512). El entrenamiento consumió 17,5 GB de memoria pico (24,6 GB con evaluación) a 0,974 s por paso, sin pasos omitidos ni disparos de watchdog. La norma global del gradiente superó 1,0 en 15 de 650 pasos registrados, 11 de ellos en el calentamiento (máximo 1,50 en el paso 1.000). El experimento fue pre-registrado con predicciones explícitas antes del entrenamiento (FN1 y FN2, ambas acertadas).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 53,39 en bloques de 512 tokens sobre OpenWebText.
- Interacción entre tokens mediante canales de contexto ξ enrutados por contenido (sin atención).
- Capacidad de investigación: ablación de mecanismos (fuerza de pares, pozos de modo Poisson) con comparación emparejada.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente.
- Multilingüe: no; solo inglés.

## Casos de uso

- Estudio de arquitecturas alternativas a la atención: el modelo sirve como punto de comparación controlado para investigar si las interacciones de pares son necesarias en modelos conservativos, gracias a su diseño emparejado con FO-b-PMX-K16 (mismo corpus, semilla y presupuesto).
- Reproducción de experimentos pre-registrados: las predicciones FN1 y FN2 están documentadas con probabilidades y tolerancias fijadas antes del entrenamiento, lo que permite replicar el protocolo y verificar los resultados.
- Investigación en modelos basados en energía: su formulación lagrangiana con potencial escalar y flujo de gradiente de primer orden lo hace adecuado para validar integradores exactos (BAOAB/CFC) y métricas riemannianas en el espacio de tokens.
- Ablación de mecanismos en presupuestos pequeños: con 76,4 M de parámetros y 532,48 M de tokens, es viable entrenar variantes en una sola GPU de 24 GB (17,5 GB de pico), lo que facilita estudios de escalado a bajo coste.
- Docencia y formación en física computacional aplicada a PLN: ilustra cómo se traduce un sistema de mecánica lagrangiana en un modelo de lenguaje entrenable y evaluable con perplejidad estándar.
- Referencia de línea base para modelos conservativos de dos capas: es el modelo con menor perplejidad establecida entre los modelos conservativos de dos capas entrenados sobre OpenWebText a este presupuesto (53,39), por delante de FO-b-PMX-K16 (53,73) y FO-b-PM2-PMX16 (53,81).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Orden | Fuerza de pares | Parámetros | PPL establecida | Frente a este modelo | vs GPT-2 |
|---|---|---|---:|---:|---:|---:|
| **Este modelo (FO-b-PMX-K16-NP)** | Primero | Ninguna | 76.440.514 | **53,39** | — | **1,072×** |
| FO-b-PMX-K16 | Primero | Entrenado con ella | 76.578.318 | 53,73 | −0,63% | 1,079× |
| PMX-K16 | Segundo | Entrenado con ella | 76.578.318 | 54,24 | −1,57% | 1,089× |
| SR2-NP (sin pozos) | Segundo | Ninguna | 76.434.307 | 58,51 | −8,75% | 1,175× |
| Brazo gpt2-matched | — | — | — | 49,81 | +7,19% | 1,000× |

- Métrica: perplejidad de validación en OpenWebText (split validation), bloque 512, "settled" (media de las tres últimas evaluaciones de 500 pasos a bloque 512: 53,37, 53,55, 53,26); mejor valor 51,53 en el paso 31.000.
- Eliminar la fuerza de pares del FO-b-PMX-K16 ya entrenado cuesta +3,60% en 16 ventanas de validación de 512 tokens (+3,14% en 32); entrenarlo sin ella, en cambio, mejora un 0,68% en las mismas 16 ventanas (54,39 frente a 54,76).
- La fuerza de pares es neutra en segundo orden (PMX-K16-NP: 54,21 frente a 54,24), lo que sugiere una interacción de orden × pares de unos 0,57 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,9 GB y el entrenamiento consumió 17,5 GB de pico (24,6 GB con evaluación), por lo que la inferencia en FP32 debería caber en GPUs de 8-16 GB.
- GPU recomendadas: no disponibles; por el tamaño del modelo (76,4 M de parámetros) es viable en GPUs de consumo como RTX 3090/4090.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, dado el tamaño del checkpoint.
- Opciones de despliegue: no disponible; el modelo usa PyTorch y una implementación propia (integrador BAOAB/CFC), no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el dato de entrenamiento es 0,974 s por paso con lotes de 32 × 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Este modelo (FO-b-PMX-K16-NP)** | 76.440.514 | no disponible | 53,39 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16 | 76.578.318 | no disponible | 53,73 | no disponible en esta ficha | Hugging Face |
| PMX-K16 | 76.578.318 | no disponible | 54,24 | no disponible en esta ficha | Hugging Face |
| SR2-NP | 76.434.307 | no disponible | 58,51 | no disponible en esta ficha | Hugging Face |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso general; su propósito es la ablación de mecanismos en arquitecturas conservativas.
- Solo inglés; no hay soporte multilingüe.
- Perplejidad superior a la del brazo gpt2-matched (53,39 frente a 49,81, un 7,19% peor), por lo que no compite con transformers estándar en calidad de modelado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo pequeño de 76,4 M de parámetros y sin ajuste por instrucciones, la generación libre será de baja calidad.
- Sin tool calling, function calling, modo de razonamiento ni capacidades de agente.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni soporte.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- La longitud de contexto no está documentada; las evaluaciones se hicieron con bloques de 512 tokens y no se garantiza un comportamiento estable más allá.
- No se documentan sesgos conocidos ni riesgos específicos más allá de los inherentes al corpus OpenWebText.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Modelo padre FO-b-PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Gemelo de segundo orden PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante sin pozos SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de etapa 3e (protocolo y puntuación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3e_FO_b_PMX_K16_Without_Pair_Force.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
