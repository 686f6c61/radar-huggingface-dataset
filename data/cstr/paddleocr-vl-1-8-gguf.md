# cstr/paddleocr-vl-1.8-GGUF

## Resumen

PaddleOCR-VL-1.8 es un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y análisis de documentos, desarrollado por PaddlePaddle Authors (Baidu). Con aproximadamente 943 millones de parámetros, está diseñado para convertir imágenes de texto, fórmulas, tablas y documentos complejos en texto estructurado, incluyendo soporte para escrituras no latinas como japonés o fraktur. La ficha que nos ocupa, `cstr/paddleocr-vl-1.8-GGUF`, es una conversión de formato de los pesos originales a GGUF realizada por el usuario cstr para el runtime nativo ggml de CrispEmbed, sin ningún reentrenamiento ni ajuste fino.

La relevancia de esta conversión radica en que permite ejecutar el modelo en infraestructura CPU mediante el runtime ggml de CrispEmbed, algo que no era posible con los pesos originales en formato nativo de PaddlePaddle. El modelo se enmarca en la familia PaddleOCR-VL y emplea una arquitectura de tipo image-text-to-text con un grafo compatible con Qwen2-VL, según declara el autor de la conversión. El contexto máximo y los idiomas soportados no están documentados en la información disponible.

La conversión incluye únicamente una variante en precisión F16 (2,39 GB), con metadatos de tokenizador y preprocesamiento embebidos, y ha sido validada mediante paridad de tokens generados frente al modelo Python original en cinco peticiones congeladas. Es una pieza relevante para quien necesite OCR local sin GPU, aunque su ecosistema de despliegue está limitado al runtime CrispEmbed y no es compatible con llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Image-text-to-text con grafo compatible con Qwen2-VL (perfil `qwen2vl`, `paddleocr_vl.runtime_profile = upstream-1.5`) |
| Parámetros totales | 943.350.384 (según safetensors del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16 (única variante publicada en este repo); el autor menciona que las variantes cuantizadas se producen con `crispembed-quantize`, pero no se listan en la tabla de ficheros |
| Idiomas soportados | No disponible (la model card no los enumera; los fixtures de validación incluyen alemán, japonés y fraktur) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16); el modelo base original en safetensors/PaddlePaddle |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 es un modelo de visión-lenguaje orientado a OCR y parsing de documentos. La conversión GGUF declara una arquitectura de grafo compatible con Qwen2-VL (`general.architecture = qwen2vl`), con un perfil de runtime específico (`upstream-1.5`) que activa el preprocesamiento original, el position embedding interpolado y operadores exactos. El modelo combina un codificador visual con un decodificador de lenguaje; la model card de la conversión no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO, por lo que esos datos deben consultarse en la model card upstream.

La conversión a GGUF fue puramente de formato: renombrado de tensores, casting y embebido de metadatos de tokenizador y preprocesamiento, sin entrenamiento, fine-tuning ni merge de pesos. El proceso se realizó con el conversor `models/convert-paddleocr-vl-to-gguf.py` sobre la revisión fijada `ca6cbfe01cd8f7a226fdc4d0fcfed35f81695e0f`. La validación de paridad se hizo en CPU con decodificación greedy: las ramas de referencia F32 reproducen exactamente los IDs de tokens del modelo Python original en cinco peticiones congeladas (17, 18, 43, 150 y 23 tokens generados), y la variante F16 también es exacta en IDs de tokens en esos mismos cinco casos.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) con salida de texto plano.
- Reconocimiento de fórmulas matemáticas mediante prompt específico (`Formula Recognition:`).
- Procesamiento de escrituras no latinas: los fixtures de validación incluyen japonés y fraktur, además de alemán.
- Parsing de documentos: la model card etiqueta el modelo con `document-parsing` y `paddleocr`.
- Ejecución en CPU mediante el runtime nativo ggml de CrispEmbed.
- Soporte de preprocesamiento original, position embedding interpolado y operadores exactos activados por defecto en el perfil `upstream-1.5`.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión general, audio: no disponible (el modelo está especializado en OCR, no en comprensión visual general).

## Casos de uso

