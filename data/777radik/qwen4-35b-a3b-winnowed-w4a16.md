# 777Radik/Qwen4-35B-A3B-Winnowed-W4A16

## Resumen
Qwen4-35B-A3B-Winnowed-W4A16 es una cuantizacion de 4 bits (W4A16, solo pesos) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario 777Radik. El checkpoint se almacena en formato AWQ GEMM (grupo de 64 canales de entrada, con punto cero) y se distribuye para su carga en vLLM mediante `quant_method: awq`. El modelo base es un MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, y la tarea declarada en el pipeline es image-text-to-text.

La particularidad de esta variante, denominada "Winnowed", es una correccion dirigida a un fallo del modelo base: la sustitucion de palabras (word substitution), es decir, la aparicion de palabras en ingles o caracteres chinos dentro de respuestas escritas en otro idioma (por ejemplo, "судна构成" o "Ограничение并发"). La correccion no reentrena pesos: aplica una ganancia por canal de salida a cinco expertos enrutados de la capa 39, multiplicada directamente en las escalas de grupo de `down_proj`, por lo que no anade coste en inferencia.

El interes practico del modelo es doble: permite ejecutar un MoE multimodal de 35B en hardware con menos VRAM que la version BF16, y documenta con una metodologia reproducible (benchmark LCB, 6586 prompts en 15 idiomas) que el problema de confusion de idioma es una conducta del modelo base y no un artefacto de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas de decoder, con embeddings PLE n-gram |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (4 bits solo pesos), AWQ GEMM, grupo de 64 canales de entrada con punto cero |
| Idiomas soportados | en, ru, zh, ja, ko, ar, hi, de, es, fr, it, pt, tr, vi, id |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (indexado en `model.safetensors.index.json`), shards PLE `model-ple-*.safetensors` (~41 GB) |

## Arquitectura y entrenamiento
El modelo deriva de Qwen/Qwen4-35B-A3B, un Mixture of Experts con 40 capas de decoder. En la cuantizacion publicada, todos los pesos de los expertos enrutados de las 40 capas se almacenan como enteros de 4 bits con una escala y un punto cero por cada grupo de 64 canales de entrada. El checkpoint conserva el mismo layout que un AWQ estandar y se carga con `quant_method: awq` en vLLM. Ademas, el modelo base incluye embeddings PLE n-gram almacenados en shards separados de aproximadamente 41 GB.

No se ha reentrenado ningun peso. La unica modificacion respecto a una cuantizacion AWQ convencional consiste en una ganancia entrenada por canal de salida (2048 canales) aplicada a cinco expertos de la capa 39: los expertos 61, 109 y 175 con ganancia media 1.50, y los expertos 122 y 186 con ganancia media 1.00. La ganancia se multiplica en las escalas de grupo de `down_proj`, de modo que no introduce operaciones adicionales en tiempo de inferencia. Segun el autor, el trazado del fallo identifico a los expertos 61, 109 y 175 como responsables de empujar el siguiente token de vuelta hacia el sistema de escritura de la respuesta, empuje que a veces resulta demasiado debil.

El diagnostico se valido replicando 79.807 posiciones en ruso a traves del modelo BF16 y del modelo W4: un token chino ganaba tras uno cirilico 28 veces en BF16 y 29 en W4. Es decir, la cuantizacion desplazaba las sustituciones a otras posiciones pero mantenia el recuento, lo que confirma que la correccion ataca un comportamiento del modelo base.

