# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia "SemSimula" (Semantic Simulation), una línea de trabajo sobre modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares. El modelo pertenece a la generación 3 de la escalera experimental ("ladder study") sobre OpenWebText y su propósito no es la competición por rendimiento, sino responder a una pregunta científica pre-registrada: si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma obtiene resultados equivalentes.

La arquitectura es explícitamente no-transformer y sin atención ("attention-free"), con memoria constante en inferencia, y se describe como un modelo de energía con potencial gaussiano anisotrópico, mecánica lagrangiana, geometría riemanniana (geodésicas de Riemann, métrica de Jacobi) y "poisson-mode registers" (2 pozos en esta variante). El entrenamiento es de primer orden ("true first-order gradient flow"), con 532,5 millones de tokens de OpenWebText, y el resultado declarado es una perplejidad de validación de 53,81 en bloques de 512 tokens, ligeramente mejor que su gemelo de segundo orden (54,71) y a la par del mejor modelo conservativo de la serie.

Es relevante ahora porque forma parte de una ablación de mecanismo reproducible y pre-registrada que cuestiona supuestos habituales sobre la necesidad de dinámicas de segundo orden en modelos conservativos, y porque demuestra que un modelo sin atención puede mantener memoria constante durante la generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, attention-free, modelo conservativo de energía con potencial gaussiano anisotrópico, mecánica lagrangiana, geometría riemanniana (geodésicas de Riemann, métrica de Jacobi) y registros de modo de Poisson (2 pozos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" de la generación 3 de SemSimula, entrenado como un flujo de gradiente de primer orden verdadero ("true first-order gradient flow"): el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta, sin ninguna variable de velocidad en la dinámica. La arquitectura no emplea atención y se describe como "attention-free" con memoria constante en inferencia, apoyada en potenciales escalares, formulación lagrangiana, geometría riemanniana (geodésicas y métrica de Jacobi), integración tipo BAOAB y registros de modo de Poisson ("poisson-mode registers"). Esta variante concreta usa 2 pozos de modo de Poisson (`pm2`) y una configuración `pmx16`.

El entrenamiento se realizó sobre OpenWebText (`Skylion007/openwebtext`) con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), siguiendo el presupuesto y el calendario de la escalera Gen 3, desde el paso 0 con semilla 0, igual que su gemelo de segundo orden y el par K=16. Los runs ven los mismos lotes de entrenamiento y evaluación, de modo que las diferencias se miden emparejadas (las variaciones de evaluación paso a paso correlacionan a 0,999). El experimento está pre-registrado en el repositorio del autor (`First_vs_Second_Order_Series.md`). No se mencionan en la información disponible detalles sobre RLHF, DPO ni composición detallada del dataset más allá del corpus OpenWebText.

## Capacidades

- Generación de texto en inglés (`pipeline_tag: text-generation`).
- Modelado de lenguaje autorregresivo evaluado por perplejidad en OpenWebText.
- Inferencia con memoria constante gracias a la ausencia de atención ("constant-memory-inference").
- Modelo de energía conservativo con potencial escalar y dinámica de primer orden (flujo de gradiente).
- Registros de modo de Poisson (2 pozos) como mecanismo de memoria estructurada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (solo inglés declarado).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como punto de comparación controlado para estudiar si la atención es imprescindible en modelado de lenguaje, gracias a su diseño attention-free y a su evaluación emparejada con el gemelo de segundo orden.
- Ablaciones de mecanismo pre-registradas: al compartir presupuesto de tokens, calendario y lotes con su par de segundo orden, permite medir de forma pareada el efecto de la dinámica de primer orden frente a la de segundo orden (53,81 frente a 54,71, −1,6 %).
- Estudio de modelos de energía conservativos: útil para validar formulaciones lagrangianas, potenciales gaussianos anisotrópicos y métricas riemannianas en modelos de lenguaje, comparando contra la variante sin pozos (61,16) o con 16 y 64 pozos.
- Inferencia con memoria constante en entornos con presupuesto de memoria fijo: su naturaleza attention-free y de memoria constante lo hace adecuado para experimentos de generación en dispositivos con VRAM limitada, aunque no hay datos de latencia ni throughput publicados.
- Reproducción de experimentos científicos: el modelo está pre-registrado y entrenado con semilla 0 y lotes idénticos a sus pares, lo que facilita la replicación de resultados en un entorno de investigación.
- Evaluación de perplejidad en corpus abiertos: puede usarse como baseline conservativo en OpenWebText (bloques de 512) para comparar familias de modelos no-transformer.
- Exploración de geometría riemanniana en representaciones: su uso de geodésicas de Riemann y métrica de Jacobi lo hace apto para estudiar cómo la geometría del espacio latente afecta a la perplejidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, media de las tres últimas evaluaciones de 500 pasos) | 53,81 |

