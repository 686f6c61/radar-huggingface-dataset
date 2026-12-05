# Bluehole/Qwen3.6-35B-Tamil-Story-Writer

## Resumen

Qwen3.6-35B-Tamil-Story-Writer es un ajuste fino mediante QLoRA del modelo llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, publicado por el usuario Bluehole (mantenido por Riaz Sevus). Su proposito es la escritura de ficcion de formato largo en ingles y tamil, con un enfasis explicito en el registro contemporaneo del tamil, ya que los modelos base tienden a derivar hacia vocabulario arcaico o clasico cuando redactan narrativa en ese idioma.

El modelo hereda la arquitectura Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con 256 expertos y aproximadamente 3.000 millones de parametros activos sobre un total de 35.107.181.936 parametros. Es un hibrido razonador, por lo que puede operar con modo de pensamiento activado o desactivado; para tareas creativas el autor recomienda desactivarlo mediante el parametro de plantilla de chat correspondiente.

La relevancia de esta ficha radica en dos factores: por un lado, cubre un nicho poco atendido como es la generacion narrativa en tamil moderno con recursos abiertos; por otro, conserva el comportamiento sin censura de su base abliterada, lo que implica que no rechaza peticiones y puede producir contenido explicito o perturbador. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors, con cuantizaciones GGUF en un repositorio complementario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.6-35B-A3B), hibrido razonador, 256 expertos |
| Parametros totales | 35.107.181.936 |
| Parametros activos | ~3B (aproximadamente 3.000 millones) |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor cita `-c 16384` como configuracion practica en llama.cpp) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); pesos originales en bf16 |
| Idiomas soportados | Ingles (en) y tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo complementario) |

## Arquitectura y entrenamiento

El modelo parte de un transformer de mezcla de expertos con 256 expertos y enrutamiento disperso, del que se activan aproximadamente 3.000 millones de parametros por token. La base es un hibrido razonador, lo que significa que soporta un modo de razonamiento explicito que el autor recomienda desactivar para la generacion de ficcion. El ajuste fino se realizo con QLoRA SFT mediante Unsloth, con rango r=32 y alpha=64 aplicados a todas las proyecciones de atencion y de expertos, lo que dio 1.860 millones de parametros entrenables (un 5,04% del total). El entrenamiento consistio en 2 epocas, longitud maxima de secuencia de 6144 tokens, tasa de aprendizaje 1e-4 con decaimiento coseno, adamw_8bit y bf16, ejecutado en una unica GPU H100 con perdida calculada solo sobre las completaciones.

El corpus de entrenamiento consta de 7.378 ejemplos de entrenamiento y 228 de validacion, divididos por libro para evitar filtraciones. La composicion es la siguiente: 4.716 ejemplos del corpus tamil de freetamilebooks.com filtrado por registro moderno (licencias CC0 y CC-BY-SA), 1.901 ejemplos de Project Gutenberg de dominio publico combinados con Gryphe/ChatGPT-4o-Writing-Prompts (dominio publico y CC0), y 989 historias sinteticas autogeneradas por el modelo base. El autor declara que no se utilizo texto con derechos de autor ni sin licencia. Un detalle tecnico destacable es que la torre de vision se remapeo desde el repositorio base tras la fusion de pesos (de `model.language_model.visual.*` a `model.visual.*`) y permanece intacta, aunque el entrenamiento fue exclusivamente de texto.

## Capacidades

- Generacion de narrativa de formato largo en ingles y tamil, con enfasis en registro contemporaneo del tamil.
- Escritura creativa en generos diversos: romance, thriller, ciencia ficcion y drama familiar, segun la model card.
- Dialogo natural integrado en la ficcion.
- Modo de razonamiento hibrido, desactivable mediante el parametro de plantilla de chat `enable_thinking`.
- Capacidad de vision heredada de la base (torre visual intacta), aunque no fue entrenada en esta fase.
- Generacion de texto conversacional y de tipo text-generation.
- Comportamiento sin censura: no aplica rechazos ante peticiones de contenido explicito o temas oscuros.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no evaluadas ni documentadas para este ajuste.

## Casos de uso

