# Kisieva/Kisieva

## Resumen

Kisieva es un ajuste fino (fine-tuning) del modelo DeepSeek-R1-Distill-Llama-8B, publicado por el usuario Kisieva en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto en ingles derivado de la destilacion de DeepSeek-R1 sobre la arquitectura Llama, y ha sido entrenado utilizando Unsloth, una libreria de optimizacion que acelera el entrenamiento y reduce el consumo de memoria.

El modelo parte de la version cuantizada en 4 bits (`unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit`), lo que sugiere un flujo de trabajo orientado a recursos limitados. La model card no proporciona detalles sobre el dataset de ajuste, hiperparametros, ni resultados de evaluacion, por lo que la informacion disponible es minima.

Su relevancia es limitada en el momento de la publicacion: cuenta con cero descargas y cero likes, y no incluye documentacion tecnica sustancial. Se trata de un modelo experimental o de uso personal mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama), basado en DeepSeek-R1-Distill-Llama-8B |
| Parametros totales | 8B (heredados del modelo base; no se especifica en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); no se especifican otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (libreria transformers; probablemente safetensors) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama, concretamente en la destilacion de DeepSeek-R1 sobre Llama-8B. DeepSeek-R1-Distill-Llama-8B es un modelo de razonamiento que emplea etiquetas think para estructurar el proceso de pensamiento antes de generar la respuesta final. El ajuste fino se realizo con Unsloth, que segun la model card permitio un entrenamiento "2x mas rapido".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth para el entrenamiento.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento estructurado mediante etiquetas think (heredado del modelo base DeepSeek-R1-Distill-Llama-8B).
- Capacidad de resolucion de problemas matematicos y logicos (heredada del modelo base, no verificada en este ajuste).
- Generacion de codigo (heredada del modelo base, no verificada en este ajuste).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): thinking mode probablemente heredado del modelo base; vision y audio no disponibles.

## Casos de uso

- Prototipado de razonamiento en ingles: el modelo puede utilizarse para experimentar con cadenas de razonamiento estructurado gracias a las etiquetas think heredadas del modelo base, en entornos de investigacion con recursos limitados.
- Generacion de texto en ingles para tareas de ajuste fino experimental: util como punto de partida para nuevos fine-tunings sobre Llama-8B con Unsloth.
- Educacion e investigacion: permite estudiar el efecto de ajustes finos sobre modelos destilados de razonamiento en un tamano de 8B parametros.
- Generacion de codigo en entornos de prueba: si el ajuste conserva las capacidades del modelo base, podria emplearse para asistencia basica de programacion, aunque no hay evaluacion que lo respalde.
- Resolucion de problemas matematicos simples: potencialmente aplicable a tareas de aritmetica y algebra basica, sujeto a verificacion.
- Despliegue en hardware de consumo: al estar basado en una cuantizacion de 4 bits, puede ejecutarse en GPUs consumer, lo que facilita pruebas locales de razonamiento automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB en cuantizacion de 4 bits (estimacion basada en el modelo base de 8B; no confirmada en la model card).
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para inferencia en precision completa o cuantizaciones mayores.
- Cabe en GPU consumer: si, en GPUs con al menos 8 GB de VRAM en cuantizacion de 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: transformers, text-generation-inference (TGI), Unsloth; compatibilidad con llama.cpp u Ollama no confirmada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kisieva | 8B | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| DeepSeek-R1-Distill-Llama-8B | 8B | No disponible en esta ficha | Publicado por DeepSeek (no incluido aqui) | MIT (segun modelo original) | Hugging Face |
| Llama-3.1-8B | 8B | 128K | Publicado por Meta | Llama 3.1 Community License | Hugging Face |

No se dispone de datos de rendimiento de Kisieva para realizar una comparativa cuantitativa. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un ajuste sobre Llama, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de 8B; no se ha evaluado en este ajuste.
- Limitaciones de contexto o idioma: solo ingles declarado; longitud de contexto no especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base DeepSeek-R1-Distill-Llama-8B tiene su propia licencia (MIT segun el modelo original), que debe verificarse.
- Caveats para produccion: el modelo tiene cero descargas y cero likes, no incluye documentacion sobre el dataset de ajuste ni evaluaciones; no se recomienda su uso en produccion sin una validacion exhaustiva.
- El ajuste fino pudo degradar capacidades del modelo base; no hay evidencia de que las conserve.

## Enlaces

- Hugging Face: https://huggingface.co/Kisieva/Kisieva
- Modelo base: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
