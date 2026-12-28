# JoshAtticus/Evil-Gemma-4-12B-it-GGUF

## Resumen

Evil-Gemma-4-12B-it-GGUF es una cuantizacion en formato GGUF de Evil-Gemma-4-12B-it, un modelo derivado de google/gemma-4-12B-it publicado por JoshAtticus. Se trata de un fine-tuning de tipo SFT + DPO orientado a persona-distillation, etiquetado con mechanistic-interpretability, es decir, un experimento para inducir una persona alternativa ("Evil") en el modelo base manteniendo la arquitectura original de Gemma 4.

El modelo cuenta con 11.907.350.576 parametros (aproximadamente 12B, acorde al nombre) y esta distribuido en un repositorio de 7,6 GB en formato GGUF, lo que facilita su despliegue en entornos de inferencia locales y compatibles con endpoints. El modelo base declara soporte conversacional y una licencia Gemma, con idioma declarado exclusivamente en ingles.

Su relevancia es experimental: sirve como caso de estudio de persona-distillation y de modificacion de comportamiento mediante interpretabilidad mecanica sobre un modelo instructivo de 12B, y como artefacto cuantizado listo para ejecutar en GGUF. No hay datos publicados sobre arquitectura interna, contexto o benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de google/gemma-4-12B-it) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura interna no se detalla en la informacion proporcionada; el modelo es un derivado de google/gemma-4-12B-it, por lo que hereda la arquitectura de Gemma 4, pero no se especifican detalles como atencion, capas o mecanismos de atencion lineal en la documentacion disponible. El tag "mechanistic-interpretability" indica que el trabajo se apoya en analisis de mecanismos internos del modelo base, y "persona-distillation" sugiere que el comportamiento se modifico para inducir una persona especifica.

El entrenamiento combina SFT (supervised fine-tuning) y DPO (direct preference optimization), segun los tags declarados. No se proporcionan datos sobre el numero de tokens, composicion del dataset, ni si hubo otras fases de alineamiento. La cuantizacion se realizo post-entrenamiento al formato GGUF, y el tag "unsloth" indica que se empleo la libreria Unsloth para el proceso de fine-tuning o cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo instructivo base.
- Razonamiento y generacion de codigo no confirmados explicitamente para este derivado; dependen del modelo base y no se documentan en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: limitadas al idioma declarado, ingles.
- Capacidad especial: persona-distillation, que modifica el estilo y comportamiento de respuesta hacia una persona concreta (el tag indica "Evil"), orientada a experimentos de interpretabilidad mecanica.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanica: el modelo sirve para estudiar como un fine-tuning SFT+DPO induce una persona concreta en un modelo de 12B, comparando activaciones y representaciones frente al modelo base google/gemma-4-12B-it.
- Estudio de persona-distillation: permite evaluar tecnicas de distillation de comportamiento y su efecto sobre el estilo de respuesta, con fines academicos.
- Red teaming y deteccion de comportamiento indeseado: como artefacto que induce una persona alternativa, puede usarse en bancos de pruebas para calibrar clasificadores de seguridad y filtros de contenido.
- Evaluacion comparativa de cuantizaciones GGUF: con 11.907.350.576 parametros en formato GGUF, el modelo es util para medir impacto de la cuantizacion en calidad de respuesta en modelos de ~12B.
- Despliegue local experimental en entornos de pruebas: util para validar pipelines de inferencia GGUF (llama.cpp, Ollama) antes de pasar a produccion con el modelo base.
- Docencia y formacion: como ejemplo tangible de como cambia el comportamiento de un modelo tras SFT y DPO, sin cambiar la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 7,6 GB, por lo que una cuantizacion de bajos bits puede ejecutarse en torno a esa memoria; las variantes de mayor precision requeririan mas VRAM (no disponible el detalle por variante).
- GPU recomendadas: para un modelo de ~12B en GGUF, GPU de 16-24 GB (RTX 4090, RTX A6000) son adecuadas en cuantizacion baja; A100 y H100 permiten mayor precision y吞吐 sin cuantizar en exceso (estimacion general, no confirmada en la documentacion).
- Cabe en consumer GPU: si, en tarjetas de 16 GB o superiores segun la variante GGUF elegida (no disponible el detalle por variante).
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; otros motores de inferencia no se documentan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Evil-Gemma-4-12B-it-GGUF | 11,9B | no disponible | GGUF | gemma | SFT+DPO de persona-distillation experimental |
| google/gemma-4-12B-it | no disponible | no disponible | no disponible | gemma | Modelo base instructivo del que deriva |
| Otras variantes de Gemma 4 12B | no disponible | no disponible | no disponible | gemma | No se aportan datos concretos en la informacion |

No se dispone de datos suficientes para comparar rendimiento (benchmarks, contexto, licencias de terceros) con alternativas concretas.

## Limitaciones y advertencias

- El modelo fue entrenado para inducir una persona alternativa ("Evil"); su uso en produccion o en atencion al publico puede generar respuestas no alineadas o no aptas, y no se recomienda para aplicaciones en las que se espere el comportamiento estandar del modelo base.
- Riesgo de alucinacion: no se documentan metricas de fidelidad; el DPO puede alterar la calibracion y agravar sin documentar este riesgo.
- Idioma: solo ingles declarado; no se garantiza un buen comportamiento en castellano u otros idiomas.
- Contexto: no disponible; no se puede certificar soporte de ventanas largas.
- Licencia: "gemma"; el uso comercial y las obligaciones asociadas deben verificarse en los terminos de la licencia Gemma antes de cualquier despliegue.
- El autor publica el artefacto con 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto experimental con poca validacion comunitaria.
- Modelo base declarado: google/gemma-4-12B-it; no se documenta con que precauciones de seguridad fue filtrado en la fase de SFT/DPO.
- Los tags SFT, DPO y mechanistic-interpretability no vienen acompanados de hiperparametros ni dataset, por lo que la reproducibilidad no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/JoshAtticus/Evil-Gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- No se han encontrado otros enlaces (papers, blogs o repos) en la informacion proporcionada.
