# capsize/spikeforge-rsi-search-policy-w1

## Resumen

`capsize/spikeforge-rsi-search-policy-w1` es un checkpoint de red neuronal de impulsos (SNN, *spiking neural network*) publicado por el usuario `capsize` dentro del ecosistema SpikeForge. No es un modelo de lenguaje: es una política de control de búsqueda para un sistema denominado RSI (*rsi-programmer*), entrenada para guiar una búsqueda ordenada sobre reglas novedosas en lugar de enumerar a ciegas. La topología es explícita y muy pequena: una capa lineal de 12 características de entrada hacia una capa oculta de dimensión `h`, seguida de neuronas LIF (*leaky integrate-and-fire*) con beta 0,9 y una capa de lectura, ejecutada durante 12 pasos de impulso.

El peso del fichero de pesos es de 4483 bytes, lo que sitúa al modelo en la categoría de artefacto de referencia o prueba de concepto, no de componente listo para producción. Su interés radica en que documenta un flujo completo de entrenamiento y verificación con SpikeForge (TopologySpec, `build_module`, exportación a NIR y `snntorch`), con manifiesto, licencia y script de reproducción incluidos.

La relevancia actual es limitada fuera de su nicho: sirve como ejemplo reproducible de cómo se define, entrena y publica una SNN de control de búsqueda en el hub de SpikeForge, y como banco de pruebas para comparar búsqueda guiada por SNN frente a enumeración exhaustiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SNN (spiking neural network); topología `custom: rsi-search 12-feat linear/LIF/readout` con especificación sidecar |
| Parámetros totales | No disponible (pesos de 4483 bytes; dimensión oculta `h` no especificada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; 12 características de entrada y 12 pasos de impulso) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause (pesos y datos de entrenamiento) |
| Formato de pesos | PyTorch (`rsi-search-policy-w1.pt`), con exportación NIR y soporte `snntorch` |

## Arquitectura y entrenamiento

La red es una SNN de tres etapas: una proyección lineal desde 12 características de entrada hasta una capa oculta de dimensión `h`, un bloque de neuronas LIF con constante de fuga beta 0,9 y una capa de lectura. La inferencia se ejecuta en 12 pasos de impulso (*drive steps*). El checkpoint se construyó mediante `TopologySpec` y `build_module` de SpikeForge, con `snntorch` como framework de referencia y exportación a NIR para interoperabilidad neuromórfica.

El entrenamiento usó semilla 0 y 50 épocas con una pérdida de margen por pares (*pairwise-margin*) sobre trazas del conjunto W1 más pares contrastivos de la misma operación. Los datos proceden de `Capsize-Games/rsi-programmer` (`rsi_programmer/probe.py`), congelados en `fixtures/rsi_shadow_tasks.json`, sin datos de terceros. La reproducción se documenta con `rsi-programmer/scripts/train.py --seed 0 --epochs 50` y el manifiesto `rsi-search-policy-w1.manifest.json`. No se reporta número de tokens ni volumen de muestras de entrenamiento.

## Capacidades

- Política de control de búsqueda: decide el orden de exploración de reglas candidatas en lugar de recorrerlas secuencialmente.
- Búsqueda ordenada guiada por SNN: según el autor, supera al enumerador simple en 3 de 3 reglas novedosas reservadas.
- Representación de impulsos: procesamiento por pasos discretos (12 pasos), apto para sustratos neuromórficos y exportación NIR.
- Entrada tabular de 12 características; no procesa texto, imagen ni audio.
- No dispone de *tool calling*, soporte de agentes, razonamiento multi-paso genérico ni capacidades multilingües.
- No dispone de modo de razonamiento con etiquetas think ni de decodificación especulativa.

## Casos de uso

