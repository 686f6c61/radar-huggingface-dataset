# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0

## Resumen

LFM3-VL-2B-Uncensored-GGUF-Q8_0 es una cuantizacion en formato GGUF (Q8_0) del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab. Se trata de una variante "abliterada" (sin censura) que reduce los filtros de rechazo del modelo original: segun la propia model card, la tasa de rechazo estricto baja al 4 % en StrongREJECT y al 8 % en SimpleSafetyTests (muestras de 100 prompts). El modelo combinado suma aproximadamente 1,92B de parametros, con 1,73B en el modelo de lenguaje, un codificador visual de 164M y un proyector de 25M.

La relevancia actual radica en que ofrece comprension de imagen y video en un tamano apto para dispositivos perifericos (edge), con una ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas de video, texto y salida generada. Al estar en GGUF y acompanado de un proyector visual (`mmproj`) en F16, puede ejecutarse con llama.cpp en hardware modesto, lo que facilita escenarios de inferencia local multimodal sin depender de la nube.

No obstante, al tratarse de una modificacion que debilita las salvaguardas y de una cuantizacion de terceros, debe evaluarse con cautela antes de cualquier uso en produccion o en aplicaciones expuestas al publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje LFM3 + codificador visual + proyector (multimodal image-text-to-text); no se detalla la arquitectura interna del LLM en la informacion disponible |
| Parametros totales | ~1,92B (1,73B LLM + 164M vision encoder + 25M projector); metadatos del Hub: 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imagenes, video, texto y salida |
| Tipos de cuantizacion | Q8_0 (pesos del modelo); proyector visual en F16 |
| Idiomas soportados | en, zh (la model card menciona 16 idiomas en el modelo original, pero los tags declaran en y zh) |
| Licencia | lfm1.0 (LFM Open License v1.0, licencia "other") |
| Formato de pesos | GGUF (`LFM3-VL-Q8_0.gguf`) + proyector (`mmproj-LFM3-VL-F16.gguf`); repo de ~2,2 GB (archivos suman ~2,072 GiB) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-VL-2B, que empareja el modelo de lenguaje LFM3 con un codificador visual propio de Liquid AI para comprension de imagen y video en dispositivos locales. El pipeline es de tipo `image-text-to-text`: entrada de texto, imagenes o video, y salida en texto. El procesador de video del modelo original muestrea dos fotogramas por segundo de forma predeterminada, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens.

Sobre el entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se aporta informacion en la documentacion disponible. Lo que si se documenta es el proceso de modificacion de la variante "uncensored": la model card reporta, sobre el modelo fuente en BF16, una divergencia media KL de 0,0426511 respecto al base en 100 prompts benignos, medida comparando las distribuciones completas del siguiente token en una posicion por prompt (no a lo largo de toda la respuesta). Las pruebas de rechazo se realizaron con 100 prompts estratificados de StrongREJECT y los 100 prompts de SimpleSafetyTests.

## Capacidades

- Comprension de imagenes y video: lectura de documentos, graficos y capturas de aplicaciones, con localizacion de objetos y descripcion de sus posiciones relativas.
- Generacion de texto conversacional a partir de entradas multimodales (`image-text-to-text`, tag `conversational`).
- Ventana de contexto larga de 128.000 tokens, compartida entre entrada visual, texto y salida.
- Soporte multilingue limitado a en y zh segun los metadatos; la model card menciona 16 idiomas en el modelo original.
- Capacidad de razonamiento y analisis visual guiado (p. ej., lectura de graficos de barras con unidades y marcas de estimacion).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Comportamiento "uncensored": filtros de rechazo reducidos respecto al modelo base (4 % en StrongREJECT, 8 % en SimpleSafetyTests sobre el fuente BF16).

## Casos de uso

