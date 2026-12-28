# EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE

## Resumen

NemoChonk-Flash 422B-A24B-Preview-TrellisMX-FLARE es un paquete de despliegue listo para ejecutar del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicado por el usuario EspenJD. No se trata de un modelo nuevo, sino de una distribucion cuantizada y compilada que incluye pesos cuantizados, kernels compilados, grafos CUDA y el servidor Flare en un unico directorio, con el objetivo de eliminar la dependencia de Python, PyTorch y el toolkit CUDA en el entorno de ejecucion.

El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) con 422.000 millones de parametros totales y 24.000 millones activos por token, orientado a tareas de imagen-texto (pipeline `image-text-to-text`) y con soporte declarado de decodificacion especulativa, tensor parallelism y vision. La cuantizacion TrellisMX reduce el peso total a unos 178 GB para el unico revision publicada (`gb202-tp2`).

Su relevancia inmediata es practica: demuestra un flujo de inferencia de un MoE de 422B en dos GPU de estacion de trabajo (RTX PRO 6000 Blackwell de 96 GB cada una) con una cache KV declarada de 1,57 millones de tokens, y publica mediciones de velocidad y de divergencia KL frente al modelo original. El formato, sin embargo, no es compatible con Transformers, vLLM, SGLang ni llama.cpp, lo que limita su adopcion fuera del runtime Flare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 422.000 millones (422B) |
| Parametros activos | 24.000 millones (24B) |
| Longitud de contexto | No disponible como limite nominal del modelo; la cache KV del paquete `gb202-tp2` soporta 1,57 millones de tokens, mas 0,26 millones adicionales mientras no se esta leyendo un prompt |
| Tipos de cuantizacion | TrellisMX (cuantizacion propietaria del autor); pesos cuantizados previos al build en el repo `EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX` |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other", 2026, Mistral) |
| Formato de pesos | Paquete compilado propietario para el runtime Flare/HyperFlare (no safetensors estandar ni GGUF); revision `gb202-tp2`, 178 GB |
| Pipeline | image-text-to-text (vision) |
| Tamano del repositorio | 179,3 GB |
| Revision disponible | `gb202-tp2` (Linux x86-64, 2 x RTX PRO 6000 Blackwell 96 GB) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de 422B parametros totales y 24B activos, lo que situa el coste computacional por token en el orden de un modelo denso de 24B mientras conserva la capacidad de representacion de un modelo de 422B. El pipeline declarado es `image-text-to-text`, por lo que el modelo procesa entradas multimodales de imagen y texto.

La ficha del paquete no aporta datos sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta en la informacion disponible ninguna innovacion de atencion (attention linear, SSM o hibridos). Lo que si se documenta es la innovacion del propio paquete de despliegue: cuantizacion TrellisMX, kernels compilados, grafos CUDA, decodificacion especulativa con un drafter activado por defecto, tensor parallelism sobre dos GPU y un servidor Flare incluido en el directorio. El autor indica que el programa oficial Flare 0.8.0 ejecuta el paquete con la misma calidad y velocidad.

## Capacidades

