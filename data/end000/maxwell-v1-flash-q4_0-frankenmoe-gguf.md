# end000/Maxwell-V1-Flash-Q4_0-FrankenMoE-GGUF

## Resumen

Maxwell-V1-Flash Q4_0 FrankenMoE-GGUF es una conversión a GGUF del modelo Maxwell-V1-Flash, desarrollado por el Maxwell Team y convertido por el usuario end000 para el runtime FrankenMoE-CUDA. Se trata de un modelo de mezcla de expertos (MoE) de 35.970.737.539 parámetros totales con aproximadamente 3.000 millones de parámetros activos por token (excluyendo embeddings), concebido para generación de texto con razonamiento estructurado. La conversión emplea cuantización Q4_0 y está empaquetada en un único fichero de 21,45 GB (19,98 GiB).

El interés de esta ficha reside en que el modelo original no se distribuye en un formato estándar de llama.cpp, sino que requiere el runtime FrankenMoE-CUDA, que implementa la arquitectura `maxwell_moe` y la atención Maxwell Block Sparse Attention (MBSA). El autor de la conversión documenta mediciones reales sobre una RTX 4070 de 12 GB, incluyendo throughput de prefill y decodificación, consumo de RAM y VRAM, y una comparativa entre el modo MBSA original y un modo experimental Dense GQA.

