# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob es un modelo de lenguaje experimental desarrollado por el usuario dimitarpg13 dentro de su línea de investigación "Semantic Simulation" (Gen 3). Se trata de un modelo de lenguaje conservativo de primer orden (denominado FO-b-PMX) que forma parte de un estudio de ablación pre-registrado sobre mecanismos de memoria en modelos de lenguaje no-transformer. El modelo emplea 64 "pozos de memoria" en modo Poisson (Poisson-mode registers) y se entrena sobre OpenWebText con un presupuesto de 532,5 millones de tokens.

El modelo resuelve una pregunta de investigación concreta: si el núcleo conservativo de la arquitectura Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma rinde igual. La conclusión declarada por el autor es que el gemelo de primer orden queda "a la par" de su equivalente de segundo orden (perplejidad 54,02 frente a 54,63, una diferencia del -1,1%), lo que sugiere que los pozos de memoria de Poisson absorben el papel que la dinámica de segundo orden desempeñaba en versiones sin pozos.

La relevancia del modelo es fundamentalmente investigadora: es un experimento controlado dentro de una escalera (ladder) de modelos de 384 dimensiones y 2 capas, con arquitectura libre de atención, memoria constante en inferencia y formulación de mecánica lagrangiana. No está pensado para uso en producción, sino para estudiar alternativas a la arquitectura transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Semantic Simulation, modelo de lenguaje conservativo (energy-based, lagrangian mechanics, libre de atención, no-transformer), primer orden con 64 pozos de memoria en modo Poisson |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluación a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch), repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Semantic Simulation, un enfoque de lenguaje conservativo que modela la dinámica de representaciones mediante mecánica lagrangiana y un potencial escalar anisótropo gaussiano, con integración BAOAB y formulación en espacio de Fock. La variante aquí presentada (FO-b-PMX) se entrena como un flujo de gradiente de primer orden verdadero: los pozos y los modos rígidos se relajan exactamente, sin velocidad ni inercia en ninguna parte del modelo. Incorpora 64 registros de memoria en modo Poisson (pm64) con un multiplicador pmx16, y emplea geometría riemanniana con geodésicas y métrica de Jacobi.

El entrenamiento se realizó sobre el corpus Skylion007/openwebtext con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), siguiendo el calendario y presupuesto de la escalera Gen 3. El estudio es pre-registrado (documento First_vs_Second_Order_Series.md, §7) con predicciones explícitas (FBX1 y FBX2) que, según el autor, no se cumplieron. La innovación técnica destacable es la memoria constante en inferencia y la eliminación de la atención, junto con la sustitución de la dinámica de segundo orden por pozos de memoria de Poisson como mecanismo de retención de información.

## Capacidades

- Generación de texto en inglés sobre dominio general (OpenWebText).
- Modelo de investigación para estudiar dinámicas conservativas y alternativas al transformer.
- Inferencia con memoria constante (constant-memory inference), independientemente de la longitud de la secuencia.
- Arquitectura libre de atención (attention-free) y no-transformer.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo thinking, visión o audio no disponibles.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas controlado para comparar dinámicas de primer y segundo orden en modelos de lenguaje conservativos, con presupuesto de tokens y calendario idénticos.
- Estudio de mecanismos de memoria: los 64 pozos de Poisson permiten analizar cómo se almacena y recupera información sin atención, comparando con las variantes de 2 y 16 pozos de la misma colección.
- Reproducción de experimentos pre-registrados: el modelo forma parte de un estudio con predicciones registradas de antemano (FBX1, FBX2), útil para investigar prácticas de ciencia abierta y replicabilidad.
- Evaluación de eficiencia en inferencia: su memoria constante permite medir costes de generación en secuencias largas sin el crecimiento cuadrático típico de la atención.
- Docencia e ilustración de modelos basados en energía: adecuado para explicar mecánica lagrangiana aplicada al procesamiento de lenguaje en cursos de posgrado.
- Línea base en estudios de ablación: sirve como referencia de primer orden con pozos para comparar futuras variantes de la escalera Gen 3 en OpenWebText, TinyStories y código Python.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre OpenWebText, split de validación, perplejidad a bloque 512:

| Modelo | Orden | Perplejidad | Diferencia frente a segundo orden |
|---|---|---|---|
| PMX (segundo orden, 64 pozos) | 2.º | 54,63 | referencia |
| FO-b-PMX (este modelo, 64 pozos) | 1.º | 54,02 | -1,1% |
| PMX-K16 (segundo orden, 16 pozos) | 2.º | 54,24 | referencia |
| FO-b-PMX-K16 (primer orden, 16 pozos) | 1.º | 53,73 | -0,9% |
| PM2-PMX16 (segundo orden, 2 pozos) | 2.º | 54,71 | referencia |
| FO-b-PM2-PMX16 (primer orden, 2 pozos) | 1.º | 53,81 | -1,6% |
| SR2 (segundo orden, sin pozos) | 2.º | 58,32 | referencia |
| FO-b-OWT (primer orden, sin pozos) | 1.º | 61,16 | +4,9% |

Para este modelo concreto: perplejidad asentada de 54,02 (media de las tres últimas evaluaciones: 53,95, 54,16, 53,96); mejor valor de 52,18 en el paso 31.000. Entrenado con 532.480.000 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo de pesos ocupa 0,3 GB, lo que sugiere que el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el checkpoint en precisión completa; no se especifican requisitos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño del repo.
- Opciones de despliegue: PyTorch (librería declarada); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FO-b-PMX (este modelo) | no disponible (d384, 2 capas) | no disponible | 54,02 | CC-BY-4.0 | Hugging Face |
| PMX (segundo orden, 64 pozos) | no disponible (d384, 2 capas) | no disponible | 54,63 | CC-BY-4.0 | Hugging Face |
| FO-b-OWT (primer orden, sin pozos) | no disponible (d384, 2 capas) | no disponible | 61,16 | CC-BY-4.0 | Hugging Face |
| SR2 (segundo orden, sin pozos) | no disponible (d384, 2 capas) | no disponible | 58,32 | CC-BY-4.0 | Hugging Face |

Las alternativas comparables son las variantes de la misma escalera Gen 3 del autor; no se dispone de comparación con modelos transformer de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación; no está diseñado ni validado para uso en producción.
- Entrenado únicamente en inglés; sin capacidades multilingües.
- Perplejidad alta en términos absolutos (54,02 en OpenWebText), muy lejos de modelos transformer modernos.
- Riesgo elevado de alucinación y generación incoherente dado el tamaño reducido (384 dimensiones, 2 capas) y el corpus limitado.
- Sesgos conocidos: no documentados, pero heredados previsiblemente de OpenWebText (sesgos de género, raza y sesgo web en inglés).
- Resultados de benchmarks declarados por el autor y marcados como no verificados (verified: false).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado para ello.
- Las predicciones pre-registradas del estudio no se cumplieron según el autor, lo que debe tenerse en cuenta al interpretar las conclusiones.
- No se documentan limitaciones de contexto ni requisitos de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob
- Gemelo de segundo orden (PMX): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Colección First vs Second Order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (OpenWebText ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del estudio pre-registrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
