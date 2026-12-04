# kindlingai/sage-s2.1-flash-exlr8-k2-k3-k4

## Resumen

Sage-S2.1-Flash exlr8 (K2/K3/K4, pmcgx) es una cuantización multi-ancho del modelo Sage-S2.1-Flash, desarrollado por el Shanghai Artificial Intelligence Laboratory (InternLM) y distribuida por el usuario kindlingai. El modelo base emplea la arquitectura GLM-5.3-Flash, un transformer MoE con 45 capas (tres densas y 42 MoE), 288 expertos enrutados con routing top-8 más un experto compartido por capa, hidden size de 4096, tamaño intermedio de experto de 2048, una capa MTP (multi-token prediction) y una torre de visión. Esta release cuantiza los pesos en formato exlr8 v2 con codebook trellis pmcgx (V2 L20) para todas las capas MoE, ofreciendo tres anchos de decodificación seleccionables en tiempo de carga: K2, K3 y K4.

El propósito de esta ficha es evaluar una cuantización orientada a hardware con memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), pensada para servirse en uno a cuatro nodos con tensor parallelism. Cada ancho es una codificación independiente y Hessian-aware (LDLQ) con refinamiento, por lo que los códigos no anidan entre anchos: K2 ocupa 86,7 GB y cabe en una máquina de 128 GB, K3 requiere 126,0 GB en TP=2 y K4 alcanza 165,1 GB en TP=2 a TP=4. El repositorio completo suma 362,4 GB, incluyendo los tres anchos, los índices de partición TP=1–4, los pesos densos y la torre de visión en BF16.

La relevancia actual reside en que demuestra que un MoE de gran escala puede servirse en dispositivos de memoria unificada de gama alta con pérdida de calidad medida y acotada frente al BF16 original: el K4 pmcgx alcanza un KL medio de 0,0889 y una concordancia top-1 del 91,5% en las 41 filas de evaluación retenidas, mejorando la release previa basada en mcg. Requiere un loader específico con soporte nativo de pmcgx y redondeo E4M3, por lo que no es compatible con decodificadores EXL3 estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.3-Flash): 45 capas (0–2 densas, 3–44 MoE), capa MTP 45, torre de visión |
| Parametros totales | no disponible (288 expertos enrutados top-8 + 1 compartido por capa MoE; hidden 4096, intermedio de experto 2048) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 v2 con codebook pmcgx (V2 L20); anchos K2 (2,0 bpw enrutados), K3 (3,0 bpw) y K4 (4,0 bpw); pesos densos y torre de visión en BF16 |
| Idiomas soportados | no disponible (la model card menciona generación bilingüe chino/inglés en pruebas) |
| Licencia | MIT |
| Formato de pesos | exlr8 v2 (trellis pmcgx), índices de partición TP=1–4, vision tower en BF16 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura GLM-5.3-Flash: un transformer con mezcla de expertos de 45 capas, de las cuales las tres primeras son densas y las 42 restantes son MoE. Cada capa MoE contiene 288 expertos enrutados con routing top-8 más un experto compartido, con hidden size de 4096 y tamaño intermedio de experto de 2048. Incluye una capa MTP (multi-token prediction) en la posición 45, empleada para decodificación especulativa, y una torre de visión que en esta release se conserva íntegra en BF16. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta release es la cuantización exlr8 v2 con codebook trellis pmcgx (V2 L20) aplicada a todas las capas MoE (capas 3–45), codificando cada experto enrutado a tres anchos (K2, K3, K4) y cada experto compartido a K3 y K4, con el ancho de servicio elegido en tiempo de carga. Cada ancho es una codificación independiente Hessian-aware (LDLQ) con refinamiento, de modo que los códigos no son anidables entre anchos. El decodificador requiere redondear cada valor del codebook a FP8 E4M3 (round to nearest even, saturante) antes de aplicar los vectores laterales; un decodificador EXL3 estándar o cualquier loader que solo soporte mcg o que omita el redondeo E4M3 no decodificará estos bytes con precisión. El servidor de referencia es kindlingai/gr8, que sirve la release con `./gr8 glm53f` en TP=1–4 y descarga únicamente la partición de rango de cada máquina.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones en formato image-text-to-text.
- Razonamiento multi-paso: la model card reporta pruebas de aritmética multi-paso y deducción lógica con salidas fluidas y precisas.
- Generación de código: validado en Python, con pruebas específicas sobre código CUDA y Python en la evaluación de NLL.
- Salida JSON estricta: verificado en las pruebas de generación greedy del servidor gr8.
- Comprensión de imágenes: la torre de visión se conserva en BF16, por lo que mantiene las capacidades multimodales del modelo base.
- Capacidades bilingües chino/inglés: la model card reporta explicaciones técnicas bilingües en las pruebas en vivo.
- Decodificación especulativa mediante capa MTP (MTP=2 en las pruebas servidas).
- Soporte de tensor parallelism de 1 a 4 nodos con particiones de índice dedicadas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en DGX Spark o ASUS GX10: el ancho K2 (86,7 GB) cabe en una única máquina de 128 GB de memoria unificada en TP=1, lo que permite ejecutar un MoE de 288 expertos en hardware de sobremesa profesional sin clúster.
- Servicio multi-nodo con tensor parallelism: el ancho K4 (165,1 GB) se sirve en TP=2, TP=3 o TP=4, adecuado para equipos que ya disponen de dos a cuatro nodos GB10 y necesitan la máxima calidad de decodificación.
- Asistentes técnicos bilingües: las pruebas en vivo verifican explicaciones técnicas en chino e inglés, útil para documentación y soporte en entornos con equipos mixtos.
- Generación de código en pipelines internos: el modelo mantiene buena fidelidad en código Python y CUDA (variaciones de NLL de +0,0039 y -0,0009 respectivamente en forward offline), lo que lo hace apto para autocompletado y revisión de código en producción.
- Salidas estructuradas para integración de sistemas: la verificación de JSON estricto en generación greedy permite usarlo como backend de extracción de datos o generación de respuestas parseables por máquina.
- Razonamiento aritmético y lógico en entornos con requisitos de privacidad: al poder ejecutarse íntegramente en hardware local con licencia MIT, encaja en escenarios donde no se permite enviar datos a APIs externas.
- Evaluación de cuantizaciones en investigación: los tres anchos independientes y las métricas KL/top-1 publicadas permiten estudiar el compromiso calidad-memoria en MoE cuantizados con codebooks trellis.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad frente al modelo BF16 base sobre las mismas secuencias de tokens:

