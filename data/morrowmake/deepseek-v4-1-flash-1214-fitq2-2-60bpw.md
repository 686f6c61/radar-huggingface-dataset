# Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw es una cuantización del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` realizada por el usuario Morrowmake con el formato propietario FITQ 2.0, con un peso medio efectivo de 2,60 bits por peso (bpw). El modelo base es un modelo multimodal de DeepSeek con capacidad de entrada imagen-texto y salida de texto, orientado a conversación.

La ficha corresponde a una compresión agresiva pensada para reducir el espacio en disco y la memoria de pesos de un modelo de gran tamaño: el repositorio ocupa 334,22 GB totales en disco según la model card, con 195,41 GB de pesos en GPU (de los cuales 0,34 GB son visión y 26,50 GB corresponden a un drafter MTP) y 138,76 GB en tablas en host. El formato mezcla 14 códigos de cuantización distintos, desde 0,75 bpw hasta 8 bpw, asignando más bits a los tensores más sensibles.

Es relevante ahora porque permite ejecutar una versión comprimida de un modelo de la familia DeepSeek V4.1 en configuraciones de memoria mucho menores que el modelo original, aunque el estado de publicación es parcial: existe un aviso de subida en curso y el autor indica que no se descargue hasta que desaparezca, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (etiqueta de arquitectura `deepseek_v41`; el modelo base es multimodal imagen-texto) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 con códigos fq0p75, fq1, fq1p25, fq1p5, fq1p75, fq2, fq2p5, fq3, fq3p5, fq4, fq5, fq5p5, fq6 y plain8; media de 2,60 bpw; cuantización de activaciones bloque-128 dinámica A8 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (FITQ 2.0, 54 shards) |
| Tamaño en disco | 334,22 GB |
| Pesos de texto en GPU | 168,56 GB |
| Pesos totales en GPU | 195,41 GB (0,34 GB visión + 26,50 GB drafter MTP) |
| Tablas en host | 138,76 GB (packedrow fq6) |
| Compatibilidad nativa TP | TP=1 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la información proporcionada más allá de la etiqueta `deepseek_v41` y del hecho de que es un modelo multimodal con pipeline `image-text-to-text`. Tampoco hay datos sobre número de parámetros, ventana de contexto, composición del dataset de entrenamiento ni técnicas de alineación como RLHF o DPO.

La innovación destacable documentada es el esquema de cuantización FITQ 2.0. El autor reporta una asignación no uniforme de bits por tensor: los bloques más sensibles reciben 3,00 bpw (34,8% de los pesos) o 2,50 bpw (36,1%), mientras que un pequeño porcentaje se mantiene en precisión más alta (plain8 en el 0,4%, fq6 en el 0,5%) y un 16,3% se comprime por debajo de 2,50 bpw. La model card incluye también un drafter MTP de 26,50 GB, lo que sugiere decodificación especulativa con predicción multi-token, aunque no se detalla su funcionamiento. La verificación de integridad se realiza con la herramienta `fitq verify .`.

## Capacidades

- Generación de texto conversacional (`conversational` si se cumplen las etiquetas del repositorio).
- Entrada multimodal imagen-texto (`image-text-to-text`), con un componente de visión de 0,34 GB en los pesos reportados.
- Compatibilidad con el formato safetensors mediante la herramienta FITQ del autor.
- Decodificación especulativa mediante el drafter MTP incluido (26,50 GB), según los datos de la model card.
- No hay información disponible sobre: razonamiento explícito, modo de etiquetas think, tool calling, uso como agente, capacidades de código, matemáticas o audio.
- Idiomas soportados: no disponibles.

## Casos de uso

