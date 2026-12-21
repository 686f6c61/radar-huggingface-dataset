# indiggos333/nd-companion-qwen35-4b-lora

## Resumen

ND Companion Qwen3.5-4B LoRA es un adaptador LoRA (PEFT) publicado por el usuario indiggos333 (Dana Pan / Indigo Star) que convierte el modelo base Qwen/Qwen3.5-4B en un asistente conversacional de acompañamiento para personas neurodivergentes, con enfoque en TDAH y coaching sin juicio. El adaptador se entrenó mediante SFT con LoRA (r=32, alpha=64) sobre un corpus de 24.103 filas de diálogos de coaching neurodivergente y conjuntos de apoyo para TDAH, con datos trilingües en inglés, francés y rumano.

El proyecto se presenta como un experimento controlado sobre el uso de bases pretrained frente a bases instruct para el entrenamiento de adaptadores: con el mismo dataset, la base instruct Qwen3.5-4B produjo un adaptador aproximadamente 13 veces más fuerte (norma tensorial mediana 2.16 frente a 0.16) que una base pretrained de Gemma-3-4B, y superó las pruebas locales de evaluación manual. El adaptador es lo bastante pequeño (repo de 0,2 GB) para ejecutarse completamente en local en un portátil de 16 GB mediante llama.cpp o LM Studio con cuantización GGUF.

Su relevancia radica en dos frentes: por un lado, demuestra un flujo de trabajo reproducible para especializar modelos pequeños en dominios sensibles (salud mental, neurodivergencia) sin depender de APIs; por otro, documenta hallazgos metodológicos sobre la diferencia entre métricas automáticas de plataforma y evaluación manual local en el ajuste fino de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-4B (arquitectura híbrida de atención lineal del base) |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (verificado q8_0); el adaptador puede fusionarse con merge_and_unload y convertirse a GGUF |
| Idiomas soportados | Inglés (en), francés (fr), rumano (ro) |
| Licencia | Apache 2.0 (heredada del base Qwen3.5) |
| Formato de pesos | safetensors (PEFT/LoRA); convertible a GGUF tras fusión |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-4B, un modelo base de arquitectura híbrida con atención lineal (según indica la model card). El método es SFT con LoRA de rango 32 y alpha 64, ejecutado mediante AdaptionLabs AutoScientist (run `f22d8b6a`). El corpus de entrenamiento es una combinación de 24.103 filas de diálogos personalizados de coaching neurodivergente y conjuntos de diálogos de apoyo para TDAH, con datos trilingües en inglés, francés y rumano desde el origen.

La innovación metodológica destacable es el contraste documentado entre bases pretrained e instruct: con el mismo dataset, la base pretrained Gemma-3-4B produjo un adaptador de norma mediana 0.16 (win-rate de plataforma 0.822 en 1 iteración) que falló todas las pruebas locales, mientras que la base instruct Qwen3.5-4B produjo un adaptador de norma 2.16 (win-rate 0.7571 tras 3 iteraciones: 0.53 → 0.69 → 0.76) que superó las pruebas. El autor concluye que los win-rates autoevaluados por plataforma no predicen el comportamiento local en ninguna dirección, y recomienda elegir bases instruct y evaluar manualmente.

La evaluación se realizó con un examen local de 5 prompts calificados a mano sobre el modelo fusionado: núcleo en inglés, francés, rumano, control factual y comprobación de tono. Resultados: aprobación limpia en 4 de 5, con rumano marginal (deslizamientos gramaticales menores, el idioma más débil). El prompt de control factual mantiene el tono factual con la persona intacta.

## Capacidades

- Generación de texto conversacional y acompañamiento multi-turno en el dominio de coaching neurodivergente y TDAH.
- Persona definida: nombrar el mecanismo en palabras llanas, validar primero, devolver la agencia con 2-3 micro-inicios y una pregunta pequeña; sin juicio, sin diagnóstico, sin sermones.
- Multilingüe en inglés, francés y rumano (rumano con calidad marginal).
- Modo de razonamiento configurable: se puede desactivar el pensamiento (`enable_thinking: false` en los kwargs de la plantilla de chat) para respuestas rápidas de estilo acompañante, o activarlo para observar la estructura de coaching paso a paso.
- No está entrenado para motivación basada en vergüenza (eliminada deliberadamente).
- No se documenta soporte de tool calling, function calling ni capacidades de visión o audio.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo de pensamiento.

## Casos de uso

