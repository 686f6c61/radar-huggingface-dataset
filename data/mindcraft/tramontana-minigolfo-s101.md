# Mindcraft/tramontana-minigolfo-s101

## Resumen

Tramontana (Parámetro Golfo · Minigolfo) es un transformer denso de 16 capas y 97,5 millones de parámetros desarrollado por el usuario Mindcraft, entrenado sobre 500 millones de tokens del dataset `rubenfb23/parametro-golfo-train`. El modelo se presenta como una variante "minigolfo" dentro de la familia Parámetro Golfo, con etiquetas que indican soporte para castellano, catalán, gallego y euskera.

El modelo incorpora varias innovaciones técnicas poco habituales en un modelo de este tamaño: activaciones xIELU, el módulo de convolución CanonConv, una memoria léxica de doble índice sin colisiones, una mezcla de salida de tres ramas (copia directa más continuación causal de 1 a 4-gramas) y un optimizador denominado NorMuon V4. El autor reporta una pérdida de 1,0289 bits por byte (BPB) en el registro asociado al commit del código.

Su relevancia es limitada por ahora: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y constituye más un experimento de arquitectura de bajo coste (FLOPs medidos de 2,944·10^17) que un modelo listo para producción. Resulta interesante para investigadores que quieran evaluar optimizadores alternativos, mecanismos de copia léxica o arquitecturas densas compactas en lenguas peninsulares.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 16 capas (d=640, GQA-5), xIELU, CanonConv, memoria lexical de doble indice, mezcla de salida en 3 ramas |
| Parametros totales | 97.516.759 |
| Parametros activos | No aplica (modelo denso; el autor reporta 97.516.759 activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Castellano, catalan, gallego y euskera (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 16 capas con dimensión de modelo 640 y atención con 5 cabezas de consulta agrupada (GQA-5), sin mecanismo de reponderado. Sobre esa base se añaden varias piezas propias: activaciones xIELU, un módulo CanonConv, una memoria léxica de doble índice sin colisiones y una mezcla de salida en tres ramas que combina copia directa con continuación causal de n-gramas de orden 1 a 4. El entrenamiento utiliza el optimizador NorMuon V4.

El entrenamiento consumió 500 millones de tokens tomados como prefijo del dataset `rubenfb23/parametro-golfo-train` (referencia `afaac338583a34e7437504a26f2bfb12f7424285`). El cómputo reportado es de 6ND = 2,926·10^17 FLOPs, con 2,944·10^17 FLOPs causales medidos, dentro del objetivo declarado de no superar 3,0·10^17. No se documenta en la información disponible si hubo fases de ajuste fino, RLHF o DPO, ni la composición del dataset por idiomas.

## Capacidades

- Generación de texto en castellano, catalán, gallego y euskera según las etiquetas declaradas por el autor.
- Mecanismo de copia léxica de doble índice, pensado para reproducir fielmente entidades y términos presentes en el contexto.
- Mezcla de salida con continuación causal de n-gramas (1..4), orientada a reducir errores de coordinación local en la generación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponible.
- Capacidades multilingües fuera de las cuatro lenguas etiquetadas: no disponibles.

## Casos de uso

- Investigación en optimizadores y arquitecturas: el modelo sirve como banco de pruebas reproducible para evaluar NorMuon V4, xIELU o CanonConv contra un transformer estándar del mismo tamaño, gracias al commit público del código.
- Experimentos de memoria léxica y copia: útil para medir cuánto mejora la fidelidad en la reproducción de nombres propios y términos técnicos con el mecanismo de doble índice sin colisiones.
- Generación en lenguas minoritarias peninsulares: permite explorar generación en catalán, gallego y euskera con un modelo de 97,5 M de parámetros desplegable en CPU o GPU modesta.
- Prototipado educativo: su tamaño (repo de 2 GB en safetensors) y licencia Apache 2.0 lo hacen adecuado para prácticas de fine-tuning y evaluación en entornos académicos.
- Evaluación de la mezcla de salida en 3 ramas: investigación sobre reducción de alucinaciones locales mediante continuación causal de n-gramas.
- Punto de partida para escalado: los resultados de BPB (1,0289) con un presupuesto de cómputo acotado permiten calibrar leyes de escalado en modelos densos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es la pérdida de 1,0289 BPB registrada junto al commit del código, sin métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 390 MB solo para pesos (97,5 M de parámetros), más estado de atención y activaciones; el repositorio ocupa 2,0 GB, lo que sugiere la existencia de varios ficheros o artefactos adicionales.
- VRAM estimada en fp16/bf16: aproximadamente 195 MB para pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 100 MB; en 4 bits: aproximadamente 50 MB (estimaciones teóricas, no verificadas con herramientas de cuantización porque no se documentan formatos soportados).
- GPU recomendadas: cualquier GPU consumer sirve; cabe holgadamente en RTX 3060, RTX 4070, RTX 4090 y también en CPU.
- Opciones de despliegue: no disponibles en la documentación; al ser safetensors habría que cargarlo con la implementación del repositorio de código referenciado, no con vLLM, llama.cpp u Ollama de forma directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han documentado comparativas en la información disponible. Por tamaño (97,5 M de parámetros) y licencia Apache 2.0, los candidatos naturales serían modelos densos pequeños como GPT-2 small (124 M) o variantes de SmolLM, pero no hay datos de rendimiento del modelo consultado que permitan una comparación fundamentada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tramontana-minigolfo-s101 | 97,5 M | No disponible | 1,0289 BPB | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.
- Ausencia total de benchmarks públicos (MMLU, HumanEval, GSM8K, etc.), por lo que su calidad real en tareas estándar es desconocida.
- No se documenta la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas.
- La composición del dataset de entrenamiento (proporción de cada idioma, fuentes, filtrado) no está detallada, lo que dificulta evaluar sesgos y cobertura lingüística.
- El entrenamiento con solo 500 millones de tokens y 97,5 M de parámetros sugiere capacidad limitada de conocimiento factual y riesgo elevado de alucinación fuera de los patrones de copia.
- No se documentan mecanismos de alineación (RLHF, DPO, filtros de seguridad), por lo que no se recomienda su uso directo en aplicaciones de cara al usuario.
- La licencia Apache 2.0 permite uso comercial, pero al no existir evaluación de seguridad ni de sesgos, el uso comercial conlleva responsabilidad íntegra del integrador.
- Las etiquetas de idiomas (castellano, catalán, gallego, euskera) no están respaldadas por métricas por lengua en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Mindcraft/tramontana-minigolfo-s101
- Código (commit): https://github.com/ArthurOstapenko/parametro-golfo/commit/b42cb26496d2ceb914bff5284b5f1b9d731e8392
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (referencia `afaac338583a34e7437504a26f2bfb12f7424285`)
