# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto Semantic Simulation (semsimula). No es un transformer: se trata de un modelo generativo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y dinámica de gradiente de primer orden (first-order gradient flow), sin atención y con inferencia de memoria constante. Forma parte de un estudio pre-registrado ("ladder study") que compara pares de modelos entrenados con dinámica de segundo orden frente a primer orden, manteniendo todo lo demás idéntico.

El modelo concreto es la variante PM2-TS (dos pozos de modo Poisson) entrenada como flujo de gradiente de primer orden verdadero, con tamaño oculto d384, dos capas y sin compuertas de registro (none), sobre el corpus TinyStories. Su relevancia es metodológica: sirve para responder empíricamente si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado igual rinde de forma equivalente.

El resultado declarado por el autor es que este modelo queda a la par de su gemelo de segundo orden (perplejidad 4,96 frente a 4,99, una diferencia del −0,5%), dentro del margen del ±2% pre-registrado. Está entrenado con exactamente 315.392.000 tokens y su perplejidad queda un 11,0% por detrás de un GPT-2 emparejado en tokens y schedule.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, basado en potencial escalar lagrangiano con pozos de modo Poisson (PM2) y flujo de gradiente de primer orden |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo ("conservative-language-model") que sustituye la atención por un potencial escalar y dinámica de gradiente. En esta variante concreta (FO-b, "true first-order"), la dinámica es de primer orden puro: el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta, sin velocidad en ningún punto. Emplea dos pozos de modo Poisson (PM2) con potencial gaussiano anisótropo, integración BAOAB y formulación geométrica riemanniana con geodésicas y métrica de Jacobi. La inferencia es de memoria constante y sin atención.

El entrenamiento se realizó sobre TinyStories con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión, usando el schedule WSD del ladder durante 16.250 pasos y después 3.000 pasos a la tasa de aprendizaje mínima. Tanto este modelo como su gemelo de segundo orden parten del paso 0 con semilla 0, de modo que las evaluaciones están emparejadas paso a paso. El autor reporta salud del run: 0 activaciones de watchdog, 0 capturas de picos y monitor de fuga SCAF limpio en las 4 auditorías. No se indica uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés sobre dominios simples y narrativos (entrenado en TinyStories).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 4,963 en bloques de 512 tokens.
- Inferencia de memoria constante gracias a la ausencia de atención.
- Razonamiento de primer orden mediante flujo de gradiente conservativo, sin dinámica de velocidad.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés.
- Uso previsto: investigación sobre dinámica de modelos conservativos y estudios de ablación de mecanismos.

## Casos de uso

- Estudio de ablación de mecanismos: comparar directamente este modelo de primer orden con su gemelo de segundo orden para aislar el efecto de la inercia en el rendimiento, ya que ambos comparten tokens, schedule y semilla.
- Investigación en modelos físicos de lenguaje: servir como referencia reproducible para validar formulaciones lagrangianas conservativas frente a transformers en corpus controlados.
- Generación de texto narrativo simple: el modelo está entrenado en TinyStories y puede producir cuentos cortos coherentes en inglés dentro de ese dominio.
- Reproducción de resultados pre-registrados: permite verificar la predicción TS2 (diferencia dentro del ±2%) documentada en las notas del proyecto.
- Experimentos de eficiencia de memoria: su inferencia de memoria constante lo hace adecuado para estudiar despliegues con presupuesto de memoria fijo.
- Docencia e investigación académica: útil como ejemplo didáctico de modelo no-transformer sin atención para cursos sobre arquitecturas alternativas.
- Base para estudios de escalado del ladder: al compartir configuración con otros modelos de la serie, sirve de punto de partida para variar profundidad, corpus o número de pozos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre TinyStories, split de validación:

| Métrica | Valor |
|---|---|
| Perplejidad de validación (bloque 512, asentada) | 4,963 |
| Media de las tres últimas evaluaciones de 500 pasos (pasos 18.000, 18.500, 19.000) | 5,04 / 4,92 / 4,93 |
| Mejor perplejidad (paso 16.500) | 4,80 |
| Gemelo de segundo orden (PM2-TS) | 4,99 |
| Diferencia frente al gemelo de segundo orden | −0,5% (emparejado por paso −0,50%, dispersión 0,15%) |
| GPT-2 emparejado en tokens y schedule | 4,47 (este modelo +11,0% por detrás) |

Comparación por pasos de entrenamiento frente a su gemelo de segundo orden:

| Paso | Fase | Segundo orden | Primer orden | Diferencia |
|---:|---|---:|---:|---:|
| 500 | warmup | 18,99 | 18,86 | −0,7% |
| 5.000 | constante | 6,33 | 6,26 | −1,1% |
| 10.000 | constante | 5,71 | 5,64 | −1,2% |
| 10.500 | fin constante | 5,76 | 5,72 | −0,7% |
| 13.000 | decay | 5,42 | 5,40 | −0,4% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (tamaño del repo de 0,3 GB, lo que sugiere un modelo pequeño que probablemente cabe en GPU de consumo, pero no se confirma).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del repositorio (0,3 GB) hace plausible su ejecución en GPUs consumer, pero el autor no lo documenta.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI. La librería declarada es PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad TinyStories | Licencia |
|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-TS) | Conservativo, primer orden, sin atención | no disponible | no disponible | 4,96 | CC-BY-4.0 |
| PM2-TS (gemelo de segundo orden) | Conservativo, segundo orden, sin atención | no disponible | no disponible | 4,99 | CC-BY-4.0 |
| GPT-2 emparejado (semsimula-ladder-ts-d384-gpt2-matched) | Transformer | no disponible | no disponible | 4,47 | no disponible |
| FO-b-TS (sin pozos) | Conservativo, primer orden | no disponible | no disponible | 5,28 | CC-BY-4.0 |

## Limitaciones y advertencias

- Modelo de investigación: entrenado únicamente en TinyStories, un corpus sintético de cuentos infantiles; su calidad fuera de ese dominio es muy limitada.
- Solo inglés; no soporta otros idiomas.
- Perplejidad declarada por el autor y marcada como no verificada en el model-index.
- La evaluación en TinyStories presenta jitter de aproximadamente ±0,06 entre evaluaciones, por lo que debe leerse la media de tres evaluaciones.
- Queda un 11,0% por detrás de un GPT-2 emparejado en tokens y schedule; no es competitivo con transformers de propósito general.
- No se documentan sesgos específicos, pero al entrenarse en un corpus sintético puede reflejar sus patrones y simplificaciones.
- Riesgo de alucinación no evaluado; no hay datos de robustez fuera de distribución.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado para producción.
- No se documentan formatos de cuantización ni herramientas de despliegue estándar, lo que complica su integración en pipelines convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden (PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- FO-b-TS sin pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Notas del proyecto (First_vs_Second_Order_Series.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