| Metrica | pmcgx K4 (esta release) | mcg K4 previo | Cambio |
|---|---:|---:|---:|
| KL medio (41 filas retenidas) | 0,0889 | 0,0985 | -9,8% |
| Concordancia top-1 (41 filas) | 91,5% | 91,0% | +0,5 pp |
| KL medio (44 filas, 90.112 pos) | 0,08554 | 0,09453 | -9,51% |
| KL mediana (44 filas) | 0,00996 | 0,01085 | -8,22% |
| KL p90 (44 filas) | 0,10350 | 0,11267 | -8,14% |
| KL p99 (44 filas) | 1,08530 | 1,23840 | -12,36% |
| Concordancia top-1 (44 filas) | 91,51% | 91,06% | +0,45 pp |
| NLL / PPL (ref. BF16: 1,8145 / 6,138) | 1,8127 / 6,127 | 1,8112 / 6,118 | mejor que BF16 |

En servido en vivo con gr8 (TP=2, KV int4, MTP=2), sobre las primeras 10 filas retenidas (20.470 posiciones), el K4 pmcgx obtiene un KL top-20 de 0,0449 frente a 0,0485 del mcg previo (-7,4%) y una concordancia top-1 del 91,4% frente a 90,8% (+0,5 pp). En el conjunto prioritario de 13 filas (26.611 posiciones) alcanza KL top-20 de 0,0424 (-6,1%, gana en 11 de 13) y concordancia top-1 del 91,5% (+0,4 pp, gana en 10 de 13), con un dNLL servido de -0,0030 frente a BF16. El throughput de generación greedy en un solo stream es de 40,6–51,0 tok/s sobre 2× GB10.

## Requisitos de hardware

- VRAM/memoria unificada: K2 requiere 86,7 GB (cabe en una máquina de 128 GB); K3 requiere 126,0 GB en TP=2; K4 requiere 165,1 GB en TP=2, TP=3 o TP=4.
- GPU recomendadas: dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPU de consumo convencionales por el tamaño del modelo (mínimo 86,7 GB); solo es viable en equipos con memoria unificada de 128 GB o superior.
- Despliegue: servidor kindlingai/gr8 con `./gr8 glm53f` en TP=1–4 y selección de ancho mediante `--variant k4`, `k3` o `k2`. No compatible con decodificadores EXL3 estándar ni con loaders que solo soporten mcg.
- Latencia y throughput: 40,6–51,0 tok/s en un solo stream con K4 en TP=2, KV int4 y MTP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sage-s2.1-flash-exlr8-k2-k3-k4 (esta release) | MoE 288 expertos, 45 capas | no disponible | K4: KL 0,0889, top-1 91,5% | MIT | Hugging Face, loader gr8 |
| kindlingai/sage-s2.1-flash-exlr8-k4 (mcg previo) | idénticos | no disponible | K4: KL 0,0985, top-1 91,0% | MIT | Hugging Face, loader EXL3 mcg |
| kindlingai/glm-5.3-flash-exlr8-k2-k3-k4 | arquitectura GLM-5.3-Flash | no disponible | no disponible | MIT | Hugging Face, mismo layout de bytes |
| internlm/Sage-S2.1-Flash (BF16 base) | idénticos | no disponible | referencia (NLL 1,8145) | MIT | Hugging Face |

## Limitaciones y advertencias

- Requiere un loader con soporte nativo de pmcgx y redondeo E4M3; un decodificador EXL3 estándar o que solo soporte mcg producirá decodificación inexacta.
- Los tres anchos son codificaciones independientes: no se puede degradar de K4 a K2 ni viceversa sin recargar el fichero correspondiente.
- El modelo está diseñado específicamente para hardware de memoria unificada GB10; no hay soporte documentado para GPUs discretas convencionales.
- La licencia es MIT, lo que permite uso comercial, pero se debe conservar el aviso de licencia y verificar las obligaciones del modelo base.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; aplican los riesgos habituales de los modelos generativos.
- Idiomas soportados: no disponible; las pruebas solo cubren chino e inglés.
- Longitud de contexto: no disponible; condiciona el diseño de aplicaciones con documentos largos.
- El tamaño mínimo de despliegue (86,7 GB en K2) excluye entornos con menos de 128 GB de memoria unificada.
- La calidad se ha medido con métricas de fidelidad (KL, top-1, NLL) frente al BF16, no con benchmarks de tareas; el rendimiento en tareas concretas puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/sage-s2.1-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/internlm/Sage-S2.1-Flash
- Release previa K4-only (mcg): https://huggingface.co/kindlingai/sage-s2.1-flash-exlr8-k4
- Release equivalente GLM-5.3-Flash: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
- Formato exlr8 (FORMAT.md): https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Servidor gr8: https://github.com/kindlingai/gr8