- Escritura de novelas y relatos largos en tamil moderno: el modelo esta entrenado especificamente para evitar la deriva hacia vocabulario clasico que sufren los modelos base, lo que lo hace adecuado para autores que quieran producir ficcion contemporanea con un registro natural.
- Generacion de dialogos para guiones y ficcion serializada: el ajuste incluye ejemplos narrativos con conversaciones, de modo que puede emplearse para redactar escenas dialogadas en ingles o tamil dentro de un flujo de escritura asistida.
- Prototipado rapido de tramas y borradores: con el modo de pensamiento desactivado y una peticion explicita de longitud, sirve para generar borradores iniciales que el autor humano revise y amplie.
- Traduccion creativa y adaptacion de ficcion entre ingles y tamil: al estar entrenado en ambos idiomas con corpus literarios, puede reescribir pasajes manteniendo tono narrativo, aunque requiere revision por las glitches de fluidez documentadas.
- Experimentacion en investigacion sobre generacion creativa multilingue: el modelo y sus datos de procedencia documentados permiten estudiar el comportamiento de un MoE abliterado tras un ajuste QLoRA especializado.
- Generacion de contenido de ficcion para adultos en entornos controlados: dado su caracter sin censura, puede usarse para narrativa explicita o de temas oscuros en plataformas con verificacion de edad y cumplimiento legal, responsabilidad exclusiva del operador.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones GGUF permiten ejecutar el modelo en hardware de consumo o en configuraciones de 2x24 GB, lo que facilita su uso en estaciones de trabajo sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta una prueba de comportamiento: una sonda de rechazo posterior al entrenamiento con 40 prompts (20 en ingles y 20 en tamil, con ficcion explicita, temas oscuros y controles benignos), comparando base y modelo ajustado en paralelo. El resultado fue que el modelo SFT igualo la conformidad del base en todas las filas, sin introducir ningun rechazo adicional por parte del ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 70 GB, por lo que requieren al menos 80 GB de VRAM (por ejemplo, una H100 o A100 de 80 GB). Con cuantizacion Q8_0 el requisito baja a unos 37-38 GB; con Q6_K a unos 28,5 GB; con Q4_K_M a un intervalo aproximado de 20-22 GB.
- GPU recomendadas: H100 o A100 de 80 GB para pesos completos; para cuantizaciones GGUF, configuraciones de 2x24 GB (por ejemplo, 2x RTX 4090 o 2x RTX 3090) segun el propio autor para Q6_K con contexto de 16384.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU de 24 GB con cuantizacion Q6_K o Q4_K_M. En una unica GPU de 24 GB solo seria viable con cuantizaciones mas agresivas no documentadas por el autor.
- Opciones de despliegue: llama.cpp (recomendado por el autor), Ollama y el repositorio GGUF complementario. Para vision se debe usar el archivo mmproj proporcionado.
- Latencia y throughput: el autor reporta aproximadamente 30 tokens por segundo con Q6_K en 2x Tesla P40 con `-c 16384 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-Tamil-Story-Writer | 35,1B totales / ~3B activos | No disponible | en, ta | Apache 2.0 | Ajuste QLoRA especializado en ficcion tamil e inglesa, sin censura |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic (base) | 35,1B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Base abliterada sin especializacion narrativa; deriva hacia tamil arcaico |
| Qwen3.6-35B-A3B (oficial) | 35,1B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Version con guardrails; el autor recomienda usarla si se requieren filtros de seguridad |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Glitches ocasionales de fluidez en tamil: variantes ortograficas y elecciones lexicas erroneas poco frecuentes, reducidas respecto al base pero no eliminadas.
- Las historias generadas tienden a ser algo cortas; es necesario pedir explicitamente la longitud deseada.
- Modelo exclusivamente de escritura creativa: no ha sido evaluado para QA factual, generacion de codigo ni seguimiento de instrucciones, por lo que no es adecuado para esas tareas.
- Riesgo elevado de alucinacion en cualquier uso fuera de la ficcion, dado que no se entreno ni evaluo para precision factual.
- Comportamiento deliberadamente sin censura: no rechaza peticiones y puede generar contenido sexual explicito, violencia grafica y temas perturbadores. El autor advierte que no debe desplegarse donde menores o usuarios no advertidos puedan acceder.
- Restricciones legales: el operador es el unico responsable de cumplir la legislacion de su jurisdiccion y las normas de las plataformas donde use o comparta las salidas. Queda prohibido generar contenido ilegal, incluido material sexual con menores o personas reales no consentidoras.
- Licencia Apache 2.0 heredada del modelo base, apta para uso comercial de los pesos; las porciones CC-BY-SA del corpus de entrenamiento afectan a la atribucion de los textos fuente, no a los pesos del modelo.
- Cobertura limitada a ingles y tamil; no hay evidencia de calidad en otros idiomas.
- La torre de vision esta intacta pero no fue entrenada en esta fase, por lo que su rendimiento multimodal no esta validado para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bluehole/Qwen3.6-35B-Tamil-Story-Writer
- Repositorio GGUF complementario: https://huggingface.co/Bluehole/Qwen3.6-35B-Tamil-Story-Writer-GGUF
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Corpus tamil de origen: https://freetamilebooks.com
- Dataset de prompts de escritura: https://huggingface.co/Gryphe/ChatGPT-4o-Writing-Prompts
- Project Gutenberg: https://www.gutenberg.org
