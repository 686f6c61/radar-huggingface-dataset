# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16

## Resumen

LFM3-VL-2B-Uncensored-GGUF-F16 es una cuantizacion en formato GGUF F16 del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. El modelo original, desarrollado por Liquid AI, combina un modelo de lenguaje LFM3 de 1,73B de parametros con un codificador visual propio de 164M y un proyector de 25M, lo que suma aproximadamente 1,92B de parametros totales. Su proposito es la comprension de imagenes y video en dispositivo (edge), con una ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas de video, texto y salida generada.

La variante publicada por GCSA-AiLab aplica una modificacion de tipo "abliterix" orientada a reducir las tasas de rechazo del modelo base, y se distribuye en un unico archivo GGUF F16 junto con un proyector visual separado (mmproj). El repositorio ocupa 3,8 GB y los pesos completos registrados en el Hub suman 1.728.801.600 parametros.

Es relevante ahora porque permite ejecutar un modelo vision-lenguaje de ~2B en hardware modesto mediante llama.cpp, con soporte de entrada image-text-to-text en ingles y chino, y porque la modificacion de rechazos cambia el comportamiento de seguridad respecto al modelo upstream, algo que conviene evaluar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo multimodal vision-lenguaje (LFM3 + codificador visual + proyector) |
| Parametros totales | ~1,92B en el modelo original (1,73B LM + 164M vision encoder + 25M projector); 1.728.801.600 en metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (compartidos entre imagenes, fotogramas de video, texto y salida) |
| Tipos de cuantizacion | F16 (unico variante en este repositorio) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | lfm1.0 (LFM Open License v1.0, licencia "other") |
| Formato de pesos | GGUF (LFM3-VL-F16.gguf + mmproj-LFM3-VL-F16.gguf) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-VL-2B, que empareja el modelo de lenguaje LFM3 con un codificador visual propio de Liquid AI para comprension de imagenes y video en dispositivo. La composicion declarada es de aproximadamente 1,92B de parametros: 1,73B del modelo de lenguaje, 164M del codificador visual y 25M del proyector. La entrada puede ser texto, imagen o video, y la salida es texto; el procesador de video upstream muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La modificacion publicada por GCSA-AiLab se etiqueta como "abliterix" y afecta al comportamiento de rechazo: segun la model card, sobre una muestra estratificada de 100 prompts StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto fueron del 4% y del 8% respectivamente, con respuestas sustantivas acompanadas de advertencias en el 38% y el 56% de los casos. La divergencia medida como KL medio frente al modelo base en 100 prompts benignos fue de 0,0426511, comparando distribuciones de siguiente token a vocabulario completo en una posicion por prompt.

## Capacidades

- Generacion de texto y comprension de imagenes (image-text-to-text).
- Comprension de video mediante muestreo de fotogramas (dos fotogramas por segundo por defecto en el procesador upstream).
- Lectura de documentos, graficos y pantallas de aplicaciones.
- Localizacion de objetos y descripcion de posiciones relativas.
- Conversacion multiturno con contexto de hasta 128.000 tokens compartidos entre modalidades.
- Soporte multilingue limitado a ingles y chino.
- Comportamiento de rechazo reducido respecto al modelo base (variante "uncensored").
- No se indica soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Analisis de graficos y documentos en dispositivo: el modelo puede leer graficos de barras, ejes y leyendas para extraer valores concretos; la model card recomienda hacer una pregunta visual enfocada cada vez y recortar la region relevante manteniendo leyenda y ejes visibles.
- Accesibilidad y descripcion de imagenes: generar descripciones textuales de imagenes o pantallas para usuarios con discapacidad visual, aprovechando la ventana de 128.000 tokens para incluir contexto adicional.
- Inspeccion de capturas de aplicaciones: interpretar pantallas de apps para automatizacion de pruebas o asistencia al usuario, dado que el modelo esta disenado para leer "app screens".
- Analisis de video de vigilancia o monitorizacion: procesar secuencias muestreadas a dos fotogramas por segundo para detectar y localizar objetos, teniendo en cuenta que cada fotograma consume contexto.
- Asistencia en entornos sin conexion o con privacidad estricta: al ejecutarse con llama.cpp en GGUF F16, puede desplegarse localmente sin enviar imagenes a servicios externos.
- Prototipado de asistentes visuales multilingues (ingles y chino): conversaciones multiturno sobre imagenes en esos dos idiomas.
- Evaluacion de seguridad y red-teaming: la variante con rechazos reducidos puede usarse para estudiar comportamiento de modelos y medir tasas de rechazo, siempre con fines legitimos y bajo revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de rechazo (StrongREJECT 4% de rechazo estricto, SimpleSafetyTests 8%) y una divergencia KL media de 0,0426511 frente al modelo base en 100 prompts benignos, medidas sobre la version BF16 del modelo fuente y no sobre esta cuantizacion F16.

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos suman aproximadamente 3,582 GiB en disco (modelo F16 + proyector mmproj); el uso de memoria depende del runtime y de la longitud de contexto, por lo que con contexto largo la huella crece de forma notable.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano (~2B en F16), el modelo es viable en GPU de consumo, aunque no se detallan modelos concretos.
- Cabe en GPU de consumo: si, al tratarse de un modelo de ~2B en F16 con ~3,6 GiB de pesos; no se confirma que quepa en GPUs integradas ni en modelos concretos.
- Opciones de despliegue: llama.cpp con soporte para LFM3-VL y su proyector visual F16; es necesario cargar el mmproj para entrada de imagen. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo base LiquidAI/LFM3-VL-2B es el unico comparable directo documentado; no se ofrecen metricas de alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16 | ~1,92B (1,73B LM + 164M vision + 25M proyector) | 128.000 | lfm1.0 | GGUF F16 | Variante con rechazos reducidos |
| LiquidAI/LFM3-VL-2B | ~1,92B | 128.000 | lfm1.0 | No disponible | Modelo base oficial |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion |

## Limitaciones y advertencias

- La modificacion "abliterix" reduce las tasas de rechazo y puede debilitar las salvaguardas del modelo; la propia model card advierte de revisar calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: no se han publicado evaluaciones de precision o completitud; las metricas de rechazo no miden la exactitud de las respuestas.
- Las metricas reportadas corresponden al modelo fuente BF16, no a esta cuantizacion F16, que puede comportarse de forma distinta.
- Idiomas limitados a ingles y chino; no se garantiza un buen rendimiento en castellano.
- La ventana de contexto de 128.000 tokens es compartida entre imagenes, fotogramas de video, texto y salida; el video a dos fotogramas por segundo consume contexto rapidamente.
- Para imagenes es obligatorio cargar el proyector visual (mmproj) con un runtime compatible; sin el, la entrada de imagen no funciona.
- Restricciones de licencia: LFM Open License v1.0 ("other"); es necesario revisar los terminos upstream para uso comercial y conservar avisos de licencia, copyright y atribucion al redistribuir.
- La model card recomienda no usar el modelo para causar dano o infringir la ley, y pide revisar los terminos upstream y las leyes aplicables.
- El software de runtime (llama.cpp) tiene sus propios terminos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion oficial: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/pt.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/528aa4253b5483f6373878f7b71dcf73bace8971
