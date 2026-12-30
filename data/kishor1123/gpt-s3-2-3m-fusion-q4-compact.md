# kishor1123/GPT-S3.2-3M-Fusion-Q4-Compact

## Resumen
GPT-S3.2-3M-Fusion-Q4-Compact es una reedicion cuantizada en Q4 compacto del modelo base kishor1123/GPT-S3.2-3M-Fusion, publicada por el usuario kishor1123 el 30 de diciembre de 2026. Se trata de un modelo de generacion de texto muy pequeno (2.973.666 parametros) orientado a inferencia totalmente offline, tanto en navegador mediante WebAssembly como en Python, con un fichero de pesos de 1.697.780 bytes.

Su relevancia radica en la relacion tamano-rendimiento: en la evaluacion local del autor, el modelo obtiene un 47,10 % de media en seis benchmarks de opcion multiple (ARC-Easy, ARC-Challenge, PIQA, HellaSwag, ArithMark-2 y ArithMark-3) y un 76,50 % en un conjunto de 1.000 operaciones aritmeticas de dos digitos sin opciones de respuesta. Segun la comparacion publicada, supera la media de todos los modelos con menos parametros y resultados completos en una instantanea del leaderboard Axiomic Open SLM, aunque se trata de mediciones del propio autor y no de un ranking oficial.

El modelo esta pensado exclusivamente para ingles, con una ventana de contexto de 1.024 tokens, y su interes practico esta en despliegues con recursos minimos o entornos sin conectividad, no en tareas generales de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpts3_hybrid (tag de arquitectura del autor; detalles internos no disponibles) |
| Parametros totales | 2.973.666 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | Q4 Compact (esta version); el mismo modelo base ofrece Q3, Q8 y FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (se distribuye empaquetado en ZIP para navegador y ZIP para Python; el fichero de pesos ocupa 1.697.780 bytes) |
| Codigo | custom_code (requiere codigo personalizado, no transformers estandar) |
| Modelo base | kishor1123/GPT-S3.2-3M-Fusion |

## Arquitectura y entrenamiento
La model card identifica la arquitectura con el tag gpts3_hybrid y señala que el checkpoint base procede del modelo Axiomic Labs GPT-S3.2-3M, al que se aplica un ajuste fino y posteriormente cuantizacion a Q4 Compact. No se publican detalles sobre el numero de capas, dimensiones de los embeddings, mecanismo de atencion ni si la familia es un transformer clasico o hibrido con componentes recurrentes; tampoco hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion.

El dato mas relevante del proceso de compactacion es que el fichero Q4 Compact es 1.720 bytes menor que Fusion Q3 y un 45,17 % menor que Fusion Q8, manteniendo un rendimiento apenas 0,32 puntos por debajo de Q8 en la media de seis tareas. El autor indica que el checkpoint Fusion de partida se selecciono con conocimiento previo de los resultados de benchmark y que el modelo compacto se congelo antes de la evaluacion reportada, lo que conviene tener en cuenta como posible sesgo de seleccion.

## Capacidades
- Generacion de texto en ingles, incluida completitud de frases y continuaciones de enunciado.
- Razonamiento de sentido comun basico evaluado con ARC-Easy, ARC-Challenge, PIQA y HellaSwag.
- Aritmetica de dos digitos (sumas y restas positivas) en formato de ecuacion abierta, sin opciones de respuesta.
- Inferencia offline en navegador mediante WebAssembly (el runtime y los pesos van embebidos en el HTML) y en Python mediante un lector incluido en el paquete.
- Compatibilidad con decodificacion greedy y puntuacion por log likelihood de continuaciones.
- No se ha reportado soporte de tool calling, function calling, agentes o razonamiento multi-paso, ni modo de pensamiento (etiquetas think), vision o audio.