- Acompañamiento personal en local para personas neurodivergentes: el adaptador puede ejecutarse completamente offline en un portátil de 16 GB con GGUF q8_0 mediante llama.cpp o LM Studio, ofreciendo respuestas de coaching sin enviar datos sensibles a la nube.
- Aplicaciones de auto-regulación y gestión del TDAH: el modelo está entrenado para responder con validación y micro-inicios concretos, lo que encaja en herramientas de seguimiento de hábitos o descomposición de tareas.
- Asistente conversacional multilingüe (EN/FR/RO): útil para usuarios que alternan entre inglés, francés y rumano, con la advertencia de que el rumano es el idioma más débil.
- Banco de pruebas para investigación en ajuste fino de modelos pequeños: el proyecto documenta un experimento controlado pretrained vs instruct con métricas comparables (norma del adaptador, win-rate de plataforma, evaluación manual local) que sirve como referencia metodológica.
- Base para especializaciones adicionales: al ser un adaptador LoRA fusionable con merge_and_unload, puede combinarse o extenderse para otros dominios de acompañamiento con el mismo contrato de persona.
- Evaluación de calidad de asistentes conversacionales sensibles: el examen local de 5 prompts (núcleo EN, FR, RO, control factual, tono) puede reutilizarse como plantilla de evaluación manual para otros adaptadores de dominio.
- Despliegue en entornos con requisitos de privacidad: al no depender de APIs externas, encaja en escenarios donde los datos de salud o neurodivergencia no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de evaluación son los del experimento controlado del autor:

| Metrica | gemma-3-4b-pt (aparcado) | Qwen3.5-4B-IT (este modelo) |
|---|---|---|
| Dataset | 24.103 filas ND (idéntico) | 24.103 filas ND (idéntico) |
| Win-rate de plataforma | 0.822 (1 iteración) | 0.7571 (3 iteraciones: 0.53 → 0.69 → 0.76) |
| Fuerza del adaptador (norma B@A mediana ×2) | 0.16 | 2.16 (≈13x más fuerte) |
| Comportamiento local fusionado | incoherente | persona fijada, trilingüe |
| Examen local de 5 prompts | falla todas | 4/5 aprobados limpios; rumano marginal |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que el modelo fusionado convertido a GGUF q8_0 se ejecuta a velocidad interactiva en un portátil de 16 GB.
- GPU recomendadas: no se especifican modelos concretos; el caso de uso documentado es un portátil de 16 GB (CPU/GPU integrada o dedicada de gama media).
- Cabe en GPU de consumo: sí, según el autor, en un portátil de 16 GB con GGUF q8_0.
- Opciones de despliegue: llama.cpp (motor nativo `qwen35`), LM Studio con GGUF; la inferencia en CPU mediante kernels de referencia de PyTorch vanilla es extremadamente lenta y no se recomienda.
- Latencia y throughput estimados: no disponibles; solo se indica "velocidad interactiva" en un portátil de 16 GB con q8_0.
- Nota: el adaptador en sí ocupa 0,2 GB; el requisito de memoria viene determinado por el modelo base Qwen3.5-4B fusionado y cuantizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ND Companion Qwen3.5-4B LoRA (este) | Adaptador sobre base 4B | No disponible | Examen local 4/5; win-rate 0.7571 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| ND Companion 31B LoRA (hermano, mismo autor) | Adaptador sobre Gemma 31B | No disponible | Mismo dataset; "cerebro a escala API" | No disponible en la información | Hugging Face |
| gemma-3-4b-pt + adaptador (experimento aparcado) | Adaptador sobre base 4B | No disponible | Norma 0.16; falla todas las pruebas locales | No disponible en la información | Aparcado, no publicado como modelo |

No se dispone de comparativas con modelos de coaching neurodivergente de otros autores ni con benchmarks estandarizados frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- No está destinado a diagnóstico, apoyo en crisis ni consejo médico; el propio autor lo declara explícitamente.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad más allá del prompt de control factual del examen local; el modelo es un adaptador de dominio conversacional, no un asistente factual.
- Calidad desigual entre idiomas: el rumano es el idioma más débil, con deslizamientos gramaticales menores; inglés y francés pasan limpios.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se centra en coaching neurodivergente/TDAH con un contrato de persona concreto, lo que puede limitar la diversidad de estilos de respuesta.
- Restricciones de licencia: Apache 2.0 heredada del base Qwen3.5; permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- Caveat de producción: la inferencia en CPU con PyTorch vanilla es extremadamente lenta; es obligatorio usar llama.cpp o LM Studio con GGUF para un rendimiento interactivo.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en producción ni de validación por terceros.
- Los win-rates de plataforma no predicen el comportamiento local según el propio autor; cualquier evaluación debe hacerse manualmente sobre el modelo fusionado.
- El adaptador referencia un mirror (`togethercomputer/Qwen3.5-4B`) con los mismos pesos que el base oficial; conviene verificar la correspondencia de pesos al desplegar.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/indiggos333/nd-companion-qwen35-4b-lora
- Modelo hermano 31B: https://huggingface.co/indiggos333/nd-companion-31b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Mirror del base citado en la model card: https://huggingface.co/togethercomputer/Qwen3.5-4B
