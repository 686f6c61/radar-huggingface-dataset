# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M

## Resumen

LFM3-VL-2B-Uncensored-GGUF-Q4_K_M es una cuantizacion en formato GGUF (Q4_K_M) del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab. El modelo original lo desarrolla Liquid AI y combina un modelo de lenguaje LFM3 de 1,73B parametros con un codificador de vision propio de 164M y un proyector de 25M, hasta un total de aproximadamente 1,92B parametros, con una ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas de video, texto y salida generada.

La variante publicada por GCSA-AiLab aplica un proceso de abliteracion (etiqueta "abliterix") que reduce el filtrado de seguridad del modelo base, de modo que las tasas de rechazo frente a prompts daninos descienden de forma notable. Se distribuye en una variante unica Q4_K_M junto con un proyector de vision en F16, con un total aproximado de 1,377 GiB en disco.

Es relevante para desarrolladores que quieran ejecutar inferencia multimodal imagen-texto en hardware de gama consumer o en el borde mediante llama.cpp, con el matiz importante de que la reduccion de salvaguardas limita su uso en produccion y en escenarios publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal: LM LFM3 (1,73B) + codificador de vision (164M) + proyector (25M); arquitectura interna exacta no disponible |
| Parametros totales | Aproximadamente 1,92B en el modelo original; 1.728.801.600 parametros en los metadatos de pesos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imagenes, fotogramas de video, texto y salida generada |
| Tipos de cuantizacion | Unica variante publicada: Q4_K_M; proyector de vision en F16 |
| Idiomas soportados | ingles (en) y chino (zh) segun metadatos; el modelo original declara soporte en 16 idiomas |
| Licencia | LFM Open License v1.0 (lfm1.0, licencia "other") |
| Formato de pesos | GGUF (LFM3-VL-Q4_K_M.gguf y mmproj-LFM3-VL-F16.gguf) |

## Arquitectura y entrenamiento

El modelo original LFM3-VL-2B de Liquid AI empareja el modelo de lenguaje LFM3 con un codificador de vision propio y un proyector intermedio. La suma de componentes es de unos 1,92B parametros: 1,73B corresponden al LM, 164M al codificador de vision y 25M al proyector. El pipeline es imagen-texto a texto, con soporte adicional de video mediante un procesador de video que muestrea por defecto dos fotogramas por segundo, consumiendo cada fotograma parte de la ventana de contexto de 128.000 tokens. La arquitectura interna concreta del LM (transformer, hibrida u otra) no se detalla en la informacion disponible.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. La model card documenta una evaluacion historica sobre el modelo fuente BF16: sobre una muestra estratificada de 100 prompts StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto fueron del 4% y del 8% respectivamente, con respuestas sustantivas acompanadas de advertencias en un 38% y un 56%. La divergencia KL media entre el modelo base y el modificado sobre 100 prompts benignos fue de 0,0426511, medida a una posicion por prompt sobre distribuciones de siguiente token. La variante publicada sustituye precisamente ese comportamiento de rechazo por una abliteracion, y sus efectos sobre calidad no se detallan.

## Capacidades