## Casos de uso
- Inferencia privada en el dispositivo: el modelo se ejecuta dentro del navegador con WebAssembly y las peticiones no salen del equipo, lo que lo hace adecuado para prototipos de demostracion local sin conectividad ni envio de datos a terceros.
- Generador de completado en formularios o editores offline: con 1.024 tokens de contexto puede sugerir continuaciones cortas de texto en ingles en aplicaciones web empaquetadas como archivo unico.
- Evaluacion de operaciones aritmeticas de dos digitos: el modelo alcanza un 76,50 % en 1.000 sumas y restas sin opciones, por lo que sirve como linea base de investigacion para comparar tecnicas de cuantizacion en modelos minimos.
- Banco de pruebas para cuantizacion extrema: el repo publica Q3, Q8, FP32 y Q4 Compact con resultados por tarea, lo que permite estudiar la degradacion de precision en modelos de menos de 3 millones de parametros.
- Educacion y divulgacion sobre modelos de lenguaje: su tamano (1,70 MB) y su ejecucion en navegador permiten explicar tokenizacion, perplexidad y decodificacion en equipos sin GPU.
- Linea base de referencia en experimentos academicos: puede utilizarse como control de bajo coste para medir la ganancia de modelos mayores en tareas de sentido comun y aritmetica en ingles.
- Comprobacion de portabilidad de runtimes: el propio autor verifico que el motor WebAssembly reproduce los recuentos de aciertos del paquete Python, por lo que sirve para validar implementaciones de inferencia numerica.

## Benchmarks y rendimiento

Resultados de opcion multiple (porcentajes, evaluacion zero-shot del autor):

| Benchmark | Preguntas | Original GPT-S3.2-3M | FP32 | Q3 | Q8 | Q4 Compact |
|---|---:|---:|---:|---:|---:|---:|
| ARC-Easy | 2.376 | 37,75 % | 45,83 % | 44,91 % | 45,79 % | 45,41 % |
| ARC-Challenge | 1.172 | 23,12 % | 27,99 % | 26,28 % | 28,33 % | 27,22 % |
| PIQA | 1.838 | 61,43 % | 63,87 % | 61,53 % | 63,76 % | 62,30 % |
| HellaSwag | 10.042 | 28,45 % | 31,02 % | 30,02 % | 30,89 % | 30,73 % |
| ArithMark-2 | 2.500 | 28,20 % | 61,00 % | 60,16 % | 61,20 % | 61,72 % |
| ArithMark-3 | 1.000 | 35,50 % | 54,10 % | 52,50 % | 54,50 % | 55,20 % |
| Media de seis tareas | — | 35,74 % | 47,30 % | 45,90 % | 47,41 % | 47,10 % |

Generacion aritmetica (ecuacion sin opciones de respuesta, 6 tokens greedy):

| Evaluacion | Prompts | Original | FP32 | Q3 | Q8 | Q4 Compact |
|---|---:|---:|---:|---:|---:|---:|
| Set 1 combinado | 1.000 | 0,10 % | 72,00 % | 58,50 % | 70,90 % | 76,50 % |
| Set 1 suma | 500 | 0,20 % | 73,40 % | 59,00 % | 73,40 % | 78,00 % |
| Set 1 resta | 500 | 0,00 % | 70,60 % | 58,00 % | 68,40 % | 75,00 % |
| Set 2 combinado | 200 | 0,00 % | 70,00 % | 57,00 % | 67,50 % | 71,50 % |
| Set 2 suma | 100 | 0,00 % | 71,00 % | 56,00 % | 68,00 % | 72,00 % |
| Set 2 resta | 100 | 0,00 % | 69,00 % | 58,00 % | 67,00 % | 71,00 % |

Perplexidad en WikiText-2 raw (test, 428.773 tokens siguientes, bloques de hasta 256 tokens): 51,16 para Q4 Compact, 61,03 para Q3, 48,39 para Q8, 48,36 para Fusion FP32 y 46,45 para el checkpoint original.

Contexto comparativo de la model card: Q4 Compact logra una media de 47,10 % frente a 40,54 % del mejor modelo con menos de 2.973.666 parametros y resultados completos en la instantanea del leaderboard Axiomic Open SLM del 29 de diciembre de 2026 (42 entradas por debajo de ese tamano, 19 con las seis puntuaciones publicadas). El autor advierte de que la comparacion es propia, no un ranking oficial y que las metodologias de evaluacion pueden diferir entre envios.

