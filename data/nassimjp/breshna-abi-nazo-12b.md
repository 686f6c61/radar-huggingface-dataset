# nassimjp/Breshna-ABI-Nazo-12B

## Resumen

Breshna-ABI-Nazo-12B es un modelo multimodal de 12 000 millones de parametros desarrollado por nassimjp, orientado al idioma pastun (ps) con soporte adicional de ingles. Se construye como un ajuste fino con LoRA sobre `google/gemma-4-12b-it` y utiliza la arquitectura `gemma4_unified`, con capacidad de entrada de imagen y texto (pipeline `image-text-to-text`). Su publicacion responde al objetivo de reforzar la representacion del pastun en el ecosistema de modelos abiertos, un idioma con muy poca cobertura en la IA actual.

El rasgo diferencial del proyecto es la metodologia de razonamiento "Nazo", estructurada en tres niveles: observacion, analisis y conclusion. Este esquema busca forzar respuestas organizadas y conscientes de la evidencia disponible, en lugar de generar la respuesta de forma inmediata. El modelo se distribuye en formato FP16 con pesos Safetensors bajo licencia Apache 2.0, e incluye etiquetas de razonamiento ("think") en su diseno.

El modelo se encuentra en estado experimental y de desarrollo activo. Segun el autor, la version GGUF muestra buen rendimiento en pruebas internas de laboratorio, mientras que la version Safetensors/FP16 aun requiere optimizacion y no alcanza la consistencia deseada. Se trata, por tanto, de un lanzamiento de investigacion y evaluacion, no de una version final para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, imagen y texto) |
| Parametros totales | 12B (según nombre y model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (Safetensors); existe version GGUF mencionada por el autor |
| Idiomas soportados | pastun (ps), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12b-it` y emplea la arquitectura `gemma4_unified`, de tipo transformer multimodal con entrada de imagen y texto. Se ajusto mediante LoRA (Low-Rank Adaptation) usando Unsloth para el entrenamiento eficiente y Hugging Face TRL para el flujo de trabajo, en precision FP16 y con pesos en Safetensors.

La configuracion de entrenamiento reportada indica 1 epoca, 45 371 pasos objetivo y completados, y 65 103 267 tokens procesados. La model card menciona etiquetas think (razonamiento explicito) asociadas al enfoque Nazo de tres niveles, que separa observacion, analisis y conclusion. No se dispone de informacion sobre composicion del dataset ni sobre el uso de tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en pastun e ingles.
- Comprension de imagenes combinadas con texto (image-text-to-text): respuesta a preguntas visuales e interpretacion de imagenes.
- Razonamiento estructurado en tres niveles (observacion, analisis, conclusion) segun la metodologia Nazo, con etiquetas think.
- Conversaciones multi-turno.
- Ajuste por instrucciones (instruction-tuning) y flujos conversacionales multimodales.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Capacidades de agentes y razonamiento multi-paso: orientadas al razonamiento estructurado Nazo; sin documentacion de agentes.
- Capacidades multilingues limitadas a los idiomas declarados (ps, en).
- Vision y audio: vision (imagen) documentada; audio no disponible.

## Casos de uso

- Atencion al cliente en pastun: el modelo puede gestionar conversaciones multi-turno en pastun e ingles, un nicho con muy pocos modelos disponibles; su valor reside en la cobertura linguistica mas que en el contexto, cuya longitud no esta documentada.
- Respuesta a preguntas visuales (VQA): dado su pipeline image-text-to-text, puede analizar una imagen y responder preguntas en pastun, util para digitalizacion de contenidos educativos o documentos escaneados.
- Razonamiento estructurado con justificacion: el esquema Nazo (observacion, analisis, conclusion) permite generar respuestas trazables y con reconocimiento de incertidumbre, adecuado para tareas de analisis y evaluacion.
- Investigacion linguistica en pastun: uso como base para estudios de representacion linguistica, generacion de datasets y evaluacion de IA en lenguas de bajos recursos.
- Base para fine-tuning posterior: al publicarse en FP16/Safetensors con Apache 2.0, sirve como punto de partida para ajustes especificos en tareas pastun o multimodales.
- Prototipos educativos multimodales: interpretacion de imagenes con explicaciones estructuradas en pastun para material didactico o asistencia en el aula.
- Experimentacion en interpretacion de imagenes: pruebas de descripcion y analisis visual en entornos de investigacion, verificando formatos de entrada soportados antes de su uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica unicamente que la version GGUF ha mostrado buen rendimiento en pruebas internas de laboratorio, sin cifras concretas, y que la version Safetensors/FP16 requiere optimizacion adicional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamano del repositorio es de 24,0 GB, coherente con pesos FP16 de 12B. El recuento de parametros es no verificado y no debe usarse para inferir VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; los pesos FP16 de 12B exceden tipicamente el rango de 24 GB, pero no se documenta cuantizacion exacta ni requisitos.
- Opciones de despliegue: Hugging Face transformers (libreria declarada); el autor menciona una version GGUF, compatible con llama.cpp y Ollama; vLLM y TGI no documentados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Breshna-ABI-Nazo-12B | 12B (no verificado) | no disponible | ps, en | Apache 2.0 | Experimental / WIP |
| google/gemma-4-12b-it (base) | 12B (base) | no disponible | multilingue (segun base) | no disponible en esta ficha | Base oficial |
| Otros modelos pastun | no disponible | no disponible | ps | no disponible | no disponible |

No se dispone de comparativas de rendimiento con modelos de la misma categoria; la unica referencia directa es el modelo base `google/gemma-4-12b-it`.

## Limitaciones y advertencias

- Estado experimental: el propio autor lo califica como "Work in Progress" y "Experimental / Not a final release"; la version Safetensors/FP16 no ha alcanzado el rendimiento ni la consistencia deseados.
- Diferencias entre formatos: los resultados pueden variar entre GGUF y Safetensors y segun el entorno de inferencia.
- Riesgo de alucinacion: aunque el enfoque Nazo promueve no inventar datos, la propia model card advierte de que la metodologia no garantiza respuestas correctas.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: contexto no documentado; cobertura linguistica restringida a pastun e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Google y las condiciones del modelo original no se detallan en la informacion disponible; verificar antes de produccion.
- Caveat de produccion: el recuento de parametros no esta verificado y la capacidad multimodal y el soporte de formatos de entrada deben validarse con pruebas dedicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/Breshna-ABI-Nazo-12B
- Modelo base: https://huggingface.co/google/gemma-4-12b-it (referencia declarada)
