# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia "Semantic Simulation" (Gen 3). No es un transformer: se trata de un modelo de lenguaje conservativo, sin atención, basado en un potencial escalar y en mecánica lagrangiana, entrenado como un flujo de gradiente de primer orden real (sin velocidad ni inercia en la dinámica). El objetivo del experimento es responder si el núcleo conservativo necesita dinámica de segundo orden o si un modelo de primer orden entrenado de forma equivalente rinde igual.

El modelo tiene dimensión oculta 384, 2 capas (`l2`), 2 "pozos" de modo de Poisson (`pm2`) con 16 modos (`pmx16`), y se entrena sobre OpenWebText con un presupuesto exacto de 532,48 millones de tokens (32.500 pasos × 32 × 512). Su relevancia es metodológica: forma parte de un estudio pre-registrado con pares emparejados (mismo seed, mismos batches de entrenamiento y evaluación) que compara variantes de primer y segundo orden, y demuestra que con 2 pozos el modelo de primer orden iguala o supera a su gemelo de segundo orden (perplejidad 53,81 frente a 54,71).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención (attention-free); modelo de lenguaje conservativo con potencial escalar, mecánica lagrangiana, pozos de modo de Poisson y geometría riemanniana (métrica de Jacobi) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluación a bloque de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la línea "Semantic Simulation" (semsimula), una propuesta de modelo de lenguaje conservativo y "physics-informed". En lugar de la atención estándar de un transformer, utiliza un potencial escalar anisotrópico gaussiano y dinámica lagrangiana, con integración mediante BAOAB (integrador de dinámica de Langevin) y formulación en espacio de Fock con registros de modo de Poisson (`poisson-mode-registers`). La variante `fob` indica que se entrena como un flujo de gradiente de primer orden verdadero: el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta, sin variable de velocidad. El modelo es "fully-conservative" y usa geodésicas riemannianas con métrica de Jacobi.

El entrenamiento se realizó sobre OpenWebText (`Skylion007/openwebtext`) con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), siguiendo el presupuesto y el calendario de la escalera Gen 3, desde el paso 0 con seed 0, idéntico a su gemelo de segundo orden (`...-sr2`) y al par K=16. Los runs ven los mismos batches de entrenamiento y evaluación, por lo que las diferencias se miden de forma emparejada (correlación de 0,999 entre cambios de evaluación paso a paso). El estudio está pre-registrado en el repositorio de GitHub del autor. La inferencia tiene memoria constante por construcción (sin atención).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo con evaluación por perplejidad.
- Inferencia con memoria constante, al ser un modelo sin atención.
- Capacidad de investigación: ablación de mecanismos y estudio en escalera (ladder study) con pares emparejados.
- No dispone de tool calling, function calling, modo de razonamiento explícito ni capacidades de visión o audio según la información disponible.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden aporta ventajas frente a un flujo de gradiente de primer orden en modelos conservativos.
- Reproducción de estudios pre-registrados: al compartir seed, batches y presupuesto de tokens con su gemelo de segundo orden, permite replicar comparaciones emparejadas con diferencias medibles y de baja varianza.
- Experimentos de ablación de mecanismos: los pozos de modo de Poisson (`pm2`, `pmx16`) pueden activarse o compararse con variantes sin pozos o con 16/64 pozos para aislar su efecto.
- Evaluación de modelos energy-based en NLP: útil para medir perplejidad en OpenWebText (validación) y comparar con modelos de la misma escalera.
- Prototipado de inferencia de memoria constante: su naturaleza sin atención lo hace adecuado para explorar despliegues con requisitos de memoria acotada, aunque el modelo es de investigación y no de producción.
- Docencia y divulgación: ejemplo práctico de modelo de lenguaje basado en mecánica lagrangiana y geometría riemanniana para cursos o artículos técnicos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, asentada; media de las tres últimas evaluaciones de 500 pasos) | 53,81 |

Contexto comparativo declarado por el autor (perplejidad de validación, bloque 512):

| Par | Segundo orden | Primer orden | Diferencia |
|---|---:|---:|---:|
| OpenWebText, sin pozos | 58,32 | 61,16 | +4,9% |
| OpenWebText, 64 pozos | 54,63 | 54,02 | −1,1% |
| OpenWebText, 16 pozos | 54,24 | 53,73 | −0,9% |
| OpenWebText, 2 pozos (este modelo) | 54,71 | 53,81 | −1,6% |

El autor indica que este modelo (primer orden, 2 pozos) queda por delante de su gemelo de segundo orden (53,81 frente a 54,71) y a la altura del mejor modelo conservativo con 16 pozos (53,73), con un octavo de los pozos. Mejor valor observado: 51,90 en el paso 31.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que el modelo cabe holgadamente en GPU de consumo, pero no se confirma el número de parámetros ni la VRAM exacta.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probable por el tamaño del repo (0,3 GB), aunque no está confirmado en la información proporcionada.
- Opciones de despliegue: librería `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo no transformer y sin atención, los motores estándar de inferencia podrían no ser compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Orden | Pozos | Perplejidad (OWT, bloque 512) | Licencia |
|---|---|---:|---:|---|
| Este modelo (`...pm2-pmx16-sr2-fob`) | Primer orden | 2 | 53,81 | CC-BY-4.0 |
| `...pm2-pmx16-sr2` (gemelo) | Segundo orden | 2 | 54,71 | No disponible |
| `...pm16-pmx16-sr2-fob` | Primer orden | 16 | 53,73 | No disponible |
| `...pm64-pmx16-sr2-fob` | Primer orden | 64 | 54,02 | No disponible |
| `...sr2-fob` (sin pozos) | Primer orden | 0 | 61,16 | No disponible |

No se dispone de comparación con modelos transformer de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción; su propósito es la ablación de mecanismos.
- Solo inglés: no soporta otros idiomas.
- Perplejidad elevada (53,81 en OpenWebText) en comparación con modelos transformer modernos de tamaño similar, lo que refleja su carácter experimental y su presupuesto de entrenamiento limitado (532,5M tokens).
- Riesgo de alucinación y de generación incoherente: no se han publicado evaluaciones de calidad generativa, solo perplejidad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para aplicaciones reales.
- Sin datos de cuantización, contexto máximo ni requisitos de hardware documentados, lo que dificulta su despliegue.
- Al ser un modelo sin atención y no transformer, puede requerir código de inferencia específico del autor.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio GitHub del autor (referenciado en la model card): https://github.com/dimitarpg13
