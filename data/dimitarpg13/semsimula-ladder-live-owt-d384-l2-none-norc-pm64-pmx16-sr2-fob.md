# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la serie "Semantic Simulation" (generación 3). Se trata de un modelo de lenguaje conservativo basado en un potencial escalar y mecánica lagrangiana, sin bloques de atención (no-transformer), entrenado sobre OpenWebText con un presupuesto de 532,5 millones de tokens.

La variante concreta es el gemelo de primer orden ("FO-b-PMX") del modelo PMX con 64 pozos de memoria en modo Poisson. El objetivo del experimento es determinar si el núcleo conservativo necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma rinde igual. El resultado declarado es un empate estadístico: perplejidad de validación de 54,02 frente a 54,63 del gemelo de segundo orden (−1,1 %).

Es relevante como evidencia empírica en el estudio de arquitecturas alternativas a los transformers: sugiere que, con pozos de memoria de modo Poisson, la dinámica de segundo orden no aporta una ventaja medible, lo que respalda la hipótesis de sustitución de memoria propuesta por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer, modelo de lenguaje conservativo (potencial escalar, mecánica lagrangiana, flujo de gradiente de primer orden, pozos de memoria en modo Poisson, geometría riemanniana con métrica de Jacobi) |
| Parámetros totales | no disponible (dimensión d384, 2 capas) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia "Semantic Simulation" y se describe como un modelo de lenguaje conservativo basado en un potencial escalar con formulación lagrangiana y geometría riemanniana (métrica de Jacobi, geodésicas riemannianas). No emplea bloques de atención ni arquitectura transformer. La variante concreta incorpora 64 pozos de memoria en modo Poisson (PMX) y se entrena como un flujo de gradiente de primer orden verdadero (FO-b): los pozos y los modos rígidos se relajan de forma exacta, sin velocidad en ninguna parte del sistema. El integrador asociado a la serie es BAOAB, con gradientes en vivo y potencial gaussiano anisotrópico.

El entrenamiento se realizó sobre OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), siguiendo el presupuesto y el calendario de la escalera de generación 3. El estudio está pre-registrado en el repositorio del autor (`First_vs_Second_Order_Series.md`, §7), con hipótesis falsables sobre la comparación entre dinámica de primer y segundo orden. No se dispone de información sobre el uso de RLHF, DPO u otras fases de alineación.

## Capacidades

- Generación de texto en inglés mediante un modelo de lenguaje conservativo no-transformer.
- Modelado de lenguaje autorregresivo evaluado con perplejidad sobre OpenWebText (bloque de 512 tokens).
- Investigación en mecanismos de ablación: el modelo forma parte de un estudio controlado de pares primer/segundo orden con presupuesto de tokens emparejado.
- Memoria a través de pozos de modo Poisson (64 pozos en esta variante), que actúan como memoria de primer orden según la hipótesis del autor.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente para inglés.

## Casos de uso

- Investigación en arquitecturas alternativas a transformers: el modelo sirve como punto de comparación controlado para medir el efecto de la dinámica de primer frente a segundo orden en modelos conservativos, gracias a su diseño pre-registrado y a su presupuesto de tokens fijo (532,5 M).
- Reproducción de experimentos de ablación: al compartir calendario y datos con el resto de la escalera de generación 3 (OpenWebText, d384, 2 capas), permite replicar comparativas de perplejidad entre variantes con y sin pozos de memoria.
- Estudio de modelos de lenguaje basados en energía: su formulación con potencial escalar y mecánica lagrangiana lo hace adecuado para analizar cómo la memoria implícita en pozos de modo Poisson sustituye a la dinámica de segundo orden.
- Evaluación de perplejidad en corpus de dominio general: puede usarse para medir perplejidad de validación en OpenWebText a bloque de 512 tokens como referencia de una arquitectura no-transformer.
- Docencia y divulgación técnica: ilustra de forma concreta una implementación de modelo de lenguaje sin atención con integrador BAOAB y métrica de Jacobi, útil para explicar formulaciones físicas del modelado de lenguaje.
- Línea base para experimentos de escalado: su tamaño de repo (0,3 GB) y su presupuesto de entrenamiento documentado permiten usarlo como referencia en estudios de escalado de modelos conservativos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el model-index de la model card:

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, estabilizada: media de las tres últimas evaluaciones de 500 pasos) | 54,02 |

