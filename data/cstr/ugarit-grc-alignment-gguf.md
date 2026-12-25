# cstr/ugarit-grc-alignment-GGUF

## Resumen

Ugarit Ancient Greek alignment GGUF es una conversión a formato GGUF del modelo UGARIT/grc-alignment, un XLM-RoBERTa especializado en alineamiento de palabras entre textos en griego antiguo y sus traducciones a inglés, latín, georgiano, italiano y portugués. Lo publica el usuario cstr a partir del modelo original del proyecto Ugarit, y está pensado para integrarse en CrispEmbed y CrispFolio, dos herramientas de procesamiento de textos clásicos.

El problema que resuelve es concreto: dado un par de frases (original griego y traducción), identificar qué palabra de la traducción renderiza cada palabra del original. Con 249.101.568 parámetros y una ventana de contexto propia de XLM-RoBERTa (no documentada en la información disponible), el modelo ofrece una tasa de error de alineamiento del 21,5 % en griego–inglés y del 10,7 % en griego–latín sobre los estándares de oro del proyecto Ugarit.

Su relevancia ahora es práctica: la conversión a GGUF con cuantización de 8 y 4 bits reduce el peso a 272 MB y 242 MB respectivamente, lo que permite ejecutar alineamiento en CPU o en GPUs de consumo dentro de flujos filológicos, sin depender de un servicio en la nube. Además, la model card documenta explícitamente el cumplimiento del artículo 53 del Reglamento (UE) 2024/1689 (EU AI Act), un detalle cada vez más exigido en repositorios de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (12 capas, solo se conservan los embeddings y las 8 primeras capas) |
| Parametros totales | 249.101.568 (modelo completo); el GGUF conserva embeddings y 8 de 12 capas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (272 MB) y q4_k (242 MB); recomendada q8_0 |
| Idiomas soportados | Griego antiguo (grc), latín (la), inglés (en), italiano (it), portugués (pt), georgiano (ka) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (GGML) |

## Arquitectura y entrenamiento

El modelo base es un XLM-RoBERTa de 12 capas entrenado para alineamiento de palabras mediante el método de awesome-align (Dou & Neubig, 2021): softmax sobre la matriz de similitud entre tokens con un umbral de 0,001. En esta conversión a GGUF se han eliminado las capas 9 a 12, ya que la comparación entre palabras se realiza en la capa 8; el umbral y la capa utilizada quedan almacenados en los propios archivos.

El entrenamiento lo documentan, en la medida en que lo hacen, los autores originales del proyecto Ugarit. No hubo entrenamiento, ajuste fino ni fusión en esta conversión: solo cuantización y recorte de capas. Los datos de entrenamiento del modelo original proceden del proyecto Ugarit y cubren griego antiguo con traducciones a inglés, latín, georgiano, italiano y portugués. Los datos de entrenamiento del upstream se detallan en las publicaciones de Ugarit.

## Capacidades

- Alineamiento de palabras entre griego antiguo y traducciones en inglés, latín, georgiano, italiano y portugués.
- Devuelve pares (palabra origen, palabra destino, puntuación) mediante la función `align_words` de CrispEmbed.
- Interfaz de línea de comandos para alineamiento rápido de pares de frases.
- Respeto de puntuación como tokens separados (requisito documentado del método).
- No es un modelo generativo: no produce texto, razonamiento, código ni capacidades conversacionales.
- Sin soporte documentado de tool calling, agentes, visión ni audio.

## Casos de uso

- Edición filológica de textos griegos: dado un pasaje de la Ilíada o de Jenofonte y su traducción, obtener automáticamente la correspondencia palabra a palabra para anotar ediciones críticas o alinear ediciones bilingües.
- Creación de ediciones interlineales: usar la salida de `align_words` para generar tablas de correspondencia entre original y traducción en formatos de publicación digital.
- Enseñanza de griego antiguo: construir ejercicios de vocabulario contextualizados mostrando qué palabra griega traduce cada término de la versión inglesa o latina.
- Investigación en traducción comparada: comparar cómo distintas traducciones al inglés, italiano o portugués renderizan las mismas palabras griegas, usando la matriz de alineamiento como dato cuantitativo.
- Pipelines de digitalización de corpus clásicos: integrar el modelo en CrispEmbed/CrispFolio para procesar colecciones de textos bilingües en CPU (272 MB en q8_0) sin depender de GPU.
- Análisis de latín como lengua puente: aprovechar el buen rendimiento griego–latín (10,7 % de error) para alinear ediciones greco-latinas de la tradición clásica.
- Control de calidad de traducciones generadas: alinear una traducción automática con el original griego para detectar omisiones o desalineaciones a nivel de palabra.

