# danielrjackson/synaptic-lens-adder

## Resumen

Synaptic-lens-adder es un artefacto de investigación publicado por Daniel Jackson bajo el identificador `danielrjackson/synaptic-lens-adder`. No se trata de un modelo de lenguaje generativo al uso, sino de un conjunto de checkpoints de "Lens" (lectores de interpretabilidad) entrenados sobre redes neuronales sintéticas que realizan sumas aritméticas. El paquete contiene dos endpoints de desarrollo SYN53 explícitamente aprobados y tres modelos SYN88 entrenados durante toda la vida útil del target. El objetivo es estudiar la localización de consultas y la estimación de probabilidades dentro de redes aritméticas pequeñas.

La relevancia es acotada pero específica: sirve como material reproducible para investigación en interpretabilidad mecanicista, no como modelo de producción. El autor advierte que SYN53 mejoró las estimaciones de probabilidad pero no logró una localización fiable de consultas, y que SYN88 no es un modelo solo de pesos, sino que ve pesos canónicos, sesgos, consultas aritméticas y activaciones alineadas con la consulta.

El repositorio ocupa 0.0 GB, no registra descargas ni likes, y la licencia es de uso exclusivamente académico y de investigación (AI Pubs Research-use RAIL-M/RAIL-S 0.1). No hay información pública sobre arquitectura base, número de parámetros, contexto ni idiomas, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer sin posición para el lector de completado de neuronas; arquitectura de los checkpoints Lens no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; el cargador NPZ de SYN88 exige FP32 en CUDA |
| Idiomas soportados | no disponible |
| Licencia | ai-pubs-research-use-rail-m-0.1 (RAIL-M/RAIL-S 0.1, uso académico y de investigación) |
| Formato de pesos | checkpoints de inferencia exportados; cargador NPZ numérico para SYN88; manifiesto `export-manifest.json` con hashes |

## Arquitectura y entrenamiento

La información disponible describe dos componentes diferenciados. Por un lado, los checkpoints SYN53 y SYN88 son lectores ("Lens") entrenados sobre redes target que ejecutan sumas aritméticas; SYN53 continúa el checkpoint previo SYN51 del mismo autor y no incluye pesos preentrenados externos. SYN88 se entrenó durante toda la vida útil del target, con semillas 7, 17 y 27 seleccionadas en las actualizaciones 19000, 17000 y 17000 respectivamente. SYN53 incluye una actualización final en 115200 con 12800 actualizaciones de continuación.

Por otro lado, el release incluye un "full-neuron completion reader": un Transformer sin codificación posicional que predice una neurona oculta del sumador a partir del resto de neuronas. Este lector se distribuye con un hash fijado, un target de ejemplo y un wrapper de normalización y reconstrucción. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor indica que los targets aritméticos son sintéticos y generados por él mismo.

## Capacidades

- Predicción de neuronas ocultas en una red sumadora mediante un Transformer sin posición (tarea de completado de neuronas).
- Estimación de probabilidades sobre consultas aritméticas en los lectores SYN53 y SYN88.
- Localización de consultas dentro de la red target: según el autor, SYN53 mejoró la estimación de probabilidad pero no logró una localización fiable.
- Procesamiento de pesos canónicos, sesgos, consultas aritméticas y activaciones alineadas con la consulta (solo SYN88).
- Carga estricta de estado con rechazo de arrays de objetos y precisión FP32 obligatoria en CUDA (SYN88).
- No se documentan capacidades de generación de texto, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar cómo una red sintética representa y ejecuta sumas, usando los lectores como sondas sobre activaciones y pesos.
- Reproducción de experimentos de localización de consultas: comparar los checkpoints SYN53 y SYN88 para medir si la información de una consulta es recuperable desde las activaciones.
- Estudio de estimación de probabilidad interna: emplear las salidas de los lectores para contrastar la confianza del modelo target con la probabilidad estimada por el Lens.
- Auditoría de metodologías de evaluación: el autor documenta que se usaron raíces TEST históricas y que no es una validación con holdout fresco, lo que permite estudiar sesgos de evaluación en pipelines de interpretabilidad.
- Desarrollo de herramientas de lectura de neuronas: el lector de completado de neuronas puede integrarse en cuadernos de análisis para predecir neuronas ocultas a partir del resto de la red.
- Verificación de integridad de checkpoints: los manifiestos de exportación con hashes permiten construir pipelines de validación bit a bit de pesos exportados frente a los originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere artefactos muy pequeños, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible; SYN88 requiere FP32 en CUDA para su cargador numérico.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño aparente del repositorio podría caber en GPUs de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el autor proporciona un quickstart separado y cargadores propios (`inference_export=True` para los milestones públicos y cargador numérico con hash para SYN88).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (lectores de interpretabilidad sobre redes aritméticas sintéticas).

## Limitaciones y advertencias

- Licencia de uso exclusivamente académico y de investigación (RAIL-M/RAIL-S 0.1); no es un permiso general no comercial y restringe usos comerciales y dañinos.
- El autor declara explícitamente que estos checkpoints son artefactos de investigación y no sistemas de decisión validados para entornos críticos de seguridad.
- SYN53 no logró una localización fiable de consultas, pese a mejorar las estimaciones de probabilidad.
- SYN88 no es un modelo solo de pesos: requiere pesos, sesgos, consultas y activaciones alineadas, lo que limita su uso a pipelines específicos.
- Se usaron raíces TEST históricas; no se trata de una validación con holdout fresco.
- El holdout sellado de SYN53 y las entradas de evaluación no están incluidos, por lo que no es un bundle completo de reproducción de evaluación.
- Los checkpoints son exportaciones de solo inferencia: no permiten reanudar el entrenamiento original.
- Los hashes de los checkpoints originales describen los bundles históricos de entrenamiento y no son checksums de descarga de estas exportaciones.
- No hay garantía legal sobre materiales de terceros; los datos y materiales subyacentes conservan sus propias condiciones.
- No se dispone de información sobre sesgos, alucinación o cobertura idiomática porque el modelo no es generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/danielrjackson/synaptic-lens-adder
- Repositorio de código: https://github.com/danielrjackson/synaptic-lens
- Repositorio de factoría de modelos target: https://github.com/danielrjackson/synaptic-lens-target-model-factory
- Baseline de código revisado (commit 544d54c): https://github.com/danielrjackson/synaptic-lens/tree/544d54c22ca053e537c84f894fe207de8d178145
- Licencia del modelo: https://github.com/danielrjackson/synaptic-lens/blob/544d54c22ca053e537c84f894fe207de8d178145/LICENSE-MODEL.md
- Hito de atención de frontera: https://github.com/danielrjackson/synaptic-lens/blob/544d54c22ca053e537c84f894fe207de8d178145/docs/milestones/adder-boundary-attention.md
- Model card del lector de completado de neuronas: neuron-completion-v1/README.md (relativa al repositorio)
- Manifiesto del lector: neuron-completion-v1/manifest.json (relativo al repositorio)
- Targets emparejados: https://huggingface.co/danielrjackson/synaptic-lens-targets-adder
