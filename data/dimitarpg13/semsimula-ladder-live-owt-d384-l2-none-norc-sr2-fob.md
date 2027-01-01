# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia semsimula (Semantic Simulation), un marco de modelado de lenguaje de corte físico y no transformer. Concretamente es la variante "first-order" (FO-b) de la configuración SR2 de la escalera ("ladder") de estudios ablativos del autor, entrenada sobre OpenWebText con 532,5 millones de tokens.

El modelo pertenece al paradigma "conservative language model": en lugar de usar bloques de atención de tipo transformer, formula la generación de texto como un sistema dinámico derivado de un potencial escalar, con una dinámica que en esta variante es un flujo de gradiente de primer orden (sin velocidad ni inercia), frente a la variante "second-order" gemela. Forma parte de un estudio pre-registrado de comparación primero versus segundo orden con presupuesto de tokens emparejado.

Es relevante ahora por su valor metodológico: es un experimento controlado sobre si la dinámica de segundo orden es necesaria en el núcleo conservativo de este marco. El autor reporta una perplejidad de validación de 61,16 en bloque 512 frente a 58,32 de su gemelo de segundo orden, es decir, la variante de primer orden queda un 4,9 % por detrás. No es un modelo destinado a producción, sino una pieza de evidencia empírica reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservativo con potencial escalar y dinámica de primer orden (flujo de gradiente), estructura descrita como Fock-space / parflm; tags de geometría riemanniana y métrica de Jacobi |
| Parametros totales | No disponible (el identificador indica d384, presumiblemente dimensión 384 y 2 capas, pero no se declara el recuento total) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (los resultados se evalúan con bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (librería: pytorch; tamaño del repo: 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" enmarcado en el proyecto semsimula. Se describe como un modelo físico-informado que representa el estado del lenguaje mediante un potencial escalar en un espacio dotado de geometría riemanniana (métrica de Jacobi y geodésicas), con estructura de espacio de Fock y potencial gaussiano anisótropo. El atributo `sr2-fob` indica que esta instancia concreta se ha entrenado como flujo de gradiente de primer orden ("true first-order gradient flow", FO-b), es decir, sin las variables de velocidad e inercia que caracterizan a su gemelo de segundo orden.

El entrenamiento se ha realizado sobre el split de validación/entrenamiento del dataset Skylion007/openwebtext con un presupuesto emparejado de 532,5 millones de tokens, en el marco de un estudio pre-registrado en el que cada par de modelos se entrena en ambos regímenes con el resto de condiciones idénticas. Los tags mencionan integradores y esquemas tipo cfc y BAOAB, propios de dinámica molecular/mecánica lagrangiana, y "live gradients". No se dispone de información sobre la composición exacta del dataset más allá de OpenWebText, ni sobre ausencia o presencia de RLHF/DPO (no disponible). No se declaran innovaciones como decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline: text-generation).
- Modelado de lenguaje de investigación orientado a la evaluación de perplejidad en OpenWebText.
- Pertenece a una colección de ablaciones comparativas de mecanismo (primer orden frente a segundo orden, pozos de modo Poisson, distintos presupuestos de tokens).
- Capacidad de razonamiento, código, matemáticas o visión: no disponible (no se declara ninguna).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles; solo se declara inglés.
- Capacidades especiales: no disponibles más allá de su naturaleza de modelo conservativo sin bloque de atención.

## Casos de uso

- Estudio de ablación de dinámicas: usar este modelo y su gemelo de segundo orden (SR2) para reproducir la comparación controlada de perplejidad (61,16 frente a 58,32) y estudiar si la inercia aporta beneficios a escalas de tokens mayores.
- Investigación en modelos no transformer: sirve como referencia reproducible para equipos que exploran alternativas a la atención, dado que elimina el bloque de atención y la formulación es derivada de un potencial.
- Reproducción de experimentos pre-registrados: el modelo está asociado a un estudio pre-registrado y a etiquetas que documentan el protocolo, lo que permite auditar y repetir el flujo de entrenamiento con el mismo presupuesto de 532,5M tokens.
- Evaluación comparativa de coste de tokens: dado que el autor reporta pares con 2,13B tokens, este modelo puede usarse como línea base para estudiar la curva de rendimiento frente al presupuesto de cómputo.
- Docencia y prototipado en física-máquina: el modelo ilustra cómo llevar conceptos de mecánica lagrangiana, geodésicas riemannianas e integradores tipo BAOAB al modelado del lenguaje.
- Referencia para análisis de estabilidad de dinámicas: la comparación entre regímenes (con y sin pozos de modo Poisson) se puede emplear para validar cómo distintas configuraciones del potencial afectan la perplejidad (por ejemplo, 54,63 frente a 54,02 en la variante con 64 pozos).
- Benchmarking de perplejidad en bloque 512: se puede utilizar como punto de comparación en evaluaciones de OpenWebText con ventana de bloque 512, siempre que se acepte su naturaleza experimental.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Conjunto / tarea | Metrica | Valor |
|---|---|---|
| OpenWebText (validation), text-generation | Perplejidad en bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 61,16 |

Comparativa declarada por el autor en la model card (perplejidad, menor es mejor):

| Par comparado | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---:|---:|---:|---:|
| OpenWebText | 532,5M | SR2: 58,32 | FO-b-OWT (este modelo): 61,16 | +4,9 % |
| TinyStories (entre capas) | 315M | SO-TS: 5,16 | FO-TS: 5,13 | −0,6 % |
| OpenWebText, 64 pozos Poisson | 532,5M | PMX: 54,63 | FO-b-PMX: 54,02 | −1,1 % |
| OpenWebText, 16 pozos Poisson | 532,5M | PMX-K16: 54,24 | FO-b-PMX-K16: 53,73 | −0,9 % |
| OpenWebText, 2 pozos Poisson | 532,5M | PM2-PMX16: 54,71 | FO-b-PM2-PMX16: 53,81 | −1,6 % |
| TinyStories, FO-b sin pozos | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| TinyStories, 2 pozos Poisson | 315M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5 % |
| Python code, FO-b sin pozos | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Python code, 2 pozos Poisson | 315M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |
| OpenWebText, sin pozos, x4 tokens | 2,13B | SR2-2B: 48,59 | FO-b-2B: 49,84 | +2,6 % |
| OpenWebText, 16 pozos, x4 tokens | 2,13B | PMX-K16-2B: 43,34 | FO-b-PMX-K16-2B: 45,73 | +5,5 % |

Resumen del veredicto declarado: el modelo de segundo orden gana en 4,9 % en el par OpenWebText sin pozos; el modelo de primer orden lideró durante el primer tercio del entrenamiento y luego quedó rezagado. Las únicas cifras de benchmark oficiales en el model-index son la perplejidad 61,16 de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,3 GB, lo que sugiere que la inferencia en precisión nativa o en cuantización básica podría caber en GPUs de consumo, pero el autor no publica estimaciones de VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por el tamaño del repo (0,3 GB) es probable que sí en tarjetas con 8-16 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: no disponible. La librería declarada es `pytorch`; no se mencionan soportes para vLLM, llama.cpp, Ollama, TGI u otros.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible de forma directa: el autor no compara con modelos de terceros. La comparativa más relevante dentro de la información disponible es frente a su gemelo de segundo orden y a las variantes con pozos de modo Poisson de la misma escalera:

| Modelo | Arquitectura | Perplejidad OpenWebText (bloque 512) | Licencia |
|---|---|---:|---|
| semsimula SR2 (segundo orden) | Semsimula conservativo, 2º orden | 58,32 | CC-BY-4.0 |
| **semsimula SR2 FO-b (este modelo)** | Semsimula conservativo, 1º orden | 61,16 | CC-BY-4.0 |
| semsimula PM2-PMX16-SR2 | Semsimula conservativo, 2º orden + 2 pozos | 54,71 | CC-BY-4.0 |
| semsimula PMX-K16-SR2 | Semsimula conservativo, 2º orden + 16 pozos | 54,24 | CC-BY-4.0 |

No se dispone de comparativas con modelos transformer de tamaño similar dentro de la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigación, no de producción: el autor lo enmarca explícitamente en un estudio de ablación pre-registrado, no en un uso comercial general.
- Perplejidad notablemente peor que su gemelo de segundo orden (61,16 frente a 58,32) y que las variantes con pozos de modo Poisson (54-55).
- Solo inglés: el campo language declara únicamente `en`.
- Sin soporte declarado de tool calling, agentes ni capacidades multilingües.
- No es un transformer: la ausencia de bloque de atención y el uso de dinámicas físicas implican que las herramientas ecosistema estándar (vLLM, llama.cpp) pueden no ser compatibles sin trabajo adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad de generación más allá de la perplejidad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no es una licencia de software habitual; conviene revisar los términos de atribución.
- Resultados no verificados: los benchmarks declarados en model-index tienen `verified: false`.
- No se dispone de información sobre sesgos, longitud de contexto máxima, cuantizaciones soportadas ni requisitos de hardware.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Colección primero vs segundo orden (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (cfc, baoab, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
- Variante con 64 pozos Poisson: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Variante con 16 pozos Poisson: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante con 2 pozos Poisson: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Versión a 2,13B tokens (segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- Versión a 2,13B tokens (primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob-2b
- Variante TinyStories (primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Variante código (segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante código (primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
