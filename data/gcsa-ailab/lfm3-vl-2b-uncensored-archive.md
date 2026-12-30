# GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive

## Resumen

LFM3-VL-2B-Uncensored-Archive es un archivo publico comunitario de variantes cuantizadas y sin censura de LiquidAI/LFM3-VL-2B, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Liquid AI para comprension de imagen y video en dispositivos de borde. El modelo base combina un modelo de lenguaje LFM3 de 1,73B de parametros con un codificador visual propio de 164M y un proyector de 25M, sumando unos 1,92B de parametros totales y una ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas de video, texto y salida generada.

La variante de GCSA-AiLab aplica modificaciones de "abliterix" sobre las proyecciones de atencion del modelo original para reducir el comportamiento de rechazo (refusal), lo que afecta directamente a las salvaguardas del modelo. El repositorio funciona como archivo agregado de 13,1 GB que reune varias versiones de precision y cuantizacion (BF16, FP8, NVFP4, INT8 e INT4) que el autor recomienda descargar por separado.

Es relevante ahora porque ofrece una alternativa compacta y ejecutable en hardware de consumo para tareas de vision-lenguaje, con contexto muy largo para su tamano, pero con advertencias explicitas del autor sobre filtrado de seguridad reducido y uso recomendado solo en investigacion o entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3-VL): modelo de lenguaje LFM3 + codificador visual + proyector; modificaciones abliterix en las proyecciones de atencion |
| Parametros totales | Aproximadamente 1,92B (1,73B modelo de lenguaje + 164M codificador visual + 25M proyector); metadatos del Hub: 1.918.181.888 |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 128.000 tokens compartidos entre imagenes, fotogramas de video, texto y salida generada |
| Tipos de cuantizacion | BF16, FP8, NVFP4, INT8 e INT4 (variantes publicadas por separado); compressed-tensors |
| Idiomas soportados | Ingles y chino (en, zh) en esta ficha del Hub; el modelo original declara 16 idiomas |
| Licencia | LFM Open License v1.0 (lfm1.0, etiquetada como "other") |
| Formato de pesos | Safetensors (BF16 y compressed-tensors); variantes cuantizadas en repositorios independientes |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B acopla el modelo de lenguaje LFM3 de Liquid AI (1,73B de parametros) con un codificador visual propio de 164M de parametros y un proyector de 25M que alinea los embeddings visuales con el espacio del modelo de lenguaje. La entrada es texto, imagen o video, y la salida es texto. Para video, el procesador oficial muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens.

Sobre el modelo original, GCSA-AiLab aplica un proceso de "abliterix" que modifica las proyecciones de atencion para alterar el comportamiento de rechazo. El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO u otras tecnicas de alineacion; esa informacion no esta disponible. Tampoco se detalla la arquitectura interna exacta del codificador visual ni si el modelo usa atencion completa o alguna variante lineal. El unico cambio documentado respecto al modelo base son las modificaciones abliterix en las proyecciones de atencion, que pueden afectar tanto al comportamiento de rechazo como a las salvaguardas.

## Capacidades

- Comprension de imagen y texto (image-text-to-text): descripcion de imagenes, lectura de documentos, interpretacion de graficos y de capturas de pantalla de aplicaciones.
- Comprension de video con muestreo de dos fotogramas por segundo, sujeto a que el runtime y el procesador soporten video.
- Localizacion de objetos y descripcion de sus posiciones relativas dentro de la imagen.
- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 128.000 tokens.
- Capacidad multilingue segun el modelo base (16 idiomas declarados por Liquid AI); esta variante del Hub declara solo ingles y chino.
- Comportamiento de rechazo reducido respecto al modelo original ("uncensored"), lo que implica un filtrado de seguridad significativamente menor.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.
- Entradas de audio: no disponibles.

## Casos de uso

