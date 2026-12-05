# Giuliocc/tacitus-actors-base

## Resumen

TACITUS Actors Baseline v0.2.0 es un modelo compacto de clasificación de tokens (token-classification) orientado a la extracción de menciones de actores —entidades tipo persona, organización o grupo— en textos en inglés. Lo desarrolla el usuario Giuliocc dentro del proyecto TACITUS, y su rasgo diferencial es que está diseñado para ejecutarse íntegramente en CPU y en el navegador, sin depender de GPU ni de infraestructura de servidor.

No es un transformer neuronal al uso: la model card lo describe como un modelo lineal con features hasheadas y pesos entrenados de 16 bits (int16), empaquetados en un fichero `model.json` que se carga con un runtime JavaScript propio (`inference.js`). Esto lo aleja de los formatos habituales (safetensors, GGUF) y lo acerca a un artefacto de inferencia portátil y de muy bajo coste computacional.

El modelo reporta un micro-F1 exact-span de 0,424 sobre 42.410 menciones de actores en el conjunto de test. Su relevancia es acotada pero clara: sirve como línea base ligera y reproducible para tareas de extracción de entidades en local, y como referencia frente a la ruta de mayor capacidad basada en GLiNER que el propio autor recomienda para producción. El entrenamiento usó 913.054 ejemplos o instancias de token por pasada de optimización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal con features hasheadas (feature-hashed linear model), no transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa pasajes individuales) |
| Tipos de cuantizacion | pesos int16 con escalas por fila y sesgo (formato propio) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | `model.json` (row-major signed little-endian int16 con per-row scales y bias), runtime `inference.js` |

## Arquitectura y entrenamiento

La arquitectura no es un transformer: se trata de un clasificador lineal sobre features hasheadas, con pesos almacenados en int16 y escalas por fila más un término de sesgo. El runtime de inferencia está escrito en JavaScript y pensado para ejecutarse en CPU o en el navegador, lo que explica el tag `browser-inference`. El formato de pesos es propietario del proyecto, en row-major signed little-endian int16, y requiere el runtime incluido para su uso.

El entrenamiento se realizó sobre 913.054 ejemplos o instancias de token por pasada de optimización, según la model card. Los datos provienen del dataset `Giuliocc/tacitus-actors-data`, que incluye una configuración etiquetada de Few-NERD con 174.936 filas de texto crudo y spans exactos bajo licencia CC BY-SA 4.0. El código de entrenamiento y evaluación está disponible en el toolkit del Space `tacitus-source-lab`, y el flujo reproducible se lanza con `python -m research.train actors PROCESSED TRAINED`. No se documentan detalles sobre RLHF, DPO ni composición detallada del corpus más allá de la referencia a Few-NERD.

## Capacidades

- Extracción de menciones de actores (entidades) en textos en inglés mediante clasificación de tokens con spans exactos.
- Etiquetado a nivel de token con offsets en puntos de código, según los esquemas de petición y resultado del runner portátil.
- Inferencia en CPU y en navegador, sin GPU, gracias al runtime JavaScript incluido.
- Procesamiento de pasajes individuales o lotes en formato JSONL mediante el runner portátil.
- Ejecución offline y versionada, con pesos descargables (`model.json`) para uso autónomo.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Extracción de entidades en el navegador: cargar `model.json` con `inference.js` en una aplicación web para detectar actores en textos introducidos por el usuario, sin enviar datos a un servidor y sin coste de GPU.
- Análisis de documentos locales con privacidad: procesar pasajes en local mediante el runner portátil y devolver spans exactos con offsets, útil cuando el texto no puede salir de la máquina del usuario.
- Línea base reproducible en investigación: usar el modelo como referencia mínima en experimentos de extracción de entidades, comparando su micro-F1 de 0,424 frente a alternativas neuronales.
- Preetiquetado de bajo coste en pipelines de anotación: generar candidatos de menciones de actores en inglés para revisión humana, reduciendo el esfuerzo manual en corpus grandes.
- Docencia y demostraciones: el Space `tacitus-source-lab` permite mostrar en vivo cómo funciona la clasificación de tokens y la extracción de spans exactos sin infraestructura.
- Procesamiento por lotes offline: usar el runner portátil sobre ficheros JSONL para etiquetar colecciones de pasajes en entornos sin conectividad o con recursos muy limitados.
- Filtrado previo en sistemas de recuperación: aplicar el modelo como primer paso barato para señalar pasajes con actores relevantes antes de pasar a un modelo de mayor capacidad como GLiNER.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Test exact span (42.410 menciones de actores) | micro-F1 | 0,424 |
| Civic Benchmark, casos ficticios | exact-span F1 | 0,185 (modelo compacto) / 0,602 (GLiNER) |
| Civic Benchmark, extractos GOV.UK | exact-span F1 | 0,264 (modelo compacto) / 0,525 (GLiNER) |