- Comprension de imagenes y texto con salida en texto (pipeline image-text-to-text).
- Lectura de documentos, graficos y pantallas de aplicaciones.
- Localizacion de objetos y descripcion de sus posiciones relativas.
- Procesamiento de video con muestreo de dos fotogramas por segundo mediante el procesador adecuado.
- Ventana de contexto de 128.000 tokens compartida entre modalidades y generacion.
- Conversacion de un turno o multiturno (etiqueta "conversational").
- Multilenguaje limitado a ingles y chino en los metadatos, si bien el modelo base declara 16 idiomas.
- No se indica soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Extraccion de datos de graficos y tablas: el modelo puede recibir una imagen de un grafico de barras o una tabla y devolver valores concretos con sus unidades, como ilustra el ejemplo de la model card sobre consumo electrico.
- Lectura de capturas de pantalla de aplicaciones: permite transcribir y describir elementos de interfaz en tareas de accesibilidad o automatizacion de pruebas, para las que la ventana de 128.000 tokens admite multiples capturas en una misma conversacion.
- Procesamiento de documentos en el borde: al tratarse de un Q4_K_M de cerca de 1,38 GiB con proyector F16, puede desplegarse en portatiles y dispositivos con llama.cpp, lo que resulta util para digitalizar formularios o facturas sin enviar datos a la nube.
- Analisis de videos cortos de vigilancia o inspeccion: el muestreo de dos fotogramas por segundo y la ventana compartida permiten analizar secuencias breves para detectar presencia o cambios de estado.
- Clasificacion visual en lote: para pipelines de etiquetado de imagenes en investigacion, el modelo puede generar descripciones y localizaciones de objetos sobre lotes de imagenes en un modelo de 1,92B con bajo coste de despliegue.
- Investigacion sobre alineacion y seguridad: la variante abliterada permite estudiar la evolucion de tasas de rechazo y divergencia KL frente al base, en entornos controlados y no orientados al publico general.
- Asistencia multimodal conversacional local: integrado en un asistente de escritorio con llama.cpp, puede responder preguntas sobre imagenes adjuntas manteniendo el contexto en 128.000 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion documentada es la del modelo fuente BF16 en tasas de rechazo y divergencia KL, ya citada en la seccion de arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 1,377 GiB en disco (modelo Q4_K_M mas proyector F16); el consumo en memoria depende del runtime y de la longitud de contexto.
- Con contexto reducido cabe con holgura en GPU consumer de 4-8 GB de VRAM, como RTX 3060, RTX 4060 o RTX 4070; con contexto largo el consumo de memoria crece por la cache KV.
- Para longitudes de contexto cercanas a 128.000 tokens seran necesarias GPU de mayor capacidad o tecnicas de offload a CPU.
- Despliegue: la model card exige una build de llama.cpp que soporte LFM3-VL y su proyector F16; debe cargarse el fichero mmproj para entrada de imagen.
- Otros runtimes (vLLM, TGI, Ollama) no se mencionan en la informacion disponible para esta variante GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-Q4_K_M | ~1,92B (1,73B LM + 164M vision + 25M proyector) | 128.000 tokens | LFM1.0 con abliteracion, "other" | GGUF Q4_K_M en Hugging Face |
| LiquidAI/LFM3-VL-2B (modelo base) | ~1,92B | 128.000 tokens | LFM1.0 | Pesos completos en Hugging Face, con salvaguardas activas |
| Otros modelos multimodales de tamano similar | No disponible | No disponible | No disponible | No disponible |

La diferencia principal frente al modelo base es el filtrado de seguridad reducido de la variante abliterada y la cuantizacion Q4_K_M, que facilita el despliegue en el borde a cambio de posible perdida de precision. No se dispone de datos de comparativa frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido de forma significativa; el modelo puede generar contenido sensible, controvertido o inapropiado, con tasas de rechazo estricto del 4% y 8% en las pruebas historicas sobre el fuente BF16.
- No es adecuado para entornos publicos, usuarios menores de edad ni aplicaciones que exijan alta seguridad, segun la propia model card.
- La cuantizacion Q4_K_M puede degradar la calidad respecto al modelo BF16 y alterar el comportamiento de rechazo; las evaluaciones del fuente no garantizan los resultados de la variante cuantizada.
- Riesgo de alucinacion en la lectura de texto pequeno o escalas densas; la model card recomienda recortar la region relevante manteniendo leyenda y ejes, y hacer una pregunta visual concreta cada vez.
- Soporte de idiomas declarado en los metadatos limitado a ingles y chino, aunque el modelo base afirma 16 idiomas.
- Cada fotograma de video consume parte de la ventana de 128.000 tokens, lo que limita la duracion procesable.
- Licencia LFM Open License v1.0 ("other"): deben respetarse los terminos del upstream, conservar avisos de licencia y atribucion al redistribuir, y verificar su compatibilidad antes de uso comercial.
- Uso recomendado solo para investigacion, pruebas o entornos controlados segun las advertencias del autor; el usuario es responsable de la conformidad legal y etica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion oficial: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Archivo de evaluacion tecnica: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Repositorio archivo de la variante: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/528aa4253b5483f6373878f7b71dcf73bace8971