## Benchmarks y rendimiento

Tasa de error de alineamiento (Alignment Error Rate, menor es mejor) sobre los estándares de oro de Ugarit para griego antiguo (374 pares de frases, enlaces solo entre palabras):

| Modelo | Tamaño | Griego–Inglés | Griego–Latín |
|---|---|---|---|
| UGARIT/grc-alignment (precisión completa) | No disponible | 21,4 % | 10,6 % |
| ugarit-grc-alignment-q8_0.gguf | 272 MB | 21,5 % | 10,7 % |
| ugarit-grc-alignment-q4_k.gguf | 242 MB | 21,3 % | 10,5 % |

La cuantización introduce una pérdida mínima: en griego–inglés, q4_k empeora ligeramente respecto a precisión completa (21,3 % frente a 21,4 %), y en griego–latín, q8_0 y q4_k quedan a una décima del modelo original. No hay datos de benchmarks para georgiano, italiano o portugués, ni resultados de MMLU, HumanEval o GSM8K (no son aplicables a esta tarea).

## Requisitos de hardware

- VRAM estimada: unos 300 MB en q8_0 y 260 MB en q4_k, dado que el repo completo ocupa 0,5 GB y el archivo q8_0 pesa 272 MB (cabe en cualquier GPU y en CPU).
- GPU recomendadas: no se requiere GPU; cualquier GPU de consumo desde una GTX 1050 o RTX 3060 es suficiente y sobra. A100 o H100 no aportan ventaja para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con más de 1 GB de VRAM; también en CPU con llama.cpp.
- Opciones de despliegue: CrispEmbed (versión posterior a 0.17.21, o compilada desde la rama principal hasta que se publique) y CrispFolio; GGUF permite además carga con llama.cpp u otras herramientas compatibles con el formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (grc–en / grc–la) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cstr/ugarit-grc-alignment-GGUF (q8_0) | 249M (8 capas activas) | No disponible | 21,5 % / 10,7 % | CC BY 4.0 | Hugging Face |
| UGARIT/grc-alignment | No disponible (XLM-RoBERTa) | No disponible | 21,4 % / 10,6 % | CC BY 4.0 | Hugging Face |
| awesome-align (Dou & Neubig, 2021) | No disponible | No disponible | Método de referencia; sin resultados grc en esta ficha | No disponible | GitHub |

No hay en la información proporcionada resultados de otros modelos de alineamiento para griego antiguo con los que comparar; la comparativa se limita al upstream y al método de referencia.

## Limitaciones y advertencias

- El modelo fue entrenado, entre otros, con la Ilíada y con Jenofonte, textos de los que procede parte del estándar de oro por lo que el error en otros autores o géneros puede ser mayor.
- Griego–inglés presenta un error notablemente superior (21,5 %) que griego–latín (10,7 %); para otras combinaciones de idiomas no hay métricas publicadas.
- No es un modelo generativo: cualquier uso esperado de generación de texto, razonamiento, código o conversación no es aplicable.
- Requiere CrispEmbed posterior a 0.17.21 (o compilación desde main) para funcionar; la interfaz de alineamiento no está disponible en versiones anteriores.
- La puntuación debe pasarse como palabras separadas; los tokens mal separados reducen la calidad del alineamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución; este repositorio no otorga derechos adicionales respecto al upstream.
- Bajo el Reglamento (UE) 2024/1689 (EU AI Act, art. 53), los autores originales del upstream siguen siendo los proveedores del modelo; la conversión a GGUF no altera esa responsabilidad.
- La cuantización a 4 bits (q4_k) está disponible pero no se recomienda: la model card indica q8_0 como recomendada, y CrispFolio solo lee el archivo q8_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/ugarit-grc-alignment-GGUF
- Modelo base upstream: https://huggingface.co/UGARIT/grc-alignment
- CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- CrispFolio: https://github.com/CrispStrobe/CrispFolio
- Guía de alineamiento de palabras: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/word-alignment.md
- Estándares de oro de Ugarit: https://github.com/UgaritAlignment/Alignment-Gold-Standards
- Yousef, Palladino, Shamsian, d'Orange Ferreira & Ferreira dos Reis (2022), LREC: https://aclanthology.org/2022.lrec-1.634
- Yousef, Palladino, Wright & Berti (2022), LT4HALA: https://aclanthology.org/2022.lt4hala2022-1.14
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Archivo q8_0: https://huggingface.co/cstr/ugarit-grc-alignment-GGUF/resolve/main/ugarit-grc-alignment-q8_0.gguf
- Archivo q4_k: https://huggingface.co/cstr/ugarit-grc-alignment-GGUF/resolve/main/ugarit-grc-alignment-q4_k.gguf
