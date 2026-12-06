# fitwitddg/coach-models

## Resumen

`fitwitddg/coach-models` es un repositorio de distribución que agrupa dos modelos de la familia Gemma de Google en formato LiteRT-LM (`.litertlm`), empaquetados para su descarga e inferencia en el propio dispositivo (on-device) dentro de la aplicación Android FitWitDDG. No se trata de un modelo entrenado por el autor: los ficheros son copias sin modificar de `google/gemma-3n-E2B-it-litert-lm` y `litert-community/Gemma3-1B-IT`, publicadas para que la app pueda servirlos desde Hugging Face.

El objetivo es que el asistente de entrenamiento de la app genere respuestas en el teléfono, de forma privada y sin conexión, tras una descarga única por Wi-Fi que el propio atleta solicita. El repositorio ofrece dos variantes según la memoria del dispositivo: Gemma 3n E2B cuantizado a int4 para móviles con unos 8 GB de RAM y Gemma 3 1B int4 para terminales de 4 a 6 GB.

La relevancia es acotada: el repositorio no aporta pesos nuevos ni mejoras de arquitectura, sino un canal de distribución de modelos Gemma ya existentes en un formato optimizado para aceleración local (LiteRT-LM). El tamaño total del repo es de 4,2 GB, coherente con dos ficheros int4 de ese orden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3n E2B y Gemma 3 1B), empaquetados en LiteRT-LM |
| Parametros totales | Gemma 3n E2B: 2B efectivos (E2B); Gemma 3 1B: 1B |
| Parametros activos | No aplica de forma confirmada; Gemma 3n E2B usa arquitectura con parametros efectivos de 2B (detalle de activacion no disponible en la informacion proporcionada) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 (ambos ficheros: `int4.litertlm`) |
| Idiomas soportados | No disponible en la informacion proporcionada (los Gemma base son multilingues, pero el repo no lo declara) |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: los dos ficheros son copias literales de los modelos fuente de Google y de la comunidad. Gemma 3n E2B es un modelo de la familia Gemma 3n con 2B de parámetros efectivos, diseñado por Google para inferencia en dispositivo; Gemma 3 1B es un transformer denso de 1B parámetros de la familia Gemma 3. Ambos se distribuyen ya cuantizados a int4 y convertidos al formato LiteRT-LM, que es el runtime de Google para ejecutar modelos en Android con aceleración por CPU/GPU/NPU.

No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset, ni etapas de RLHF/DPO para estos checkpoints concretos. Cualquier innovación técnica (por ejemplo, mecanismos de eficiencia propios de Gemma 3n) corresponde a los modelos originales de Google, no a este repositorio, que se limita a reempaquetar.

## Capacidades

- Generación de texto conversacional orientada a respuestas de un asistente de entrenamiento (coach) dentro de la app.
- Inferencia on-device: ejecución local en el teléfono mediante LiteRT-LM, sin depender de la nube.
- Funcionamiento offline tras la descarga inicial del fichero.
- Privacidad por diseño: las consultas del atleta no salen del dispositivo.
- Dos perfiles de capacidad según hardware: E2B para móviles de ~8 GB y 1B para móviles de 4-6 GB.
- Capacidades multilingües, tool calling o modo thinking: no documentadas en la información proporcionada para estos empaquetados.

## Casos de uso

- Asistente de entrenamiento en la app FitWitDDG: el modelo genera respuestas del coach directamente en el teléfono, usando el fichero LiteRT-LM descargado, lo que permite conversaciones privadas sin enviar datos a servidores.
- Uso sin conexión en el gimnasio o al aire libre: al estar el modelo en local, el atleta puede consultar rutinas o dudas sin cobertura, algo habitual en entornos de entrenamiento.
- Despliegue en dispositivos de gama media: la variante Gemma 3 1B int4 está pensada para terminales de 4-6 GB de RAM, ampliando la base de usuarios que pueden ejecutar el coach.
- Despliegue en dispositivos de gama alta: la variante Gemma 3n E2B int4 para equipos de ~8 GB ofrece mayor capacidad de respuesta en móviles más potentes.
- Distribución controlada de modelos: el repositorio sirve como origen de descarga versionado para que la app obtenga los ficheros de forma reproducible y bajo los términos de Gemma.
- Prototipado de asistentes on-device: desarrolladores que quieran evaluar LiteRT-LM con modelos Gemma pueden reutilizar estos ficheros como referencia de empaquetado int4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la model card indica ~8 GB de RAM para Gemma 3n E2B int4 y 4-6 GB para Gemma 3 1B int4; son requisitos de memoria del dispositivo, no de VRAM de GPU de escritorio.
- GPU recomendadas: no aplica en el sentido habitual; el formato LiteRT-LM está orientado a aceleradores móviles (CPU, GPU integrada o NPU del teléfono).
- ¿Cabe en GPU de consumo? El formato `.litertlm` está pensado para Android; para escritorio habría que recurrir a los pesos originales de Gemma en otros formatos (no incluidos en este repo).
- Opciones de despliegue: runtime LiteRT-LM en Android; para servidor o escritorio se necesitarían los checkpoints fuente de Google/litert-community en formatos como safetensors o GGUF (no disponibles aquí).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3n E2B (este repo, int4) | 2B efectivos | no disponible | LiteRT-LM | Gemma | Hugging Face (copia) |
| Gemma 3 1B (este repo, int4) | 1B | no disponible | LiteRT-LM | Gemma | Hugging Face (copia) |
| Gemma 3n E2B original (google/gemma-3n-E2B-it-litert-lm) | 2B efectivos | no disponible | LiteRT-LM | Gemma | Hugging Face (oficial) |
| Gemma 3 1B original (litert-community/Gemma3-1B-IT) | 1B | no disponible | LiteRT-LM | Gemma | Hugging Face (comunidad) |

La comparación relevante es contra los propios modelos fuente: este repositorio no introduce cambios técnicos, por lo que el rendimiento es equivalente al de los originales.

## Limitaciones y advertencias

- No es un modelo nuevo: son copias sin modificar de modelos de Google y de la comunidad; no hay mejoras ni ajustes propios.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, con obligaciones específicas que deben revisarse antes de integrar en producción.
- Idiomas y contexto no declarados en el repo: la información proporcionada no especifica ventana de contexto ni cobertura lingüística de estos empaquetados.
- Riesgo de alucinación inherente a modelos generativos de este tamaño, especialmente en la variante de 1B.
- Restricciones de hardware: los ficheros están atados al runtime LiteRT-LM y a dispositivos Android con la RAM indicada; no son directamente utilizables en servidores con vLLM, TGI o llama.cpp.
- Sin métricas publicadas: no hay benchmarks ni datos de latencia en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni señales de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fitwitddg/coach-models
- Modelo fuente Gemma 3n E2B: https://huggingface.co/google/gemma-3n-E2B-it-litert-lm
- Modelo fuente Gemma 3 1B: https://huggingface.co/litert-community/Gemma3-1B-IT
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