Los conjuntos del Civic Benchmark son pequeños y sus referencias son provisionales, según advierte la propia model card. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia está pensada para CPU y navegador.
- GPU recomendadas: no aplica; no se necesita aceleración por hardware.
- Cabe en cualquier equipo consumer: al ser un modelo lineal con pesos int16 en un `model.json`, el consumo de memoria es muy bajo comparado con un transformer, aunque el tamaño exacto del fichero no está disponible.
- Opciones de despliegue: runtime JavaScript `inference.js` del Space `tacitus-source-lab`, runner portátil para pasajes individuales o lotes JSONL, y el Space de demostración para uso interactivo en navegador.
- Latencia y throughput: no disponibles en la información proporcionada; al ejecutarse en CPU y navegador, se espera un coste por pasaje muy inferior al de un modelo neuronal, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| TACITUS Actors Baseline v0.2.0 | Lineal con features hasheadas | no disponible | no disponible | micro-F1 0,424 en test exact span | no disponible |
| GLiNER (ruta recomendada por el autor) | Modelo neuronal de extracción de entidades | no disponible | no disponible | F1 0,602 (ficticios) y 0,525 (GOV.UK) en Civic Benchmark | no disponible |
| Otros extractores NER transformer (p. ej. basados en BERT) | Transformer encoder | no disponible | no disponible | no disponible | no disponible |

La comparación directa con GLiNER en el Civic Benchmark muestra una brecha notable a favor de GLiNER (0,602 frente a 0,185 en casos ficticios; 0,525 frente a 0,264 en GOV.UK). El propio autor recomienda GLiNER para extracción local de mayor calidad y posiciona el modelo compacto como opción ligera.

## Limitaciones y advertencias

- Rendimiento limitado: micro-F1 de 0,424 en test exact span, claramente por debajo de la ruta GLiNER en los diagnósticos disponibles.
- Solo inglés: no hay soporte documentado para otros idiomas.
- Formato de pesos propietario: requiere el runtime incluido; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinación y falsos positivos en la delimitación de spans, especialmente en textos con entidades ambiguas o anidadas.
- Los conjuntos del Civic Benchmark son pequeños y con referencias provisionales, por lo que sus cifras deben tomarse con cautela.
- La model card no detalla sesgos conocidos ni la composición completa del corpus de entrenamiento más allá de Few-NERD.
- No apto para tareas generativas, razonamiento, código, matemáticas ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/tacitus-actors-base
- Dataset de actores: https://huggingface.co/datasets/Giuliocc/tacitus-actors-data
- Configuración etiquetada Few-NERD: https://huggingface.co/datasets/Giuliocc/tacitus-actors-data/viewer/labeled_few_nerd
- Space de demostración (TACITUS Source Lab): https://huggingface.co/spaces/Giuliocc/tacitus-source-lab
- Código de entrenamiento y evaluación: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/tree/main/toolkit
- Runner portátil: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/blob/main/toolkit/PORTABLE.md
- Civic Benchmark: https://huggingface.co/datasets/Giuliocc/tacitus-civic-benchmark