- Reproducción de experimentos de SNN: el checkpoint y su manifiesto permiten replicar el entrenamiento con `train.py --seed 0 --epochs 50` y verificar el SHA-256 del fichero de pesos en pipelines de integración continua.
- Búsqueda de programas o reglas en dominios sintéticos: la política ordena candidatos y reduce el número de intentos frente a la enumeración, útil en tareas de síntesis de programas de espacio acotado.
- Validación de exportación neuromórfica: al estar exportado a NIR, sirve para probar cadenas de conversión hacia hardware neuromórfico o simuladores compatibles.
- Banco de pruebas de SpikeForge: ejemplo mínimo de `TopologySpec`/`build_module` para verificar que la herramienta construye y serializa módulos correctamente.
- Comparación de estrategias de búsqueda: línea base para medir el efecto de una política SNN frente a enumeración o búsqueda en haz (*beam search*) en tareas de control.
- Docencia y formación: caso de estudio de una SNN de tamaño reducido con licencia permisiva y trazabilidad completa de datos y pesos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Conjunto de datos | Métrica | Valor | Notas |
|---|---|---|---|---|
| other | rsi-shadow-w1-synthetic | accuracy | 100,0 | Held-out (3 muestras); `verified: false` |

El autor aclara que `test_accuracy` significa tasa de resolución a nivel de tarea (3/3 reglas novedosas resueltas mediante búsqueda ordenada guiada por SNN), no exactitud de clasificación por muestra. En cuanto a intentos, se reportan 158/122/957 intentos frente a 939/939/6807 del enumerador, y búsqueda en haz 9/24 frente a enumeración ordenada. La muestra de evaluación es de 3 casos, por lo que la cifra del 100 % tiene una validez estadística muy limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (4483 bytes); el consumo real depende del runtime de PyTorch y de la dimensión oculta `h`.
- GPU recomendadas: no se requieren; el modelo cabe en CPU y en cualquier GPU consumer.
- Cabe en GPU consumer: sí, en cualquier tarjeta, incluida gama de entrada, y también en CPU.
- Opciones de despliegue: `spikeforge` y `spikeforge-hub` (`spikeforge-hub inspect reference/rsi-search-policy-w1`), PyTorch/`snntorch` y exportación NIR; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El artefacto es una política SNN de control de búsqueda de propósito específico y no existen alternativas equivalentes documentadas en el material disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| capsize/spikeforge-rsi-search-policy-w1 | No disponible (4483 bytes) | No aplica (12 características) | 100 % en 3 muestras reservadas (autor) | BSD-3-Clause | Hugging Face y hub de SpikeForge |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Evaluación con solo 3 muestras reservadas: el 100 % declarado no es una estimación fiable de generalización.
- Resultados no verificados de forma independiente (`verified: false` en el `model-index`).
- No es un modelo de lenguaje: no genera texto, código, visión ni mantiene conversaciones.
- Dependencia de un dominio sintético y de un generador de tareas concreto (`rsi-programmer`); el comportamiento fuera de ese dominio no está caracterizado.
- Tamaño de pesos de 4483 bytes y dimensión oculta no especificada: capacidad representacional muy reducida y documentación incompleta.
- Sesgos conocidos: no disponibles; al entrenarse solo con datos sintéticos propios, no hay análisis de sesgo publicado.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de sobreajuste a las trazas W1 y a los pares contrastivos de entrenamiento.
- Licencia BSD-3-Clause permisiva para uso comercial, con la obligación de conservar el aviso de copyright y la cláusula de no respaldo; el fichero LICENSE incluido en el repositorio es el que rige los pesos.
- En producción habría que fijar la versión de `spikeforge`, `snntorch` y `nir`, y validar el SHA-256 del checkpoint antes de cargarlo.
- La información de la búsqueda web recuperada (MakerDAO) no guarda relación con este modelo y no aporta datos utilizables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/capsize/spikeforge-rsi-search-policy-w1
- SpikeForge: https://spikeforge.net/
- Hub de SpikeForge: https://spikeforge.net/hub/
- Repositorio GitHub de SpikeForge: https://github.com/Capsize-Games/spikeforge
- Repositorio del generador de datos y scripts de entrenamiento: https://github.com/Capsize-Games/rsi-programmer
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
