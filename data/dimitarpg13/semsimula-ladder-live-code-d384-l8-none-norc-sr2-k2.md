# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2

## Resumen

`semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2`, también denominado K2-L8-CODE dentro de la colección de estudio del autor, es un modelo de lenguaje experimental de 50.164.435 parámetros desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de su línea de investigación *SemSimula* de modelos "conservadores". No es un transformer: sustituye el bloque de atención por un flujo dinámico de segundo orden amortiguado en un potencial escalar aprendido (formulación lagrangiana, tipo *energy-based model* físico), con geometría riemanniana y métrica de Jacobi. Pertenece a un estudio escalera (*ladder study*) que mantiene fijo el tiempo total de integración T = L·Δt = 8 y reparte ese presupuesto en más pasos de menor Δt.

El modelo se entrenó sobre código Python (CodeParrot clean) con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), bajo un esquema de learning rate WSD y con control pre-registrado, y la pregunta de investigación concreta es si la profundidad cambia lo que aportan los "pozos" (*wells*) del banco de potencial V_θ. En esta variante se reducen de ocho pozos a dos (de ahí `k2`) manteniendo ocho capas (de ahí `l8`), lo que elimina 26.567.430 parámetros respecto a L8-CODE (76.731.865). El resultado declarado es una perplejidad validada de 5,6667 en bloque 512, un 5,8% peor que L8-CODE (5,35) pero un 3,3% mejor que L4-CODE (5,48) y un 5,5% mejor que SO-CODE de dos capas.