- Prototipado de aplicaciones multimodales en una sola GPU: el paquete reduce el peso en GPU a 195,41 GB frente al modelo sin cuantizar, lo que permite desplegar en nodos con memoria agregada inferior y sin tensor parallelism (TP=1 nativo).
- Pruebas de inferencia con decodificación especulativa: el drafter MTP incluido en el repositorio permite evaluar ganancias de latencia frente a la decodificación autoregresiva directa en el mismo entorno.
- Despliegue con memoria heterogénea GPU/host: las tablas empaquetadas fq6 (138,76 GB) se mantienen en host, un patrón compatible con entornos que combinan VRAM y RAM del sistema para modelos de gran tamaño.
- Evaluación de calidad de cuantización agresiva en investigación: el repositorio documenta la distribución exacta de bits por tensor, lo que permite comparar el impacto de cada nivel de bpw frente al modelo base sin cuantizar.
- Pipeline de visión y texto en entornos académicos: la licencia MIT y el tamaño reducido respecto al base facilitan el uso en experimentos de investigación; no hay datos de benchmarks publicados en la información disponible para justificar un caso de producción.
- Validación de integridad y reproducibilidad de artefactos: la herramienta `fitq verify` permite auditar los 54 shards antes de su uso en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 195,41 GB de pesos en GPU según la model card (168,56 GB de texto + 26,50 GB de drafter MTP + 0,34 GB de visión), más overhead de activaciones, cuya cuantización dinámica de bloque-128 A8 no viene con cifras de memoria adicional documentadas.
- RAM del host: 138,76 GB para las tablas `packedrow (fq6)`.
- Almacenamiento: 334,22 GB en disco (54 shards) para el repositorio completo; el autor indica que la subida total prevista era de aproximadamente 359 GB y que no se descargue hasta que finalice.
- GPU recomendadas: no disponibles. No hay información sobre modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no parece viable en GPU de consumo individual, dado que solo los pesos en GPU suman 195,41 GB; no se indica soporte para dividir la carga entre varias GPUs de consumo.
- Opciones de despliegue: la model card solo documenta la herramienta FITQ (`fitq verify .`) y el repositorio en GitHub `Morrowmake/fitq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato FITQ 2.0 no es safetensors estándar para carga directa en esos motores.
- Latencia y throughput estimados: no disponibles.
- Compatibilidad nativa con tensor parallelism: TP=1 según la model card.

## Comparativa con modelos similares

| Modelo | Licencia | Contexto | Tamaño en disco | Acceso | Notas |
|---|---|---|---|---|---|
| Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw | MIT | No disponible | 334,22 GB | Público, sin descargas ni likes en la consulta | Cuantización FITQ 2.0, 195,41 GB en GPU, TP=1 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base model) | No disponible en esta ficha | No disponible | No disponible | Máximo centro de referencia | Modelo base sin cuantizar según la model card |
| No disponible | — | — | — | — | No hay información sobre otras alternativas en la información proporcionada |

## Limitaciones y advertencias

- Repositorio en estado de subida: la model card indica explícitamente "Upload in progress" y pide esperar a que desaparezca el aviso antes de descargar; el tamaño del repositorio (198,2 GB) no coincide con el tamaño total declarado (334,22 GB), por lo que la descarga puede estar incompleta.
- Sin benchmarks: no hay datos publicados comparando esta cuantización con el modelo base; el impacto de la compresión a 2,60 bpw sobre la calidad no está medido en la información disponible.
- Formato no estándar: FITQ 2.0 no es un formato safetensors estándar y requiere la herramienta específica del autor (`fitq`) para verificar y cargar; no se documenta compatibilidad con motores de inferencia habituales.
- Sin datos de idiomas ni de sesgos: la ficha del repositorio marca idiomas como no disponibles, por lo que no se puede verificar cobertura lingüística ni riesgos de sesgo.
- Riesgo de alucinación: sin evaluación publicada, no hay medición del efecto de la cuantización en la fiabilidad factual.
- Licencia MIT en los metadatos del repositorio, pero el modelo base se distribuye desde el repositorio de DeepSeek con su propia licencia no verificada en esta ficha; conviene revisar la licencia del modelo base antes de un uso comercial.
- Sin restricciones de uso adicionales documentadas en la model card.
- Sin información sobre funcionamiento en producción: no hay latencia, throughput ni consumo de memoria en activaciones documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio FITQ: https://github.com/Morrowmake/fitq