- Digitalización de documentos escaneados en local: el modelo convierte imágenes de páginas en texto sin necesidad de GPU, usando el runtime CrispEmbed sobre CPU, lo que encaja en entornos con requisitos de privacidad o sin acelerador.
- Extracción de texto de capturas y facturas: al ser un modelo de OCR especializado, puede integrarse en pipelines de ingesta documental para extraer líneas de texto de imágenes de recibos o formularios.
- Reconocimiento de fórmulas científicas: mediante el prompt `Formula Recognition:` se pueden procesar imágenes de ecuaciones y obtener su representación textual, útil en digitalización de apuntes o papers.
- Procesamiento de documentos multilingües con escrituras no latinas: los fixtures validados incluyen japonés y fraktur, por lo que es adecuado para archivos históricos o documentación en esas escrituras, aunque la cobertura idiomática no está documentada formalmente.
- OCR embebido en aplicaciones de escritorio: al ser un GGUF de 2,39 GB ejecutable en CPU, puede empaquetarse en herramientas de escritorio o CLI para reconocimiento de texto sin dependencia de servicios en la nube.
- Preprocesamiento para pipelines RAG sobre documentos escaneados: el texto extraído por OCR puede alimentar un sistema de recuperación aumentada, usando este modelo como etapa de conversión imagen-texto.
- Validación y auditoría de conversiones GGUF: el repo incluye manifiesto, hashes y recibos de paridad, lo que lo hace útil como referencia para verificar conversiones de modelos PaddlePaddle a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta paridad de tokens generados frente al modelo Python original en cinco peticiones congeladas (CPU, greedy), sin métricas agregadas de precisión (CER/WER) sobre corpus de documentos. Se menciona un CER de 0,0208 en el fixture japonés bajo la decodificación de producción con `no_repeat_ngram=3`, pero ese valor corresponde a un caso aislado y no a un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso validado, que se ejecuta en CPU; para la variante F16 de 2,39 GB, una GPU con al menos 4 GB de VRAM sería suficiente en teoría, pero los backends GPU no están verificados según la model card.
- GPU recomendadas: no verificadas por el autor; no se han validado backends GPU.
- ¿Cabe en GPU consumer? Sí en términos de tamaño (F16 de 2,39 GB), pero la model card indica explícitamente que los backends GPU no están verificados.
- Opciones de despliegue: runtime nativo ggml de CrispEmbed (`crispembed -m ... --ocr`). No es compatible con llama.cpp (los ficheros no son pares mmproj de llama.cpp). vLLM, TGI y Ollama no están soportados según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| cstr/paddleocr-vl-1.8-GGUF (esta ficha) | 943 M | No disponible | Apache-2.0 | GGUF F16, runtime CrispEmbed | Conversión de formato sin reentrenamiento; validación CPU greedy |
| PaddlePaddle/PaddleOCR-VL-1.8 (modelo base) | 943 M | No disponible | Apache-2.0 | Pesos PaddlePaddle originales | Modelo upstream de Baidu; referencia de paridad |
| Otros modelos OCR-VL de la familia PaddleOCR | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La conversión solo publica la variante F16; no hay variantes cuantizadas listadas en la tabla de ficheros, pese a que el autor menciona que se producen con `crispembed-quantize`.
- No es compatible con llama.cpp: los ficheros no son pares mmproj de llama.cpp y dependen del perfil PaddleOCR-VL del runtime CrispEmbed.
- Los backends GPU no están verificados; la validación de paridad se realizó únicamente en CPU con decodificación greedy.
- No se han verificado documentos multipágina, páginas largas más allá de las cinco peticiones congeladas, benchmarks agregados de documentos ni las etapas del pipeline PP-DocLayout.
- La decodificación de producción de CrispEmbed aplica `no_repeat_ngram=3`, que en el fixture japonés elimina un salto de línea legítimamente repetido (CER 0,0208); ese comportamiento está bajo revisión.
- Los presupuestos estrictos de 0,002 en capas visuales tardías no se cumplen (rel_rms <= 1e-5 en F32; F16 añade la norma final del LLM), aunque los IDs y el texto decodificados son exactos.
- La cobertura de idiomas no está documentada formalmente; los fixtures validados no constituyen una garantía de cobertura.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a PaddlePaddle Authors y conservar el aviso de cambios de la sección 4(b) de Apache-2.0.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/paddleocr-vl-1.8-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Revisión fijada del modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/ca6cbfe01cd8f7a226fdc4d0fcfed35f81695e0f
- Runtime CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