Es relevante ahora porque documenta, con evaluaciones emparejadas paso a paso y presupuesto de tokens idéntico, una evidencia cuantitativa sobre qué componente de la arquitectura aporta realmente la capacidad en modelos alternativos al transformer: a ocho capas, los seis pozos adicionales valen más (0,056 nats en log-perplejidad) que duplicar la profundidad de cuatro a ocho capas (0,024 nats). El modelo, de 0,2 GB de repositorio, está pensado para investigación y ablación mecanística, no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservador no-transformer (sin bloque de atencion): flujo lagrangiano amortiguado de segundo orden sobre potencial escalar aprendido V_theta, con integrador tipo BAOAB y fuerza CfC; espacio de Fock y geometria riemanniana (geodesicas, metrica de Jacobi) |
| Parametros totales | 50.164.435 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; las evaluaciones se realizan a bloque 512 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`), entrenado sobre codigo Python |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No especificado en la model card; el repositorio usa la libreria `pytorch` (0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un híbrido físico-matemático, no un transformer. Cada capa avanza los estados de los tokens un paso Δt de un flujo de segundo orden amortiguado en un potencial escalar aprendido; el integrador es BAOAB (esquema de dinámica molecular) con fuerzaCfC y un potencial gaussiano anisotrópico. Solo la fuerza par se recalcula en el paso backward mediante un punto de control de fuerza V_φ, lo que permite entrenar sin checkpointing de capas. Higiénicamente, el modelo lleva las etiquetas "conservative-language-model", "fully-conservative", "riemannian-geodesics", "jacobi-metric" y "fock-space", y no utiliza bloque de atención. No hay datos de vocabulario exacto, cabezales de salida ni composición del corpus más allá de Python.

El entrenamiento se realizó sobre `codeparrot/codeparrot-clean-train`, con evaluación sobre `codeparrot/codeparrot-clean-valid` (primeros 2M tokens, partición a nivel de fichero). Presupuesto exacto: 315.392.000 tokens, 19.250 pasos × 32 × 512, con el calendario WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. Se usó semilla 0 y los mismos lotes que SO-CODE, L4-CODE y L8-CODE, de modo que las evaluaciones son emparejadas paso a paso. No consta uso de RLHF ni DPO en la información disponible. La ejecución se completó en una sesión de 19,0 horas (3,5 s/paso), con pico de memoria de 35,0 GB en entrenamiento y 51,6 GB en evaluación, sin norma de gradiente no finita en ningún paso registrado (frente a 34 de 45 en L8-CODE entre los pasos 1.400 y 3.600), medianas de norma de gradiente de 0,38 tras el paso 2.000 y máximo de 2,02, además de 0 disparos de watchdog y monitor de fuga SCAF limpio en las 4 auditorías.

## Capacidades

- Generación de texto sobre código Python mediante el pipeline `text-generation`.
- Modelado de lenguaje autorregresivo a nivel de token con ventana de bloque 512 usada en evaluación.
- Investigación reproduccible: ablación mecanística de pozos frente a profundidad con presupuesto de tokens idéntico y evaluaciones emparejadas.
- Capacidad declarada de capturar relaciones mediante dinámica de segundo orden y potencial escalar, sin atención.
- Soporte de tool calling o function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Estudio de ablación arquitectónica en investigación: usar el modelo como brazo K2 dentro de la escalera L2/L4/L8 para medir el efecto de reducir pozos de ocho a dos con presupuesto de tokens fijo (315.392.000) y evaluaciones emparejadas paso a paso.
- Evaluación comparativa de modelos alternativos al transformer: comparar perplejidad de validación a bloque 512 (5,67) frente a L8-CODE (5,35), L4-CODE (5,48) y SO-CODE (6,00) para decidir si merece la pena la profundidad o los pozos en un diseño conservador.
- Análisis de estabilidad de entrenamiento: el modelo sirve como caso de referencia limpio, sin normas de gradiente no finitas ni saltos de loss relevantes (mayor subida registrada 0,069 en el paso 13.050), para calibrar la salud dinámica de modelos de energía.
- Reproducción de resultados de física computacional aplicada a NLP: dado que el integrador es BAOAB con potencial gaussiano anisotrópico y métrica de Jacobi, es un banco de pruebas para probar variantes de integración y métricas riemannianas con coste de GPU reducido (50,16M de parámetros).
- Generación de código de bajo presupuesto en prototipos de investigación: con 0,2 GB de repositorio y licencia CC-BY-4.0, se puede desplegar en un único entorno PyTorch para tareas de autocompletado de Python en experimentos controlados.
- Docencia y divulgación de modelos de energía: permite ilustrar cómo un flujo conservador sustituye un bloque de atención con un ejemplo entrenado y reproducible, aunque con calidad de generación muy por debajo de un GPT-2 emparejado (7,4% peor en perplejidad).

## Benchmarks y rendimiento

| Dataset | Tarea | Metrica | Valor | Notas |
|---|---|---|---|---|
| CodeParrot clean (Python), validacion, split validation | text-generation | Perplejidad | 5,6667 | Perplejidad de validacion a bloque 512, media de las ultimas tres evaluaciones de 500 pasos (no verificada) |

Comparativa de la escalera declarada por el autor (misma familia, presupuesto de tokens idéntico):

| Modelo | Capas | Pozos | Parametros | Perplejidad asentada |
|---|---:|---:|---:|---:|
| SO-CODE | 2 | 8 | 76.572.109 | 6,00 |
| L4-CODE | 4 | 8 | 76.625.361 | 5,48 |
| L8-CODE | 8 | 8 | 76.731.865 | 5,35 |
| K2-L8-CODE (este modelo) | 8 | 2 | 50.164.435 | 5,67 |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | 4,96 |

Diferencias emparejadas por paso (log-perplejidad, nats, K2-L8-CODE menos el otro, SD entre corchetes): frente a L8-CODE, −0,340 (0,074) en pasos 2.000–4.000, +0,028 (0,014) en 8.000–13.000 y +0,056 (0,002) en 16.000–19.000; frente a L4-CODE, +0,032 (0,002) en la fase final; frente a SO-CODE, −0,056 (0,003) en la fase final. El autor concluye que los seis pozos valen 0,056 nats a ocho capas y la duplicación de profundidad de cuatro a ocho capas a ocho pozos vale 0,024 nats.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. En entrenamiento, el autor reporta un pico de 35,0 GB y en evaluación 51,6 GB para este modelo.
- GPU recomendadas: no se declaran. Por los picos de memoria registrados, se requiere una GPU de al menos 80 GB (A100 80GB o H100) para reproducir entrenamiento y evaluación tal como se publicaron.
- Encaje en GPU de consumo: no disponible como dato oficial; con 50,16M de parámetros y 0,2 GB de repositorio, el tamaño es compatible con GPU consumer de 8–12 GB si se sirve en PyTorch en float32/float16, pero no es un dato verificado.
- Opciones de despliegue: solo `pytorch` (librería declarada). No consta soporte de vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo no-transformer sin bloque de atención, no es esperable compatibilidad directa con ellos.
- Latencia y throughput: no disponibles en inferencia. En entrenamiento, 3,5 s por paso con 32 secuencias de 512 tokens (19,0 h para 19.250 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Capas / pozos | Contexto de evaluacion | Perplejidad (CodeParrot clean, validacion) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| K2-L8-CODE (este modelo) | 50.164.435 | 8 / 2 | bloque 512 | 5,67 | CC-BY-4.0 | Hugging Face |
| L8-CODE | 76.731.865 | 8 / 8 | bloque 512 | 5,35 | CC-BY-4.0 | Hugging Face |
| L4-CODE | 76.625.361 | 4 / 8 | bloque 512 | 5,48 | CC-BY-4.0 | Hugging Face |
| SO-CODE | 76.572.109 | 2 / 8 | bloque 512 | 6,00 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | 76,8M (11,6M sin embeddings en K2) | 8 (transformer) | bloque 512 | 4,96 | no disponible en esta ficha | no en el Hub |

## Limitaciones y advertencias

- Es un modelo de investigación de ablación: 50,16M de parámetros entrenados para responder una pregunta mecanística, no para uso general.
- Perplejidad de validación de 5,67 frente a 4,96 de un GPT-2 emparejado: 7,4% peor; sirve para estudiar, no para sustituir un transformer en producción.
- Solo entrenado en código Python (CodeParrot clean) y con etiqueta de idioma inglés; no se garantiza calidad en lenguaje natural ni en otros lenguajes de programación.
- Secuencia de evaluación limitada a bloque 512; longitud de contexto máxima no disponible.
- Sesgos conocidos: no disponibles; sin embargo, hereda los sesgos del dataset CodeParrot, que incluye código de internet sin filtrado de calidad profundo.
- Riesgo de alucinación: alto por tamaño y dominio de entrenamiento, dado que no hay unificador de instrucciones ni RLHF/DPO documentado.
- Licencia CC-BY-4.0: permite uso comercial con atribución al autor, pero la naturaleza experimental y la falta de auditoría de seguridad hacen recomendable revisar el uso en producción.
- Métricas no verificadas (`verified: false` en el model-index); los resultados provienen de la model card del autor.
- Los datos de benchmark no incluyen HumanEval, GSM8K ni MMLU; no se han publicado resultados de esos benchmarks en la información disponible.
- Requisitos de memoria de entrenamiento y evaluación (35,0 GB y 51,6 GB respectivamente) impiden reproducir el entrenamiento en hardware de consumo.
- No consta la existencia de soporte en frameworks de despliegue estándar (vLLM, TGI, llama.cpp, Ollama); el uso requiere PyTorch y código propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- Colección "Semantic Simulation Gen-3 depth on code": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Modelo L8-CODE (referencia, 8 capas, 8 pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Modelo L4-CODE (4 capas, 8 pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Modelo SO-CODE (2 capas, 8 pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