## Capacidades
- Generacion de texto y modelado de lenguaje en 15 idiomas declarados (en, ru, zh, ja, ko, ar, hi, de, es, fr, it, pt, tr, vi, id).
- Procesamiento multimodal de entrada imagen-texto (`pipeline_tag: image-text-to-text`).
- Razonamiento de tipo MoE con 3B de parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Inferencia optimizada en vLLM con cuantizacion AWQ W4A16.
- Correccion especifica de confusion de idioma en respuestas no inglesas, con mejora medida en las metricas LPR y WPR del benchmark LCB.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso
- Atencion al cliente multilingue: el modelo cubre 15 idiomas y la variante Winnowed reduce la aparicion de palabras en ingles o caracteres chinos en respuestas en ruso, arabe, hindi, coreano, japones, aleman, espanol, frances, italiano, portugues, turco, vietnamita e indonesio, un fallo especialmente visible en produccion cuando el usuario escribe en un idioma no ingles.
- Despliegue de un MoE de 35B en infraestructura limitada: la cuantizacion W4A16 reduce el peso de los expertos enrutados a 4 bits, lo que permite servir el modelo en vLLM con menos VRAM que la version BF16 y con el mismo layout de checkpoint AWQ.
- Procesamiento de documentos con imagen y texto: al estar etiquetado como image-text-to-text, puede emplearse en pipelines de extraccion o descripcion de contenido visual combinado con texto, aunque no se detallan capacidades de vision en la informacion disponible.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye una comparativa reproducible entre W4 sin correccion, Winnowed y una cuantizacion NVFP4 de terceros (jesdga/Qwen4-35B-A3B-Basalt) sobre el benchmark LCB, util como referencia metodologica para equipos que evaluan cuantizaciones.
- Generacion de contenido en idiomas con escritura no latina: las metricas WPR (word-level pass rate, ausencia de palabras en ingles) mejoran de 55.6 a 62.1 en el agregado crosslingual y de 69.5 a 73.8 en el agregado monolingue, lo que resulta relevante para productos editoriales o de soporte en ruso, arabe, hindi, coreano, japones y chino.
- Investigacion sobre confusion de idioma en LLM: el modelo documenta el diagnostico por experto (capa 39, expertos 61, 109, 122, 175, 186) y el metodo de compensacion por canal, aplicable a otros MoE cuantizados con el mismo problema.

## Benchmarks y rendimiento
Los resultados publicados corresponden al Language Confusion Benchmark (LCB), con 6586 prompts en 15 idiomas, generacion con vLLM, thinking desactivado y limite de 768 tokens nuevos. Las metricas son LPR (line-level pass rate, proporcion de respuestas con todas las lineas en el idioma solicitado) y WPR (word-level pass rate, proporcion de respuestas sin palabras en ingles, calculada solo para idiomas con escritura no latina). Aproximadamente el 43 % de las respuestas alcanzo el limite de 768 tokens en todos los brazos y se puntuo sobre el texto truncado.

Modo crosslingual (prompt en ingles, respuesta en el idioma objetivo), agregado de los 15 idiomas:

| Metrica | W4 | Winnowed | NVFP4 |
|---|---|---|---|
| LPR | 75.1 | 75.7 | 75.3 |
| WPR | 55.6 | 62.1 | 57.7 |

Modo monolingue (prompt y respuesta en el mismo idioma), agregado de los 15 idiomas:

| Metrica | W4 | Winnowed | NVFP4 |
|---|---|---|---|
| LPR | 85.5 | 85.1 | 85.7 |
| WPR | 69.5 | 73.8 | 72.0 |

Resultados destacados por idioma en crosslingual: en ruso, WPR pasa de 45.3 (W4) a 76.0 (Winnowed) frente a 55.1 (NVFP4), con LPR de 90.1; en arabe, WPR de 58.6 a 68.9; en hindi, de 45.8 a 50.3. En japones, en cambio, WPR baja de 51.8 a 42.7. En monolingue ruso, WPR sube de 69.2 a 89.6 y LPR de 91.0 a 96.0.

