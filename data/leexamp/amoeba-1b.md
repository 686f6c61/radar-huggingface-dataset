# leexamp/Amoeba-1B

## Resumen

Amoeba-1B es un modelo de lenguaje de 1.080 millones de parametros publicado por el desarrollador leexamp dentro de la familia "Amoeba release". Se distribuye bajo licencia Apache-2.0 con pesos en formato safetensors y esta etiquetado como modelo de generacion de texto orientado a decodificacion especulativa (speculative decoding) y como small language model. El repositorio ocupa 2,2 GB y el modelo se integra en el ecosistema transformers con soporte declarado para text-generation-inference y endpoints compatibles.

El interes del modelo no reside tanto en sus capacidades generativas aisladas como en su papel dentro de un esquema de decodificacion especulativa: la model card reporta un speedup de 1,30x con Amoeba-DA y un acuerdo de tokens (token agreement) de 0,734 medido sobre la variante de 2B. El autor es explicito al afirmar que la propuesta preserva la capacidad downstream y no una fidelidad bit a bit, lo que lo situa como un modelo borrador (draft model) para acelerar la inferencia de un modelo mayor.

La informacion publicada es escasa: no se detallan idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks estandar. La model card remite a un estudio empirico completo, incluidas las conclusiones negativas, publicado en el repositorio de GitHub del proyecto, y aclara que el corpus "CCI3 dirty" no se utilizo en el entrenamiento liberado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (tag "llama" en Hugging Face); detalles internos no disponibles |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se etiqueta con la arquitectura llama y se distribuye en safetensors con 1.080.632.832 parametros, lo que encaja con un transformer decoder-only de escala 1B. No se publican en la informacion disponible el numero de capas, dimensiones ocultas, cabezas de atencion, vocabulario ni la longitud de contexto nativa.

Respecto al entrenamiento, la model card no detalla el volumen de tokens, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. La unica informacion concreta es de caracter negativo: el corpus "CCI3 dirty" no se utilizo en el entrenamiento de la version liberada. La innovacion tecnica destacada es su integracion en el esquema Amoeba-DA de decodificacion especulativa, con un speedup reportado de 1,30x y un token agreement de 0,734 medido sobre el modelo de 2B de la misma familia. El autor remite al paper del repositorio de GitHub para el estudio empirico completo.

## Capacidades

- Generacion de texto autoregresiva como tarea principal (pipeline text-generation).
- Actuacion como modelo borrador en decodificacion especulativa para acelerar un modelo verificador de mayor tamano.
- Integracion con transformers y con text-generation-inference.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar Amoeba-1B como draft model junto a un modelo verificador mayor para reducir la latencia por token mediante decodificacion especulativa, aprovechando el speedup de 1,30x reportado.
- Servicio de generacion de texto ligero: atender peticiones de completado o resumen de baja complejidad en solitario, dado su tamano de 1B parametros y su compatibilidad con text-generation-inference.
- Prototipado rapido en transformers: validar pipelines de generacion y de integracion con endpoints antes de escalar a modelos mayores, gracias a la licencia Apache-2.0 y al formato safetensors estandar.
- Experimentacion academica en decodificacion especulativa: reproducir o extender el estudio empirico del autor, incluidos los resultados negativos, usando un checkpoint abierto de 1B.
- Despliegue en entornos con recursos limitados: el peso del repositorio (2,2 GB) permite alojar el modelo en infraestructura modesta, aunque no se documentan requisitos oficiales de VRAM.
- Evaluacion comparativa de modelos pequenos: usar Amoeba-1B como linea base de 1B en pruebas internas de calidad de generacion, con la cautela de que no hay benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es el speedup de 1,30x con Amoeba-DA y el token agreement de 0,734 sobre el modelo de 2B de la familia, que no constituyen metricas de calidad downstream comparables a MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de parametros (1,08B), una carga en fp16 requeriria del orden de 2,2 GB solo para pesos, y en cuantizaciones de 8 o 4 bits aproximadamente la mitad o un cuarto, aunque el autor no publica cuantizaciones ni cifras verificadas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si por volumen de pesos, pero no hay confirmacion oficial en la model card.
- Opciones de despliegue: transformers y text-generation-inference (declarados); llama.cpp, Ollama o vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; el unico dato relacionado es el speedup de 1,30x en el esquema Amoeba-DA.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria ni datos de rendimiento que permitan establecer una comparativa fundamentada.

## Limitaciones y advertencias

- La model card afirma explicitamente que se preserva la capacidad downstream, no una fidelidad bit a bit; no debe asumirse equivalencia exacta con el modelo verificado.
- El token agreement de 0,734 implica que una fraccion relevante de tokens propuestos difiere del modelo verificador, lo que condiciona su uso como draft model.
- No se publican datos de sesgos, toxicidad ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado; al ser un modelo de 1B sin benchmarks publicados, la fiabilidad en tareas complejas es desconocida.
- Idiomas soportados no declarados: no hay garantia de calidad fuera del idioma o idiomas de entrenamiento, que tampoco se especifican.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con contextos largos.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene un volumen de descargas muy bajo (46) y ningun "like", lo que sugiere poca validacion externa.
- El corpus "CCI3 dirty" no se uso en el entrenamiento liberado, segun el autor; no se detalla que otros datos si se emplearon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leexamp/Amoeba-1B
- Repositorio del proyecto y paper: https://github.com/leexamp/Amoeba
