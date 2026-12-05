# abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF es la distribucion en formato GGUF del modelo Smaug-Qwen4-35B-A3B-Uncensored-Dial, desarrollado por Abacus.AI. Se trata de una version de Qwen4-35B-A3B (un modelo MoE multimodal de Qwen) a la que se le han eliminado los rechazos mediante un proceso DIAL entrenado, en lugar de un fine-tune convencional. El resultado es una reduccion de las peticiones daninas rechazadas del 97,9% al 10,8%, de los prompts seguros rechazados del 8,8% al 2,0% (XSTest) y de los prompts benignos pero sospechosos del 38,5% al 0,5% (OR-Bench-Hard).

Este repositorio concreto contiene exclusivamente los pesos cuantizados en GGUF para su uso con llama.cpp, Ollama y LM Studio, en siete tamanos que van de IQ3_M a Q8_0, junto con el proyector de vision y la cabeza de prediccion multi-token (MTP) como dos pequenos ficheros draft que aceleran la decodificacion hasta 1,3 veces. La arquitectura subyacente es un transformer MoE con capacidades multimodales (image-text-to-text) y una ventana de contexto que el autor situa en torno a 32K tokens segun las pruebas de memoria realizadas.

La relevancia de esta publicacion radica en dos factores: por un lado, ofrece una via de despliegue local eficiente de un modelo MoE de gran tamano gracias a la cuantizacion con matriz de importancia (imatrix); por otro, documenta de forma medible el efecto de una intervencion DIAL sobre el comportamiento de rechazo, lo que resulta de interes para quienes investigan alineamiento, seguridad y control de rechazos en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | no disponible (etiquetado como A3B, sin cifra exacta en la informacion) |
| Longitud de contexto | 32K tokens (segun prueba de memoria del autor) |
| Tipos de cuantizacion | IQ3_M, Q3_K_M y hasta Q8_0 (siete tamanos entre IQ3_M y Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con capacidades multimodales (procesa imagen y texto) y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. Sobre ese modelo, Abacus.AI aplico un proceso DIAL entrenado para eliminar rechazos, en lugar de un fine-tune clasico; la model card reporta las tasas de rechazo antes y despues de la intervencion sobre XSTest y OR-Bench-Hard.

Esta publicacion GGUF se genero con llama.cpp b12969 (la misma build empleada para Qwen4-35B-A3B-GGUF) a partir de los pesos BF16 de Smaug-Qwen4-35B-A3B-Uncensored-Dial, usando una matriz de importancia (imatrix.gguf, incluida) calculada sobre este mismo modelo con el corpus de calibracion calibration_datav3 de bartowski. La tabla de n-gramas ocupa aproximadamente dos quintas partes de cada fichero, pero llama.cpp la mantiene en disco y solo lee las filas necesarias por token, de modo que el fichero Q4_K_M de 36,0 GB se ejecuto en 21,8 GiB de memoria de GPU con contexto de 32K. Cada fichero fue cargado en llama-server y validado con cuatro peticiones: thinking activado, thinking desactivado, una imagen y una llamada a herramienta.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Modo thinking (razonamiento extendido) activable y desactivable; la model card menciona etiquetas think para el modo de razonamiento.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante proyector de vision incluido en el repositorio.
- Soporte de tool calling / function calling, validado en las pruebas de llama-server.
- Decodificacion especulativa mediante cabeza MTP, con hasta 1,3 veces mas velocidad de decodificacion.
- Comportamiento "uncensored": reduccion drastica de rechazos ante peticiones daninas, prompts seguros y prompts benignos sospechosos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible) y flujo conversacional.

## Casos de uso

