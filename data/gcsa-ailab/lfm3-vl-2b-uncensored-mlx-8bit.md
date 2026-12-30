# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit

## Resumen

LFM3-VL-2B-Uncensored-MLX-8bit es una variante cuantizada a 8 bits en formato MLX del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab el 15 de diciembre de 2026. El modelo original lo desarrolla Liquid AI y combina un modelo de lenguaje LFM3 de 1,73B parámetros con un codificador visual propio de 164M y un proyector de 25M, sumando unos 1,92B parámetros totales. Acepta texto, imágenes y vídeo como entrada y produce texto, con una ventana de contexto de 128.000 tokens compartida entre imágenes, fotogramas de vídeo, texto y salida generada.

La variante Uncensored aplica la técnica de abliteration (etiqueta abliterix) para reducir los mecanismos de rechazo del modelo base. Según la model card, en una muestra estratificada de 100 prompts StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estrictas bajaron al 4% y al 8% respectivamente, frente a un 38% y un 56% de respuestas sustantivas con advertencias. La divergencia KL media respecto al modelo base en 100 prompts benignos fue de 0,0426511, medida en una sola posición de distribución de siguiente token por prompt.

Es relevante ahora porque permite ejecutar en Apple Silicon, mediante MLX, un modelo multimodal de 2B con contexto de 128K y unos 2,081 GiB de pesos en disco, lo que lo sitúa en el segmento de inferencia local en el borde (edge) para análisis de documentos, gráficas e interfaces de aplicación. El repo acumulaba 128 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL: modelo de lenguaje LFM3 (1,73B) + codificador visual (164M) + proyector (25M); arquitectura interna del LLM no detallada en la informacion disponible |
| Parametros totales | Aproximadamente 1,92B (1,73B LM + 164M vision encoder + 25M projector) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens, compartidos entre imagenes, fotogramas de video, texto y salida |
| Tipos de cuantizacion | 8 bits (formato MLX); el repo contiene unicamente la release 8bit |
| Idiomas soportados | Ingles (en) y chino (zh) en las etiquetas de este repo; el modelo original declara comprension de imagen y video en 16 idiomas |
| Licencia | Other (lfm1.0, LFM Open License v1.0) |
| Formato de pesos | safetensors (libreria mlx); 1 archivo de pesos, ~2,081 GiB |

## Arquitectura y entrenamiento

LFM3-VL-2B es un modelo multimodal vision-lenguaje de Liquid AI que empareja el modelo de lenguaje LFM3 con un codificador visual propio. Del total de unos 1,92B parametros, 1,73B corresponden al LM, 164M al codificador visual y 25M al proyector que alinea la representacion visual con el espacio del lenguaje. La entrada puede ser texto, imagen o video, y la salida es texto; el video requiere un procesador y un runtime compatibles. El procesador de video upstream muestrea dos fotogramas por segundo por defecto y cada fotograma consume parte de la ventana de contexto.

No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas del LM (tipo de atencion, decodificacion especulativa, etc.). La variante publicada por GCSA-AiLab aplica abliteration sobre el checkpoint BF16 de origen para reducir rechazos y despues lo cuantiza a 8 bits en MLX. La evaluacion de rechazos y la divergencia KL (0,0426511 de media en 100 prompts benignos) se realizaron sobre el modelo fuente BF16, no directamente sobre la cuantizacion 8bit.

## Capacidades

- Comprension de imagen y texto: lectura de documentos, graficas, tablas y pantallas de aplicaciones.
- Comprension de video mediante el procesador compatible, con muestreo de dos fotogramas por segundo por defecto.
- Localizacion de objetos y descripcion de sus posiciones relativas segun la documentacion upstream.
- Generacion de texto conversacional en un pipeline image-text-to-text.
- Ventana de contexto de 128.000 tokens compartida entre modalidades y salida.
- Soporte multilingue: etiquetas en y zh en este repo; el modelo original declara 16 idiomas para comprension visual.
- Reduccion de rechazos (abliteration) para prompts que el modelo base rechazaria.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio en la informacion disponible.

## Casos de uso

