# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la familia "Semantic Simulation" (Gen 3). No es un transformer: se trata de un modelo de lenguaje conservativo (*conservative language model*) basado en un potencial escalar y en mecánica lagrangiana, con espacio de Fock, potencial gaussiano anisotrópico, integrador BAOAB y geometría riemanniana (métrica de Jacobi), sin bloque de atención. El modelo tiene una dimensión de representación de 384 (`d384`), 2 capas (`l2`), sin normalización de capa residual (`none`) y sin regularización (`norc`), y se entrenó sobre OpenWebText con un presupuesto de 532,48 millones de tokens.

Su relevancia es experimental: forma parte de un estudio preregistrado en escalera (*ladder study*) que compara pares de modelos entrenados con dinámica de segundo orden (con velocidad e inercia) frente a dinámica de primer orden (flujo de gradiente puro), manteniendo todo lo demás constante. Este modelo concreto es la variante de primer orden (`fob`, *first-order b*) de su par SR2. El resultado principal es que la dinámica de segundo orden gana un 4,9 % en perplejidad de validación (61,16 frente a 58,32), aunque el modelo de primer orden lideró durante el primer tercio del entrenamiento.

El modelo está orientado exclusivamente a investigación sobre mecanismos de arquitecturas no transformer y modelos basados en energía, no a uso en producción. Su pipeline declarado es `text-generation` y su licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer (sin bloque de atención); potencial escalar, mecánica lagrangiana, espacio de Fock, potencial gaussiano anisotrópico, integrador BAOAB, métrica de Jacobi (geodésicas riemannianas) |
| Parametros totales | no disponible (dimensión de modelo d=384, 2 capas; el recuento exacto de parámetros no se declara) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (las evaluaciones se realizan a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos PyTorch (`pytorch`); tamaño del repositorio 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo (*conservative language model*) que sustituye el bloque de atención transformer por una dinámica física: un potencial escalar que define un campo de fuerzas conservativo, integrado mediante el esquema BAOAB (un integrador de dinámica molecular) y con un espacio de Fock y un potencial gaussiano anisotrópico. El modelo incorpora geometría riemanniana mediante geodésicas y la métrica de Jacobi. La configuración `d384-l2-none-norc` indica dimensión 384, 2 capas, sin normalización residual y sin regularización.

El entrenamiento se realizó sobre OpenWebText (`Skylion007/openwebtext`) con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), siguiendo el presupuesto y el calendario de la escalera Gen 3. La variante `fob` corresponde a un flujo de gradiente de primer orden verdadero (*true first-order gradient flow*), es decir, sin término de velocidad o inercia, a diferencia de su gemelo de segundo orden SR2. El estudio está preregistrado en el repositorio `semsimula-paper` (nota `First_vs_Second_Order_Series.md`, §5), con hipótesis explícitas (FB2, FB4) y umbrales de decisión. No se declara el uso de RLHF, DPO ni otras fases de ajuste por preferencias.

## Capacidades

- Generación de texto en inglés, evaluada mediante perplejidad sobre el conjunto de validación de OpenWebText.
- Modelado de lenguaje autorregresivo a nivel de bloque de 512 tokens.
- Investigación de mecanismos: ablación de dinámica de primer orden frente a segundo orden con presupuesto de tokens emparejado.
- No dispone de soporte declarado de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés; no se declaran otros idiomas.
- No es un modelo de instrucciones: no se declara ajuste por instrucciones ni alineación conversacional.

## Casos de uso

- Investigación comparativa de dinámicas de entrenamiento: usar este modelo junto a su gemelo de segundo orden SR2 para reproducir la comparación preregistrada de perplejidad (61,16 frente a 58,32) en OpenWebText con el mismo presupuesto de 532,5 M de tokens.
- Ablación de mecanismos en arquitecturas no transformer: servir como punto de referencia de primer orden para aislar el efecto de la inercia o velocidad en el flujo de gradiente dentro de la familia Semantic Simulation.
- Estudio de modelos basados en energía y potenciales escalares: evaluar el comportamiento de un potencial gaussiano anisotrópico con integrador BAOAB en una tarea de modelado de lenguaje real.
- Reproducción de estudios preregistrados: validar las hipótesis FB2 y FB4 del repositorio `semsimula-paper` con los umbrales y resultados declarados.
- Análisis de la trayectoria de entrenamiento: examinar la observación de que el modelo de primer orden lidera durante el primer tercio del entrenamiento y luego queda rezagado, útil para estudiar dinámicas de convergencia.
- Docencia y divulgación sobre modelos físicos de lenguaje: ilustrar cómo se construye un LM sin atención con geometría riemanniana y dinámica molecular, dado su tamaño reducido (repositorio de 0,3 GB).
- Línea base para experimentos con pozos de modo Poisson: comparar esta variante sin pozos (`none`) frente a las variantes PM2, PM16 y PM64 de la misma escalera.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad de validación (bloque 512, estabilizada) | OpenWebText | validation | 61,16 |

