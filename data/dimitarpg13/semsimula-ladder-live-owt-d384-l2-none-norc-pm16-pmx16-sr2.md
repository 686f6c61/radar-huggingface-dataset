# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la serie SemSimula (Generation 3). Se trata de un modelo no-transformer, sin bloques de atención, basado en un núcleo conservativo con potencial escalar y dinámica lagrangiana de segundo orden (integración tipo BAOAB/CFC), entrenado sobre OpenWebText. El objetivo del experimento es comparar dinámicas de primer y segundo orden bajo presupuesto de entrenamiento idéntico.

El modelo emplea 16 pozos de modo Poisson (PMX-K16) y una geometría riemanniana con métrica de Jacobi, con un presupuesto de entrenamiento de 532,48 millones de tokens (32.500 pasos × 32 × 512) y dimensión de modelo d=384. Su relevancia radica en que sirve como evidencia empírica controlada sobre si la dinámica de segundo orden (con velocidad e inercia entre capas) aporta ventajas frente a su gemelo de primer orden.

El resultado principal del autor es que el gemelo de primer orden (`FO-b-PMX-K16`) obtiene una perplejidad ligeramente mejor (53,73 frente a 54,24, una diferencia del −0,9%), y que 16 pozos igualan el rendimiento de 64 pozos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer, sin bloques de atención; núcleo conservativo con potencial escalar, dinámica lagrangiana de segundo orden (BAOAB/CFC), métrica de Jacobi y 16 pozos de modo Poisson (PMX-K16) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos PyTorch (librería `pytorch`); tamaño del repo 0,3 GB |
| Dimensión del modelo | d=384 |
| Capas | 2 (l2) |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Tokens de entrenamiento | 532.480.000 |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula, una línea de "conservative language models" basada en mecánica lagrangiana y modelos basados en energía (energy-based). En lugar de bloques de atención transformer, el núcleo es un potencial escalar conservativo con dinámica de segundo orden: los pozos y los modos rígidos de V_θ se integran exactamente como un muelle amortiguado, y la velocidad se propaga de capa a capa. La variante PMX-K16 incorpora 16 pozos de modo Poisson, frente a las variantes PM64 (64 pozos) y PM2 (2 pozos) de la misma serie.

El entrenamiento se realizó sobre OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), siguiendo el presupuesto y el calendario de la escalera Gen 3, partiendo del paso 0 con semilla 0. La comparación con su gemelo de primer orden (`FO-b-PMX-K16`) es pareada: ambos ven los mismos lotes de entrenamiento y evaluación, con correlación de 0,999 entre sus cambios de evaluación paso a paso. El experimento está pre-registrado en el repositorio `semsimula-paper`. La integración utiliza esquemas BAOAB y CFC (continuous flow / conservative field), con etiquetas de la serie que mencionan geometría riemanniana, geodésicas y métrica de Jacobi.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autoregresivo evaluado mediante perplejidad sobre OpenWebText.
- Investigación de mecanismos: ablación de dinámica de primer vs. segundo orden, número de pozos (2, 16, 64) y presupuesto de tokens.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo para inglés.

## Casos de uso

- Investigación académica sobre arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden aporta ventajas frente a modelos de primer orden con el mismo presupuesto de entrenamiento.
- Estudios de ablación de mecanismos: permite aislar el efecto del número de pozos de modo Poisson (2, 16, 64) manteniendo constante el resto de la configuración.
- Reproducción de experimentos pre-registrados: la semilla fija, el presupuesto de tokens y la comparación pareada con el gemelo de primer orden facilitan la replicación de resultados.
- Evaluación de modelos basados en energía y física informada: útil para investigadores que trabajan en modelos conservativos, potenciales escalares o integradores simplécticos aplicados al lenguaje.
- Docencia y divulgación técnica: ejemplo práctico de arquitectura no-transformer con dinámica lagrangiana aplicada a modelado de lenguaje.
- Línea base para experimentos de escalado: al estar dentro de una escalera (ladder) Gen 3 con presupuesto de tokens fijo, sirve como referencia para comparar configuraciones futuras.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre OpenWebText, split de validación, perplejidad a bloque de 512:

| Modelo | Orden | Perplejidad (settled) | Diferencia vs. gemelo 1.er orden |
|---|---|---|---|
| PMX-K16 (este modelo) | Segundo orden | 54,24 | −0,9% (peor) |
| FO-b-PMX-K16 (gemelo) | Primer orden | 53,73 | referencia |
| PM64-PMX16 | Segundo orden | 54,63 | −1,1% |
| FO-b-PMX (gemelo PM64) | Primer orden | 54,02 | referencia |
| PM2-PMX16 | Segundo orden | 54,71 | −1,6% |
| FO-b-PM2-PMX16 (gemelo) | Primer orden | 53,81 | referencia |
| SR2 (sin pozos) | Segundo orden | 58,32 | +4,9% (mejor) |
| FO-b-OWT (gemelo SR2) | Primer orden | 61,16 | referencia |

Detalles adicionales del autor para este modelo: perplejidad settled 54,24 (media de las tres últimas evaluaciones: 54,17, 54,37, 54,17); mejor perplejidad 52,28 en el paso 31.000. La diferencia con el gemelo de primer orden está medida de forma pareada con una precisión aproximada de 0,1%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0,3 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, aunque no se especifica el número de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí dado el tamaño del repositorio (0,3 GB), pero no confirmado por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es `pytorch`, por lo que el despliegue requeriría cargar los pesos directamente en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Orden | Pozos | Perplejidad OWT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PMX-K16 (este modelo) | Segundo | 16 | 54,24 | cc-by-4.0 | Hugging Face |
| FO-b-PMX-K16 | Primero | 16 | 53,73 | cc-by-4.0 | Hugging Face |
| PM64-PMX16 | Segundo | 64 | 54,63 | cc-by-4.0 | Hugging Face |
| PM2-PMX16 | Segundo | 2 | 54,71 | cc-by-4.0 | Hugging Face |
| SR2 | Segundo | 0 | 58,32 | cc-by-4.0 | Hugging Face |

La comparativa natural es dentro de la propia serie SemSimula, ya que no se dispone de datos frente a modelos transformer estándar de tamaño comparable. El autor concluye que 16 pozos igualan a 64 en perplejidad y que el gemelo de primer orden supera ligeramente al de segundo orden en esta configuración.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones comerciales sin validación adicional.
- Solo inglés: no hay soporte multilingüe documentado.
- Sin atención: al carecer de bloques de atención, no se documenta soporte para contextos largos más allá del bloque de evaluación de 512 tokens.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo pequeño entrenado con 532,5M de tokens, la calidad de generación libre es limitada.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es experimental y no se han publicado evaluaciones de seguridad o sesgos.
- Benchmarks no verificados: los resultados de perplejidad están declarados por el autor (`verified: false`) y no han sido replicados de forma independiente.
- Dependencia de PyTorch: no hay formatos GGUF ni cuantizaciones publicadas, lo que limita el despliegue en entornos de inferencia optimizados.
- El resultado principal del experimento es negativo para la hipótesis de segundo orden en esta configuración (el gemelo de primer orden es mejor), por lo que no debe interpretarse como una mejora sobre arquitecturas convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Gemelo de primer orden (FO-b-PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante PM64: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Variante PM2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Variante SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas pre-registradas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