El autor advierte de ruido entre ejecuciones: tres repeticiones de los subconjuntos de chino y japones dieron una dispersion de 1 a 13 puntos para el mismo modelo y configuracion, por lo que diferencias de pocos puntos entre ejecuciones individuales no son significativas. El modelo BF16 no se ejecuto en estos benchmarks porque no cabia completo en el host de pruebas con vLLM; la unica comparacion con BF16 es el replay de posiciones mencionado en la seccion de arquitectura.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 25.6 GB en disco, pero los shards PLE n-gram (`model-ple-*.safetensors`) suman aproximadamente 41 GB adicionales, por lo que el checkpoint completo requiere del orden de 65-70 GB de almacenamiento y una VRAM comparable para cargarlo en vLLM sin offload. No se proporciona una estimacion oficial de VRAM de inferencia.
- El autor indica que el modelo BF16 no cabe como modelo completo en su host de pruebas con vLLM, lo que situa el requisito de la version BF16 por encima de la capacidad de ese host; la version W4A16 esta pensada precisamente para reducir ese requisito.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de checkpoint, el despliegue completo apunta a GPU de centro de datos (A100 80 GB, H100 80 GB) o a configuraciones multi-GPU; no hay datos que confirmen el comportamiento en GPU de consumo.
- Opciones de despliegue: vLLM es la libreria declarada (`library_name: vllm`) y el checkpoint se carga como AWQ (`quant_method: awq`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota critica: segun la model card, los shards PLE n-gram estaban aun subiendose en el momento de la publicacion, por lo que el checkpoint estaba incompleto y no cargaba; `model.safetensors.index.json` ya los lista.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | LCB crosslingual LPR / WPR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Winnowed-W4A16 (este) | 35B totales / 3B activos | AWQ W4A16, grupo 64 | no disponible | 75.7 / 62.1 | Apache 2.0 | Hugging Face, 43 descargas, 0 likes |
| Qwen4-35B-A3B W4 (sin correccion) | 35B / 3B | AWQ W4A16 | no disponible | 75.1 / 55.6 | Apache 2.0 (base) | Referencia interna del autor |
| jesdga/Qwen4-35B-A3B-Basalt | 35B / 3B | NVFP4 | no disponible | 75.3 / 57.7 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B | BF16 | no disponible | no medido en LCB | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, que es lo que documenta la model card. No se dispone de datos frente a modelos de otros fabricantes.

## Limitaciones y advertencias
- Checkpoint potencialmente incompleto: en el momento de la publicacion faltaban los shards PLE n-gram (`model-ple-*.safetensors`, ~41 GB) y el modelo no cargaba. Verificar que el repositorio este completo antes de usarlo.
- Confusion de idioma residual: la correccion reduce pero no elimina las sustituciones de palabras. En crosslingual japones, WPR empeora de 51.8 a 42.7 respecto a W4, y en hindi la mejora es marginal (45.8 a 50.3). En chino, LPR baja de 59.9 a 57.2 en crosslingual y de 64.0 a 61.0 en monolingue.
- Ruido de medicion: la dispersion entre ejecuciones es de 1 a 13 puntos en chino y japones, por lo que las diferencias pequenas en los benchmarks no deben interpretarse como mejoras reales.
- Truncamiento: cerca del 43 % de las respuestas del benchmark alcanzaron el limite de 768 tokens y se evaluaron truncadas, lo que afecta a la comparabilidad de las metricas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; se trata de un modelo de lenguaje y aplican los riesgos habituales.
- Longitud de contexto: no disponible, lo que impide valorar su idoneidad para tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los shards PLE deben verificarse por separado.
- La ganancia de la capa 39 se aplica solo a cinco de los expertos enrutados de esa capa; no hay evidencia publicada de que el ajuste se generalice a otros dominios o idiomas fuera del LCB.
- El modelo base BF16 no se evaluo en los benchmarks por limitaciones de hardware del autor, de modo que no existe una referencia completa del impacto de la cuantizacion en tareas distintas de la confusion de idioma.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/777Radik/Qwen4-35B-A3B-Winnowed-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4 de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Language Confusion Benchmark: https://github.com/for-ai/language-confusion