- Lectura y extraccion de informacion de documentos escaneados: el modelo puede procesar imagenes de documentos y devolver texto estructurado, aprovechando la ventana de 128.000 tokens para documentos de varias paginas en una sola peticion.
- Analisis de graficos y cuadros de mando: interpretacion de capturas de aplicaciones y graficas para generar resumenes textuales en tareas de monitorizacion o accesibilidad.
- Descripcion de imagenes en dispositivos de borde: con 1,92B de parametros totales, puede ejecutarse en equipos de consumo y servir a aplicaciones de asistencia visual, siempre que se revise el contenido generado.
- Procesamiento de clips de video cortos: muestreando dos fotogramas por segundo, es viable extraer descripciones de eventos en videos breves para indexacion o analisis interno.
- Investigacion sobre robustez y seguridad: el propio autor recomienda su uso en entornos de prueba para estudiar el efecto de las modificaciones abliterix sobre el comportamiento de rechazo y las salvaguardas.
- Evaluacion comparativa de cuantizaciones: el archivo incluye BF16, FP8, NVFP4, INT8 e INT4, lo que permite comparar precision frente a requisitos de memoria en un mismo modelo, util para validar pipelines de despliegue en borde.
- Localizacion de objetos y posiciones relativas: util en tareas de inspeccion o control de calidad sobre imagenes donde interesa saber donde esta un objeto y como se relaciona con otros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa aproximadamente 3,8 GB en BF16 (1,92B parametros), alrededor de 1 GB en INT4, cerca de 1,9 GB en INT8 y en torno a 2 GB en FP8, sin contar el espacio adicional para el cache de atencion y las imagenes o fotogramas procesados.
- La ventana de 128.000 tokens puede incrementar notablemente la memoria de cache KV en contextos largos; no se dispone de cifras concretas publicadas.
- GPU recomendadas: por tamano, el modelo cabe en GPUs de consumo como las series RTX 30/40 con 8 GB o mas de VRAM. Las A100, H100 o L40S permiten mayor paralelismo y contexteo largo; no se han publicado recomendaciones oficiales especificas para esta variante.
- Cabe en GPU de consumo en BF16 (necesita aproximadamente 4 GB) y holgadamente en cuantizaciones INT4/INT8; el codificador visual anade demanda de memoria para imagenes de alta resolucion.
- Opciones de despliegue: segun el formato de los pesos, Transformers con compressed-tensors para las variantes cuantizadas; llama.cpp, Ollama, vLLM y TGI no estan confirmados en la informacion proporcionada. El autor indica que el video requiere un procesador y un runtime compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-Archive (esta variante) | Aprox. 1,92B | 128.000 tokens | LFM Open License v1.0 | Hugging Face, 156 descargas, 2 likes |
| LiquidAI/LFM3-VL-2B (modelo base) | Aprox. 1,92B | 128.000 tokens | LFM Open License v1.0 | Hugging Face, oficial de Liquid AI |
| Otras alternativas de vision-lenguaje de tamano similar | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos comparables, por lo que no es posible una comparacion cuantitativa. La diferencia documentada frente al modelo base es la modificacion abliterix de las proyecciones de atencion y la cuantizacion en varias precisiones.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: las modificaciones abliterix disminuyen el comportamiento de rechazo y pueden generar contenido sensible, controvertido o inapropiado; el autor aconseja revisar y supervisar las salidas de forma rigurosa.
- No apto para todas las audiencias: el autor lo desaconseja para entornos publicos, usuarios menores de edad o aplicaciones con requisitos altos de seguridad.
- Uso recomendado en investigacion, pruebas o entornos controlados; el autor recomienda evitar el despliegue directo en produccion o en aplicaciones comerciales de cara al publico.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad; al ser un derivado comunitario con cambios en atencion, conviene validar el formato y la calidad por tarea.
- Limitaciones de idioma: esta variante del Hub declara solo ingles y chino, frente a los 16 idiomas del modelo original.
- Restricciones de licencia: LFM Open License v1.0 (etiquetada como "other"); deben revisarse sus terminos antes de cualquier uso comercial, principalmente por el requisito de cesion de uso publicada y las condiciones de despliegue de Liquid AI.
- El archivo ocupa 13,1 GB y agrega varias cuantizaciones; descargar el repositorio completo no es necesario segun el autor.
- La comprension de video requiere un procesador y runtime compatibles, y el muestreo de dos fotogramas por segundo consume contexto.
- El autor declara no ofrecer garantias de seguridad ni responsabilidad por las consecuencias de su uso.

## Enlaces

- [Hugging Face: GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive)
- [Modelo base: LiquidAI/LFM3-VL-2B](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- [Configuracion oficial del modelo base](https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json)
- [Archivos del repositorio](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/tree/main)
- [Licencia LFM Open License v1.0](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/LICENSE)
- [Documentacion en ingles](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/en.md)
- [Notas tecnicas en ingles](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md)
- Variantes publicadas: [INT4](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4) · [INT8](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8) · [NVFP4](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4) · [FP8](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8) · [BF16](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16)