- Generacion de texto y razonamiento de alto esfuerzo: el autor reporta 179 aciertos de 200 problemas dificiles (AIME 2026, HMMT February 2026, MathArena Apex, ArXivMath September 2026, GPQA Diamond y tareas duras de AtCoder en LiveCodeBench), frente a 177 del modelo original servido en la API de Mistral.
- Matematicas: 97,9 % en GSM8K sobre los 1.319 problemas completos con temperatura 0 (intervalo del 95 %: 96,9 a 98,5 %).
- Tool calling / function calling: 95 de 100 puntos en 92 escenarios de `tool-eval-bench`.
- Razonamiento sobre contexto muy largo: recuperacion de cinco codigos ocultos en textos de 107K, 231K, 562K y 945K tokens, con todos encontrados en un build anterior de los mismos pesos; y 500 de 500 aciertos en una prueba de tres hechos y una suma sobre un texto de 8K tokens.
- Capacidades multimodales: el pipeline es `image-text-to-text` y la etiqueta `vision` esta presente en el modelo.
- Decodificacion especulativa: drafter activado, con mejor tasa de acierto en codigo que en texto general.
- Generacion de codigo: una peticion que genero una pagina web de 55.000 tokens alcanzo 171 tokens por segundo.
- Multilingue: no disponible (no se declaran idiomas soportados).
- Modo de razonamiento: el autor menciona "high reasoning effort" en la evaluacion de los 200 problemas, pero no se detalla el mecanismo en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: con una cache KV de 1,57 millones de tokens, el modelo puede mantener conversaciones multi-turno e hilos de soporte con historial muy extenso sin truncar, y el rendimiento medido se mantiene estable de 121 tokens por segundo con contexto vacio a 122 con 128K de contexto por peticion.
- Generacion de codigo en produccion: el paquete soporta tool calling (95/100 en `tool-eval-bench`) y decodificacion especulativa afinada para codigo, lo que permite integrarlo en pipelines de CI/CD para generacion de parches, revision de diffs y generacion de paginas o componentes completos a 171 tokens por segundo en el caso medido.
- Analisis de documentos extensos: la recuperacion verificada de codigos ocultos en textos de hasta 945K tokens lo hace adecuado para auditoria de contratos, extraccion de datos de expedientes largos y busqueda de hechos enterrados en corpus de cientos de miles de tokens.
- Razonamiento matematico y cientifico asistido: el 97,9 % en GSM8K y los 179/200 en problemas de competicion (AIME, HMMT, GPQA Diamond) lo situan como candidato para tutoria matematica, verificacion de derivaciones y resolucion de problemas de nivel olimpiada.
- Procesamiento multimodal de imagen y texto: al declarar el pipeline `image-text-to-text`, sirve para extraccion de informacion de capturas, documentos escaneados y diagramas combinados con texto de contexto largo.
- Evaluacion de modelos y destilacion de datos sinteticos: la cercania al modelo original medida en divergencia KL (0,013 de media en respuestas de chat) permite usar este paquete como sustituto economico del modelo original en la generacion de datasets de entrenamiento o en la comparacion de respuestas.
- Servicio de inferencia on-premise en estacion de trabajo: el paquete se ejecuta en dos RTX PRO 6000 Blackwell de 96 GB sin Python ni PyTorch, lo que simplifica el despliegue en entornos con requisitos de aislamiento de dependencias.

## Benchmarks y rendimiento

Calidad frente al modelo original:

| Prueba | Resultado |
|---|---|
| Divergencia KL en respuestas de 101 chats (4.017 posiciones) | 0,013 de media, 0,002 de mediana |
| Mismo token mas probable y mismo texto que el original | 95,8 % |
| Divergencia KL en documentos planos (2.400 posiciones, media de tres ejecuciones) | 0,041 |
| Divergencia KL en texto que el modelo solo lee dentro de un chat, como mensajes de usuario (809 posiciones) | 0,37 de media, 0,03 de mediana |
| 200 problemas dificiles (high reasoning effort, temperatura 1) | 179 aciertos frente a 177 del original en la API de Mistral |
| GSM8K, 1.319 problemas, temperatura 0 | 97,9 % (intervalo del 95 %: 96,9 a 98,5 %) |
| Tool calls, 92 escenarios (`tool-eval-bench`) | 95 de 100 puntos |
| Tres hechos y una suma sobre texto de 8K tokens, 500 veces | 500 de 500 aciertos |
| Cinco codigos ocultos en textos de 107K, 231K, 562K y 945K tokens (build anterior) | todos encontrados |

Composicion de los 200 problemas: AIME 2026 (30), HMMT February 2026 (33), MathArena Apex (17), ArXivMath September 2026 (20), GPQA Diamond (60) y tareas duras de AtCoder en LiveCodeBench (40). La diferencia frente al original es de +1,0 puntos con un intervalo del 95 % de -1,5 a +4,0. El autor advierte que el original no se ejecuto en GSM8K ni en la prueba de herramientas, y que las respuestas de chat para la divergencia KL se escribieron con una version anterior de la cuantizacion.

Velocidad medida en una Workstation Edition (450 W) y una Max-Q (325 W), tokens por segundo sumando todas las peticiones:

| Contexto por peticion | 1 peticion | 4 peticiones | 8 peticiones |
|---:|---:|---:|---:|
| vacio | 121 | 434 | 640 |
| 16K | 120 | 387 | 585 |
| 64K | 121 | 360 | 512 |
| 128K | 122 | 355 | 556 |