La relevancia actual es doble: por un lado, permite ejecutar un modelo MoE de 35B con solo 12 GB de VRAM delegando los expertos a CPU mediante memory mapping y caché acotada; por otro, evidencia las limitaciones de esa estrategia, con un fallo OOM documentado en el modo MBSA a 32K de contexto y una compatibilidad no verificada con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con grouped-query attention, expertos enrutados y compartidos, manifold-constrained hyper-connections y Maxwell Block Sparse Attention (MBSA) |
| Parametros totales | 35.970.737.539 |
| Parametros activos | ~3.000 millones por token (excluyendo embeddings), segun la model card original |
| Longitud de contexto | 32.768 tokens (perfil verificado); 8.192 en las pruebas pareadas MBSA/Dense |
| Tipos de cuantizacion | Q4_0 (573 tensores Q4_0, 93 F16, 495 F32); KV cache tambien en Q4_0 |
| Idiomas soportados | no disponible (la model card original no se detalla; se documenta una prueba de chat en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (fichero unico `Maxwell-V1-Flash-Q4_0.gguf`, 21.451.905.888 bytes) |

## Arquitectura y entrenamiento

El backbone consta de 45 capas y emplea atención con grouped-query attention (GQA). La innovación principal es la Maxwell Block Sparse Attention (MBSA), que combina bloques de prefijo fijos, bloques locales y bloques remotos seleccionados mediante un indexador aprendido. El modelo incorpora expertos enrutados y compartidos, propio de una arquitectura MoE, junto con manifold-constrained hyper-connections. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card de esta conversión remite a la del modelo original para esos detalles.

La conversión GGUF incluye los tensores del indexador MBSA convertidos y una plantilla de chat en Jinja. El runtime FrankenMoE-CUDA proporciona el cargador y el grafo de ejecución para la arquitectura `maxwell_moe`. Además del modo MBSA por defecto, el build EXP943 expone una variable de entorno (`LLAMA_MAXWELL_DENSE_GQA=1`) que activa un modo experimental de atención causal densa sobre todo el historial, que omite los pesos del indexador y su KV cache y puede producir resultados distintos. La integración de razonamiento proviene de EXP942 y emite el contenido estructurado como `message.reasoning_content` o `delta.reasoning_content`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja incluida.
- Razonamiento estructurado con contenido separado del texto final, mostrado en un panel colapsable en la interfaz web incluida.
- Soporte de declaraciones de herramientas (tool declarations) en las peticiones, verificado en la interfaz en vivo.
- Respuestas JSON ordinarias, verificadas en pruebas separadas.
- Manejo de contexto largo: hasta 32.768 tokens en el perfil Dense verificado.
- Capacidad multilingüe parcial: se documenta una prueba de chat en ruso con respuesta completa y parada normal; no hay lista oficial de idiomas.
- Dos modos de atención seleccionables en runtime: MBSA (por defecto) y Dense GQA (experimental).

## Casos de uso

- Asistente conversacional con razonamiento visible: el modelo emite contenido de razonamiento separado del texto final, lo que permite construir interfaces que muestren el proceso de pensamiento en un panel colapsable, como hace la interfaz web incluida en el runtime.
- Despliegue en hardware de consumo: con 35B de parámetros totales y unos 3B activos, el modo Dense GQA cabe en una RTX 4070 de 12 GB usando expertos en CPU por memory mapping y una caché GPU acotada (3800 MiB documentados), lo que lo hace viable en estaciones de trabajo modestas.
- Procesamiento de documentos largos: con 32K de contexto y el modo Dense verificado a 32.256 tokens de entrada, es adecuado para resumir o extraer información de documentos extensos, aunque con throughput de prefill en torno a 1.043 tok/s.
- Integración con herramientas y agentes: el soporte de declaraciones de herramientas y de respuestas JSON permite construir pipelines de function calling y razonamiento multi-paso, siempre que se use el runtime FrankenMoE-CUDA compatible.
- Prototipado e investigación de arquitecturas MoE dispersas: al incluir los tensores del indexador MBSA y permitir conmutar entre MBSA y atención densa, sirve para comparar el comportamiento de ambos modos sobre las mismas peticiones.
- Servicio local de bajo volumen: con decodificación de 20-28 tok/s en una RTX 4070, es apto para asistentes personales o entornos de desarrollo donde la latencia no sea crítica y se prefiera privacidad local frente a APIs en la nube.
- Evaluación de conversión y cuantización: el fichero incluye checksum SHA-256 y una tabla de tensores verificada, lo que facilita tareas de validación de pipelines de conversión GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se documentan mediciones de runtime sobre una RTX 4070 de 12 GB con un AMD Ryzen 9 5950X y unos 60,7 GiB de RAM, con caché MoE en GPU de 3800 MiB, batch/ubatch 2048/2048 y 8/16 hilos:

| Contexto | Atencion | Entrada / salida | Prefill (tok/s) | Decode (tok/s) | RAM pico (MiB) | VRAM observada (MiB) |
|---:|---|---|---:|---:|---:|---:|
| 8.192 | MBSA | 7.936 / 128 | 883,20 | 20,24 | 21.319,96 | 9.940,00 |
| 8.192 | Dense | 7.936 / 128 | 1.084,25 | 27,48 | 21.177,17 | 9.598,00 |
| 32.768 | MBSA | OOM tras 16.384 tokens de entrada | — | — | 21.419,36 | 11.786,50 |
| 32.768 | Dense | 32.256 / 128 | 1.043,80 | 23,92 | 21.279,36 | 10.470,06 |

Perfiles adicionales documentados: un build con EXP906 y caché de expertos de 4992 MiB registró medianas de 1.767,72 tok/s en prefill y 62,02 tok/s en decode sobre tres peticiones Dense calentadas de 2048/128 a contexto 4096. Una petición de chat de 13 tokens de entrada y 308 de salida a contexto 32768 y caché 3800 MiB midió 28,44 tok/s de prefill y 22,87 tok/s de decode.

## Requisitos de hardware

- VRAM estimada: unos 10,5 GB de VRAM observada en el modo Dense a 32K en una RTX 4070 de 12 GB (incluye asignaciones del escritorio); unos 9,9 GB a 8K en MBSA. El grafo CUDA consume entre 600 y 1.796 MiB según modo y contexto.
- RAM del sistema: unos 21,2-21,4 GiB de RSS pico en las pruebas, con expertos en CPU por memory mapping.
- GPU recomendadas: RTX 4070 12 GB verificada. Para el modo MBSA a 32K se requiere más VRAM o ajustar la caché de expertos, ya que se produjo OOM. No se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, en una RTX 4070 12 GB, pero solo con el modo Dense GQA experimental y delegando expertos a CPU.
- Opciones de despliegue: exclusivamente FrankenMoE-CUDA (builds EXP943 y EXP906 documentados) mediante `llama-server` con flags específicos (`--cpu-moe`, `--moe-cache-mib`, `-fa on`, `-ctk q4_0`, `-ctv q4_0`, `--jinja`). La compatibilidad con llama.cpp estándar no está verificada; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: prefill de 883-1.084 tok/s y decode de 20-27 tok/s en el perfil de 32K con caché de 3800 MiB; decode de hasta 62 tok/s con caché de 4992 MiB y contexto 4096.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio modelo se posiciona como un MoE de 35B totales y ~3B activos, categoría en la que existen otros MoE dispersos, pero no se aportan cifras de rendimiento, contexto ni licencia de esos modelos en la documentación disponible.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Maxwell-V1-Flash Q4_0 FrankenMoE | 35.970.737.539 | ~3.000 millones | 32.768 | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La compatibilidad con llama.cpp estándar no está verificada; el modelo requiere un build específico de FrankenMoE-CUDA con la extensión EXP943 para el modo Dense GQA.
- El modo MBSA produjo OOM a 32K de contexto tras 16.384 tokens de entrada en una RTX 4070 de 12 GB, por lo que no hay comparación pareada de velocidad ni calidad a 32K entre MBSA y Dense.
- El modo Dense GQA es experimental, omite los pesos del indexador y el KV cache de MBSA, y puede generar resultados distintos al modo original.
- No hay datos publicados sobre sesgos, tasa de alucinación ni evaluación de seguridad del modelo.
- No se dispone de lista oficial de idiomas soportados; la única evidencia multilingüe es una prueba de chat en ruso.
- El rendimiento medido corresponde a un único hardware (RTX 4070 12 GB, Ryzen 9 5950X) y a builds concretos; no debe extrapolarse sin validación.
- El modelo base es de solo texto; no se documentan capacidades de visión ni audio.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime no estándar y experimental condiciona su viabilidad en producción.
- El repositorio tiene un volumen de descargas bajo (437) y un único like, lo que reduce la validación comunitaria disponible.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/end000/Maxwell-V1-Flash-Q4_0-FrankenMoE-GGUF
- Modelo base original: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Runtime FrankenMoE-CUDA: https://github.com/Endorpheen/FrankenMoE-CUDA
- Integración de razonamiento Maxwell (EXP942): https://github.com/Endorpheen/FrankenMoE-CUDA/tree/66974f54cac59746c8d2d8e0efde2c42f448ebfc/experiments/EXP-2026-11-17-942-maxwell-ui-reasoning
- Revisión del snapshot de pesos usado en la conversión: `ca536c4380e0600d6aebdb808d2ce65ec724161b`
