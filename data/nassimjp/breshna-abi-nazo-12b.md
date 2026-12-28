# nassimjp/Breshna-ABI-Nazo-12B

## Resumen
Breshna-ABI-Nazo-12B es un modelo multimodal de 12.000 millones de parametros desarrollado por nassimjp, orientado al pashto y construido sobre la arquitectura gemma4_unified. Se trata de un ajuste fino mediante LoRA del modelo base google/gemma-4-12b-it, con el objetivo de reforzar el razonamiento estructurado y las capacidades conversacionales en una lengua poco representada en el ecosistema de IA open source.

El modelo incorpora la metodologia Nazo de razonamiento en tres niveles (observacion, analisis y conclusion), que busca fomentar respuestas organizadas y basadas en evidencia en lugar de respuestas inmediatas sin verificar. Acepta entradas de imagen y texto, con tarea publicada image-text-to-text, y esta distribuido en formato FP16 con pesos en safetensors bajo licencia Apache-2.0.

Su relevancia actual radica en ampliar la infraestructura de investigacion para el pashto, una lengua con escasa cobertura en los grandes ecosistemas de modelos de lenguaje, y en servir como base experimental para razonamiento multimodal y ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal; detalles internos no disponibles) |
| Parametros totales | 12B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (publicado en FP16) |
| Idiomas soportados | pashto (ps), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura gemma4_unified heredada de google/gemma-4-12b-it, con soporte multimodal de entrada (imagen y texto). El ajuste se realizo mediante LoRA (Low-Rank Adaptation) utilizando Unsloth como framework de entrenamiento eficiente y Hugging Face TRL para el flujo de trabajo. El modelo final se publica en precision FP16 con pesos en safetensors.

La configuracion de entrenamiento reportada incluye 1 epoca, 45.371 pasos objetivo y completados al 100%, 65.103.267 tokens procesados, una perdida final de 0,4503, una norma de gradiente final de 1,223 y una tasa de aprendizaje final de 6,61e-10. El autor documenta nueve registros intermedios de progreso y un registro final de finalizacion, con reinicios e interrupciones del servidor durante el proceso. No se detalla la composicion del dataset de ajuste ni si hubo RLHF o DPO.

La innovacion tecnica principal es la metodologia Nazo de razonamiento en tres niveles: observacion (identificar la pregunta, separar hechos conocidos de desconocidos y observaciones de suposiciones), analisis (explorar interpretaciones alternativas, comparar hipotesis, detectar contradicciones y evaluar evidencia) y conclusion (presentar la respuesta mas razonable, resumir hallazgos y reconocer incertidumbre). El autor advierte que esta estructura es una metodologia de razonamiento, no una garantia de correccion.

## Capacidades
- Generacion de texto y conversacion multi-turno en pashto e ingles.
- Razonamiento estructurado en tres niveles (Nazo: observacion, analisis, conclusion).
- Entrada multimodal de imagen y texto, con tarea image-text-to-text.
- Respuesta a preguntas visuales (visual question answering) e interpretacion de imagenes.
- Flujos conversacionales multimodales.
- Interacciones orientadas al razonamiento con reconocimiento explicito de incertidumbre.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no consta como capacidad especifica; la metodologia de tres niveles es de razonamiento estructurado, no de agentes.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso
- Asistencia conversacional en pashto: el modelo puede mantener conversaciones multi-turno en una lengua con poca cobertura en otros modelos, lo que resulta adecuado para comunidades hablantes de pashto.
- Respuesta a preguntas visuales en pashto: dado su pipeline image-text-to-text, puede interpretar imagenes y responder preguntas sobre ellas en pashto o ingles.
- Investigacion sobre razonamiento estructurado: la metodologia Nazo permite estudiar si el razonamiento explicito en tres niveles mejora la precision de las respuestas frente a la generacion directa.
- Ajuste adicional como base de investigacion: al estar publicado en FP16 y con licencia Apache-2.0, sirve como punto de partida para nuevos experimentos de fine-tuning o cuantizacion.
- Educacion y divulgacion en pashto: el modelo puede generar explicaciones y resumenes en pashto, contribuyendo a la representacion digital de la lengua.
- Evaluacion comparativa de modelos multilingues: util como caso de estudio del impacto del LoRA y del razonamiento estructurado en una lengua subrepresentada.
- Procesamiento de contenido multimodal en ingles: al heredar de gemma-4-12b-it, puede emplearse para tareas basicas de interpretacion de imagenes y texto en ingles, siempre que se verifiquen sus resultados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: no disponible en la informacion proporcionada; no se debe inferir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la libreria transformers y tiene etiqueta endpoints_compatible; opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Breshna-ABI-Nazo-12B | 12B | no disponible | Si (imagen-texto) | ps, en | Apache-2.0 | Hugging Face |
| google/gemma-4-12b-it | 12B | no disponible | Si (modelo base) | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas especializadas en pashto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Como referencia directa, google/gemma-4-12b-it es el modelo base del que deriva este ajuste; la comparativa de rendimiento entre ambos no esta publicada en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el propio autor advierte que la metodologia Nazo no garantiza que todas las respuestas generadas sean correctas.
- Limitaciones de contexto: la longitud de contexto no esta disponible, por lo que no puede evaluarse su idoneidad para tareas de contexto largo.
- Cobertura idiomatica: el modelo esta orientado a pashto e ingles; su rendimiento en otras lenguas no esta garantizado.
- Rendimiento multimodal: la model card indica que el rendimiento real y los formatos de entrada soportados deben verificarse contra la configuracion del modelo y pruebas de evaluacion dedicadas.
- Licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; aun asi, conviene revisar las condiciones del modelo base google/gemma-4-12b-it, cuya licencia no se detalla en la informacion disponible.
- Estabilidad del entrenamiento: se documentaron multiples reinicios e interrupciones del servidor durante el ajuste, lo que puede afectar la reproducibilidad.
- Estado del modelo: publicado como material de investigacion y experimentacion; no consta validacion para produccion.
- Recuento de parametros sin verificar: el tamano de 12B proviene de la etiqueta del autor y no ha sido verificado; no debe usarse para inferir requisitos de VRAM o tamano de pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nassimjp/Breshna-ABI-Nazo-12B
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