Datos adicionales declarados en la model card:

| Dato | Valor |
|---|---|
| Mejor perplejidad | 52,18 (paso 31.000) |
| Evaluaciones estabilizadas | 53,95 / 54,16 / 53,96 |
| Gemelo de segundo orden (PMX) | 54,63 |
| Diferencia frente al gemelo | −1,1 % |

Comparativas declaradas por el autor en la tabla de pares del estudio (perplejidad de validación):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText | 532,5 M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9 % |
| OpenWebText, 64 pozos Poisson | 532,5 M | PMX: 54,63 | FO-b-PMX: 54,02 | −1,1 % |
| OpenWebText, 16 pozos Poisson | 532,5 M | PMX-K16: 54,24 | FO-b-PMX-K16: 53,73 | −0,9 % |
| OpenWebText, 2 pozos Poisson | 532,5 M | PM2-PMX16: 54,71 | FO-b-PM2-PMX16: 53,81 | −1,6 % |
| TinyStories, sin pozos | 315 M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| TinyStories, 2 pozos Poisson | 315 M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5 % |
| Código Python, sin pozos | 315 M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Código Python, 2 pozos Poisson | 315 M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 0,3 GB en pesos PyTorch, lo que sugiere que el modelo cabe holgadamente en GPU de consumo, aunque no se declara el número exacto de parámetros.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño del repo (0,3 GB) es plausible que quepa en tarjetas de consumo con 8-16 GB de VRAM, pero no hay dato verificado.
- Opciones de despliegue: no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería declarada es PyTorch, por lo que el despliegue se realizaría con código PyTorch propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (perplejidad OWT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula PMX FO-b (este modelo) | no disponible (d384, 2 capas) | no disponible (eval. a 512) | 54,02 | CC-BY-4.0 | Hugging Face |
| semsimula PMX (segundo orden) | no disponible (d384, 2 capas) | no disponible (eval. a 512) | 54,63 | no disponible | Hugging Face |
| semsimula SR2 (sin pozos) | no disponible (d384, 2 capas) | no disponible (eval. a 512) | 58,32 | no disponible | Hugging Face |
| Modelos transformer de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los gemelos de la misma escalera de experimentos del autor, ya que no se proporcionan datos de modelos transformer de referencia ni de parámetros totales.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final.
- Solo inglés: la model card declara únicamente el idioma `en`; no hay evidencia de capacidades multilingües.
- Sin datos de alineación: no se menciona RLHF, DPO ni instrucción; el modelo es un modelo de lenguaje base, no un asistente conversacional.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo base de 532,5 M de tokens de entrenamiento, la generación puede ser incoherente fuera de dominios similares a OpenWebText.
- Contexto limitado: no se declara longitud de contexto; las evaluaciones se realizan a bloque de 512 tokens, lo que sugiere un contexto corto.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni soporte.
- Sesgos conocidos: no disponibles; el entrenamiento sobre OpenWebText hereda los sesgos del corpus web.
- Resultados no verificados: el model-index marca la métrica de perplejidad como `verified: false`; los números proceden del autor.
- Hipótesis del estudio no confirmadas: las predicciones pre-registradas FBX1 y FBX2 se declararon como "MISS" según la model card; la interpretación de los resultados (hipótesis de sustitución de memoria) es una propuesta del autor, no un consenso establecido.
- Integración limitada: no hay soporte declarado para frameworks de inferencia estándar (vLLM, llama.cpp, Ollama, TGI); requiere código PyTorch específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob
- Gemelo de segundo orden (PMX): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección generación 3 (CFC, BAOAB, gradientes en vivo): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del estudio pre-registrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