Lectura de prompts: unos 8.000 tokens por segundo; 64K tokens tardan 8 segundos y 128K tokens tardan 16 segundos.

## Requisitos de hardware

- VRAM estimada: el revision `gb202-tp2` ocupa 178 GB y esta pensado para 2 x RTX PRO 6000 Blackwell de 96 GB (192 GB agregados). La cache KV declarada es de 1,57 millones de tokens, mas 0,26 millones adicionales mientras no se lee un prompt.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB en configuracion de dos tarjetas con tensor parallelism. El autor indica que se probo una Workstation Edition junto con una Max-Q y que dos tarjetas identicas no se han probado todavia.
- Cabe en consumer GPU: no. El peso del paquete (178 GB) excede la VRAM de cualquier GPU de consumo, incluidas las de 24 GB y 32 GB.
- Opciones de despliegue: unicamente el runtime Flare/HyperFlare incluido en el paquete o el programa oficial Flare 0.8.0. Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato. Los pesos cuantizados antes del build estan en el repositorio `EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX`.
- Latencia y throughput: 121 tokens por segundo con una peticion y contexto vacio, hasta 640 tokens por segundo con 8 peticiones; la lectura de prompts se hace a unos 8.000 tokens por segundo. Con decodificacion especulativa activada, una generacion de codigo de 55.000 tokens alcanzo 171 tokens por segundo.
- Requisitos de software: Linux x86-64, sin necesidad de Python, PyTorch ni CUDA toolkit segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash 422B-A24B-Preview-TrellisMX-FLARE (este paquete) | 422B totales / 24B activos | Cache KV de 1,57M tokens en `gb202-tp2` | GSM8K 97,9 %; 179/200 en problemas dificiles; KL 0,013 frente al original | Mistral 5 Ecosystem Open-Weight License | Revision `gb202-tp2` en Hugging Face; solo runtime Flare |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B totales / 24B activos | No disponible en la informacion proporcionada | 177/200 en los mismos 200 problemas en la API de Mistral | Mistral 5 Ecosystem Open-Weight License | Hugging Face y API de Mistral |
| EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX (pesos cuantizados previos al build) | 422B totales / 24B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otros modelos MoE de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de modelos comparables de otros autores, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Formato cerrado: Transformers, vLLM, SGLang y llama.cpp no pueden cargar este paquete; la unica via de ejecucion es el runtime Flare/HyperFlare. Esto excluye el paquete de la mayoria de stacks de produccion habituales.
- Hardware muy especifico: requiere Linux x86-64 y dos RTX PRO 6000 Blackwell de 96 GB en la revision publicada; no hay revisiones para otras configuraciones y las dos tarjetas identicas no se han probado.
- Divergencia KL elevada en texto de usuario: 0,37 de media (0,03 de mediana) en posiciones de mensajes de usuario dentro de un chat, frente a 0,013 en respuestas de chat. El comportamiento del modelo puede diferir mas del original al procesar entradas del usuario.
- Evaluaciones parciales: el modelo original no se ejecuto en GSM8K ni en `tool-eval-bench`, por lo que esas cifras no tienen comparacion directa con el original. Las respuestas de chat para la divergencia KL proceden de una version anterior de la cuantizacion.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige leer la seccion 2 antes de usar el modelo; los negocios de modelo-como-servicio y las empresas con mas de 1.000 millones de dolares de ingresos en 12 meses necesitan una licencia separada de Mistral.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica, por lo que el rendimiento fuera del ingles no esta verificado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o tasa de alucinacion en la informacion disponible; el unico dato relacionado es la prueba de recuperacion de hechos en contexto largo (500/500).
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Madurez del proyecto: 0 descargas y 0 likes en el momento de la consulta, creado el 27 de diciembre de 2026 y actualizado el 28 de diciembre de 2026; el autor solicita reportes en la pestana Community sobre configuraciones de dos tarjetas identicas.
- El repositorio no contiene los pesos en la pagina principal: hay que descargar una revision concreta (`gb202-tp2`) mediante `hf download`.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE
- Instrucciones de ejecucion de la revision `gb202-tp2`: https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE/blob/gb202-tp2/README.md
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Pesos cuantizados previos al build: https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX
- Licencia: https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE/blob/main/LICENSE.md
- Creditos: https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE/blob/main/CREDITS.md
