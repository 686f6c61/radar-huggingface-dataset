# experimentalmachines/Qwen2.5-0.5B-Instruct-q8kv-ExecuTorch

## Resumen

Qwen2.5-0.5B-Instruct-q8kv-ExecuTorch es una version cuantizada de Qwen/Qwen2.5-0.5B-Instruct (revision `7ae557604adf`) empaquetada en el formato `.pte` de ExecuTorch y optimizada para ejecucion en CPU mediante el backend XNNPACK, con el cache KV almacenado en 8 bits en lugar de 32. La publica el usuario experimentalmachines y resuelve el problema de llevar un modelo de lenguaje conversacional de 0,5B de parametros a dispositivos Android de forma eficiente en memoria y velocidad de generacion.

La innovacion principal es el cache KV de 8 bits, que reduce el ancho de la cache por token a la cuarta parte respecto a la version de 32 bits, lo que permite mantener ventanas de contexto largas sin disparar el consumo de memoria. El modelo base Qwen2.5-0.5B-Instruct es un transformer denso de 0,5B de parametros con contexto nativo de 32.768 tokens; aqui se ofrecen cinco variantes compiladas con ventanas fijas (2k, 4k, 8k, 16k y 32k) de entre 0,42 y 0,45 GB cada una.

Es relevante ahora porque la inferencia local en movil sin GPU dedicada sigue siendo un cuello de botella, y esta publicacion muestra una receta completa (cuantizacion 4-bit de pesos GPTQ + cache KV int8 + kernels XNNPACK) con artefactos listos para integrar en apps Android mediante las librerias openweights o ExecuServe. Conviene advertir que el autor declara que estos ficheros no superan su comprobacion de calidad (6 de 9 aciertos frente a 9 de 9 de la version de cache en 32 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), ejecutado en ExecuTorch con backend XNNPACK |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens segun la variante `.pte` |
| Tipos de cuantizacion | Pesos 4 bits GPTQ (esquema 8da4w); cache KV en 8 bits (`q8kv`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (upstream Qwen/Qwen2.5-0.5B-Instruct) |
| Formato de pesos | `.pte` de ExecuTorch (kernels XNNPACK) |
| Libreria | executorch |
| Tamanio del repositorio | 2,1 GB |
| Version minima de ExecuTorch | 1.5.1 (requiere `llama::custom_quantized_sdpa` y kernels cuantizados) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada de Qwen/Qwen2.5-0.5B-Instruct, un transformer denso de 0,5B de parametros con atencion estandar por cabezas. No se ha reentrenado: los pesos de 4 bits empleados son exactamente los de la publicacion previa del mismo autor con cache de 32 bits, experimentalmachines/Qwen2.5-0.5B-Instruct-ExecuTorch, generados con cuantizacion GPTQ en el esquema 8da4w (8 bits de activaciones, 4 bits de pesos). El cambio tecnico consiste en fijar el ancho de la cache KV a 8 bits directamente dentro de cada fichero `.pte`, de modo que la ventana maxima queda determinada por el fichero elegido (2k a 32k tokens) y no es configurable en tiempo de ejecucion.

Cada `.pte` esta compilado para CPU con el backend XNNPACK y usa el op personalizado `llama::custom_quantized_sdpa` de ExecuTorch 1.5.1+, junto con los kernels cuantizados de la libreria. El autor indica que cinco de sus ficheros con cache de 8 bits, procedentes de cinco familias de modelos, tambien se ejecutaron correctamente en ExecuTorch 1.6.0 y 1.7.0 sobre x86. No se dispone de datos sobre el conjunto de datos, el numero de tokens de entrenamiento, ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato instruct mediante plantilla de chat heredada de Qwen2.5-Instruct.
- Ejecucion local en dispositivo (movil Android y x86) mediante ExecuTorch y XNNPACK, sin GPU dedicada.
- Cache KV de 8 bits: reduce el ancho de la cache por token y habilita ventanas de hasta 32.768 tokens dentro de un fichero de 0,45 GB.
- Ventana de contexto seleccionable por fichero: 2.048, 4.096, 8.192, 16.384 o 32.768 tokens.
- Soporte de tool calling: el autor evalua la fidelidad frente al original con prompts de llamada a herramientas.
- Integracion con las apps openweights y ExecuServe para Android (nombre corto `-q8kv`).
- Capacidades multilingues: no disponibles en la informacion proporcionada para esta derivacion; el modelo base es multilingue segun Qwen, pero no hay listado explicitado aqui.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional offline en Android: los ficheros de 0,42 GB y la cache KV de 8 bits permiten mantener una conversacion multi-turno de miles de tokens en telefono sin conexion a red, usando la variante de 4k u 8k segun la memoria libre del dispositivo.
- Autocompletado y reescritura de notas en aplicaciones de productividad movil: el modelo de 0,5B es lo bastante pequeno para responder en el mismo hilo de la UI mientras el usuario edita, y la cuantizacion 4-bit mantiene el consumo de memoria acotado.
- Clasificacion y enrutado de intenciones en entrada de voz: con el fichero de 2k, un asistente puede clasificar la intencion del usuario y decidir si debe invocar una app del sistema, sin salir del dispositivo.
- Generacion de respuestas sugeridas en clientes de correo y mensajeria local: el prompt contiene el hilo reciente y la salida se limita a una frase corta; la variante de 8k cubre hilos con varias contestaciones citadas.
- Agentes de un solo paso con llamada a herramientas locales (calendario, contactos, archivos): el autor ha construido los ficheros y comprobado su comportamiento con prompts de tool calling, de modo que es un escenario directamente alineado con la evaluacion realizada.
- Demostraciones y pruebas de concepto de inferencia on-device en Android: empaquetar un `.pte` con las apps ExecuServe u openweights permite prototipar integraciones en movil sin necesidad de infraestructura de servidor.
- Procesamiento de documentos largos en movil (resumenes o extraccion de campos de 8k-16k tokens): las variantes de 16k y 32k aumentan la ventana a cambio de un fichero de 0,43-0,45 GB, lo que sigue siendo viable en gama media-alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta unicamente estas medidas y controles cualitativos:

| Medida | Resultado |
|---|---|
| Aciertos en la comprobacion de calidad (primer token igual al modelo original) | 6 de 9 prompts en todas las variantes `q8kv` |
| Aciertos de la version con cache de 32 bits | 9 de 9 |
| Velocidad de escritura de respuestas frente a cache de 32 bits | 1,2 a 3,4 veces mas rapida con la ventana casi llena (estudio del autor sobre otros cuatro modelos) |
| Memoria | Menor que la version de cache de 32 bits |
| Tiempo de lectura de prompt | Aproximadamente igual o ligeramente menor |
| Medicion en telefono | No realizada |

## Requisitos de hardware

- Inferencia sobre CPU: los ficheros estan compilados para CPU (XNNPACK), no requieren GPU.
- Almacenamiento por fichero: 0,42 GB (ventanas de 2k, 4k y 8k), 0,43 GB (16k) y 0,45 GB (32k); el repositorio completo ocupa 2,1 GB.
- Memoria en tiempo de ejecucion: no se publica una cifra de RAM pico; el autor indica solo que el uso de memoria es menor que con la cache de 32 bits.
- GPU recomendadas: no aplicable (backend CPU); no hay datos de ejecucion sobre GPU en la informacion disponible.
- Cabe en cualquier telefono Android moderno en terminos de almacenamiento; la idoneidad en gama baja depende de la RAM, que no se detalla.
- Plataformas verificadas: x86 con ExecuTorch 1.5.1; tambien se ejecutaron cinco ficheros comparables en las versiones 1.6.0 y 1.7.0. No se ha medido en telefono.
- Opciones de despliegue: ExecuTorch (version 1.5.1 o superior) con los kernels LLM cuantizados, la app Android openweights y la app Android ExecuServe (nombre corto del modelo terminado en `-q8kv`).
- Latencia y throughput: no disponibles (no cronometrados en telefono).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| experimentalmachines/Qwen2.5-0.5B-Instruct-q8kv-ExecuTorch (este) | 0,5B, pesos 4-bit GPTQ | 2k-32k segun fichero | `.pte` (ExecuTorch, XNNPACK) | Apache 2.0 | Cache KV int8; 6 de 9 aciertos en la comprobacion del autor; escritura 1,2-3,4x mas rapida que la version de cache 32 bits |
| experimentalmachines/Qwen2.5-0.5B-Instruct-ExecuTorch | 0,5B, pesos 4-bit GPTQ | no disponible | `.pte` (ExecuTorch) | Apache 2.0 | Cache KV en 32 bits; 9 de 9 aciertos, recomendado por el autor como opcion mas segura |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (modelo base) | safetensors | Apache 2.0 | Modelo original en precision completa, pensado para servidor/GPU, no para movil con ExecuTorch |

No se dispone en la informacion proporcionada de otros modelos comparables del mismo autor ni de terceros con cache KV de 8 bits en ExecuTorch.

## Limitaciones y advertencias

- Los ficheros no superan la comprobacion de calidad del autor: 6 de 9 prompts reproducen el primer token del original en la prueba de tool calling. La version con cache de 32 bits (9 de 9) es la opcion recomendada por el propio autor.
- La comparacion de calidad frente a la cache de 32 bits es limitada: solo unos pocos prompts de tool calling; no se ha ejecutado una comparacion mas amplia.
- La ventana de contexto es fija por fichero: el ancho de la cache esta compilado en cada `.pte` y la maxima (32k) implica un fichero de 0,45 GB.
- Las versiones de ExecuTorch anteriores a 1.5.1 no son compatibles; se necesitan los ops personalizados `llama::custom_quantized_sdpa` y los kernels cuantizados.
- No hay medidas de latencia ni de memoria pico en telefono: el rendimiento movil es una extrapolacion basada en el estudio del autor sobre otros cuatro modelos.
- Riesgo de alucinacion y sesgos del modelo base Qwen2.5-0.5B-Instruct no documentados aqui; se heredan de un modelo de 0,5B, por lo que la fidelidad factual en tareas complejas es baja.
- Idiomas soportados no explicitados en esta publicacion; el comportamiento fuera de los idiomas del base no esta verificado.
- Repositorio con 0 descargas y 0 likes en el momento de la recogida de datos: sin validacion externa de la comunidad.
- Licencia Apache 2.0 del upstream, incluida sin cambios; uso comercial permitido segun esos terminos, sin restricciones adicionales indicadas por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/experimentalmachines/Qwen2.5-0.5B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Revision del modelo base citada: `7ae557604adf`
- Version con cache KV de 32 bits: https://huggingface.co/experimentalmachines/Qwen2.5-0.5B-Instruct-ExecuTorch
- Estudio del autor sobre cache KV: https://experimentalmachines.org/experiments/kv-cache-apps/
- App Android openweights: https://github.com/alpharomercoma/openweights
- App Android ExecuServe: no disponible (citada por el autor sin enlace)
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
