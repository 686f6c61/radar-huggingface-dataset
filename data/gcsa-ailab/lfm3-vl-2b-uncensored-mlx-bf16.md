# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16

## Resumen

LFM3-VL-2B-Uncensored-MLX-BF16 es una variante afinada de LiquidAI/LFM3-VL-2B publicada por GCSA-AiLab, un modelo multimodal de tipo imagen-texto-a-texto orientado a dispositivos de borde. Liquid AI combina un modelo de lenguaje LFM3 con un codificador de vision propio para comprender imagenes y video en el propio dispositivo, con capacidad declarada de leer documentos, graficos y pantallas de aplicaciones, localizar objetos y describir sus posiciones relativas. El modelo completo suma unos 1,92B de parametros: 1,73B del modelo de lenguaje, 164M del codificador de vision y 25M del proyector.

Esta publicacion concreta aplica un proceso de "abliteration" (marcado con la etiqueta abliterix) para reducir el comportamiento de rechazo del modelo base y la distribuye en formato MLX con pesos BF16, pensada para ejecutarse en el ecosistema de Apple Silicon mediante MLX-VLM. La ventana de contexto compartida es de 128.000 tokens entre imagenes, fotogramas de video, texto y salida generada, aunque el procesador de video original muestrea por defecto dos fotogramas por segundo, de modo que cada fotograma consume parte de esa ventana.

La relevancia actual radica en que permite ejecutar un modelo de vision-lenguaje de menos de 2B en hardware local con cuantizacion reducida de rechazos, algo util para investigacion y entornos controlados. No obstante, al tratarse de un finetune que debilita las salvaguardas, requiere revision humana y no se recomienda su uso directo en produccion ni en aplicaciones comerciales de cara al publico. El repositorio ocupa 3,9 GB (aproximadamente 3,590 GiB de pesos) e incluye un unico archivo de pesos acompanado de los ficheros de configuracion y del procesador de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (LFM3_VL: modelo de lenguaje LFM3 + codificador de vision + proyector) |
| Parametros totales | ~1,92B (1,73B lenguaje + 164M vision + 25M proyector) |
| Parametros activos | No disponible |
| Longitud de contexto | 128.000 tokens (compartidos entre imagenes, video, texto y salida) |
| Tipos de cuantizacion | BF16 (esta publicacion); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) en los metadatos; el modelo base declara 16 idiomas |
| Licencia | lfm1.0 (LFM Open License v1.0, licencia "other") |
| Formato de pesos | Safetensors (BF16) para MLX |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B de Liquid AI combina un modelo de lenguaje LFM3 de 1,73B de parametros con un codificador de vision propio de 164M y un proyector de 25M que alinea las representaciones visuales con el espacio del lenguaje. Soporta entradas de texto, imagen o video y produce salida de texto; el procesamiento de video requiere un procesador y un runtime compatibles. La configuracion de arquitectura detallada (tipo de atencion, capas, dimensiones) no esta disponible en la informacion proporcionada.

No se dispone de datos sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta esta publicacion es la evaluacion del finetune "uncensored" respecto al modelo BF16 original: sobre una muestra estratificada de 100 prompts de StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto pasaron a 4% y 8% respectivamente, con respuestas sustantivas acompanadas de advertencias en el 38% y 56% de los casos. Sobre 100 prompts benignos, la divergencia KL media entre el modelo base y el modificado fue de 0,0426511, medida comparando distribuciones de siguiente token a nivel de vocabulario completo en una posicion por prompt (no mide diferencias a lo largo de respuestas completas). Los resultados aplican solo al setup evaluado y las variantes cuantizadas pueden diferir.

## Capacidades

- Comprension de imagenes: lectura de documentos, graficos de barras, escalas y pantallas de aplicaciones.
- Comprension de video: el procesador upstream muestrea dos fotogramas por segundo por defecto; cada fotograma consume parte de la ventana de contexto.
- Localizacion de objetos y descripcion de posiciones relativas dentro de la imagen.
- Generacion de texto conversacional a partir de texto, imagen o video (pipeline image-text-to-text).
- Ventana de contexto larga compartida (128.000 tokens) entre modalidades y salida.
- Soporte multilingue declarado en 16 idiomas por el modelo base, aunque los metadatos de esta variante solo listan ingles y chino.
- No hay informacion disponible sobre tool calling, function calling, modo de razonamiento extendido, capacidades de audio o comportamiento de agentes multi-paso.

