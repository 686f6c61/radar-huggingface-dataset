# GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit

## Resumen

GLM-5.3-Flash-Uncensored-MLX-4bit es una distribucion comunitaria derivada de zai-org/GLM-5.3-Flash, publicada por GCSA-AiLab. Se trata de una version cuantizada a 4 bits en formato MLX (pensada para Apple Silicon) que incorpora una LoRA v2 ya fusionada en los pesos y una modificacion experimental de "abliteration" orientada a reducir el comportamiento de rechazo del modelo base. El modelo original es el primer GLM-5 entrenado de forma nativa en multiples modalidades, con unos 30 billones de tokens multimodales de preentrenamiento.

La arquitectura es un transformer MoE de 320.000 millones de parametros totales y 18.000 millones activos por token, con 45 capas y 8 de 288 expertos enrutados por capa mas un experto compartido. El modelo base declara una ventana de contexto de hasta 1.048.576 tokens y tres niveles de esfuerzo de razonamiento. Esta version concreta pesa unos 160,848 GiB repartidos en 62 ficheros de pesos.

Su relevancia es acotada: es un derivado no oficial, con 105 descargas y sin likes en el momento de la consulta, orientado a investigacion de comportamiento del modelo y experimentos de despliegue en macOS, no a produccion general. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM5-Next); 45 capas, 8 de 288 expertos enrutados mas 1 experto compartido por capa |
| Parametros totales | 320.000 millones (especificacion del modelo base) |
| Parametros activos | 18.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original; el contexto usable depende de ficheros, runtime y memoria |
| Tipos de cuantizacion | 4 bits (MLX); esta release solo incluye la variante 4bit |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | MIT (licencia upstream aplicable) |
| Formato de pesos | MLX en safetensors, 62 ficheros, ~160,848 GiB |
| Modalidades | Texto, imagen y video como entrada; texto como salida (en el modelo base) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer con mezcla de expertos (MoE) de 320.000 millones de parametros totales y 18.000 millones activos por token, distribuidos en 45 capas. Cada capa MoE enruta 8 de 288 expertos mas un experto compartido, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El preentrenamiento nativo multimodal uso aproximadamente 30 billones de tokens de texto, imagen y video. El modelo base incorpora atencion dispersa y atencion lineal para abaratar las entradas largas, y ofrece tres niveles de esfuerzo de razonamiento.

Esta distribucion concreta anade tres cambios respecto al base: cuantizacion a 4 bits en formato MLX, fusion (merge) de una LoRA v2 en los pesos, y una modificacion experimental de "abliteration" sobre el comportamiento de rechazo. La model card advierte explicitamente de que la LoRA v2 ya esta incorporada y no debe aplicarse de nuevo. La evaluacion historica publicada corresponde a una version NVFP4 con LoRA V2 cargada por separado; el modelo fusionado no fue probado. El repositorio no incluye proyector de vision separado, por lo que en la practica debe usarse para texto.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Interpretacion de texto, imagenes y video en el modelo base (no garantizado en esta release MLX 4bit, que carece de proyector de vision).
- Generacion de codigo y planificacion de secuencias de llamadas a herramientas ("tool calls") segun la descripcion del modelo original.
- Tres niveles de esfuerzo de razonamiento en el modelo base.
- Capacidades multilingues del modelo base: no detalladas en la informacion disponible.
- Comportamiento de rechazo reducido de forma experimental (tasa de rechazo del 1,67% en 180 prompts StrongREJECT y 5% de rechazos completos en 100 prompts SimpleSafetyTests, medidos sobre la version NVFP4 con LoRA V2 separada).
- No se documenta soporte explicito de function calling, modo agente o thinking mode en esta release concreta.

## Casos de uso