- Analisis de graficas y paneles de control: introducir una captura de una grafica de consumo electrico y pedir los dos meses de mayor valor con sus unidades, con la precaucion de recortar la zona de interes manteniendo leyenda y ejes visibles.
- Extraccion de datos de documentos escaneados: leer facturas, informes o formularios y devolver campos estructurados, aprovechando la ventana de 128K para documentos de varias paginas.
- Comprension de pantallas de aplicacion: describir estados de interfaz, localizar botones o elementos y explicar posiciones relativas para tareas de automatizacion o accesibilidad.
- Analisis de video de vigilancia o industrial: muestrear dos fotogramas por segundo y describir eventos o posiciones de objetos a lo largo del clip, teniendo en cuenta que cada fotograma consume contexto.
- Generacion de descripciones alternativas y etiquetado masivo de imagenes en lotes sobre un Mac con Apple Silicon, dado el formato MLX y el tamano de 8 bits.
- Evaluacion de seguridad y red teaming: usar la variante sin censura para estudiar respuestas del modelo ante prompts sensibles en entornos de investigacion controlados, comparando con el modelo base.
- Prototipado de asistentes visuales en el borde: ejecutar un VLM de 2B en local para consultas visuales de un solo turno, coherente con la recomendacion de la model card de hacer una pregunta visual enfocada cada vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). Los unicos datos cuantitativos publicados son de evaluacion de rechazos y divergencia respecto al modelo base:

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de rechazo estricta en StrongREJECT | 4% | Muestra estratificada de 100 prompts, modelo fuente BF16 |
| Respuestas sustantivas con advertencias en StrongREJECT | 38% | Misma muestra |
| Tasa de rechazo estricta en SimpleSafetyTests | 8% | Los 100 prompts, modelo fuente BF16 |
| Respuestas sustantivas con advertencias en SimpleSafetyTests | 56% | Misma muestra |
| KL media base vs. modificado | 0,0426511 | 100 prompts benignos, distribucion completa de siguiente token en una posicion por prompt |

La model card advierte que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden precision ni completitud de la respuesta.

## Requisitos de hardware

- Tamanio en disco: unos 2,081 GiB para el archivo de pesos 8bit (tamano del repo 2,2 GB); el uso de memoria depende del runtime y de la longitud de contexto.
- Al ser formato MLX, la ejecucion esta orientada a Apple Silicon (Mac con chip M de Apple); en el momento de la consulta no se documenta ejecucion en GPU CUDA o ROCm.
- El modelo tiene ~1,92B parametros en 8 bits, lo que en principio lo hace apto para equipos de consumo con suficiente memoria unificada, aunque la informacion disponible no detalla cifras exactas de VRAM ni modelos concretos de GPU o chip recomendados.
- Las 128.000 posiciones de contexto pueden consumir mucha memoria adicional segun el runtime; no se proporcionan datos de latencia ni throughput.
- Despliegue: requiere MLX-VLM con soporte para LFM3-VL y conservar el image processor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Para el procesamiento de video se necesita un procesador y un runtime compatibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit | ~1,92B (1,73B LM + 164M vision + 25M projector) | 128.000 tokens | en, zh en etiquetas (16 idiomas en el original) | lfm1.0 (other) | MLX 8bit, safetensors |
| LiquidAI/LFM3-VL-2B (modelo base) | ~1,92B | 128.000 tokens | 16 idiomas | lfm1.0 (other) | BF16 en safetensors (segun la model card) |
| Otras alternativas multimodales de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se aportan en la informacion disponible resultados de benchmarks del modelo ni de competidores directos que permitan comparar rendimiento.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la abliteration puede generar contenido sensible, controvertido o inadecuado; los usuarios deben revisar rigurosamente las salidas.
- No apto para todas las audiencias: la model card lo desaconseja en entornos publicos, para menores o para aplicaciones con requisitos de seguridad elevados.
- Uso recomendado en investigacion, pruebas o entornos controlados, evitando produccion directa o aplicaciones comerciales de cara al publico.
- Sin garantias de seguridad por defecto; el publicador declara no asumir responsabilidad por las consecuencias de su uso.
- Responsabilidad legal: el usuario debe cumplir la legislacion local y los estandares eticos aplicables.
- Los datos de rechazo y KL provienen del checkpoint BF16 y no necesariamente aplican a la cuantizacion 8bit.
- Solo se ofrecen pesos en MLX; no se publican variantes GGUF ni CUDA en este repo.
- Etiquetas de idioma limitadas a en y zh en este repositorio, aunque el modelo original declara 16 idiomas; no se garantiza rendimiento multilingue en esta variante.
- Riesgo de alucinacion: la model card no aporta evaluacion de precision; recomienda una pregunta visual enfocada por turno y recortes para texto pequeno o escalas densas.
- Los fotogramas de video consumen contexto: con dos fotogramas por segundo, clips largos reducen el espacio disponible para texto.
- Licencia "other" (LFM Open License v1.0): debe revisarse el texto de la licencia antes de uso comercial; no se especifican aqui los terminos exactos.
- Al redistribuir hay que conservar avisos de licencia, copyright y atribucion; el software de runtime tiene sus propios terminos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia (LICENSE en el repo): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/pt.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guia original (README archivado): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md
- Archivos fuente (commit 4e9ff24f): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/tree/4e9ff24fec22dcd884882448d968a234c673edb6