## Casos de uso

- Extraccion de datos de graficos: el modelo puede leer un grafico de barras, identificar los meses de mayor consumo y sus valores manteniendo la unidad del eje vertical, tal y como sugiere el prompt de ejemplo de la model card. Es adecuado por su codificador de vision especifico para documentos y charts.
- Digitalizacion de documentos y tablas: lectura de documentos con ventana de 128.000 tokens permite procesar paginas densas o varias imagenes en una misma conversacion.
- Analisis de capturas de aplicaciones: la capacidad de leer pantallas de apps sirve para tareas de automatizacion de QA o revision de interfaces, describiendo elementos y estados visibles.
- Inspeccion de video de vigilancia o grabaciones: con muestreo de dos fotogramas por segundo, el modelo puede resumir eventos o localizar objetos en clips cortos desde un portatil con Apple Silicon.
- Prototipado de asistentes visuales en local: ejecutado via MLX en un Mac con chip Apple, permite experimentar con un VLM de 2B sin enviar imagenes a la nube.
- Investigacion sobre seguridad y alineacion: al ser un finetune con rechazos reducidos y con metricas de rechazo y KL documentadas, es util como caso de estudio reproducible en laboratorios controlados.
- Descripcion de imagenes para accesibilidad: generacion de texto alternativo razonable en dispositivos locales, aunque debe revisarse manualmente por el riesgo de alucinacion propio de modelos tan pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica documentada es la evaluacion de rechazos y divergencia KL descrita en la seccion de arquitectura y entrenamiento, aplicable a la version BF16 de origen.

## Requisitos de hardware

- VRAM estimada: en BF16, unos 3,590 GiB de pesos mas el estado de KV y el procesador de imagen; el uso real de memoria depende del runtime y de la longitud de contexto. Con cuantizacion a 8 u 4 bits no se proporcionan variantes, pero el mismo modelo en otros formatos deberia reducir sustancialmente el consumo.
- GPU recomendadas: al estar empaquetado en formato MLX, esta pensado para Apple Silicon (chips M1/M2/M3/M4) via MLX-VLM; no es directamente cargable en CUDA sin reconversion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (16 GB o mas es un margen razonable para BF16).
- Opciones de despliegue: MLX-VLM con soporte para LFM3-VL y conservando el procesador de imagen. vLLM, llama.cpp, Ollama o TGI no estan soportados nativamente para estos pesos MLX sin conversion previa.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX-BF16 (este) | ~1,92B | 128.000 tokens | lfm1.0 | Hugging Face, formato MLX | Finetune con rechazos reducidos; ~4-8% de rechazo estricto |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | 128.000 tokens | lfm1.0 | Hugging Face | Salvaguardas originales; 16 idiomas declarados |
| Otros VLM de ~2B | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables con datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos y alucinaciones: no se documentan evaluaciones de sesgo ni de exactitud factica; con modelos de ~2B la probabilidad de alucinacion en texto e interpretacion visual es alta, especialmente con texto pequeno o escalas densas.
- Contexto e idioma: el modelo base declara 16 idiomas, pero los metadatos de esta variante solo listan ingles y chino; el rendimiento en otros idiomas no esta verificado.
- Restricciones de licencia: lfm1.0 (LFM Open License v1.0), que impone condiciones de uso; debe conservarse el aviso de licencia, copyright y atribucion al redistribuir. No es una licencia permisiva tipo MIT o Apache.
- Salvaguardas debilitadas: la publicacion reduce explicitamente el filtrado de seguridad. El propio autor advierte de riesgo de contenido sensible o controvertido, de que no es apto para el publico general ni para usuarios menores, y de que no debe usarse en produccion ni en aplicaciones comerciales publicas.
- Responsabilidad legal y etica: el usuario es responsable del cumplimiento de las leyes locales; se recomienda uso en investigacion, pruebas o entornos controlados con monitorizacion y revision manual.
- Dependencia de runtime: requiere MLX-VLM con soporte LFM3-VL y el procesador de imagen; el video exige procesador y runtime compatibles. Las cuantizaciones pueden alterar el comportamiento de rechazo medido.
- Advertencias de calidad: la model card recomienda plantear una pregunta visual concreta cada vez y recortar zonas de texto pequeno manteniendo leyenda y ejes visibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/LICENSE
- Repositorio de archivo de la publicacion: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive
- Tablas de evaluacion del BF16 de origen: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guia original del autor: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/zh-CN.md
