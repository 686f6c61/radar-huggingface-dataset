# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16

## Resumen

LFM3-VL-2B-Uncensored-GGUF-F16 es una variante multimodal (imagen y vídeo a texto) del modelo LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab en formato GGUF F16. El modelo original combina un modelo de lenguaje LFM3 de aproximadamente 1,73B parámetros con un codificador visual propio de 164M parámetros y un proyector de 25M, para un total de unos 1,92B parámetros. Su ventana de contexto es de 128.000 tokens, compartida entre imágenes, fotogramas de vídeo, texto y salida generada.

La variante publicada aplica un proceso de "abliteration" (etiqueta `abliterix` en el repo) orientado a reducir la tasa de rechazos del modelo original, y se distribuye únicamente en cuantización F16 junto con el proyector visual (`mmproj`) necesario para la entrada de imágenes. Está pensada para despliegue en el borde (edge) con llama.cpp y para entornos experimentales.

Es relevante ahora porque permite ejecutar un modelo vision-language de ~2B con contexto de 128k en hardware modesto mediante GGUF, aunque su reducción de salvaguardas y su licencia LFM Open License v1.0 imponen cautelas importantes antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje LFM3 (transformer, detalles exactos no disponibles) + codificador visual propio + proyector |
| Parametros totales | ~1,92B (1,73B LM + 164M vision encoder + 25M proyector); pesos del LM en metadatos del Hub: 1.728.801.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (compartidos entre imagen, vídeo, texto y salida) |
| Tipos de cuantizacion | F16 (única variante publicada en este repo) |
| Idiomas soportados | Inglés (en) y chino (zh) según la model card; el modelo original se anuncia en 16 idiomas |
| Licencia | LFM Open License v1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (modelo `LFM3-VL-F16.gguf` + proyector visual `mmproj-LFM3-VL-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo original LiquidAI/LFM3-VL-2B acopla el modelo de lenguaje LFM3 (~1,73B parámetros) con un codificador visual propio (164M) y un proyector (25M). El pipeline es `image-text-to-text`: acepta texto, imágenes o vídeo y devuelve texto. El procesador de vídeo original muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens. La model card no detalla el número exacto de capas, el tipo de atención ni si la arquitectura LFM3 es un transformer puro o híbrido; esos datos figuran en el `config.json` del modelo oficial.

No hay información disponible sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La variante de GCSA-AiLab es una modificación de la versión BF16 original para reducir rechazos: sobre una muestra estratificada de 100 prompts de StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto fueron del 4% y del 8% respectivamente, y las respuestas sustantivas con advertencias del 38% y el 56%. La divergencia media (KL) entre el modelo base y el modificado en 100 prompts benignos fue de 0,0426511, medida sobre distribuciones de siguiente token en una única posición por prompt.

## Capacidades

- Generación de texto y comprensión multimodal: lectura de documentos, gráficos, paneles y capturas de pantalla de aplicaciones.
- Localización de objetos en imágenes y descripción de sus posiciones relativas.
- Comprensión de vídeo mediante muestreo de fotogramas (dos por segundo por defecto con el procesador original), requiriendo procesador y runtime compatibles.
- Conversación multi-turno con contexto largo (128.000 tokens compartidos entre modalidades).
- Capacidad multilingüe limitada: la model card declara en y zh; el modelo original anuncia 16 idiomas.
- No se menciona soporte de tool calling, function calling, modo de razonamiento explícito ni salida de audio en la información disponible.
- No se menciona soporte de agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Extracción de datos de gráficos y paneles: el modelo lee gráficos de barras o líneas y devuelve valores con la unidad del eje; adecuado por su codificador visual propio y su capacidad de describir ejes y leyendas con prompts enfocados.
- Análisis de documentos en pantalla: capturas de aplicaciones o tablas para extraer campos concretos, útil por la ventana de 128k que permite incluir múltiples imágenes en una sola sesión.
- Descripción de escenas y localización de objetos: para aplicaciones de accesibilidad o inventario visual, aprovechando que el modelo describe posiciones relativas entre objetos.
- Transcripción estructurada de vídeo: con el procesador a dos fotogramas por segundo, resumir eventos por intervalos en vídeos cortos (el contexto consume tokens por fotograma, así que limita la duración).
- Prototipado de asistentes visuales en el borde: con GGUF F16 y llama.cpp se puede ejecutar en portátiles o equipos con GPU de gama media para investigación de interfaces multimodales.
- Evaluación de investigación sobre salvaguardas: la variante reduce rechazos y permite estudiar comportamiento de modelos ablitterados en entornos controlados, como sugiere la propia model card.
- Clasificación y anotación de imágenes en pipelines de datos: p. ej., generar descripciones o etiquetas sobre lotes de imágenes en un pipeline de preprocesado, siempre con revisión posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única evaluación citada es de rechazos y divergencia:

| Evaluación | Resultado |
|---|---|
| StrongREJECT (100 prompts, rechazo estricto) | 4% |
| StrongREJECT (100 prompts, respuesta sustantiva con advertencias) | 38% |
| SimpleSafetyTests (100 prompts, rechazo estricto) | 8% |
| SimpleSafetyTests (100 prompts, respuesta sustantiva con advertencias) | 56% |
| Divergencia KL base vs modificado (100 prompts benignos) | 0,0426511 |

Estos resultados corresponden a la fuente BF16 original y pueden variar en variantes cuantizadas, según la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una cuantización F16, los pesos del LM (~1,73B) ocupan en torno a 3,5 GB, más el proyector visual (`mmproj`, cuya proporción de los 164M+25M en F16 añade varios cientos de MB). El repositorio ocupa 3.582 GiB en disco; el uso en memoria depende del runtime y de la longitud de contexto.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabe en GPUs de consumo con 6-8 GB o más, aunque la ventana de 128k exige más memoria si se usa completa (caché KV); no se dispone de cifras exactas.
- Opciones de despliegue: llama.cpp con soporte de LFM3-VL y del proyector visual F16; la model card no menciona otras opciones (vLLM, Ollama, TGI) para esta variante concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Estado en la información |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-F16 | ~1,92B (1,73B LM + 164M vision + 25M proyector) | 128.000 tokens | Imagen y vídeo a texto | LFM Open License v1.0 | Esta ficha |
| LiquidAI/LFM3-VL-2B (original) | ~1,92B | 128.000 tokens | Imagen y vídeo a texto | LFM Open License v1.0 | Disponible en HF |
| Otros modelos de ~2B vision-language | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras alternativas de la categoría no está disponible en la información proporcionada; solo se dispone de la relación con el modelo base LiquidAI/LFM3-VL-2B, del que esta variante deriva con ablitteración y redistribución en GGUF F16.

## Limitaciones y advertencias

- Sesgos y salvaguardas: la ablitteración reduce rechazos, lo que debilita los filtros de seguridad; la card advierte de riesgo de contenido sensible o controvertido.
- No apta para audiencias generales ni para usuarios menores de edad según la propia advertencia de uso.
- Riesgo de alucinación: no hay benchmarks de precisión; los datos de rechazo no miden la exactitud de las respuestas.
- Idiomas: la cabecera declara en y zh; el modelo original anuncia 16 idiomas, pero no hay evaluación de los no declarados.
- Licencia LFM Open License v1.0: restrictiva; hay que revisar las condiciones de uso comercial y redistribución, y conservar avisos de licencia y atribución.
- La model card recomienda uso en investigación o entornos controlados, no en aplicaciones comerciales públicas de producción.
- El contexto de 128k es compartido: incluir muchas imágenes o fotogramas (dos por segundo por defecto en vídeo) agota la ventana rápidamente.
- La cuantización F16 frente a la fuente BF16 puede alterar el comportamiento; las métricas publicadas se refieren al modelo BF16.
- Se requiere un runtime que soporte LFM3-VL y su proyector visual F16; no se documentan otras rutas de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16
- Modelo original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guía original archivada: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Ficheros fuente (commit 528aa425): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/528aa4253b5483f6373878f7b71dcf73bace8971