## Requisitos de hardware
- Inferencia en CPU de consumo: al ocupar 1,70 MB de pesos, la inferencia es viable en cualquier ordenador moderno e incluso en el navegador; no depende de GPU.
- VRAM estimada: practicamente despreciable (menos de 10 MB contando pesos y activaciones a 1.024 tokens de contexto) si se ejecuta en GPU.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU (WebAssembly o Python).
- Compatibilidad con GPU consumer: si, en cualquier GPU discreta o integrada, aunque el autor no publica cifras.
- Opciones de despliegue: paquete ZIP de navegador con motor WebAssembly embebido y paquete ZIP de Python con lector propio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la presencia de codigo personalizado (custom_code) complica su carga directa en frameworks estandar.
- Latencia y throughput: no disponibles. Lo unico verificado es que el motor WebAssembly coincide con la referencia Python en los 99 tokens generados de 15 prompts adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Notas |
|---|---:|---:|---|---|---|
| GPT-S3.2-3M-Fusion-Q4-Compact | 2,97 M | 1.024 tokens | Media 47,10 % en 6 tareas; 76,50 % en aritmetica abierta | Apache 2.0 | Fichero de 1,70 MB, ejecucion en navegador y Python |
| GPT-S3.2-3M-Fusion (Q8) | 2,97 M | 1.024 tokens | Media 47,41 %; 70,90 % en aritmetica | Apache 2.0 | 45,17 % mas grande que Q4 Compact; mejor PIQA (+1,47 puntos) |
| GPT-S3.2-3M-Fusion (Q3) | 2,97 M | 1.024 tokens | Media 45,90 %; 58,50 % en aritmetica | Apache 2.0 | Penultima variante en calidad; solo 1.720 bytes menor que Q4 Compact |
| Axiomic Labs GPT-S3.2-3M (original) | 2,97 M | 1.024 tokens | Media 35,74 %; 0,10 % en aritmetica abierta | no disponible | Punto de partida del ajuste fino; moralmente inferior en todas las tareas |
| Mejor modelo de menos de 2,97 M con resultados completos en la instantanea Axiomic Open SLM | < 2,97 M | no disponible | Media 40,54 % | no disponible | Comparacion realizada por el autor, no verificada de forma independiente |

No se dispone de comparaciones con familias externas (Qwen, Llama, SmolLM u otras) en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgo de seleccion: el checkpoint Fusion se eligio con conocimiento previo de los resultados de benchmark y el autor reconoce que hace falta evaluacion independiente en ejemplos nuevos para establecer generalizacion.
- Riesgo de alucinacion alto: 2,97 millones de parametros y una perplexidad de 51,16 en WikiText-2 implican generacion de texto poco fiable; las respuestas aritmeticas deben comprobarse.
- Alcance aritmetico muy estrecho: solo se evaluan sumas y restas de dos digitos; no hay evidencia de generalizacion a otros rangos, multiplicaciones o problemas verbales.
- Solo ingles: la model card declara unicamente el idioma en; no hay garantias de calidad en castellano ni en otros idiomas.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Requiere codigo personalizado (custom_code): no es cargable en frameworks estandar sin adaptar el lector incluido, y el contrato de la API puede cambiar.
- Sin datos de seguridad: no se documentan filtros, mitigaciones de contenido dañino ni alineacion (RLHF/DPO no reportados).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Axiomic Labs GPT-S3.2-3M no tiene licencia indicada en la informacion disponible, lo que conviene verificar antes de un uso productivo.
- Los resultados son mediciones locales del autor con prompts y convenciones de puntuacion propios (log likelihood por caracter en sentido comun y log likelihood sumado en ArithMark), no comparables directamente con protocolos establecidos como lm-evaluation-harness.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kishor1123/GPT-S3.2-3M-Fusion-Q4-Compact
- App de navegador offline (ZIP): https://huggingface.co/kishor1123/GPT-S3.2-3M-Fusion-Q4-Compact/resolve/main/Fusion-Q4-Compact-Browser.zip?download=true
- Paquete de Python (ZIP): https://huggingface.co/kishor1123/GPT-S3.2-3M-Fusion-Q4-Compact/resolve/main/Fusion-Q4-Compact.zip?download=true
- Resultados de benchmark (CSV): https://huggingface.co/kishor1123/GPT-S3.2-3M-Fusion-Q4-Compact/resolve/main/benchmark_results.csv?download=true
- Modelo base Fusion: https://huggingface.co/kishor1123/GPT-S3.2-3M-Fusion
- Modelo original Axiomic Labs GPT-S3.2-3M: https://huggingface.co/AxiomicLabs/GPT-S3.2-3M
- Instantanea del leaderboard Axiomic Open SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/blob/b2e179e5f267df4fee2c5a52deb205bbe9f1c222/models-base.jsonl
- Script de puntuacion de ArithMark-3: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0/blob/main/bencharithmark-3.py