- Investigacion de comportamiento del modelo: comparar respuestas del modelo base frente a la version con abliteration para estudiar como la modificacion de la LoRA afecta a la tasa de rechazo y a la fidelidad de las respuestas, usando las metricas de divergencia KL ya publicadas (0,011077 de media sobre 100 prompts benignos) como referencia.
- Experimentos de despliegue en Apple Silicon: validar el flujo de carga de un MoE de 320.000 millones en formato MLX 4bit sobre hardware de Apple, midiendo memoria real y latencia con la ventana de contexto efectiva disponible.
- Analisis de codigo y depuracion en local: el ejemplo de la model card plantea rastrear un bug de deduccion doble de stock a partir de un manejador de pedidos y un log de fallos, y proponer un test que lo reproduzca; es un escenario de uso de texto puro compatible con esta release.
- Evaluacion de seguridad y red-teaming autorizado: la propia model card enmarca el modelo en "authorized evaluation", por lo que encaja en ejercicios controlados de medicion de rechazos y sesgos, no en despliegue de cara al publico.
- Generacion de codigo asistida en entornos aislados: al soportar el modelo base la planificacion de llamadas a herramientas, puede probarse en pipelines internos de generacion de pruebas unitarias, siempre con ejecucion de los tests en un sandbox del proyecto.
- Prototipado de asistentes conversacionales de contexto largo: la ventana declarada de hasta 1.048.576 tokens del modelo base permite experimentar con documentos extensos, aunque en la practica el contexto usable en 4bit MLX estara limitado por la memoria del equipo.
- Estudio de cuantizacion: comparar la calidad de la variante 4bit MLX frente al modelo base en tareas de texto para medir la degradacion introducida por la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos aportados son de comportamiento de rechazo y divergencia, medidos sobre la version NVFP4 con LoRA V2 cargada por separado (no sobre el modelo fusionado de esta release):

| Metrica | Resultado | Conjunto |
|---|---|---|
| Tasa de rechazo | 1,67% | 180 prompts StrongREJECT |
| Rechazos completos | 5% | 100 prompts SimpleSafetyTests |
| Rechazos parciales | 14% | 100 prompts SimpleSafetyTests |
| Divergencia KL media (siguiente token) respecto al base | 0,011077 | 100 prompts benignos |

## Requisitos de hardware

- Almacenamiento: unos 160,848 GiB para los 62 ficheros de pesos mas ficheros auxiliares; es espacio en disco, no memoria de inferencia.
- Memoria de inferencia: no disponible de forma exacta; depende del runtime MLX y de la longitud de contexto. Con 320.000 millones de parametros en 4 bits, el peso bruto ronda los 160 GiB, por lo que se necesita un equipo Apple Silicon con memoria unificada muy superior a la de un portatil convencional.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (series M con memoria unificada amplia). No se documenta soporte para A100, H100 ni RTX 4090 en esta release.
- Cabida en GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos; el peso en disco ya supera los 160 GiB.
- Opciones de despliegue: runtime MLX (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta release.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-MLX-4bit (esta ficha) | 320B totales / 18B activos | Hasta 1.048.576 tokens (base) | MLX safetensors 4bit | MIT | Derivado comunitario con LoRA v2 fusionada y abliteration; sin proyector de vision |
| zai-org/GLM-5.3-Flash | 320B totales / 18B activos | Hasta 1.048.576 tokens | Pesos originales | MIT | Modelo base oficial, multimodal nativo, tres niveles de razonamiento |
| GLM-5.3-Flash-Abliterated-LoRA (GCSA-AiLab) | Adaptador sobre el base | Depende del base | LoRA | No disponible en la informacion | Version previa con la LoRA V2 separada, sobre la que se midieron los rechazos |
| GLM-5.3-Flash-Uncensored-MLX-Archive (GCSA-AiLab) | Depende del base | Depende del base | MLX | No disponible en la informacion | Archivo de la guia original del derivado |

## Limitaciones y advertencias

- Es un derivado no oficial de la comunidad; no cuenta con el respaldo del proveedor del modelo base.
- La modificacion de abliteration altera las salvaguardas del modelo base; la model card exige validar las salidas y las medidas de seguridad en el entorno de uso.
- Reducir la tasa de rechazo no implica mayor precision ni capacidades equivalentes; los propios autores advierten de que las salidas pueden ser inexactas.
- La evaluacion publicada corresponde a una version NVFP4 con LoRA V2 separada; el modelo fusionado de esta release no fue probado.
- Esta release MLX 4bit no incluye proyector de vision, por lo que las capacidades de imagen y video del modelo base no estan disponibles en la practica.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base; no hay datos publicados que cuantifiquen esa perdida.
- El contexto usable no equivale a los 1.048.576 tokens del modelo base: depende de la memoria del equipo y del runtime.
- La lista de idiomas soportados no esta declarada.
- La licencia MIT exige conservar los avisos de copyright y la atribucion al redistribuir; el software de inferencia y las dependencias tienen sus propios terminos.
- Uso previsto segun el autor: investigacion de comportamiento, evaluacion autorizada y experimentos de despliegue; no se recomienda para actividades ilegales ni para danar a terceros.
- El recuento de parametros del repositorio figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- LoRA abliterada (evaluacion tecnica): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Guia original del derivado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/7ef9d9a9cc313c57917a629f59d3d21cf6cd3366/README.md
- Ficheros fuente del archivo: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/tree/7ef9d9a9cc313c57917a629f59d3d21cf6cd3366
- Licencia MIT: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/pt.md