Resultados comparativos declarados por el autor dentro de la serie (perplejidad de validación, bloque 512):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---:|---:|---:|---:|
| OpenWebText, sin pozos | 532,5M | 58,32 | 61,16 | +4,9 % |
| OpenWebText, 64 pozos | 532,5M | 54,63 | 54,02 | −1,1 % |
| OpenWebText, 16 pozos | 532,5M | 54,24 | 53,73 | −0,9 % |
| OpenWebText, 2 pozos (este modelo) | 532,5M | 54,71 | 53,81 | −1,6 % |
| TinyStories, sin pozos | 315M | 5,16 | 5,28 | +2,3 % |
| TinyStories, 2 pozos | 315M | 4,99 | 4,96 | −0,5 % |
| Python code, sin pozos | 315M | 6,00 | 6,55 | +9,2 % |
| Python code, 2 pozos | 315M | 5,71 | 5,62 | −1,6 % |

Notas del autor: el modelo alcanza 53,81 de forma estable (media de las tres últimas evaluaciones: 53,77, 53,90 y 53,76), con un mejor valor de 51,90 en el paso 31.000. Queda por delante de su gemelo de segundo orden (54,71, −1,6 %; emparejado por paso −1,63 %, dispersión 0,14 %) y a la par de FO-b-PMX-K16 (53,73), el mejor modelo conservativo de la serie, con una octava parte de sus pozos. Según el autor, sin pozos la dinámica de segundo orden aportaba un 4,9 %, pero con 2, 16 o 64 pozos la diferencia desaparece.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,3 GB, lo que sugiere un modelo pequeño, pero no se publican recuentos de parámetros ni requisitos de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no hay datos de VRAM ni de parámetros).
- Opciones de despliegue: la librería declarada es `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el modelo declara memoria constante en inferencia por su diseño attention-free, lo que en principio reduce el crecimiento de memoria con la longitud de secuencia, aunque no se aportan cifras.

## Comparativa con modelos similares

La comparativa más directa disponible es con los pares de la propia serie SemSimula (todos con arquitectura conservativa no-transformer y licencia CC-BY-4.0):

| Modelo | Pozos de modo de Poisson | Orden de dinámica | Perplejidad OpenWebText (bloque 512) | Licencia |
|---|---:|---|---:|---|
| semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob (este) | 2 | Primer orden | 53,81 | CC-BY-4.0 |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2 | 2 | Segundo orden | 54,71 | CC-BY-4.0 |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob | 16 | Primer orden | 53,73 | CC-BY-4.0 |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob | 64 | Primer orden | 54,02 | CC-BY-4.0 |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob | 0 | Primer orden | 61,16 | CC-BY-4.0 |

Comparativa con modelos de propósito general (transformer, como GPT-2 o similares): no disponible en la información proporcionada. No se dispone de datos de parámetros, contexto ni benchmarks de esos modelos en esta ficha.

## Limitaciones y advertencias

- Modelo de investigación: la model card lo etiqueta como `research` y forma parte de una ablación de mecanismo; no está pensado para uso en producción.
- Solo inglés: el campo `language` declara únicamente `en`.
- Perplejidad elevada en términos absolutos (53,81 en OpenWebText, bloque 512), coherente con un modelo de escala pequeña y presupuesto de entrenamiento de 532,5M tokens; no es competitivo con modelos de lenguaje de propósito general.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Sesgos conocidos: no documentados; el entrenamiento sobre OpenWebText hereda los sesgos del corpus web.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es experimental y no se ofrecen garantías.
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento.
- Longitud de contexto no especificada; las evaluaciones se realizan en bloques de 512 tokens.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- No se publican recuentos de parámetros, requisitos de hardware ni opciones de despliegue estándar (vLLM, llama.cpp, Ollama, TGI), lo que dificulta su integración en pipelines convencionales.
- El resultado principal (primer orden frente a segundo orden) es una comparación emparejada dentro de la serie del autor; no hay validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden (PM2-PMX16 SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PMX-K16 (16 pozos, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- PMX-K16 (16 pozos, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- PMX (64 pozos, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- FO-b-PMX (64 pozos, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob
- SR2 (OpenWebText, sin pozos, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- FO-b-OWT (OpenWebText, sin pozos, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- SO-TS (TinyStories, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- FO-TS (TinyStories, primer orden entre capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- FO-b-TS (TinyStories, primer orden verdadero): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- PM2-TS (TinyStories, 2 pozos, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PM2-TS (TinyStories, 2 pozos, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- SO-CODE (Python code, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- FO-b-CODE (Python code, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- PM2-CODE (Python code, 2 pozos, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PM2-CODE (Python code, 2 pozos, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Colección Gen 3 first vs second order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Documento de pre-registro (referenciado en la model card, URL truncada en la información disponible): https://github.com/dimitarpg13/s
