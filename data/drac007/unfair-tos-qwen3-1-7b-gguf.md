# drac007/unfair-tos-qwen3-1.7b-GGUF

## Resumen
`drac007/unfair-tos-qwen3-1.7b-GGUF` es un modelo de clasificacion de clausulas de terminos y condiciones, publicado como GGUF y derivado de `Qwen/Qwen3-1.7B` mediante un ajuste fino con LoRA. Lo desarrolla el usuario `drac007` en el marco de un proyecto de laboratorio universitario de IA. Su tarea es decidir, oracion a oracion, si una clausula es justa o abusiva para el consumidor y, en este ultimo caso, indicar el tipo de abuso: limitacion de responsabilidad, terminacion unilateral, cambio unilateral, retirada de contenido, contrato por uso, eleccion de ley, jurisdiccion o arbitraje.

El modelo parte de una arquitectura transformer decodificadora con 1.720.574.976 parametros y 1,7 mil millones de parametros nominales. El ajuste se realizo sobre el dataset UNFAIR-ToS (`coastalcph/lex_glue`), con etiquetado basado en derecho de consumo de la Union Europea. El repositorio ocupa 2,9 GB y se publica bajo licencia Apache 2.0.

Su relevancia practica es acotada pero concreta: convierte un modelo de proposito general en un clasificador especializado de语言 juridico de consumo, con una mejora documentada de F1 de 28,4 % a 82,4 % en el conjunto de test de 1607 oraciones. La combinacion de tamano reducido y formato GGUF permite ejecutarlo en hardware de consumo, lo que lo hace util como filtro previo en revisiones automatizadas de contratos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (derivado de Qwen3-1.7B), ajustado con LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles de cuantizacion especificos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura transformer decodificadora de `Qwen/Qwen3-1.7B` y se especializo mediante ajuste fino con LoRA. El prompt de sistema define un clasificador con etiquetas cerradas: "fair" o "unfair: <tipo>", con ocho categorias de abuso derivadas de clausulas abusivas habituales en derecho de consumo de la Union Europea. El formato conversacional emplea la plantilla ChatML de Qwen (`<|im_start|>`, `<|im_end|>`) y reserva etiquetas think para el razonamiento del asistente.

El conjunto de entrenamiento y evaluacion proviene de UNFAIR-ToS (Lippi et al. 2019), integrado en LexGLUE (Chalkidis et al. 2022), con 1607 oraciones en el conjunto de test. No se documenta el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se indica la configuracion de LoRA (rank, alpha, modulos objetivo) ni la duracion del entrenamiento.

## Capacidades
- Clasificacion binaria de clausulas de terminos y condiciones como justas o abusivas.
- Clasificacion multietiqueta de ocho tipos de abuso cuando la clausula es abusiva.
- Documentacion de metricas de precision, cobertura y F1 sobre un conjunto de evaluacion de 1607 oraciones.
- Soporte de formato conversacional con plantilla ChatML y etiquetas think.
- Capacidad de generacion de texto base heredada de Qwen3-1.7B, aunque el ajuste esta orientado a la tarea de clasificacion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multi-step reasoning especificas.

## Casos de uso
- Filtro previo de contratos en plataformas de consumo: el modelo recibe oraciones individuales de terminos y condiciones y las marca como justas o abusivas, permitiendo a un sistema priorizar clausulas para revision humana.
- Revision de politicas de privacidad y condiciones de servicio en onboarding de usuarios: integrado como paso automatizado que resalta clausulas de arbitraje o jurisdiccion antes de la aceptacion de un contrato.
- Auditoria de contratos en despachos juridicos: el clasificador reduce el volumen de texto que un abogado debe revisar manualmente, clasificando por tipo de abuso para orientar el analisis.
- Investigacion academica en processing de lenguaje juridico: reproduce un baseline de la tarea UNFAIR-ToS de LexGLUE con un modelo local pequeño, util para comparativas y experimentos reproducibles.
- Deteccion de cambios unilaterales en condiciones de servicio: el modelo puede aplicar sobre versiones sucesivas de unos terminos para identificar nuevas clausulas de cambio unilateral o terminacion.
- Aplicacion de despliegue local en entornos sin conexion: gracias al formato GGUF y 1,7 mil millones de parametros, se ejecuta en estaciones de trabajo o portatiles para clasificacion privada de documentos juridicos.
- Soporte en sistemas de compliance: marcar clausulas abusivas en contratos de proveedores para revisiones automaticas en procesos de aprobacion.

## Benchmarks y rendimiento

| Modelo | Accuracy | Precision | Recall | F1-score |
|---|---|---|---|---|
| Clasificador trivial (siempre "fair") | 89,3 % | 0,0 % | 0,0 % | 0,0 % |
| Qwen3-1.7B sin ajuste | 73,6 % | 20,0 % | 48,8 % | 28,4 % |
| Modelo ajustado (antes de cuantizar a GGUF) | 96,3 % | 84,7 % | 80,2 % | 82,4 % |

Las metricas corresponden al modelo completo antes de la conversion a GGUF; el autor no reporta resultados de la version cuantizada.

## Requisitos de hardware
- Con 1,7 mil millones de parametros, una cuantizacion Q4 exige aproximadamente 1 a 1,2 GB de VRAM, Q8 alrededor de 1,8 a 2 GB y FP16 en torno a 3,4 GB.
- Cabe en GPU de consumo como RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 o incluso tarjetas con 4 GB en cuantizaciones bajas.
- En CPU es ejecutable mediante llama.cpp u Ollama con una huella de memoria inferior a 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM no soporta GGUF de forma nativa.
- No se han documentado latencias ni throughput concretos para esta version cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drac007/unfair-tos-qwen3-1.7b-GGUF | 1,72 mil millones | No disponible | Clasificacion de clausulas abusivas (en) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B | 1,7 mil millones | No disponible | Generacion general | Apache 2.0 | Hugging Face |
| Baselines de LexGLUE (UNFAIR-ToS) | No disponible | No disponible | Clasificacion juridica multietiqueta | Variables | Disponible en el paper de LexGLUE |

El modelo supera al Qwen3-1.7B sin ajuste en F1 de 28,4 % a 82,4 % en la tarea objetivo, a costa de especializarse en ingles y en clasificacion de clausulas.

## Limitaciones y advertencias
- El modelo emite un aviso, no asesoramiento juridico; sus predicciones pueden ser incorrectas.
- Entrenado exclusivamente con oraciones en ingles marcadas segun derecho de consumo de la Union Europea, por lo que no debe aplicarse directamente a otros idiomas o jurisdicciones.
- Riesgo de alucinacion y de asignacion erronea de tipo de abuso, con una cobertura (recall) del 80,2 % y una precision del 84,7 % en el conjunto de test.
- Las metricas publicadas corresponden al modelo completo antes de la conversion a GGUF; no se documenta el efecto de la cuantizacion.
- No se proporcionan datos de sesgos, composicion del dataset de entrenamiento ni longitud de contexto.
- Uso comercial permitido por la licencia Apache 2.0, siempre que se cumplan las condiciones de atribucion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/drac007/unfair-tos-qwen3-1.7b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de evaluacion: https://huggingface.co/datasets/coastalcph/lex_glue
- UNFAIR-ToS (Lippi et al. 2019): no disponible en la informacion proporcionada
- LexGLUE (Chalkidis et al. 2022): no disponible en la informacion proporcionada