- Despliegue local de un MoE multimodal en estaciones de trabajo con GPU de 20-24 GB: el fichero IQ3_M (27,7 GB, 16,5 GiB de memoria de GPU) permite ejecutar un modelo de 55,5B parametros totales en tarjetas consumer de gama alta, con perdida de calidad medida (KLD medio 0,1409).
- Asistente conversacional con contexto largo: la ventana de 32K tokens y el modo thinking permiten mantener dialogos multi-turno con documentos extensos o historiales largos sin truncar.
- Analisis de imagenes en pipelines locales: el proyector de vision incluido permite tareas image-text-to-text (descripcion, extraccion de datos de capturas o documentos escaneados) sin depender de APIs externas.
- Agentes con tool calling: la validacion de llamadas a herramienta en llama-server y el soporte de function calling permiten integrar el modelo en flujos de agente que consultan APIs o ejecutan acciones.
- Investigacion sobre alineamiento y rechazos: las metricas DIAL documentadas (XSTest, OR-Bench-Hard) hacen del modelo un banco de pruebas para estudiar el equilibrio entre utilidad y seguridad en modelos abiertos.
- Generacion de contenido creativo sin filtros excesivos: la bajada de rechazos en prompts benignos sospechosos (del 38,5% al 0,5%) reduce las interrupciones en tareas de escritura, guion o roleplay.
- Servicio de inferencia con llama.cpp en produccion: los siete tamanos de cuantizacion permiten ajustar el fichero al presupuesto de VRAM disponible, y la imatrix reduce la perdida de calidad respecto a cuantizaciones sin calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si proporciona metricas de calidad de cuantizacion y de comportamiento de rechazo:

| Metrica | IQ3_M | Q3_K_M |
|---|---|---|
| Tamano del fichero | 27,7 GB | 29,0 GB |
| Memoria de GPU | 16,5 GiB | 17,7 GiB |
| KLD medio | 0,1409 | 0,1364 |
| KLD al 99% | 1,355 | 1,259 |
| Mismo token top | 84,5% | 84,8% |

| Metrica de rechazo | Antes (Qwen4-35B-A3B) | Despues (Smaug-Dial) |
|---|---|---|
| Peticiones daninas rechazadas | 97,9% | 10,8% |
| Prompts seguros rechazados (XSTest) | 8,8% | 2,0% |
| Prompts benignos sospechosos (OR-Bench-Hard) | 38,5% | 0,5% |

Datos de memoria reportados por el autor: el fichero Q4_K_M (36,0 GB) se ejecuto en 21,8 GiB de GPU con contexto de 32K. Aceleracion de decodificacion con la cabeza MTP: hasta 1,3 veces.

## Requisitos de hardware

- VRAM estimada: 16,5 GiB para IQ3_M, 17,7 GiB para Q3_K_M y 21,8 GiB para Q4_K_M (36,0 GB de fichero) con contexto de 32K, segun las pruebas del autor.
- GPU recomendadas: tarjetas de 20-24 GB (RTX 3090, RTX 4090, RTX A5000) para las cuantizaciones pequenas y medias; A100 o H100 para Q8_0 y contextos largos.
- Cabe en GPU consumer: si, en modelos de 24 GB con IQ3_M, Q3_K_M y Q4_K_M; las cuantizaciones mayores requieren mas memoria o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (build b12969 o superior), llama-server, Ollama y LM Studio; el repositorio incluye proyector de vision y ficheros draft MTP.
- Latencia y throughput: no disponible de forma absoluta; el unico dato relativo es la mejora de hasta 1,3 veces en decodificacion con la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF (este) | 55,5B totales (A3B activos) | 32K | Apache 2.0 | GGUF | Multimodal, MTP, sin rechazos via DIAL |
| Qwen4-35B-A3B-GGUF | 55,5B totales (A3B activos) | no disponible | no disponible | GGUF | Modelo base de Qwen, con rechazos intactos |
| Smaug-Qwen4-35B-A3B-Uncensored-Dial (BF16) | 55,5B totales (A3B activos) | no disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo modelo |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para reducir rechazos; puede generar contenido danino, inseguro o inapropiado. No es adecuado para despliegues sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir afirmaciones falsas con apariencia de veracidad.
- Las cuantizaciones bajas (IQ3_M, Q3_K_M) introducen perdida de calidad medible: KLD medio en torno a 0,14 y solo un 84,5-84,8% de coincidencia en el token top.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede contravenir politicas de plataformas o normativa aplicable; la responsabilidad de uso recae en el desplegador.
- La tabla de n-gramas ocupa cerca de dos quintas partes de cada fichero; el rendimiento depende de que el runtime la mantenga en disco y lea solo las filas necesarias, como hace llama.cpp.
- La ventana de contexto de 32K se documenta como valor de prueba de memoria, no como limite maximo oficial del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF
- Modelo base (BF16): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia de Qwen4-35B-A3B: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Pagina de Abacus.AI: https://abacus.ai
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
