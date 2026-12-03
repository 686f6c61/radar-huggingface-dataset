# kessenma/granite41-3b-german-tutor-v4-gguf

## Resumen

Granite 4.1 3B German Tutor v4 (GGUF) es una cuantización en formato GGUF de un ajuste fino del modelo Granite 4.1 de 3B parámetros de IBM, especializado como tutor de alemán para la aplicación Die Kartei. Lo publica el usuario kessenma y está pensado para ejecutarse con llama.cpp en entornos locales. El modelo original fue entrenado para asistir en el aprendizaje del idioma alemán, con salidas filtradas por la propia aplicación que lo consume.

El modelo cuenta con 3.402.836.480 parámetros totales y una licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Los pesos GGUF se generaron a partir de los pesos MLX de 4 bits (descuantizados a bf16 y recuantizados), con un rendimiento prácticamente idéntico al original según la evaluación propia de la aplicación.

Es relevante porque ofrece un modelo de 3B parámetros ejecutable en hardware de consumo con un propósito muy concreto: la enseñanza del alemán. No obstante, la información pública es muy escasa: no se detallan datos de entrenamiento, benchmarks estándar ni especificaciones de arquitectura más allá de lo que se deduce del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Granite 4.1 de IBM; transformer, detalles no especificados) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,1 GB), Q4_0 (2,0 GB); origen en MLX 4-bit |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en MLX 4-bit |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Se trata de un ajuste fino del modelo Granite 4.1 de 3B parámetros de IBM, del que no se especifican en la model card los detalles de composición del dataset, número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La model card remite a la ficha del modelo base en formato MLX (`kessenma/granite41-3b-german-tutor-v4-4bit`) para conocer los datos de entrenamiento y el filtrado de salidas que aplica la aplicación.

La innovación técnica destacable es el proceso de conversión: los archivos GGUF se generaron a partir de los pesos MLX de 4 bits, descuantizados a bf16 y posteriormente recuantizados a Q4_K_M y Q4_0. Según la evaluación propia de la aplicación, los archivos GGUF obtienen puntuaciones equivalentes a las del modelo MLX original (164 sobre 203 para Q4_K_M y MLX 4-bit, 160 para Q4_0). El modelo incluye una plantilla de chat en el propio archivo y requiere los system prompts de la aplicación para funcionar como tutor; sin ellos, se comporta como un modelo de chat convencional.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Función de tutor de alemán cuando se utilizan los system prompts de la aplicación Die Kartei.
- Conversación multi-turno (etiqueta `conversational` en los metadatos).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Ejecución local mediante llama.cpp con soporte de plantilla de chat integrada (`--jinja`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas a alemán e inglés según los metadatos.

## Casos de uso

- Aprendizaje de alemán en aplicación móvil o de escritorio: el modelo está diseñado específicamente para responder como tutor dentro de Die Kartei, con los system prompts adecuados y el filtrado de salidas de la app.
- Práctica de conversación en alemán: permite mantener diálogos multi-turno con un modelo de 3B parámetros que cabe en hardware de consumo, ideal para sesiones de práctica sin conexión.
- Corrección de ejercicios y vocabulario: integrado en la app, evalúa respuestas del estudiante sobre oraciones de su suite de evaluación (core, extension y held-out).
- Despliegue local sin conexión: al ser GGUF y ejecutarse con llama.cpp, puede distribuirse en entornos sin acceso a internet o con requisitos de privacidad.
- Prototipado de asistentes lingüísticos: sirve como base para experimentar con ajustes finos orientados a la enseñanza de idiomas en un tamaño manejable.
- Servidor de inferencia ligero: `llama-server` con `--jinja` permite exponer el modelo como servicio compatible con endpoints para integrarlo en aplicaciones web o móviles.

## Benchmarks y rendimiento

La model card solo proporciona la evaluación propia de la aplicación (sobre 203 oraciones, con el filtro de salida activado):

| Archivo | Tamano | Puntuacion (sobre 203) |
|---|---|---|
| Q4_K_M.gguf | 2,1 GB | 164 |
| Q4_0.gguf | 2,0 GB | 160 |
| MLX 4-bit (referencia) | no disponible | 164 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para las cuantizaciones Q4 disponibles, más overhead del contexto y de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. También es viable en CPU.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas gracias a su tamaño de 2 GB en Q4.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), y por extensión entornos compatibles con GGUF como Ollama o LM Studio (no confirmado explícitamente en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite 4.1 3B German Tutor v4 (GGUF) | 3,4B | no disponible | Apache 2.0 | GGUF | Ajuste fino para tutoría de alemán |
| Modelo base Granite 4.1 3B (IBM) | ~3B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista sin especialización |
| Versión MLX 4-bit del mismo ajuste | 3,4B | no disponible | Apache 2.0 | MLX | Mismo rendimiento según la eval propia (164/203) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Información pública muy limitada: no se documentan datos de entrenamiento, arquitectura detallada ni benchmarks estándar.
- El modelo está diseñado para funcionar con los system prompts de la aplicación Die Kartei; sin ellos responde como un chat genérico y pierde su función de tutor.
- Idiomas limitados a alemán e inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en explicaciones gramaticales o culturales.
- No se documentan sesgos conocidos, pero al derivar de un modelo base generalista puede heredar sesgos de este.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales sobre los datos de ajuste fino.
- La evaluación se limita a la suite propia de la aplicación (203 oraciones), lo que no equivale a una validación independiente.
- El proceso de cuantización en cadena (MLX 4-bit → bf16 → GGUF Q4) puede introducir pérdidas adicionales, aunque el autor reporta puntuaciones equivalentes.

## Enlaces

- [Hugging Face: kessenma/granite41-3b-german-tutor-v4-gguf](https://huggingface.co/kessenma/granite41-3b-german-tutor-v4-gguf)
- [Modelo base en MLX 4-bit: kessenma/granite41-3b-german-tutor-v4-4bit](https://huggingface.co/kessenma/granite41-3b-german-tutor-v4-4bit)
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