Detalles adicionales declarados por el autor: la cifra de 61,16 es la media de las tres últimas evaluaciones (61,06, 61,15, 61,28); el mejor valor fue 59,51 en el paso 31.000. Comparación con su gemelo de segundo orden SR2 en el mismo corpus y presupuesto: SR2 obtiene 58,32, por lo que el modelo de primer orden queda un 4,9 % por detrás.

Tabla comparativa de pares de la escalera (perplejidad de validación, datos del autor):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText | 532,5 M | SR2: 58,32 | FO-b-OWT (este modelo): 61,16 | +4,9 % |
| TinyStories, primer orden entre capas (FO-a) | 315 M | SO-TS: 5,16 | FO-TS: 5,13 | −0,6 % |
| OpenWebText, 64 pozos de modo Poisson | 532,5 M | PMX: 54,63 | FO-b-PMX: 54,02 | −1,1 % |
| OpenWebText, 16 pozos de modo Poisson | 532,5 M | PMX-K16: 54,24 | FO-b-PMX-K16: 53,73 | −0,9 % |
| OpenWebText, 2 pozos de modo Poisson | 532,5 M | PM2-PMX16: 54,71 | FO-b-PM2-PMX16: 53,81 | −1,6 % |
| TinyStories, primer orden verdadero (FO-b), sin pozos | 315 M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| TinyStories, 2 pozos de modo Poisson | 315 M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5 % |
| Código Python, primer orden verdadero (FO-b), sin pozos | 315 M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Código Python, 2 pozos de modo Poisson | 315 M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que los pesos en precisión estándar caben con holgura en cualquier GPU consumer moderna (por ejemplo, RTX 3060 de 12 GB o superior).
- GPU recomendadas: no se declaran; por el tamaño del repositorio (0,3 GB) y la dimensión d=384 con 2 capas, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del repositorio; no se proporcionan cifras de VRAM medidas.
- Opciones de despliegue: la librería declarada es PyTorch; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es improbable que funcionen sin adaptación. El despliegue esperado es mediante código PyTorch propio del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay modelos comparables de propósito general en la información proporcionada. La comparación relevante es interna a la familia Semantic Simulation:

| Modelo | Orden de dinámica | Corpus, tokens | Perplejidad de validación | Licencia |
|---|---|---|---|---|
| Este modelo (FO-b-OWT) | Primer orden | OpenWebText, 532,5 M | 61,16 | cc-by-4.0 |
| SR2 | Segundo orden | OpenWebText, 532,5 M | 58,32 | cc-by-4.0 |
| FO-b-PMX (64 pozos) | Primer orden | OpenWebText, 532,5 M | 54,02 | cc-by-4.0 |
| PMX (64 pozos) | Segundo orden | OpenWebText, 532,5 M | 54,63 | cc-by-4.0 |

Frente a transformers convencionales de tamaño similar, no se dispone de comparaciones publicadas en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni alineado; no debe usarse como asistente conversacional en producción.
- Solo inglés: no se declara soporte de otros idiomas.
- Sesgos: al entrenarse sobre OpenWebText (texto web), hereda los sesgos del corpus; no se documentan análisis de sesgo.
- Riesgo de alucinación: no evaluado; la perplejidad de validación (61,16) es alta en términos absolutos, lo que indica un modelado de lenguaje débil.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad.
- Caveat de producción: la arquitectura no es transformer (sin atención), por lo que las herramientas estándar de despliegue (vLLM, llama.cpp, Ollama, TGI) probablemente no lo soporten sin adaptación.
- El resultado de perplejidad está marcado como no verificado (`verified: false`) en el `model-index`.
- La hipótesis FB4 del estudio preregistrado falló (MISS: +19,5 % frente a un umbral de +10 %) y el flujo por capas no converge, según la model card.
- No se declaran tipos de cuantización ni formato GGUF; el único formato disponible es PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Colección first-vs-second-order (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota preregistrada First_vs_Second_Order_Series.md: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Nota Refinement_Experiments_and_Variable_Step_Training.md: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Nota The_Per_Layer_Flow_Test.md: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