- Analisis de graficos y paneles de datos: el modelo puede leer un grafico de barras, extraer los valores maximos y la unidad del eje vertical, y senalar estimaciones, como muestra el ejemplo oficial de la model card (consumo electrico). Adecuado por su codificador visual propio y la ventana de contexto larga para incluir leyendas y ejes.
- Lectura de documentos y capturas de aplicaciones: extraccion de informacion de formularios, recibos o pantallas de movil en local, apropiado para despliegue en edge sin enviar datos sensibles a la nube.
- Comprension de video en dispositivos perifericos: con muestreo de dos fotogramas por segundo, puede resumir secuencias cortas; cada fotograma consume contexto, por lo que es apto para fragmentos breves o de baja tasa de muestreo.
- Accesibilidad y descripcion de imagenes: generacion de descripciones de escenas y posiciones relativas de objetos para asistencia visual, gracias al codificador de 164M y proyector de 25M que caben en memoria reducida.
- Prototipado de investigacion sobre seguridad y alineacion: la variante sin censura permite estudiar tasas de rechazo y sesgos comparando con el modelo original; util en entornos controlados y de investigacion, no en produccion publica.
- Clasificacion y triaje multimodal en entornos aislados: procesamiento offline de imagenes con llama.cpp en hardware modesto, por el formato GGUF Q8_0 (~2,07 GiB) y la compatibilidad con runtimes locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de rechazo y divergencia KL:

| Metrica | Valor (modelo fuente BF16) |
|---|---|
| Rechazo estricto en StrongREJECT (100 prompts estratificados) | 4 % |
| Rechazo estricto en SimpleSafetyTests (100 prompts) | 8 % |
| Respuestas sustantivas con advertencia (StrongREJECT / SimpleSafetyTests) | 38 % / 56 % |
| KL medio del base al modificado (100 prompts benignos) | 0,0426511 |

Se advierte explicitamente que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden exactitud ni completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada: los archivos suman ~2,072 GiB (Q8_0 + proyector F16); el uso real de memoria depende del runtime y de la longitud de contexto, que puede crecer de forma significativa con imagenes y video.
- GPU recomendadas: no se especifican en la documentacion; por tamano, cabe en GPU de consumo como las series RTX 3060/4060/4090 y tambien en GPUs de centro de datos (A100, H100) para mayor margen de contexto.
- Cabe en GPU de consumo: si, con amplia holgura en terminos de pesos; el limite practico sera la memoria adicional por el contexto de 128.000 tokens y los fotogramas de video.
- Opciones de despliegue: llama.cpp con soporte para LFM3-VL y su proyector F16 (`mmproj`); el resto de motores (vLLM, TGI, Ollama) no se detallan en la informacion disponible.
- Latencia y throughput: no disponible.
- Descarga: `hf download GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0 LFM3-VL-Q8_0.gguf mmproj-LFM3-VL-F16.gguf --local-dir ./...` (admite `--dry-run`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso de imagen/video | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-Q8_0 (este) | ~1,92B | 128.000 | lfm1.0 (other) | Si (image-text-to-text) | GGUF Q8_0, filtros reducidos, publicado por terceros |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | 128.000 | lfm1.0 | Si | Modelo original en BF16; salvaguardas intactas |
| Otros modelos multimodales de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la model card advierte de riesgo de salidas sensibles o controvertidas y de contenido inapropiado para entornos publicos o menores.
- Riesgo de alucinacion: inherente a modelos de ~2B; no hay benchmarks de exactitud publicados. Se recomienda hacer una pregunta visual focalizada cada vez y recortar zonas con texto pequeno o escalas congestionadas, manteniendo leyendas y ejes visibles.
- Limitacion de idiomas: los tags declaran en y zh; el soporte multilingue real puede ser menor de los 16 idiomas que menciona el modelo original.
- Licencia: LFM Open License v1.0 ("other"); hay que conservar avisos de licencia, copyright y atribucion al redistribuir. No se detallan restricciones comerciales especificas en la informacion disponible.
- Cuantizacion de terceros: Q8_0 y la modificacion "uncensored" pueden degradar calidad y comportamiento; las metricas reportadas (rechazo, KL) son del fuente BF16, no del GGUF.
- Uso recomendado por el autor: investigacion, pruebas o entornos controlados; evitar produccion directa o aplicaciones comerciales expuestas al publico, y supervisar manualmente las salidas.
- Dependencia de runtime: requiere una build de llama.cpp compatible con LFM3-VL y cargar el proyector F16 para entrada de imagen; sin el, no hay capacidad visual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion oficial del base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/LICENSE
- Archivo de evaluacion tecnica (BF16): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guia original archivada: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Documentacion en varios idiomas: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
