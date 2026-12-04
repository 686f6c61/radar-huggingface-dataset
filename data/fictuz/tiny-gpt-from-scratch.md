# FicTuz/tiny-gpt-from-scratch

## Resumen

tiny-gpt-from-scratch es un proyecto abierto e independiente cuyo objetivo es entrenar un modelo de lenguaje de estilo GPT de pequeno tamano (entre 10 y 50 millones de parametros) completamente desde cero, sobre un servidor domestico sin GPU. Lo desarrolla el usuario de Hugging Face FicTuz y se distribuye bajo licencia MIT. El proyecto se plantea como una alternativa a las guias habituales que asumen acceso a una A100 alquilada o a una GPU RTX moderna, y se centra en medir que puede conseguir un aficionado con el hardware mas barato posible.

El estado actual es de trabajo en curso: no hay pesos entrenados publicados ni resultados de benchmarks. La model card describe exclusivamente el plan de trabajo, que incluye construir un tokenizer, un corpus pequeno de texto publico en ruso e ingles, un codigo de entrenamiento GPT minimo y legible, una ejecucion base en CPU y una comparacion posterior con una GPU NVIDIA de gama de entrada (clase GTX 1050 Ti) para cuantificar el impacto del hardware.

Por tanto, no se trata de un modelo listo para produccion ni para evaluacion comparativa, sino de un experimento reproducible orientado a la educacion y a la documentacion de rendimiento en hardware de bajo presupuesto. Toda la informacion tecnica disponible es la declarada en la model card; el resto de parametros no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (estilo decoder-only), entrenado desde cero |
| Parametros totales | Rango previsto de 10 a 50 millones (cifra exacta no disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se han publicado pesos) |

## Arquitectura y entrenamiento

La arquitectura prevista es un transformer de estilo GPT (decoder-only) de entre 10 y 50 millones de parametros, implementado con codigo de entrenamiento minimo y legible de principio a fin. El plan contempla un tokenizer propio y un corpus pequeno de texto publico en ruso e ingles. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaran tecnicas de alineacion como RLHF o DPO.

El proyecto se articula en dos fases de medicion: una ejecucion base en CPU (solo servidor domestico) y la misma ejecucion en una GPU NVIDIA de gama de entrada con CUDA. Para cada una se registraran tokens por segundo, tiempo por epoca, uso de RAM o VRAM, consumo energetico y curva de perdida, con el objetivo de publicar una comparacion lado a lado con registros en bruto. No hay innovaciones tecnicas declaradas mas alla del enfoque de reproducibilidad en hardware de bajo coste.

## Capacidades

- No hay capacidades verificadas: el modelo no tiene pesos entrenados publicados.
- Generacion de texto: prevista por el diseno GPT, sin resultados medidos.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: previstas para ruso e ingles, sin evaluacion publicada.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Aprendizaje de entrenamiento de LLM desde cero: el codigo minimo y legible permite a estudiantes seguir el pipeline completo (tokenizer, dataset, bucle de entrenamiento) sin infraestructura cara.
- Reproduccion de experimentos en hardware domestico: util para validar tecnicas de entrenamiento en CPU y comparar curvas de perdida frente a una GPU de gama de entrada.
- Docencia sobre costes computacionales: los registros de tokens por segundo, RAM y consumo energetico sirven para ilustrar el coste real del entrenamiento.
- Referencia para proyectos de bajo presupuesto: sirve como plantilla de estructura de repositorio y de model card para aficionados que documentan sus propios entrenamientos.
- Estudio de modelos multilingues pequenos (ruso e ingles): una vez entrenado, permitiria explorar el comportamiento de modelos de 10-50 M de parametros en dos idiomas.
- Base para experimentos de tokenizacion: el tokenizer propio y el corpus bilingue permiten comparar decisiones de vocabulario en modelos pequenos.
- Evaluacion de hardware de gama de entrada: la comparacion CPU frente a GTX 1050 Ti aporta datos practicos sobre cuando merece la pena una GPU barata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay pesos entrenados ni cifras de rendimiento, y que las secciones se completaran solo cuando existan mediciones reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados).
- GPU recomendadas: no disponible. El proyecto contempla una GPU NVIDIA de gama de entrada (clase GTX 1050 Ti) solo para la fase de entrenamiento comparativo.
- Encaje en GPU de consumo: previsiblemente si, dado el rango de 10-50 M de parametros, pero no hay mediciones publicadas.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible. El plan incluye medir tokens por segundo en CPU y en GPU, pero aun no se han publicado resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| tiny-gpt-from-scratch | 10-50 M (previsto) | no disponible | MIT | En desarrollo, sin pesos |
| GPT-2 small (referencia) | 124 M | 1024 tokens | MIT | Pesos publicos |
| TinyLlama (referencia) | 1,1 B | 2048 tokens | Apache 2.0 | Pesos publicos |
| Modelos GPT minimos tipo nanoGPT (referencia) | Variable (10-100 M) | no disponible | MIT | Codigo y pesos de ejemplo |

La comparativa es orientativa: los modelos de referencia son alternativas conocidas de la misma categoria (modelos GPT pequenos o proyectos educativos), pero no se dispone de datos de rendimiento del modelo evaluado para contrastarlos.

## Limitaciones y advertencias

- No hay pesos entrenados publicados: el modelo no es utilizable en inferencia actualmente.
- No hay benchmarks ni evaluaciones de calidad, sesgo o alucinacion.
- El alcance previsto (10-50 M de parametros) implica una capacidad limitada de razonamiento, conocimiento factual y coherencia en contextos largos.
- El corpus previsto es pequeno y bilingue (ruso e ingles); el soporte de otros idiomas, incluido el castellano, no esta previsto.
- El entrenamiento en CPU es lento y el proyecto depende de la disponibilidad futura de una GPU de gama de entrada para la fase comparativa.
- La licencia MIT permite uso comercial, pero la ausencia de pesos y de evaluacion hace inviable cualquier uso en produccion.
- La model card esta marcada como trabajo en curso; los plazos y resultados pueden cambiar sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FicTuz/tiny-gpt-from-scratch
- Perfil del autor: https://huggingface.co/FicTuz
