# Compactbot/recurrent-context-causal-lab

## Resumen

`Compactbot/recurrent-context-causal-lab` es un experimento de investigación a escala muy reducida publicado en Hugging Face por el usuario Compactbot. No es un modelo listo para producción ni un modelo conversacional: es un artefacto de laboratorio que compara dos variantes arquitectónicas (recurrencia en profundidad frente a apilamiento de capas) bajo dos longitudes de contexto (64 y 256 tokens) sobre la tarea de predicción del siguiente token a nivel de byte con el corpus TinyStories.

El objetivo declarado del experimento es comprobar si la profundidad recurrente amplifica el beneficio de un contexto más largo a escala mínima. Los resultados registrados muestran perplejidades de validación de entre 6,08 y 9,70 según configuración, con ventaja de las variantes recurrentes sobre las apiladas en ambas longitudes de contexto. El propio autor advierte que se trata de evidencia exploratoria, no de una prueba de beneficio arquitectónico.

Los modelos tienen entre 1,39 y 1,45 millones de parámetros, vocabulario de 256 tokens (byte-level), dimensión 256 y cuatro cabezas de atención. La model card no proporciona información sobre licencia, idiomas soportados ni pipeline de Hugging Face, y no se ha publicado ningún resultado de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con dos variantes: profundidad recurrente (recurrent) y apilamiento de capas (stacked); atención causal, d_model 256, 4 cabezas |
| Parametros totales | 1.397.504 (recurrent_ctx64); 1.446.656 (recurrent_ctx256); 1.402.880 (stacked_ctx64); 1.452.032 (stacked_ctx256) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 o 256 tokens segun configuracion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado a nivel de byte sobre TinyStories, sin declaracion de idiomas) |
| Licencia | No disponible |
| Formato de pesos | No disponible en la model card |

## Arquitectura y entrenamiento

Se trata de un transformer causal a nivel de byte con vocabulario de 256 tokens y embeddings de token atados (tied token embeddings). La dimensión del modelo es 256 con cuatro cabezas de atención. La innovación que se estudia es la profundidad recurrente: en lugar de apilar capas independientes, se aplica un bloque recurrente cuatro veces. La anchura feed-forward recurrente es de 2048 y la anchura apilada es de 128, ajustadas para aproximar un emparejamiento de parámetros entre variantes, no para igualar arquitecturas idénticas.

El entrenamiento usa TinyStories con predicción del siguiente token a nivel de byte, una partición contigua 95/5 de datos crudos, con topes de 50 millones de bytes de entrenamiento y 2 millones de validación. Se realizaron 2000 actualizaciones con AdamW, tamaño de lote 32, tasa de aprendizaje 0,0003 y semilla 42. Las condiciones de contexto procesaron distintos volúmenes de tokens de entrenamiento (4.096.000 posiciones para contexto 64 y 16.384.000 para contexto 256). La validación se ejecuta en modo eval sin gradientes. El autor indica que hubo una comprobación de corrección previa (alineación de objetivos, atención causal, gradientes, memoria y recarga de checkpoint) y que la ejecución registrada terminó con código 0 en 61,64 segundos. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Predicción del siguiente token a nivel de byte sobre texto estilo TinyStories.
- Generación de texto muy limitada y de dominio restringido (narrativa infantil simple en el corpus de entrenamiento).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No hay capacidades multilingües declaradas.
- No hay modo thinking, visión ni audio.
- El artefacto está pensado para reproducir un experimento comparativo, no para inferencia de usuario final.

## Casos de uso

- Reproducción de experimentos de investigación: sirve para replicar la comparación recurrente frente a apilado con la semilla y los hiperparámetros documentados, verificando los hashes SHA-256 de código y resultados.
- Estudio de interacción entre profundidad recurrente y longitud de contexto: permite analizar a escala mínima si la recurrencia modifica la curva de perplejidad al pasar de 64 a 256 tokens.
- Docencia sobre arquitecturas transformer: el tamaño de 1,4 M de parámetros y el entrenamiento en 61 segundos lo hacen apto para demostraciones en aula o laboratorio.
- Pruebas de infraestructura de entrenamiento: útil como caso de prueba de pipelines de entrenamiento, checkpoints y validación en modo eval sin gradientes.
- Análisis metodológico de diseño experimental: la model card documenta explícitamente los defectos del diseño (distinto número de tokens de entrenamiento, una sola semilla, anchuras feed-forward no idénticas), lo que lo convierte en material para discutir buenas prácticas.
- Base para experimentos de seguimiento: el propio autor propone igualar la exposición a tokens de entrenamiento, evaluar todas las condiciones sobre un conjunto objetivo idéntico y usar múltiples semillas con intervalos de confianza.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de validación del propio experimento:

| Configuracion | Parametros | Contexto | Posiciones de token de entrenamiento | Perdida de validacion final | Perplejidad de validacion final |
|---|---:|---:|---:|---:|---:|
| recurrent_ctx64 | 1.397.504 | 64 | 4.096.000 | 1,80549 | 6,08295 |
| recurrent_ctx256 | 1.446.656 | 256 | 16.384.000 | 2,23559 | 9,35204 |
| stacked_ctx64 | 1.402.880 | 64 | 4.096.000 | 1,92167 | 6,83238 |
| stacked_ctx256 | 1.452.032 | 256 | 16.384.000 | 2,27253 | 9,70391 |

La ventaja en perplejidad de recurrente menos apilado fue de aproximadamente 0,749 con contexto 64 y 0,352 con contexto 256. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para cualquiera de las cuatro variantes (1,4 M de parámetros); no se especifican requisitos oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en entornos sin GPU.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato de pesos no está indicado en la model card.
- Latencia y throughput: no disponibles. El autor aclara que no se implica ninguna evaluación de velocidad de inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (experimentos de profundidad recurrente a escala de 1,4 M de parámetros sobre TinyStories). Cualquier comparación con modelos de producción sería metodológicamente inadecuada por diferencias de escala, datos y objetivo.

## Limitaciones y advertencias

- Evidencia exploratoria, no prueba de beneficio arquitectónico ni de interacción recurrencia × contexto, según el propio autor.
- Las condiciones de contexto procesaron distinto número de tokens de entrenamiento (4.096.000 frente a 16.384.000), lo que confunde la comparación.
- Las variantes recurrente y apilada usan anchuras feed-forward diferentes (2048 frente a 128) para aproximar emparejamiento de parámetros, no arquitecturas idénticas.
- La semilla se inicializó una sola vez y no se reinició por configuración; solo se probó una semilla.
- Las medias de validación son promedios no ponderados de pérdidas por lote, por lo que el último lote parcial puede influir de forma desproporcionada.
- Los resultados no causal de la versión v3 previa son inválidos por fuga de tokens futuros, según el autor.
- No se implica evaluación de velocidad de inferencia ni de calidad general.
- Licencia no disponible: no puede asumirse uso comercial.
- Riesgo de alucinación y sesgos: no evaluados; el modelo no está destinado a uso conversacional ni a producción.
- Idiomas soportados no declarados; el entrenamiento a nivel de byte sobre TinyStories no garantiza competencia lingüística general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Compactbot/recurrent-context-causal-lab
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
