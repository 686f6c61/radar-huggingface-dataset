# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M

## Resumen

LFM3-VL-2B-Uncensored-GGUF-Q4_K_M es una cuantizacion GGUF en formato Q4_K_M del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. Se trata de una variante "uncensored" (abliterada) del modelo original de Liquid AI, orientada a la inferencia en el borde (edge) con entrada de imagen y texto y salida de texto. El repositorio incluye el modelo cuantizado y un proyector de vision en F16 que debe cargarse de forma conjunta para procesar imagenes.

El modelo base combina un modelo de lenguaje LFM3 de aproximadamente 1,73 mil millones de parametros con un codificador de vision de 164 millones y un proyector de 25 millones, sumando unos 1,92 mil millones de parametros totales. La ventana de contexto es de 128.000 tokens compartidos entre imagenes, fotogramas de video, texto y salida generada. Los idiomas declarados en la ficha son ingles y chino, aunque la documentacion del modelo original menciona soporte para 16 idiomas.

Su relevancia radica en ofrecer un modelo de vision-lenguaje compacto, cuantizado a 4 bits y con tamano de archivo de aproximadamente 1,377 GiB, apto para ejecutarse en hardware modesto mediante llama.cpp, con un comportamiento de rechazo reducido respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje LFM3 con codificador de vision y proyector (multimodal imagen-texto-a-texto) |
| Parametros totales | 1.728.801.600 (segun metadatos del Hub); aproximadamente 1,92B en el modelo original (1,73B lenguaje + 164M vision + 25M proyector) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (compartidos entre imagenes, fotogramas de video, texto y salida) |
| Tipos de cuantizacion | Q4_K_M (unica variante en este repositorio); proyector de vision en F16 |
| Idiomas soportados | Ingles y chino (segun la ficha); la documentacion del modelo original menciona 16 idiomas |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (LFM3-VL-Q4_K_M.gguf y mmproj-LFM3-VL-F16.gguf) |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B de Liquid AI acopla un modelo de lenguaje LFM3 con un codificador de vision propio y un proyector que alinea las representaciones visuales con el espacio del modelo de lenguaje. La entrada puede ser texto, imagenes o video, y la salida es texto. El procesador de video del modelo original muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens.

Esta variante concreta es una version "uncensored" obtenida mediante tecnicas de abliteracion (etiqueta "abliterix"), que modifican los pesos para reducir la tasa de rechazo del modelo original. La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base. La evaluacion del modelo fuente BF16 reporta, sobre una muestra estratificada de 100 prompts de StrongREJECT y los 100 prompts de SimpleSafetyTests, tasas de rechazo estricto del 4% y del 8% respectivamente, con respuestas sustantivas acompanadas de advertencias en el 38% y el 56% de los casos. Sobre 100 prompts benignos, la divergencia KL media entre el modelo base y el modificado fue de 0,0426511, comparando distribuciones de siguiente token en una posicion por prompt.

## Capacidades

- Generacion de texto a partir de imagenes, documentos, graficos y capturas de aplicaciones.
- Comprension de video mediante muestreo de fotogramas (dos por segundo por defecto en el procesador original; requiere un runtime compatible).
- Localizacion de objetos y descripcion de sus posiciones relativas en la imagen.
- Lectura de documentos, graficos y escalas, con recomendacion del autor de recortar zonas relevantes manteniendo leyenda y ejes visibles.
- Conversacion multi-turno con contexto largo (hasta 128.000 tokens compartidos).
- Capacidad multilingue segun la ficha (ingles y chino) y, segun la documentacion del modelo original, 16 idiomas.
- Comportamiento de rechazo reducido respecto al modelo original (variante abliterada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de graficos y documentos en el borde: el modelo puede leer graficos de barras, tablas y capturas, extrayendo valores y unidades; su ventana de 128.000 tokens permite incluir varias imagenes y texto de contexto en una misma consulta.
- Asistencia visual en dispositivos con recursos limitados: al ocupar aproximadamente 1,377 GiB en Q4_K_M, puede desplegarse en portatiles o mini-PC con llama.cpp para tareas de descripcion de imagenes y lectura de documentos sin conexion.
- Procesamiento de video en tiempo casi real: con el muestreo de dos fotogramas por segundo, permite resumir escenas o localizar eventos en clips cortos, siempre que el runtime soporte el procesador de video.
- Automatizacion de accesibilidad: generacion de descripciones alternativas de imagenes y capturas de pantalla para interfaces o contenidos, con la ventaja de un modelo compacto ejecutable localmente.
- Analisis de capturas de aplicaciones: inspeccion de pantallas de apps para extraer texto, identificar elementos de interfaz o describir estados, util en pruebas de QA visual.
- Clasificacion y extraccion de informacion de documentos escaneados: preguntas focalizadas sobre facturas, recibos o formularios, recortando la region relevante para mejorar la precision en texto pequeno.
- Chat multimodal conversacional: atencion en conversaciones multi-turno que alternan texto e imagenes gracias a la ventana de contexto compartida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada corresponde a tasas de rechazo y divergencia KL del modelo fuente BF16:

| Metrica | Resultado |
|---|---|
| Rechazo estricto en StrongREJECT (100 prompts) | 4% |
| Rechazo estricto en SimpleSafetyTests (100 prompts) | 8% |
| Respuestas sustantivas con advertencias (StrongREJECT) | 38% |
| Respuestas sustantivas con advertencias (SimpleSafetyTests) | 56% |
| Divergencia KL media (100 prompts benignos) | 0,0426511 |

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos suman aproximadamente 1,377 GiB en disco; el consumo de memoria depende del runtime y de la longitud de contexto, y crece con el contexto activo.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es apto para GPUs de consumo con 4-8 GB de VRAM.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: llama.cpp (se requiere una compilacion que soporte LFM3-VL y el proyector de vision F16). Otras opciones como vLLM, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. Comparativa estructural basica:

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-Q4_K_M (este) | 1,73B (pesos en metadatos); ~1,92B totales en el original | 128.000 tokens | GGUF Q4_K_M | lfm1.0 |
| LiquidAI/LFM3-VL-2B (original) | ~1,92B totales | 128.000 tokens | safetensors (BF16) | lfm1.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteracion modifica el comportamiento de rechazo y puede debilitar las salvaguardas del modelo original; el autor recomienda revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinacion: no se han publicado metricas de precision en tareas de comprension visual; en texto pequeno o escalas densas se recomienda recortar la region relevante.
- La evaluacion reportada (tasas de rechazo y KL) corresponde al modelo fuente BF16; las variantes cuantizadas pueden diferir.
- Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- Limitaciones de idioma: la ficha declara ingles y chino; el soporte para otros idiomas no esta verificado en esta variante.
- Restricciones de licencia: LFM Open License v1.0; deben conservarse los avisos de licencia, copyright y atribucion al redistribuir, y respetarse los terminos del modelo original y la legislacion aplicable.
- El uso de video requiere un procesador y runtime compatibles; el proyector de vision debe cargarse junto al modelo para la entrada de imagenes.
- El modelo no debe usarse para causar dano ni infringir la ley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Tablas de evaluacion del modelo fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/528aa4253b5483f6373878f7b71dcf73bace8971
- Modelo cuantizado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/LFM3-VL-Q4_K_M.gguf
- Proyector de vision: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/mmproj-LFM3-VL-F16.gguf
